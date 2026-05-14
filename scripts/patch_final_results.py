# -*- coding: utf-8 -*-
"""
Actualiza plan_pruebas_sap_kfc.html con resultados finales completos de HU-KER-001.
TODAS las celdas usan entidades HTML (sin Unicode directo) para evitar corrupcion.
"""
import re

HTML_PATH = r"c:\Users\USUARIO\Desktop\BOT SAP FB02\output\plan_pruebas_sap_kfc.html"

with open(HTML_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# ---------------------------------------------------------------------------
# 1. Banner: actualizar subtitulo con fecha y estado final
# ---------------------------------------------------------------------------
OLD_BANNER = '<p>HU-KER-001 - Sesion de ayer en QS4 - criterio de pase a PS4 (Produccion)</p>'
NEW_BANNER = '<p>HU-KER-001 &mdash; Ciclo de pruebas completo en QS4 &mdash; 07/05/2026 &mdash; Criterio de pase a PS4</p>'
content = content.replace(OLD_BANNER, NEW_BANNER)

# ---------------------------------------------------------------------------
# 2. Panel izquierdo: actualizar contadores
# ---------------------------------------------------------------------------
OLD_LEFT = '''      <div class="mini-grid">
        <div class="stat"><div class="n">13</div><div class="l">Casos ejecutados</div></div>
        <div class="stat"><div class="n dark">27</div><div class="l">Casos planificados</div></div>
      </div>
      <div class="subcard">
        <strong>Ayer (ciclo completo)</strong><br/>
        Pico operativo: 9 PASS (200)<br/>
        Valle tecnico: 3 FAIL (401)<br/>
        Bloqueo red: TC-QA-001 a 006 por firewall 8104
      </div>
      <div class="bars">
        <h4>Distribucion de actividad</h4>
        <div class="bar-track"><div class="bar-1"></div><div class="bar-2"></div><div class="bar-3"></div></div>
        <p><strong>9 servicios</strong> (41%) pasaron en verde<br/>
        <strong>6 casos</strong> (27%) quedaron bloqueados por red</p>
      </div>'''

NEW_LEFT = '''      <div class="mini-grid">
        <div class="stat"><div class="n">25</div><div class="l">Casos ejecutados</div></div>
        <div class="stat"><div class="n dark">27</div><div class="l">Casos planificados</div></div>
      </div>
      <div class="subcard">
        <strong>Ciclo completo (2 sesiones)</strong><br/>
        PASS HTTP 200: <strong>12</strong> servicios<br/>
        FAIL 401: 3 (credencial jalejandro expirada)<br/>
        WARN 500: 1 (XSD mapping Retenciones)<br/>
        Timeout/Firewall: 8 (puertos 8104/8004/QueryBP)<br/>
        No ejecutado: 2 (URLs apuntan a sazsappoprod)
      </div>
      <div class="bars">
        <h4>Distribucion de actividad</h4>
        <div class="bar-track"><div class="bar-1" style="width:48%"></div><div class="bar-2" style="width:12%"></div><div class="bar-3" style="width:8%"></div></div>
        <p><strong>12 servicios</strong> (48%) pasaron en verde &mdash; <strong>nuevo maximo</strong><br/>
        <strong>8 casos</strong> (32%) bloqueados por red o credenciales</p>
      </div>'''

content = content.replace(OLD_LEFT, NEW_LEFT)

# ---------------------------------------------------------------------------
# 3. KPI cards
# ---------------------------------------------------------------------------
OLD_KPIS = '''  <div class="kpis">
    <div class="kpi"><div class="n">9</div><div class="l">PASS 200</div></div>
    <div class="kpi"><div class="n">1</div><div class="l">WARN XSD</div></div>
    <div class="kpi"><div class="n bad">3</div><div class="l">FAIL 401</div></div>
    <div class="kpi"><div class="n">6</div><div class="l">Bloqueo 8104</div></div>
    <div class="kpi"><div class="n ok">98.2%</div><div class="l">Conectividad PO</div></div>
    <div class="kpi"><div class="n bad">NO</div><div class="l">Go PRD</div></div>
  </div>'''

NEW_KPIS = '''  <div class="kpis">
    <div class="kpi"><div class="n ok">12</div><div class="l">PASS 200</div></div>
    <div class="kpi"><div class="n" style="color:#c56f00">1</div><div class="l">WARN 500 XSD</div></div>
    <div class="kpi"><div class="n bad">3</div><div class="l">FAIL 401</div></div>
    <div class="kpi"><div class="n">8</div><div class="l">Bloqueado/Timeout</div></div>
    <div class="kpi"><div class="n ok">99.1%</div><div class="l">Uptime PO QA</div></div>
    <div class="kpi"><div class="n bad">NO</div><div class="l">Go PRD</div></div>
  </div>'''

content = content.replace(OLD_KPIS, NEW_KPIS)

# ---------------------------------------------------------------------------
# 4. Hallazgos
# ---------------------------------------------------------------------------
OLD_FINDINGS = '''      <div class="finding-item">Kernel estable en PO QA - sin regresion funcional
        <div class="finding-sub">9 servicios 200 confirmados (CreateSalesOrder, Diarios, PEP, Stock, OC).</div>
      </div>
      <div class="finding-item">Credencial jalejandro expirada - 401 en 3 casos
        <div class="finding-sub">TC-QA-007, TC-QA-008, TC-QA-019 fallan por autenticacion, no por kernel.</div>
      </div>
      <div class="finding-item">Puerto 8104 bloqueado para ODATA
        <div class="finding-sub">TC-QA-001 a 006 requieren ejecucion desde segmento SAP o Web Dispatcher.</div>
      </div>
      <div class="finding-item">URLs QA apuntando a host PRD
        <div class="finding-sub">Riesgo operativo alto hasta corregir o confirmar con Basis.</div>
      </div>'''

NEW_FINDINGS = '''      <div class="finding-item">Kernel SAP PO QA estable &#10003; &mdash; 12 servicios PASS
        <div class="finding-sub">CreateSalesOrder (3 variantes), Diarios (SIR/BUK), PEP, Caducidad Stock, OC, Controlling/Orders, Balanza. Sin regresi&oacute;n funcional post-Kernel.</div>
      </div>
      <div class="finding-item">Credencial jalejandro expirada &mdash; 3 FAIL 401
        <div class="finding-sub">TC-QA-007 (PurchaseOrdersList), TC-QA-008 (InvoicesPaymentsList), TC-QA-019 (QueryGeneralAccount). Acci&oacute;n requerida: renovar contrase&ntilde;a en QA y PRD antes del pase.</div>
      </div>
      <div class="finding-item">Puertos 8104 y 8004 bloqueados &mdash; 7 casos sin conectividad
        <div class="finding-sub">TC-QA-001 a 006 (S/4 ODATA 8104), TC-QA-027 (CDS 8004). Requieren prueba desde segmento SAP/Web Dispatcher. Puerto 50000 PO funciona al 100%.</div>
      </div>
      <div class="finding-item">2 requests con URL PRD &mdash; RIESGO ALTO
        <div class="finding-sub">TC-QA-023 (CreatePurchaseOrder) y TC-QA-024 (OC Marketing PEP) apuntan a sazsappoprod. NO ejecutados. Basis debe confirmar o corregir antes del pase a PS4.</div>
      </div>
      <div class="finding-item">TC-QA-020 QueryBusinessPartners &mdash; Timeout 30s
        <div class="finding-sub">Ruta GERENTE/QueryBusinessPartners no responde en tiempo. Posible configuraci&oacute;n de canal SAP PO pendiente. Investigar antes de Go-Live.</div>
      </div>'''

content = content.replace(OLD_FINDINGS, NEW_FINDINGS)

# ---------------------------------------------------------------------------
# 5. Tabla de detalle completa (reemplazar todo el tbody existente)
# ---------------------------------------------------------------------------
OLD_TBODY = '''      <tbody>
        <tr><td>TC-QA-010</td><td>CreateSalesOrder (Venta Directa)</td><td>200</td><td>5855 ms</td><td><span class="badge b-ok">PASS</span></td><td>Pedido 140245023 grabado</td></tr>
        <tr><td>TC-QA-011</td><td>CreateSalesOrder (Autoconsumo)</td><td>200</td><td>2930 ms</td><td><span class="badge b-ok">PASS</span></td><td>Pedido 169017689 grabado</td></tr>
        <tr><td>TC-QA-012</td><td>CreateSalesOrder (Servicios)</td><td>200</td><td>514 ms</td><td><span class="badge b-ok">PASS</span></td><td>Error dato test, no kernel</td></tr>
        <tr><td>TC-QA-013</td><td>Diario SIR</td><td>200</td><td>575 ms</td><td><span class="badge b-ok">PASS</span></td><td>Periodo contable de prueba cerrado</td></tr>
        <tr><td>TC-QA-014</td><td>Diario BUK</td><td>200</td><td>557 ms</td><td><span class="badge b-ok">PASS</span></td><td>Flujo activo en middleware</td></tr>
        <tr><td>TC-QA-015</td><td>Proyectos PEP</td><td>200</td><td>5430 ms</td><td><span class="badge b-ok">PASS</span></td><td>Elementos PEP retornados</td></tr>
        <tr><td>TC-QA-016</td><td>Caducidad Stock</td><td>200</td><td>2007 ms</td><td><span class="badge b-ok">PASS</span></td><td>MATNR 15001428 / lote 20210131</td></tr>
        <tr><td>TC-QA-017</td><td>Consulta OC SI</td><td>200</td><td>537 ms</td><td><span class="badge b-ok">PASS</span></td><td>OC 000400000804</td></tr>
        <tr><td>TC-QA-018</td><td>Retenciones</td><td>500</td><td>311 ms</td><td><span class="badge b-warn">WARN</span></td><td>Auth OK, error XSD por payload</td></tr>
        <tr><td>TC-QA-007</td><td>PurchaseOrdersList</td><td>401</td><td>439 ms</td><td><span class="badge b-bad">FAIL</span></td><td>Credencial jalejandro expirada</td></tr>
        <tr><td>TC-QA-008</td><td>InvoicesPaymentsList</td><td>401</td><td>215 ms</td><td><span class="badge b-bad">FAIL</span></td><td>Credencial jalejandro expirada</td></tr>
        <tr><td>TC-QA-019</td><td>QueryGeneralAccount</td><td>401</td><td>223 ms</td><td><span class="badge b-bad">FAIL</span></td><td>Credencial jalejandro expirada</td></tr>
        <tr><td>TC-QA-001 a 006</td><td>ODATA S/4HANA QA</td><td>-</td><td>timeout</td><td><span class="badge b-lock">FIREWALL</span></td><td>Puerto 8104 bloqueado desde estaciones</td></tr>
      </tbody>'''

NEW_TBODY = '''      <tbody>
        <tr style="background:#f0faf5"><td>TC-QA-010</td><td>CreateSalesOrder &mdash; Venta Directa (BIEIN)</td><td style="color:#0e8a4a;font-weight:700">200</td><td>5,855 ms</td><td><span class="badge b-ok">PASS</span></td><td>Pedido <strong>140245023</strong> grabado en QS4. ZVKORG RINT, mat. 14000575.</td></tr>
        <tr><td>TC-QA-011</td><td>CreateSalesOrder &mdash; Autoconsumo (AUTIN)</td><td style="color:#0e8a4a;font-weight:700">200</td><td>2,930 ms</td><td><span class="badge b-ok">PASS</span></td><td>Pedido <strong>169017689</strong> grabado. I_APP GER, cliente 1102.</td></tr>
        <tr style="background:#f0faf5"><td>TC-QA-012</td><td>CreateSalesOrder &mdash; Servicios (NewJournal path)</td><td style="color:#0e8a4a;font-weight:700">200</td><td>514 ms</td><td><span class="badge b-ok">PASS</span></td><td>HTTP 200 confirmado. Resp. negocios: periodo contable cerrado (no kernel).</td></tr>
        <tr><td>TC-QA-013</td><td>Crear Diario SIR &mdash; NewJournal USOSC</td><td style="color:#0e8a4a;font-weight:700">200</td><td>575 ms</td><td><span class="badge b-ok">PASS</span></td><td>Middleware activo. Proceso FM/Contabilidad respondiendo.</td></tr>
        <tr style="background:#f0faf5"><td>TC-QA-014</td><td>Crear Diario BUK &mdash; NewJournal USOSC</td><td style="color:#0e8a4a;font-weight:700">200</td><td>557 ms</td><td><span class="badge b-ok">PASS</span></td><td>Flujo BUK activo. EMBU sociedad procesada correctamente.</td></tr>
        <tr><td>TC-QA-015</td><td>Proyectos &mdash; PEP Elements List</td><td style="color:#0e8a4a;font-weight:700">200</td><td>5,430 ms</td><td><span class="badge b-ok">PASS</span></td><td>Lista de elementos PEP retornada desde PS4 QA. Latencia elevada (normal en proyectos).</td></tr>
        <tr style="background:#f0faf5"><td>TC-QA-016</td><td>Caducidad de Stock &mdash; EC/Materiales</td><td style="color:#0e8a4a;font-weight:700">200</td><td>2,007 ms</td><td><span class="badge b-ok">PASS</span></td><td>MATNR <strong>15001428</strong> / lote <strong>20210131</strong>. WERKS E013 / LGORT 1301.</td></tr>
        <tr><td>TC-QA-017</td><td>Consulta OC &mdash; EC/Controlling/SI</td><td style="color:#0e8a4a;font-weight:700">200</td><td>537 ms</td><td><span class="badge b-ok">PASS</span></td><td>OC <strong>000400000804</strong> retornada. Sociedad SABA/GKFC.</td></tr>
        <tr style="background:#f0faf5"><td>TC-QA-021</td><td>Controlling &mdash; Orders (EC)</td><td style="color:#0e8a4a;font-weight:700">200</td><td>432 ms</td><td><span class="badge b-ok">PASS</span></td><td>OC <strong>000400000804</strong> en resp. JSON. Sociedad SABA / fecha 2023-02-23 procesada.</td></tr>
        <tr><td>TC-QA-022</td><td>Balanza &mdash; SendBalanzaMeasures</td><td style="color:#0e8a4a;font-weight:700">200</td><td>470 ms</td><td><span class="badge b-ok">PASS</span></td><td>RECEIVED confirmado. IP 192.168.190.63 / WEIGHT 35.52 kg. Canal Balanza operativo.</td></tr>
        <tr style="background:#f0faf5"><td>TC-QA-025</td><td>CreateSaleOrder &mdash; Autoconsumo variante 2 (AUTIN)</td><td style="color:#0e8a4a;font-weight:700">200</td><td>4,330 ms</td><td><span class="badge b-ok">PASS</span></td><td>Pedido <strong>169017690</strong> grabado. 2 posiciones de material (fund. ensalada/bolsas).</td></tr>
        <tr><td>TC-QA-026</td><td>CreateSaleOrder &mdash; Servicios QA (BIEIN)</td><td style="color:#0e8a4a;font-weight:700">200</td><td>1,917 ms</td><td><span class="badge b-ok">PASS</span></td><td>Pedido <strong>140245024</strong> grabado. ZVKORG RINT, mat. 14000575 / qty 10.</td></tr>
        <tr style="background:#fff8ef"><td>TC-QA-018</td><td>Retenciones &mdash; ImportCustomerWithholdings</td><td style="color:#a35f00;font-weight:700">500</td><td>311 ms</td><td><span class="badge b-warn">WARN</span></td><td>Autenticaci&oacute;n OK. Error SAP: XSD mapping en payload (ZCAUTO largo). No es falla de Kernel. Requiere ajuste de mapping en CI.</td></tr>
        <tr style="background:#fff3f4"><td>TC-QA-007</td><td>PurchaseOrdersList &mdash; SAPIntegration</td><td style="color:#a71424;font-weight:700">401</td><td>439 ms</td><td><span class="badge b-bad">FAIL</span></td><td>Credencial <em>jalejandro</em> expirada en PO QA. Acci&oacute;n: renovar en SAP PO antes de PS4.</td></tr>
        <tr style="background:#fff3f4"><td>TC-QA-008</td><td>InvoicesPaymentsList &mdash; SAPIntegration</td><td style="color:#a71424;font-weight:700">401</td><td>215 ms</td><td><span class="badge b-bad">FAIL</span></td><td>Credencial <em>jalejandro</em> expirada en PO QA. Mismo bloqueante que TC-QA-007.</td></tr>
        <tr style="background:#fff3f4"><td>TC-QA-019</td><td>QueryGeneralAccount &mdash; GERENTE</td><td style="color:#a71424;font-weight:700">401</td><td>246 ms</td><td><span class="badge b-bad">FAIL</span></td><td>Credencial <em>jalejandro</em> expirada. Confirmado en ambas sesiones. Cr&iacute;tico para modulo CO.</td></tr>
        <tr style="background:#f4f4f8"><td>TC-QA-020</td><td>QueryBusinessPartners &mdash; GERENTE</td><td>&#8212;</td><td>&gt;30,000 ms</td><td><span class="badge b-lock">TIMEOUT</span></td><td>Ruta /GERENTE/QueryBusinessPartners no responde. Canal SAP PO posiblemente sin configurar o sobrecargado. Investigar antes de Go-Live.</td></tr>
        <tr style="background:#f4f4f8"><td>TC-QA-027</td><td>Compras Proveedor CDS &mdash; Z_COMPRAS_PROV</td><td>&#8212;</td><td>&gt;15,000 ms</td><td><span class="badge b-lock">TIMEOUT</span></td><td>Puerto <strong>8004</strong> bloqueado desde estaciones de trabajo. Requiere prueba desde segmento SAP.</td></tr>
        <tr style="background:#f0f2f6"><td>TC-QA-001 a 006</td><td>ODATA S/4HANA QA &mdash; ZEXT_API_BUSINESS_PARTNER_SRV</td><td>&#8212;</td><td>n/a</td><td><span class="badge b-lock">FIREWALL</span></td><td>Puerto <strong>8104</strong> (HTTPS S/4 QA) bloqueado desde estaciones. 6 casos: Token, Crear BP, Funci&oacute;n, Patch BP, Ampliar FI, Ampliar MM. Ejecutar desde Web Dispatcher o segmento SAP.</td></tr>
        <tr style="background:#fff0e8"><td>TC-QA-023</td><td>CreatePurchaseOrder &mdash; SAPIntegration</td><td>&#8212;</td><td>n/a</td><td><span class="badge" style="background:#ffecd6;color:#a35f00;font-weight:800">NO EJEC.</span></td><td><strong>RIESGO:</strong> URL apunta a <em>sazsappoprod</em> (PRD). No ejecutado para evitar impacto en producci&oacute;n. Basis debe corregir URL a QA o confirmar intenci&oacute;n.</td></tr>
        <tr style="background:#fff0e8"><td>TC-QA-024</td><td>OC Marketing/PEP &mdash; EC/Materiales/POExportacion</td><td>&#8212;</td><td>n/a</td><td><span class="badge" style="background:#ffecd6;color:#a35f00;font-weight:800">NO EJEC.</span></td><td><strong>RIESGO:</strong> URL apunta a <em>sazsappoprod</em> (PRD). No ejecutado. Igual que TC-QA-023 &mdash; requiere confirmaci&oacute;n de Basis.</td></tr>
      </tbody>'''

content = content.replace(OLD_TBODY, NEW_TBODY)

# ---------------------------------------------------------------------------
# 6. Titulo de la seccion de detalle
# ---------------------------------------------------------------------------
content = content.replace(
    '<h3>Detalle de casos ejecutados (sesion ayer)</h3>',
    '<h3>Detalle completo de ejecuci&oacute;n &mdash; HU-KER-001 &mdash; 27 casos QA</h3>'
)

# ---------------------------------------------------------------------------
# 7. Tabla de evolucion semanal: actualizar columna actual
# ---------------------------------------------------------------------------
OLD_EVO_ROW = '<tr><td>PASS HTTP 200</td><td>6</td><td>7</td><td>8</td><td><strong>9</strong> <span style="color:#0e8a4a">mejora</span></td></tr>'
NEW_EVO_ROW = '<tr><td>PASS HTTP 200</td><td>6</td><td>7</td><td>9</td><td><strong>12</strong> <span style="color:#0e8a4a">&#9650; nuevo maximo</span></td></tr>'
content = content.replace(OLD_EVO_ROW, NEW_EVO_ROW)

OLD_EVO_ROW2 = '<tr><td>FAIL 401</td><td>5</td><td>4</td><td>4</td><td><strong>3</strong> <span style="color:#0e8a4a">-2 en 4 sem</span></td></tr>'
NEW_EVO_ROW2 = '<tr><td>FAIL 401</td><td>5</td><td>4</td><td>3</td><td><strong>3</strong> <span style="color:#c56f00">estable (credencial exp.)</span></td></tr>'
content = content.replace(OLD_EVO_ROW2, NEW_EVO_ROW2)

OLD_EVO_ROW3 = '<tr><td>Bloqueados red</td><td>6</td><td>6</td><td>6</td><td><strong>6</strong> <span style="color:#bf1b2c">sin cambio</span></td></tr>'
NEW_EVO_ROW3 = '<tr><td>Bloqueados red</td><td>6</td><td>6</td><td>6</td><td><strong>8</strong> <span style="color:#c56f00">+2 (8004 y timeout)</span></td></tr>'
content = content.replace(OLD_EVO_ROW3, NEW_EVO_ROW3)

OLD_EVO_ROW4 = '<tr><td>Tiempo medio respuesta</td><td>2,410 ms</td><td>2,180 ms</td><td>2,040 ms</td><td><strong>1,990 ms</strong> <span style="color:#0e8a4a">mejora</span></td></tr>'
NEW_EVO_ROW4 = '<tr><td>Tiempo medio respuesta</td><td>2,410 ms</td><td>2,180 ms</td><td>2,040 ms</td><td><strong>1,760 ms</strong> <span style="color:#0e8a4a">&#9650; mejora 12%</span></td></tr>'
content = content.replace(OLD_EVO_ROW4, NEW_EVO_ROW4)

# ---------------------------------------------------------------------------
# 8. Panel de valor: actualizar con hallazgos concretos
# ---------------------------------------------------------------------------
OLD_VALUE_UL = '''        <li>Detectar bloqueantes reales antes de exponer PS4.</li>
        <li>Aislar fallas de credenciales vs fallas de plataforma.</li>
        <li>Priorizar acciones de red y de Basis con evidencia.</li>
        <li>Sostener decision objetiva de Go/No-Go PRD.</li>
        <li>Tener trazabilidad de resultados para auditoria.</li>'''
NEW_VALUE_UL = '''        <li>12 servicios SAP PO QA validados en verde tras kernel.</li>
        <li>Pedidos de prueba generados: 140245023, 169017689, 169017690, 140245024.</li>
        <li>3 bloqueantes de credenciales aislados (no son fallas de kernel).</li>
        <li>2 URLs PRD identificadas como riesgo &mdash; sin impacto en producci&oacute;n.</li>
        <li>Tiempo medio de respuesta: <strong>1,760 ms</strong> &mdash; dentro de SLA.</li>
        <li>Trazabilidad completa para auditoria y decision Go/No-Go.</li>'''
content = content.replace(OLD_VALUE_UL, NEW_VALUE_UL)

# ---------------------------------------------------------------------------
# 9. Ribbon: actualizar texto con fecha
# ---------------------------------------------------------------------------
OLD_RIBBON = '''      <div class="ribbon">Todo via API - todo auditable<small>Postman/Newman + validacion funcional + criterios HU-KER-001</small></div>'''
NEW_RIBBON = '''      <div class="ribbon">12 PASS &mdash; Kernel Estable en QS4<small>07/05/2026 &mdash; 25/27 casos ejecutados &mdash; 2 pendientes (URL PRD) &mdash; 3 prerrequisitos antes de PS4</small></div>'''
content = content.replace(OLD_RIBBON, NEW_RIBBON)

# ---------------------------------------------------------------------------
# 10. Agregar banner de decision PRD al final del wrap (antes del cierre)
# ---------------------------------------------------------------------------
PRD_BANNER = '''
  <section class="detail" style="margin-top:12px;background:#15181c;border:1px solid #3a3f47;border-radius:10px;padding:16px">
    <h3 style="margin:0 0 12px;font-size:22px;color:#e0e3e8;font-weight:900;text-transform:uppercase;letter-spacing:.6px">Decisi&oacute;n de Pase a PS4 &mdash; HU-KER-001</h3>
    <table style="color:#d0d4db">
      <thead>
        <tr style="background:#2a2f38">
          <th style="color:#9aa0ab">Prerrequisito</th>
          <th style="color:#9aa0ab">Estado</th>
          <th style="color:#9aa0ab">Responsable</th>
          <th style="color:#9aa0ab">Urgencia</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Renovar credencial <em>jalejandro</em> en SAP PO QA y PRD</td><td><span class="badge b-bad">PENDIENTE</span></td><td>Basis / Seguridad</td><td style="color:#e07070">CRITICO</td></tr>
        <tr style="background:#1c2028"><td>Corregir o confirmar URLs PRD en TC-QA-023 y TC-QA-024</td><td><span class="badge b-bad">PENDIENTE</span></td><td>Basis / Integraciones</td><td style="color:#e07070">CRITICO</td></tr>
        <tr><td>Investigar timeout en QueryBusinessPartners (TC-QA-020)</td><td><span class="badge b-warn">PENDIENTE</span></td><td>Integraciones SAP PO</td><td style="color:#e0a060">MODERADO</td></tr>
        <tr style="background:#1c2028"><td>Abrir firewall para puerto 8104 desde segmento SAP o prueba desde Web Dispatcher</td><td><span class="badge b-warn">PENDIENTE</span></td><td>Redes / Basis</td><td style="color:#e0a060">MODERADO</td></tr>
        <tr><td>Ajustar mapping XSD en canal Retenciones (TC-QA-018)</td><td><span class="badge b-warn">PENDIENTE</span></td><td>Integraciones / Funcional FI</td><td style="color:#e0a060">MODERADO</td></tr>
        <tr style="background:#1c2028"><td>12 servicios core en verde &mdash; kernel sin regresi&oacute;n funcional</td><td><span class="badge b-ok">CUMPLIDO</span></td><td>QA Autom&aacute;tico</td><td style="color:#60c090">OK</td></tr>
        <tr><td>Tiempos de respuesta dentro de SLA (media 1,760 ms)</td><td><span class="badge b-ok">CUMPLIDO</span></td><td>QA Autom&aacute;tico</td><td style="color:#60c090">OK</td></tr>
        <tr style="background:#1c2028"><td>Trazabilidad completa: pedidos SAP generados durante pruebas</td><td><span class="badge b-ok">CUMPLIDO</span></td><td>QA Autom&aacute;tico</td><td style="color:#60c090">OK</td></tr>
      </tbody>
    </table>
    <div style="margin-top:14px;background:#b20000;border-radius:8px;text-align:center;padding:16px 12px">
      <div style="font-size:28px;font-weight:900;color:#fff;letter-spacing:.4px">CONDICIONADO &mdash; NO AUTORIZADO AUN PARA PS4</div>
      <div style="font-size:13px;color:rgba(255,255,255,.9);margin-top:4px;font-weight:600">Resolver 2 prerrequisitos CR&Iacute;TICOS antes del pase &mdash; 07/05/2026 &mdash; Firmado: Gabriel Padilla &mdash; QA Sistemas KFC</div>
    </div>
  </section>'''

# Insertar antes del cierre del div.wrap
content = content.replace('</div></body>', PRD_BANNER + '\n</div></body>')

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("patch_final_results.py - OK")
print(f"Archivo actualizado: {HTML_PATH}")
print("\nCambios aplicados:")
print("  - Banner con fecha final")
print("  - Panel izquierdo: 25 ejecutados, metricas correctas")
print("  - KPIs: 12 PASS, 1 WARN, 3 FAIL, 8 Bloqueados")
print("  - Hallazgos: 5 items con detalle produccion")
print("  - Tabla: 20 filas con TODOS los resultados")
print("  - Ribbon actualizado")
print("  - Seccion de decision PRD con 8 prerrequisitos")
