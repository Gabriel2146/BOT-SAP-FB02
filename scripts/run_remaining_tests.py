# -*- coding: utf-8 -*-
"""
Ejecuta los casos de prueba pendientes de HU-KER-001.
Autor: QA Automatizado - Grupo KFC
Fecha: 2026-05-07
"""

import urllib.request
import urllib.error
import base64
import json
import time

HOST_QA = "sazsappodesa.kfc.com.ec"
PORT_QA = 50000
HOST_S4_8004 = "sazsaps4qas.kfc.com.ec"
PORT_S4_8004 = 8004

def b64(user, pwd):
    return base64.b64encode(f"{user}:{pwd}".encode()).decode()

AUTH_SGERENTE  = b64("SGERENTE", "Password02")
AUTH_BALANZA   = b64("USER_IF_BALA", "inicio2020")
AUTH_SOPORTE   = b64("SOPORTERP", "Erp*2024")
AUTH_JALEJANDRO = b64("jalejandro", "PoDesa*2025")

def post(url, body, auth, timeout=30):
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Authorization", f"Basic {auth}")
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/json")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ms = int((time.time() - t0) * 1000)
            return resp.status, ms, resp.read(512).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        ms = int((time.time() - t0) * 1000)
        return e.code, ms, str(e.reason)
    except Exception as e:
        ms = int((time.time() - t0) * 1000)
        return 0, ms, str(e)

def get(url, auth, timeout=20):
    req = urllib.request.Request(url, method="GET")
    req.add_header("Authorization", f"Basic {auth}")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ms = int((time.time() - t0) * 1000)
            return resp.status, ms, resp.read(256).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        ms = int((time.time() - t0) * 1000)
        return e.code, ms, str(e.reason)
    except Exception as e:
        ms = int((time.time() - t0) * 1000)
        return 0, ms, str(e)

print("=" * 65)
print("HU-KER-001 - Ejecucion de pruebas pendientes")
print(f"Fecha: 2026-05-07  Host QA: {HOST_QA}:{PORT_QA}")
print("=" * 65)

results = []

# TC-QA-020: QueryBusinessPartners (SGERENTE)
print("\n[TC-QA-020] QueryBusinessPartners (GERENTE)...")
body_qbp = {
    "ZLOCALES": "",
    "ZCLASE_INTERLOCUTOR": {"SIGN": "I", "OPTION": "EQ", "LOW": "FLVN00", "HIGH": ""},
    "ZCOD_INTERLOCUTOR":   {"SIGN": "I", "OPTION": "EQ", "LOW": "", "HIGH": ""},
    "ZNOM_INTERLOCUTOR":   {"SIGN": "", "OPTION": "", "LOW": "", "HIGH": ""},
    "ZTIPO_INTERLOCUTOR":  {"SIGN": "", "OPTION": "", "LOW": "", "HIGH": ""},
    "ZCHDAT": {"SIGN": "", "OPTION": "", "LOW": "", "HIGH": ""},
    "ZCRDAT": {"SIGN": "", "OPTION": "", "LOW": "", "HIGH": ""},
    "ZBUKRS": [{"SIGN": "I", "OPTION": "EQ", "LOW": "RINT", "HIGH": ""}],
    "ZGROUP_INTERLOCUTOR": [{"SIGN": "I", "OPTION": "EQ", "LOW": "", "HIGH": ""}]
}
code, ms, body = post(
    f"http://{HOST_QA}:{PORT_QA}/RESTAdapter/GERENTE/QueryBusinessPartners",
    body_qbp, AUTH_SGERENTE)
print(f"  -> HTTP {code}  {ms} ms")
print(f"  -> snippet: {body[:120]}")
results.append(("TC-QA-020", "QueryBusinessPartners", code, ms, body[:200]))

# TC-QA-021: EC/Controlling/Orders (SGERENTE)
print("\n[TC-QA-021] EC/Controlling/Orders...")
body_ord = {
    "request": [{"sociedad_co": "GKFC", "sociedad": "SABA",
        "fecha_liberacion": [{"sign":"I","option":"EQ","low":"2023-02-23","high":""}]}]
}
code, ms, body = post(
    f"http://{HOST_QA}:{PORT_QA}/RESTAdapter/EC/Controlling/Orders",
    body_ord, AUTH_SGERENTE)
print(f"  -> HTTP {code}  {ms} ms")
print(f"  -> snippet: {body[:120]}")
results.append(("TC-QA-021", "EC/Controlling/Orders", code, ms, body[:200]))

# TC-QA-022: SendBalanzaMeasures (USER_IF_BALA)
print("\n[TC-QA-022] SendBalanzaMeasures (Balanza)...")
body_bal = {"ADDRESS": "192.168.190.63", "WEIGHT": 35.52}
code, ms, body = post(
    f"http://{HOST_QA}:{PORT_QA}/RESTAdapter/SAPIntegration/SendBalanzaMeasures",
    body_bal, AUTH_BALANZA)
print(f"  -> HTTP {code}  {ms} ms")
print(f"  -> snippet: {body[:120]}")
results.append(("TC-QA-022", "SendBalanzaMeasures", code, ms, body[:200]))

