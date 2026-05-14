"""
Web App Flask para BOT SAP FB02
Permite subir un archivo Excel, validar formato y ejecutar el bot.
"""

import os
import sys
import csv
import time
import threading
from pathlib import Path
from uuid import uuid4
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import openpyxl

# Importar el módulo del bot FB02
sys.path.insert(0, str(Path(__file__).parent))
from fb02_bot import (
    conectar_sap, procesar_documento, normalizar_encabezado, 
    obtener_valor_fila, ALIASES_BELNR, ALIASES_BUKRS, ALIASES_GJAHR,
    SUCCESS, SAP_ERROR, SKIP
)

app = Flask(__name__, template_folder='../templates', static_folder='../static')
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max
app.config['UPLOAD_FOLDER'] = Path(__file__).parent.parent / 'uploads'
app.config['UPLOAD_FOLDER'].mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {'xlsx', 'xls', 'csv'}
JOBS = {}
JOBS_LOCK = threading.Lock()


def archivo_permitido(filename: str) -> bool:
    """Valida que el archivo sea Excel o CSV."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def leer_excel(ruta: Path) -> list[dict]:
    """Lee un archivo Excel y devuelve lista de diccionarios."""
    registros = []
    try:
        if ruta.suffix.lower() in ['.xlsx', '.xls']:
            workbook = openpyxl.load_workbook(ruta)
            sheet = workbook.active
            encabezados = [celda.value for celda in sheet[1]]
            
            for fila_num in range(2, sheet.max_row + 1):
                fila = {}
                for col_num, encabezado in enumerate(encabezados, start=1):
                    if encabezado:
                        fila[encabezado] = sheet.cell(fila_num, col_num).value or ""
                registros.append(fila)
        else:
            # CSV
            with open(ruta, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for fila in reader:
                    registros.append(fila)
    except Exception as e:
        raise ValueError(f"Error al leer archivo: {e}")
    return registros


def validar_registros(registros: list[dict]) -> tuple[bool, str, list]:
    """Valida que los registros tengan los campos requeridos."""
    if not registros:
        return False, "El archivo está vacío.", []
    
    # Detectar si tiene los campos necesarios
    primer_registro = registros[0]
    tiene_belnr = any(normalizar_encabezado(k) in ALIASES_BELNR for k in primer_registro.keys())
    tiene_bukrs = any(normalizar_encabezado(k) in ALIASES_BUKRS for k in primer_registro.keys())
    tiene_gjahr = any(normalizar_encabezado(k) in ALIASES_GJAHR for k in primer_registro.keys())
    
    if not (tiene_belnr and tiene_bukrs and tiene_gjahr):
        return False, "El archivo debe tener columnas: N Documento (o BELNR), Sociedad (o BUKRS), Ejercicio (o GJAHR).", []
    
    # Validar que no haya filas completamente vacías
    filas_validas = []
    filas_invalidas = []
    for i, reg in enumerate(registros, start=2):
        belnr = obtener_valor_fila(reg, ALIASES_BELNR)
        bukrs = obtener_valor_fila(reg, ALIASES_BUKRS)
        gjahr = obtener_valor_fila(reg, ALIASES_GJAHR)
        
        if belnr and bukrs and gjahr:
            filas_validas.append(reg)
        else:
            filas_invalidas.append(f"Fila {i}: datos incompletos")
    
    if not filas_validas:
        return False, f"No hay filas con datos válidos. {', '.join(filas_invalidas[:3])}", []
    
    msg = f"✓ Validación OK: {len(filas_validas)} documento(s) válido(s)"
    if filas_invalidas:
        msg += f" ({len(filas_invalidas)} fila(s) incompleta(s) serán omitidas)"
    
    return True, msg, filas_validas


def _crear_resumen(contadores: dict, total: int) -> dict:
    return {
        'success': contadores[SUCCESS],
        'sap_error': contadores[SAP_ERROR],
        'skip': contadores[SKIP],
        'total': total,
    }


def _ejecutar_job(job_id: str, registros: list[dict]):
    """Ejecuta un lote en segundo plano y actualiza avance del job."""
    total = len(registros)
    resultados = []
    contadores = {SUCCESS: 0, SAP_ERROR: 0, SKIP: 0}

    with JOBS_LOCK:
        JOBS[job_id]['status'] = 'running'
        JOBS[job_id]['total'] = total

    try:
        session = conectar_sap()
    except RuntimeError as e:
        with JOBS_LOCK:
            JOBS[job_id]['status'] = 'error'
            JOBS[job_id]['error'] = str(e)
        return
    except Exception as e:
        with JOBS_LOCK:
            JOBS[job_id]['status'] = 'error'
            JOBS[job_id]['error'] = f'Error inesperado conectando a SAP: {e}'
        return

    for i, fila in enumerate(registros, start=1):
        belnr = obtener_valor_fila(fila, ALIASES_BELNR)
        bukrs = obtener_valor_fila(fila, ALIASES_BUKRS)
        gjahr = obtener_valor_fila(fila, ALIASES_GJAHR)

        estado, detalle = procesar_documento(session, belnr, bukrs, gjahr)
        contadores[estado] += 1

        resultados.append({
            'documento': belnr,
            'sociedad': bukrs,
            'ejercicio': gjahr,
            'estado': estado,
            'detalle': detalle,
        })

        with JOBS_LOCK:
            JOBS[job_id]['processed'] = i
            JOBS[job_id]['current_document'] = belnr
            JOBS[job_id]['progress_pct'] = int((i / total) * 100) if total else 100
            JOBS[job_id]['resumen'] = _crear_resumen(contadores, total)

        time.sleep(0.5)

    with JOBS_LOCK:
        JOBS[job_id]['status'] = 'done'
        JOBS[job_id]['resultados'] = resultados
        JOBS[job_id]['resumen'] = _crear_resumen(contadores, total)
        JOBS[job_id]['progress_pct'] = 100


@app.route('/')
def index():
    """Página principal de carga."""
    return render_template('index.html')


@app.route('/api/health/sap', methods=['GET'])
def health_sap():
    """Verifica si SAP GUI tiene una sesión activa y disponible para scripting."""
    try:
        conectar_sap()
        return jsonify({
            'ok': True,
            'mensaje': 'Conexión SAP disponible. Puedes ejecutar el bot.'
        })
    except RuntimeError as e:
        return jsonify({
            'ok': False,
            'error': str(e)
        }), 503
    except Exception as e:
        return jsonify({
            'ok': False,
            'error': f'Error verificando SAP: {e}'
        }), 500


@app.route('/api/validar', methods=['POST'])
def validar():
    """Valida el archivo subido."""
    if 'archivo' not in request.files:
        return jsonify({'ok': False, 'error': 'No se subió archivo.'}), 400
    
    file = request.files['archivo']
    if file.filename == '':
        return jsonify({'ok': False, 'error': 'Selecciona un archivo.'}), 400
    
    if not archivo_permitido(file.filename):
        return jsonify({'ok': False, 'error': 'Solo se permiten archivos Excel (.xlsx, .xls) o CSV.'}), 400
    
    try:
        # Guardar archivo temporal
        filename = secure_filename(file.filename)
        ruta_temp = app.config['UPLOAD_FOLDER'] / filename
        file.save(str(ruta_temp))
        
        # Leer y validar
        registros = leer_excel(ruta_temp)
        ok, msg, filas_validas = validar_registros(registros)

        return jsonify({
            'ok': ok,
            'mensaje': msg,
            'cantidad': len(filas_validas) if ok else 0,
            'registros': filas_validas if ok else []
        })
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)}), 500


@app.route('/api/ejecutar', methods=['POST'])
def ejecutar():
    """Inicia ejecución asíncrona del bot FB02 y devuelve id de seguimiento."""
    try:
        data = request.get_json(silent=True) or {}
        registros = data.get('registros', [])
        
        if not registros:
            return jsonify({'ok': False, 'error': 'No hay registros para procesar.'}), 400

        job_id = str(uuid4())
        with JOBS_LOCK:
            JOBS[job_id] = {
                'status': 'queued',
                'total': len(registros),
                'processed': 0,
                'progress_pct': 0,
                'current_document': '',
                'resultados': [],
                'resumen': {'success': 0, 'sap_error': 0, 'skip': 0, 'total': len(registros)},
                'error': '',
            }

        worker = threading.Thread(target=_ejecutar_job, args=(job_id, registros), daemon=True)
        worker.start()

        return jsonify({
            'ok': True,
            'job_id': job_id,
            'mensaje': 'Ejecución iniciada.'
        })
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)}), 500


@app.route('/api/ejecutar/estado/<job_id>', methods=['GET'])
def estado_ejecucion(job_id: str):
    """Consulta estado y avance de una ejecución asíncrona."""
    with JOBS_LOCK:
        job = JOBS.get(job_id)

    if not job:
        return jsonify({'ok': False, 'error': 'Job no encontrado.'}), 404

    if job['status'] == 'done':
        return jsonify({
            'ok': True,
            'status': 'done',
            'processed': job['processed'],
            'total': job['total'],
            'progress_pct': job['progress_pct'],
            'current_document': job['current_document'],
            'resultados': job['resultados'],
            'resumen': job['resumen'],
        })

    if job['status'] == 'error':
        return jsonify({
            'ok': False,
            'status': 'error',
            'processed': job['processed'],
            'total': job['total'],
            'progress_pct': job['progress_pct'],
            'error': job['error'],
        }), 500

    return jsonify({
        'ok': True,
        'status': job['status'],
        'processed': job['processed'],
        'total': job['total'],
        'progress_pct': job['progress_pct'],
        'current_document': job['current_document'],
        'resumen': job['resumen'],
    })


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
