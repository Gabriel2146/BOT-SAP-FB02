"""
autor: Gabriel Padilla
BOT SAP - Transacción FB02
Lee un archivo CSV con columnas técnicas (BELNR, BUKRS, GJAHR)
o nombres amigables (N Documento, Sociedad, Ejercicio).
Por cada fila, abre el documento en FB02, borra la fecha base (ZFBDT) y graba.

Requisitos:
    pip install pywin32

Uso:
    1. Abrir SAP GUI e iniciar sesión.
    2. Ejecutar: python scripts/fb02_bot.py

Estados de resultado por documento:
    SUCCESS  - El documento fue procesado y grabado correctamente.
    SAP_ERROR - SAP devolvió un mensaje de error en la barra de estado.
    SKIP     - La fila tiene datos incompletos o ocurrió un error inesperado del script.
"""

import csv
import re
import time
import sys
import unicodedata
from pathlib import Path
import win32com.client
import pythoncom


# Rutas base del proyecto (independientes del directorio desde donde se ejecute)
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "input" / "documentos.csv"
RESULTADOS_FILE = BASE_DIR / "output" / "resultados.csv"

PAUSA_ENTRE_DOCS = 1             # Segundos de espera entre documentos

# Estados posibles para cada documento
SUCCESS   = "SUCCESS"
SAP_ERROR = "SAP_ERROR"
SKIP      = "SKIP"

# IDs alternativos de la grilla de posiciones en FB02 (varía según layout/versión SAP)
GRID_BSEG_IDS = [
    "wnd[0]/usr/cntlCTRL_CONTAINERBSEG/shellcont/shell",
    "wnd[0]/usr/cntlGRID1/shellcont/shell",
    "wnd[0]/usr/cntlGRID/shellcont/shell",
    "wnd[0]/usr/subSUBSCREEN_TC:SAPMF05L:1301/cntlGRID1/shellcont/shell",
    "wnd[0]/usr/subSUBSCREEN_TC:SAPMF05L:1301/cntlCTRL_CONTAINERBSEG/shellcont/shell",
]

# Alias de encabezados permitidos en el CSV (normalizados)
ALIASES_BELNR = {
    "belnr",
    "n documento",
    "numero documento",
    "num documento",
    "nro documento",
    "documento",
}

ALIASES_BUKRS = {
    "bukrs",
    "sociedad",
    "codigo sociedad",
    "cod sociedad",
}

ALIASES_GJAHR = {
    "gjahr",
    "ejercicio",
    "ano",
    "anio",
    "year",
}


def conectar_sap():
    """Obtiene la sesión activa de SAP GUI."""
    try:
        # En Flask (hilos), COM debe inicializarse por cada hilo.
        pythoncom.CoInitialize()

        errores = []
        sap_gui_auto = None

        # Intento 1: moniker habitual usado también en VBS.
        try:
            sap_gui_auto = win32com.client.GetObject("SAPGUI")
        except Exception as e:
            errores.append(f"GetObject('SAPGUI'): {e}")

        # Intento 2: Class para algunos entornos/registraciones COM.
        if sap_gui_auto is None:
            try:
                sap_gui_auto = win32com.client.GetObject(Class="SAPGUI")
            except Exception as e:
                errores.append(f"GetObject(Class='SAPGUI'): {e}")

        # Intento 3: control de scripting.
        if sap_gui_auto is None:
            try:
                sap_gui_auto = win32com.client.Dispatch("Sapgui.ScriptingCtrl.1")
            except Exception as e:
                errores.append(f"Dispatch('Sapgui.ScriptingCtrl.1'): {e}")

        if sap_gui_auto is None:
            raise RuntimeError("No se pudo obtener objeto SAP GUI. " + " | ".join(errores))

        application = sap_gui_auto.GetScriptingEngine

        if application.Children.Count == 0:
            raise RuntimeError("SAP GUI abierto, pero sin conexiones activas.")

        connection = application.Children(0)
        if connection.Children.Count == 0:
            raise RuntimeError("No hay sesiones activas en la conexion SAP.")

        session = connection.Children(0)
        return session
    except Exception as e:
        raise RuntimeError(
            f"No se pudo conectar a SAP GUI: {e}. "
            "Asegurate de que SAP GUI esté abierto, con una sesion activa y scripting habilitado."
        )


def esperar_sap(session, timeout_seg: int = 10):
    """Espera hasta que SAP deje de estar ocupado o agote timeout."""
    fin = time.time() + timeout_seg
    while time.time() < fin:
        try:
            if not session.Busy:
                return True
        except Exception:
            # Si no se puede leer Busy, no bloqueamos el flujo.
            return True
        time.sleep(0.2)
    return False


def ir_a_fb02_acceso(session):
    """Fuerza volver a la pantalla de acceso de FB02 antes de procesar cada documento."""
    try:
        session.findById("wnd[0]/tbar[0]/okcd").text = "/nFB02"
        session.findById("wnd[0]").sendVKey(0)
        esperar_sap(session, timeout_seg=8)
    except Exception:
        # Si no se puede forzar navegación, continuamos y dejamos que el flujo falle con detalle.
        pass