# TC-QA-025: CreateSalesOrder Autoconsumo variante (SGERENTE) - payload AUTIN distinto
print("\n[TC-QA-025] CreateSalesOrder QA Autoconsumo (variante AUTIN)...")
body_auto = {
    "I_ACT": "AUTIN", "I_APP": "GER",
    "ZHEADER_SO": {
        "ZXBLNR": "GER000000319", "ZAUART": "ZP09", "ZAUGRU": "",
        "ZKUNNR": "", "ZFACTURA": "", "ZTAXNUM": "1791415132001",
        "ZPARVW_SO": "", "ZKUNWE": "1102", "ZPARVW_DM": "",
        "ZVKORG": "RINT", "ZVTWEG": "", "ZSPART": "",
        "ZBSTKD": "EC01P20108 GYE - MANTENIMIENTO", "ZERDAT": "2022-09-14",
        "ZERZET": "", "ZERNAM": "Alvaro Vega", "ZVBELN": ""
    },
    "ZITEM_SO": [
        {"ZXBLNR":"GER000000319","ZPOSNR":1,"ZMATNR":"000000000018000523",
         "ZMAKTX":"FUNDA ENSALADA KFC","ZWERKS":"E011","ZDZMENG":1,
         "ZMEINS":"","ZKSCHL":"","ZKBETR":"","ZWAERS":"USD","ZPRCTR":""}
    ]
}
code, ms, body = post(
    f"http://{HOST_QA}:{PORT_QA}/RESTAdapter/SAPIntegration/CreateSaleOrder",
    body_auto, AUTH_SGERENTE)
print(f"  -> HTTP {code}  {ms} ms")
print(f"  -> snippet: {body[:120]}")
results.append(("TC-QA-025", "CreateSaleOrder Autoconsumo (AUTIN)", code, ms, body[:200]))

# TC-QA-026: CreateSalesOrder QA Servicios
print("\n[TC-QA-026] CreateSalesOrder QA Servicios...")
body_svc = {
    "I_ACT": "BIEIN", "I_APP": "GER",
    "ZHEADER_SO": {
        "ZXBLNR": "GER000060001", "ZAUART": "ZP01", "ZAUGRU": "",
        "ZKUNNR": "", "ZFACTURA": "", "ZTAXNUM": "0800321291001",
        "ZPARVW_SO": "", "ZKUNWE": "", "ZPARVW_DM": "",
        "ZVKORG": "RINT", "ZVTWEG": "", "ZSPART": "",
        "ZBSTKD": "Venta de Servicio QA", "ZERDAT": "2026-05-07",
        "ZERZET": "", "ZERNAM": "QA KERNEL TEST", "ZVBELN": ""
    },
    "ZITEM_SO": [
        {"ZXBLNR":"GER000060001","ZPOSNR":1,"ZMATNR":"000000000014000575",
         "ZMAKTX":"PASTA DE POLLO","ZWERKS":"E010","ZDZMENG":10,
         "ZMEINS":"","ZKSCHL":"","ZKBETR":"","ZWAERS":"USD","ZPRCTR":""}
    ]
}
code, ms, body = post(
    f"http://{HOST_QA}:{PORT_QA}/RESTAdapter/SAPIntegration/CreateSaleOrder",
    body_svc, AUTH_SGERENTE)
print(f"  -> HTTP {code}  {ms} ms")
print(f"  -> snippet: {body[:120]}")
results.append(("TC-QA-026", "CreateSaleOrder Servicios (QA)", code, ms, body[:200]))

# TC-QA-027: Compras Proveedor QA (puerto 8004)
print("\n[TC-QA-027] Compras Proveedor QA (puerto 8004)...")
code, ms, body = get(
    f"http://{HOST_S4_8004}:{PORT_S4_8004}/sap/opu/odata/sap/Z_COMPRAS_PROV_CDS/$metadata",
    AUTH_SOPORTE, timeout=15)
print(f"  -> HTTP {code}  {ms} ms")
print(f"  -> snippet: {body[:120]}")
results.append(("TC-QA-027", "Compras Proveedor CDS (8004)", code, ms, body[:200]))

# TC-QA-019b: Consultar Mayores (jalejandro - reintento documentado)
print("\n[TC-QA-019b] Consultar Mayores QA (jalejandro - esperamos 401)...")
body_may = {
    "ZBUKRS":"RINT","ZGJAHR":2024,"ZPOPER":8,
    "ZIT_CADENA":{"item":{"SIGN":"I","OPTION":"EQ","LOW":"","HIGH":""}},
    "ZIT_CTO_BENEFICIOS":{"item":{"SIGN":"I","OPTION":"EQ","LOW":"SAPS4-RINT","HIGH":""}},
    "ZIT_CTA_CONTABLES":{"item":{"SIGN":"I","OPTION":"EQ","LOW":"","HIGH":""}}
}
code, ms, body = post(
    f"http://{HOST_QA}:{PORT_QA}/RESTAdapter/GERENTE/QueryGeneralAccount",
    body_may, AUTH_JALEJANDRO)
print(f"  -> HTTP {code}  {ms} ms  (esperado 401)")
results.append(("TC-QA-019b", "QueryGeneralAccount (jalejandro reintento)", code, ms, body[:200]))

print("\n" + "=" * 65)
print("RESUMEN FINAL DE PRUEBAS PENDIENTES")
print("=" * 65)
for tc, svc, http, ms, snip in results:
    status = "PASS" if http == 200 else ("WARN" if http == 500 else "FAIL" if http == 401 else "ERR")
    print(f"  {tc:12s} | HTTP {http:3d} | {ms:5d}ms | {status} | {svc}")

print("\nResultados listos para patch HTML.")