def obtener_mensaje_sap(session) -> str:
    """
    Lee la barra de estado de SAP (wnd[0]/sbar) y devuelve el texto del mensaje.
    Devuelve cadena vacía si no hay mensaje o no se puede leer.
    """
    try:
        sbar = session.findById("wnd[0]/sbar")
        return sbar.text.strip()
    except Exception:
        return ""


def hay_error_sap(session) -> tuple[bool, str]:
    """
    Verifica si SAP muestra un mensaje de error/advertencia en la barra de estado.
    Devuelve (True, mensaje) si hay error, (False, "") en caso contrario.
    SAP usa messageType: 'E' = Error, 'W' = Warning, 'A' = Abort.
    """
    try:
        sbar = session.findById("wnd[0]/sbar")
        msg_type = sbar.messageType.strip().upper()
        msg_text = sbar.text.strip()
        if msg_type in ("E", "W", "A"):
            return True, msg_text
        return False, ""
    except Exception:
        # Si no existe messageType, solo revisamos el texto
        msg = obtener_mensaje_sap(session)
        return False, msg


def obtener_grilla_bseg(session, timeout_seg: int = 8):
    """Retorna la grilla de posiciones de FB02 probando IDs alternativos con reintentos."""
    fin = time.time() + timeout_seg
    while time.time() < fin:
        for grid_id in GRID_BSEG_IDS:
            try:
                grid = session.findById(grid_id)
                return grid, grid_id
            except Exception:
                continue
        time.sleep(0.3)
    return None, ""


def normalizar_encabezado(valor: str) -> str:
    """Normaliza encabezados para comparar sin acentos, simbolos o mayusculas."""
    if not valor:
        return ""
    sin_acentos = unicodedata.normalize("NFKD", valor).encode("ascii", "ignore").decode("ascii")
    limpio = re.sub(r"[^a-zA-Z0-9]+", " ", sin_acentos).strip().lower()
    return re.sub(r"\s+", " ", limpio)


def obtener_valor_fila(fila: dict, aliases: set[str]) -> str:
    """Obtiene el valor de la fila usando cualquiera de los encabezados alias."""
    for clave, valor in fila.items():
        if normalizar_encabezado(clave) in aliases:
            return str(valor).strip()
    return ""


def procesar_documento(session, belnr: str, bukrs: str, gjahr: str) -> tuple[str, str]:
    """
    Ejecuta los pasos de FB02 para un documento.

    Retorna:
        (estado, detalle)
        estado  -> SUCCESS | SAP_ERROR | SKIP
        detalle -> mensaje descriptivo o mensaje de SAP
    """
    try:
        # Siempre partir desde la pantalla de acceso FB02
        ir_a_fb02_acceso(session)

        # Maximizar ventana principal
        session.findById("wnd[0]").maximize

        # Ingresar datos del documento
        session.findById("wnd[0]/usr/txtRF05L-BELNR").text = belnr
        session.findById("wnd[0]/usr/ctxtRF05L-BUKRS").text = bukrs
        session.findById("wnd[0]/usr/txtRF05L-GJAHR").text = gjahr
        session.findById("wnd[0]/usr/txtRF05L-GJAHR").caretPosition = len(gjahr)

        # Enter: abrir documento
        session.findById("wnd[0]").sendVKey(0)
        esperar_sap(session, timeout_seg=10)

        # Verificar si SAP rechazó la apertura del documento
        es_error, msg_apertura = hay_error_sap(session)
        if es_error:
            return SAP_ERROR, f"Error al abrir documento: {msg_apertura}"

        # Posicionarse en la columna KTONR y hacer doble clic
        try:
            shell, shell_id = obtener_grilla_bseg(session, timeout_seg=8)
            if shell is None:
                return SKIP, "No se encontró la grilla BSEG con los IDs conocidos."
            shell.currentCellColumn = "KTONR"
            shell.doubleClickCurrentCell()
            esperar_sap(session, timeout_seg=8)
        except Exception as e:
            return SKIP, f"No se pudo acceder a la grilla BSEG ({shell_id}): {e}"

        # Verificar error tras el doble clic
        es_error, msg_grid = hay_error_sap(session)
        if es_error:
            return SAP_ERROR, f"Error al navegar a posición: {msg_grid}"

        # Limpiar fecha base (ZFBDT)
        try:
            session.findById("wnd[0]/usr/ctxtBSEG-ZFBDT").text = ""
            session.findById("wnd[0]/usr/ctxtBSEG-ZFBDT").setFocus
            session.findById("wnd[0]/usr/ctxtBSEG-ZFBDT").caretPosition = 0
        except Exception as e:
            return SKIP, f"No se encontró el campo ZFBDT: {e}"

        # Confirmar cambios (Enter x2)
        session.findById("wnd[0]").sendVKey(0)
        esperar_sap(session, timeout_seg=5)
        session.findById("wnd[0]").sendVKey(0)
        esperar_sap(session, timeout_seg=5)

        # Grabar (F11)
        session.findById("wnd[0]/tbar[0]/btn[11]").press
        esperar_sap(session, timeout_seg=8)

        # Verificar resultado final en barra de estado
        es_error, msg_final = hay_error_sap(session)
        if es_error:
            return SAP_ERROR, f"Error al grabar: {msg_final}"

        msg_ok = obtener_mensaje_sap(session)
        return SUCCESS, msg_ok if msg_ok else "Documento grabado correctamente."

    except Exception as e:
        return SKIP, f"Error inesperado del script: {e}"


def leer_csv(ruta: str):
    """Lee el CSV y devuelve una lista de diccionarios."""
    registros = []
    try:
        with open(ruta, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for fila in reader:
                registros.append(fila)
    except FileNotFoundError:
        print(f"[ERROR] No se encontró el archivo: {ruta}")
        sys.exit(1)
    return registros


def escribir_resultado_csv(resultados: list[dict], ruta: Path = RESULTADOS_FILE):
    """Guarda el resumen de ejecución en un CSV de resultados con encabezados amigables."""
    campos_amigables = ["Documento", "Sociedad", "Ejercicio", "Estado", "Detalle"]
    campos_internos = ["BELNR", "BUKRS", "GJAHR", "ESTADO", "DETALLE"]
    
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos_amigables)
        writer.writerow(dict(zip(campos_amigables, campos_amigables)))
        for resultado in resultados:
            fila_amigable = {
                "Documento": resultado.get("BELNR", ""),
                "Sociedad": resultado.get("BUKRS", ""),
                "Ejercicio": resultado.get("GJAHR", ""),
                "Estado": resultado.get("ESTADO", ""),
                "Detalle": resultado.get("DETALLE", ""),
            }
            writer.writerow(fila_amigable)
    print(f"\nResumen guardado en: {ruta}")


def main():
    print("=" * 55)
    print("  BOT SAP - FB02 Borrar Fecha Base (ZFBDT)")
    print("=" * 55)

    registros = leer_csv(CSV_FILE)
    print(f"Documentos a procesar: {len(registros)}\n")

    try:
        session = conectar_sap()
    except RuntimeError as e:
        print(f"[ERROR] {e}")
        sys.exit(1)
    resultados = []

    contadores = {SUCCESS: 0, SAP_ERROR: 0, SKIP: 0}

    for i, fila in enumerate(registros, start=1):
        belnr = obtener_valor_fila(fila, ALIASES_BELNR)
        bukrs = obtener_valor_fila(fila, ALIASES_BUKRS)
        gjahr = obtener_valor_fila(fila, ALIASES_GJAHR)

        print(f"[{i}/{len(registros)}] BELNR={belnr}  BUKRS={bukrs}  GJAHR={gjahr}")

        if not belnr or not bukrs or not gjahr:
            estado  = SKIP
            detalle = "Fila incompleta o encabezados no reconocidos (use N Documento/Sociedad/Ejercicio o BELNR/BUKRS/GJAHR)."
            print(f"  [{estado}] {detalle}")
        else:
            estado, detalle = procesar_documento(session, belnr, bukrs, gjahr)
            print(f"  [{estado}] {detalle}")

        contadores[estado] += 1
        resultados.append({
            "BELNR":   belnr,
            "BUKRS":   bukrs,
            "GJAHR":   gjahr,
            "ESTADO":  estado,
            "DETALLE": detalle,
        })

        time.sleep(PAUSA_ENTRE_DOCS)

    # Resumen final
    fallidos  = [r for r in resultados if r["ESTADO"] == SAP_ERROR]
    saltados  = [r for r in resultados if r["ESTADO"] == SKIP]

    print("\n" + "=" * 55)
    print("  RESUMEN FINAL")
    print("=" * 55)
    print(f"  SUCCESS   : {contadores[SUCCESS]}")
    print(f"  SAP_ERROR : {contadores[SAP_ERROR]}")
    print(f"  SKIP      : {contadores[SKIP]}")

    if fallidos:
        print("\n  -- Documentos con ERROR de SAP --")
        for r in fallidos:
            print(f"    BELNR={r['BELNR']}  BUKRS={r['BUKRS']}  GJAHR={r['GJAHR']}")
            print(f"      Motivo: {r['DETALLE']}")

    if saltados:
        print("\n  -- Documentos SALTADOS (SKIP) --")
        for r in saltados:
            belnr_label = r['BELNR'] if r['BELNR'] else "(sin BELNR)"
            print(f"    BELNR={belnr_label}  BUKRS={r['BUKRS']}  GJAHR={r['GJAHR']}")
            print(f"      Motivo: {r['DETALLE']}")

    print("=" * 55)

    escribir_resultado_csv(resultados)


if __name__ == "__main__":
    main()
