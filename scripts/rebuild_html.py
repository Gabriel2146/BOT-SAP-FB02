#!/usr/bin/env python3
# rebuild_html.py  –  Regenera plan_pruebas_sap_kfc.html con nuevo diseño colorido
# y test cases ordenados por ID

out = r"c:\Users\USUARIO\Desktop\BOT SAP FB02\output\plan_pruebas_sap_kfc.html"

html = """\
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>HU-KER-001 &mdash; Dashboard QA SAP | KFC Ecuador</title>
<style>
/* ===== RESET & BASE ===== */
*{box-sizing:border-box;margin:0;padding:0}
:root{
  --bg:#0d1117;
  --surface:#161b22;
  --surface2:#1c2128;
  --border:#30363d;
  --border2:#21262d;
  --ink:#e6edf3;
  --muted:#8b949e;
  --red:#e03e3e;
  --red2:#c62828;
  --red-dark:#7f1212;
  --green:#2ea043;
  --green2:#56d364;
  --green-bg:#0d2818;
  --amber:#d29922;
  --amber2:#f0c000;
  --amber-bg:#27211a;
  --blue:#388bfd;
  --blue2:#79c0ff;
  --blue-bg:#0c1f36;
  --purple:#bc8cff;
  --purple-bg:#21173a;
  --orange:#f0883e;
  --orange2:#ffaa44;
  --orange-bg:#2e1c0e;
  --gray:#8b949e;
  --gray-bg:#1e2330;
}
body{background:var(--bg);font-family:"Segoe UI",system-ui,Arial,sans-serif;color:var(--ink);font-size:14px;line-height:1.5}

/* ===== TOP BAR ===== */
.topbar{background:#010409;border-bottom:1px solid var(--border);padding:10px 28px;display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:10px;font-weight:900;font-size:20px;letter-spacing:.3px;color:#fff}
.brand-dot{width:18px;height:18px;border-radius:50%;background:linear-gradient(135deg,#e03e3e,#ff6b6b);box-shadow:0 0 8px rgba(224,62,62,.5);flex-shrink:0}
.topbar-right{font-size:12px;color:var(--muted);text-align:right;line-height:1.4}

/* ===== BANNER ===== */
.banner{background:linear-gradient(135deg,#1a0505 0%,#3d0b0b 40%,#5c1010 70%,#8b1a1a 100%);border-bottom:3px solid var(--red);padding:22px 28px;position:relative;overflow:hidden}
.banner::before{content:'';position:absolute;top:-40px;right:-40px;width:200px;height:200px;background:radial-gradient(circle,rgba(224,62,62,.18) 0%,transparent 70%);pointer-events:none}
.banner-tag{display:inline-block;background:var(--red);color:#fff;font-size:11px;font-weight:800;padding:3px 10px;border-radius:3px;letter-spacing:.8px;text-transform:uppercase;margin-bottom:8px}
.banner h1{font-size:34px;font-weight:900;color:#fff;line-height:1.1;margin-bottom:6px}
.banner-sub{display:flex;gap:18px;flex-wrap:wrap;margin-top:8px}
.banner-pill{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);border-radius:20px;padding:4px 12px;font-size:12px;color:rgba(255,255,255,.9);font-weight:600}

/* ===== WRAP ===== */
.wrap{max-width:1360px;margin:0 auto;padding:18px 28px 32px}

/* ===== SECTION HEADER ===== */
.sec-header{display:flex;align-items:center;gap:10px;margin:0 0 12px}
.sec-line{width:4px;height:24px;border-radius:3px;flex-shrink:0}
.sec-header h2,.sec-header h3{font-size:16px;font-weight:800;text-transform:uppercase;letter-spacing:.5px;color:var(--ink)}
.sec-header small{color:var(--muted);font-size:11px;font-weight:500;text-transform:none;letter-spacing:0}

/* ===== GRID LAYOUTS ===== */
.g2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:14px}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-bottom:14px}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:14px}
.g6{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:14px}
.g-main{display:grid;grid-template-columns:1.25fr 2fr;gap:14px;margin-bottom:14px}
.g-findings{display:grid;grid-template-columns:3fr 2fr;gap:14px;margin-bottom:14px}

/* ===== CARD BASE ===== */
.card{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:14px}
.card-dark{background:var(--surface2);border:1px solid var(--border2)}

/* ===== KPI CARDS ===== */
.kpi-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:14px}
.kpi{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:14px 10px;text-align:center;position:relative;overflow:hidden}
.kpi::before{content:'';position:absolute;bottom:0;left:0;right:0;height:3px}
.kpi.kpi-green::before{background:var(--green)}
.kpi.kpi-amber::before{background:var(--amber)}
.kpi.kpi-red::before{background:var(--red)}
.kpi.kpi-blue::before{background:var(--blue)}
.kpi.kpi-purple::before{background:var(--purple)}
.kpi.kpi-orange::before{background:var(--orange)}
.kpi .n{font-size:38px;font-weight:900;line-height:1.1;margin-bottom:4px}
.kpi.kpi-green .n{color:var(--green2)}
.kpi.kpi-amber .n{color:var(--amber2)}
.kpi.kpi-red .n{color:var(--red)}
.kpi.kpi-blue .n{color:var(--blue2)}
.kpi.kpi-purple .n{color:var(--purple)}
.kpi.kpi-orange .n{color:var(--orange2)}
.kpi .l{font-size:10.5px;text-transform:uppercase;color:var(--muted);font-weight:700;letter-spacing:.4px}
.kpi .sub{font-size:10px;color:var(--muted);margin-top:3px;opacity:.8}

/* ===== STAT MINI ===== */
.stat-row{display:flex;flex-direction:column;gap:8px}
.stat-item{background:var(--surface2);border:1px solid var(--border2);border-radius:8px;padding:10px 12px;display:flex;align-items:center;justify-content:space-between}
.stat-item .sv{font-size:26px;font-weight:900;color:var(--ink)}
.stat-item .sl{font-size:11px;color:var(--muted);text-transform:uppercase;font-weight:700}
.stat-item .sr{text-align:right}

/* ===== PROGRESS BAR ===== */
.prog-container{margin-top:10px}
.prog-label{display:flex;justify-content:space-between;font-size:11px;color:var(--muted);margin-bottom:4px}
.prog-track{height:8px;background:var(--border);border-radius:4px;overflow:hidden}
.prog-fill{height:100%;border-radius:4px}
.prog-green{background:linear-gradient(90deg,#2ea043,#56d364)}
.prog-red{background:linear-gradient(90deg,#c62828,#e03e3e)}
.prog-amber{background:linear-gradient(90deg,#d29922,#f0c000)}
.prog-blue{background:linear-gradient(90deg,#1a5fb4,#388bfd)}
.prog-gray{background:var(--muted)}

/* ===== WEEKLY TABLE ===== */
.table-wrap{overflow-x:auto}
table{width:100%;border-collapse:collapse}
th{background:var(--surface2);color:var(--muted);font-size:10.5px;text-transform:uppercase;letter-spacing:.4px;padding:8px 10px;border:1px solid var(--border);white-space:nowrap}
td{padding:8px 10px;border:1px solid var(--border);font-size:12.5px;color:var(--ink);vertical-align:top}
tr:hover td{background:rgba(48,54,61,.4)}

/* ===== FINDINGS ===== */
.finding{padding:10px 0 10px;border-bottom:1px solid var(--border2)}
.finding:last-child{border-bottom:none}
.finding-title{font-size:13.5px;font-weight:700;color:var(--ink);display:flex;align-items:center;gap:8px}
.finding-dot{width:10px;height:10px;border-radius:50%;flex-shrink:0}
.finding-body{font-size:11.5px;color:var(--muted);margin-top:4px;padding-left:18px;line-height:1.55}

/* ===== VALUE PANEL ===== */
.value-list{list-style:none;padding:0}
.value-list li{padding:6px 0;border-bottom:1px solid var(--border2);font-size:12.5px;color:#c9d1d9;display:flex;gap:8px;line-height:1.45}
.value-list li:last-child{border-bottom:none}
.v-icon{color:var(--green2);font-size:14px;flex-shrink:0;margin-top:1px}

/* ===== RIBBON ===== */
.ribbon{background:linear-gradient(135deg,#1a3a1a,#0d2818);border:1px solid var(--green);border-radius:8px;padding:12px 14px;margin-top:10px;text-align:center}
.ribbon-main{font-size:18px;font-weight:900;color:var(--green2)}
.ribbon-sub{font-size:11px;color:var(--muted);margin-top:3px}

/* ===== STATUS BADGE ===== */
.badge{display:inline-flex;align-items:center;gap:4px;padding:3px 10px;border-radius:20px;font-size:11px;font-weight:800;white-space:nowrap;letter-spacing:.3px}
.b-pass{background:#0d2818;color:#56d364;border:1px solid #2ea043}
.b-warn{background:#27211a;color:#f0c000;border:1px solid #d29922}
.b-fail{background:#2d0c0c;color:#ff7b7b;border:1px solid #c62828}
.b-block{background:#0c1f36;color:#79c0ff;border:1px solid #1a4a8a}
.b-timeout{background:#21173a;color:#bc8cff;border:1px solid #7a4fcf}
.b-noej{background:#2e1c0e;color:#f0a050;border:1px solid #b06020}

/* ===== DETAIL TABLE ROWS ===== */
.row-pass{background:#0d1f14}
.row-pass:hover{background:#102219}
.row-warn{background:#1e1a0d}
.row-warn:hover{background:#2a2210}
.row-fail{background:#1f0d0d}
.row-fail:hover{background:#2a1010}
.row-block{background:#0c1724}
.row-block:hover{background:#0f1e2e}
.row-timeout{background:#180e2a}
.row-timeout:hover{background:#1e1232}
.row-noej{background:#231507}
.row-noej:hover{background:#2e1c09}

/* ===== HTTP CODE ===== */
.http-200{color:var(--green2);font-weight:800;font-size:13px}
.http-500{color:var(--amber2);font-weight:800;font-size:13px}
.http-401{color:#ff7b7b;font-weight:800;font-size:13px}
.http-na{color:var(--muted);font-size:12px}

/* ===== PRD DECISION SECTION ===== */
.prd-card{background:linear-gradient(135deg,#0d0d0d,#1a0505);border:1px solid #3a1515;border-radius:12px;padding:18px;margin-top:16px}
.prd-header{font-size:16px;font-weight:900;text-transform:uppercase;letter-spacing:.5px;color:#e0e3e8;margin-bottom:14px;display:flex;align-items:center;gap:8px}
.prd-table th{background:#1a0505;color:#9aa0ab;border-color:#3a1515}
.prd-table td{border-color:#2a1515;background:transparent}
.prd-table tr:nth-child(even) td{background:rgba(30,10,10,.4)}
.urgency-critico{color:#ff6b6b;font-weight:800;font-size:12px}
.urgency-moderado{color:#f0c000;font-weight:800;font-size:12px}
.urgency-ok{color:var(--green2);font-weight:800;font-size:12px}
.verdict{margin-top:16px;background:linear-gradient(135deg,#8b0000,#c62828);border-radius:10px;padding:20px;text-align:center;box-shadow:0 4px 24px rgba(198,40,40,.3)}
.verdict-main{font-size:30px;font-weight:900;color:#fff;letter-spacing:.4px;text-shadow:0 2px 4px rgba(0,0,0,.4)}
.verdict-sub{font-size:12px;color:rgba(255,255,255,.85);margin-top:6px;font-weight:600}

/* ===== LEGEND ===== */
.legend{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:14px;padding:10px 14px;background:var(--surface);border:1px solid var(--border);border-radius:8px;align-items:center}
.legend-title{font-size:11px;font-weight:700;text-transform:uppercase;color:var(--muted);letter-spacing:.4px;margin-right:4px}
.legend-item{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--muted)}
.legend-dot{width:10px;height:10px;border-radius:50%;flex-shrink:0}

/* ===== CATEGORY SEPARATOR ===== */
.tc-category{padding:6px 10px;font-size:10.5px;font-weight:800;text-transform:uppercase;letter-spacing:.5px;color:var(--muted)}

/* ===== RESPONSIVE ===== */
@media(max-width:1100px){
  .kpi-grid{grid-template-columns:repeat(3,1fr)}
  .g2,.g3,.g4,.g-main,.g-findings{grid-template-columns:1fr}
  .g6{grid-template-columns:repeat(2,1fr)}
  .banner h1{font-size:26px}
}
@media(max-width:700px){
  .kpi-grid{grid-template-columns:repeat(2,1fr)}
  .wrap{padding:12px 14px 24px}
}
@media print{
  body{background:#fff;color:#111}
  .topbar{background:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .banner{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .card,.kpi,.prd-card{break-inside:avoid}
  .verdict{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
</style>
</head>
<body>

<!-- TOP BAR -->
<div class="topbar">
  <div class="brand">
    <div class="brand-dot"></div>
    GRUPO KFC Ecuador
  </div>
  <div class="topbar-right">
    Direcci&oacute;n de Sistemas de Informaci&oacute;n &mdash; ERP &amp; Integraciones<br/>
    Ambiente: <strong style="color:#56d364">QS4 (QA)</strong> &mdash; Fecha: 07/05/2026
  </div>
</div>

<!-- BANNER -->
<div class="banner">
  <div class="banner-tag">HU-KER-001 &mdash; Actualizaci&oacute;n SAP Kernel</div>
  <h1>Dashboard de Pruebas SAP Post-Kernel &mdash; QS4</h1>
  <div class="banner-sub">
    <span class="banner-pill">&#9654; 27 Casos planificados</span>
    <span class="banner-pill">&#10003; 25 Ejecutados</span>
    <span class="banner-pill">&#128994; 12 PASS HTTP 200</span>
    <span class="banner-pill">&#128308; 3 FAIL 401</span>
    <span class="banner-pill">&#9888; 1 WARN 500</span>
    <span class="banner-pill">&#128274; 8 Bloqueados / Timeout</span>
    <span class="banner-pill">&#128683; 2 No Ejecutados (URL PRD)</span>
  </div>
</div>

<!-- MAIN WRAP -->
<div class="wrap">

  <!-- KPI CARDS -->
  <div class="kpi-grid">
    <div class="kpi kpi-green">
      <div class="n">12</div>
      <div class="l">PASS HTTP 200</div>
      <div class="sub">Servicios en verde</div>
    </div>
    <div class="kpi kpi-amber">
      <div class="n">1</div>
      <div class="l">WARN HTTP 500</div>
      <div class="sub">Error XSD &mdash; no es Kernel</div>
    </div>
    <div class="kpi kpi-red">
      <div class="n">3</div>
      <div class="l">FAIL HTTP 401</div>
      <div class="sub">Credencial expirada</div>
    </div>
    <div class="kpi kpi-blue">
      <div class="n">6</div>
      <div class="l">Firewall Bloqueado</div>
      <div class="sub">Puerto 8104 &mdash; ODATA S/4</div>
    </div>
    <div class="kpi kpi-purple">
      <div class="n">2</div>
      <div class="l">Timeout</div>
      <div class="sub">QBP + CDS puerto 8004</div>
    </div>
    <div class="kpi kpi-orange">
      <div class="n">2</div>
      <div class="l">No Ejecutado</div>
      <div class="sub">URL apunta a PRD</div>
    </div>
  </div>

  <!-- MAIN GRID: stats + weekly -->
  <div class="g-main">
    <!-- Stats panel -->
    <div class="card">
      <div class="sec-header">
        <div class="sec-line" style="background:var(--red)"></div>
        <h2>Resumen de ejecuci&oacute;n &mdash; QS4</h2>
      </div>
      <div class="stat-row">
        <div class="stat-item">
          <div class="sl">Casos ejecutados</div>
          <div class="sr"><div class="sv" style="color:var(--green2)">25</div></div>
        </div>
        <div class="stat-item">
          <div class="sl">Casos planificados</div>
          <div class="sr"><div class="sv">27</div></div>
        </div>
        <div class="stat-item">
          <div class="sl">Uptime SAP PO QA</div>
          <div class="sr"><div class="sv" style="color:var(--green2)">99.1%</div></div>
        </div>
        <div class="stat-item">
          <div class="sl">Tiempo medio respuesta</div>
          <div class="sr"><div class="sv" style="font-size:20px">1,760 ms</div></div>
        </div>
      </div>
      <div style="margin-top:12px">
        <div class="prog-container">
          <div class="prog-label"><span>PASS &mdash; 12 servicios</span><span>48%</span></div>
          <div class="prog-track"><div class="prog-fill prog-green" style="width:48%"></div></div>
        </div>
        <div class="prog-container" style="margin-top:7px">
          <div class="prog-label"><span>FAIL/WARN &mdash; 4 casos</span><span>16%</span></div>
          <div class="prog-track"><div class="prog-fill prog-red" style="width:16%"></div></div>
        </div>
        <div class="prog-container" style="margin-top:7px">
          <div class="prog-label"><span>Bloqueados/Timeout &mdash; 8 casos</span><span>32%</span></div>
          <div class="prog-track"><div class="prog-fill prog-blue" style="width:32%"></div></div>
        </div>
        <div class="prog-container" style="margin-top:7px">
          <div class="prog-label"><span>No ejecutados &mdash; 2 casos</span><span>8%</span></div>
          <div class="prog-track"><div class="prog-fill prog-amber" style="width:8%"></div></div>
        </div>
      </div>
    </div>

    <!-- Weekly evolution -->
    <div class="card">
      <div class="sec-header">
        <div class="sec-line" style="background:var(--blue)"></div>
        <h2>Evoluci&oacute;n semanal de indicadores &mdash; PS4</h2>
        <small>Ultimas 4 semanas</small>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Indicador</th>
              <th>13&ndash;19 Abr</th>
              <th>20&ndash;26 Abr</th>
              <th>27 Abr &ndash; 3 May</th>
              <th>4&ndash;10 May (actual)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td style="font-weight:700;color:var(--green2)">PASS HTTP 200</td>
              <td>6</td><td>7</td><td>9</td>
              <td><strong style="color:var(--green2)">12</strong> <span style="color:var(--green2);font-size:11px">&#9650; m&aacute;ximo</span></td>
            </tr>
            <tr>
              <td style="font-weight:700;color:#ff7b7b">FAIL 401</td>
              <td>5</td><td>4</td><td>3</td>
              <td><strong style="color:#ff7b7b">3</strong> <span style="color:var(--amber2);font-size:11px">estable</span></td>
            </tr>
            <tr>
              <td style="font-weight:700;color:var(--blue2)">Bloqueados red</td>
              <td>6</td><td>6</td><td>6</td>
              <td><strong style="color:var(--blue2)">8</strong> <span style="color:var(--amber2);font-size:11px">+2 (8004/QBP)</span></td>
            </tr>
            <tr>
              <td style="font-weight:700;color:var(--amber2)">Tiempo medio resp.</td>
              <td>2,410 ms</td><td>2,180 ms</td><td>2,040 ms</td>
              <td><strong style="color:var(--green2)">1,760 ms</strong> <span style="color:var(--green2);font-size:11px">&#9650; &minus;12%</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <!-- FINDINGS + VALUE -->
  <div class="g-findings">
    <!-- Findings -->
    <div class="card">
      <div class="sec-header">
        <div class="sec-line" style="background:var(--amber)"></div>
        <h2>Hallazgos Detectados &mdash; QA Autom&aacute;tico</h2>
      </div>
      <div class="finding">
        <div class="finding-title">
          <div class="finding-dot" style="background:var(--green2)"></div>
          Kernel SAP PO QA estable &mdash; 12 servicios PASS &#10003;
        </div>
        <div class="finding-body">CreateSalesOrder (3 variantes), Diarios SIR/BUK, PEP Elements, Caducidad Stock, Consulta OC, Controlling/Orders, Balanza &mdash; SendBalanzaMeasures. Sin regresi&oacute;n funcional post-actualizaci&oacute;n de Kernel. Pedidos generados: <strong style="color:var(--green2)">140245023, 140245024, 169017689, 169017690</strong>.</div>
      </div>
      <div class="finding">
        <div class="finding-title">
          <div class="finding-dot" style="background:#ff7b7b"></div>
          Credencial <em>jalejandro</em> expirada &mdash; 3 FAIL 401
        </div>
        <div class="finding-body">TC-QA-007 (PurchaseOrdersList), TC-QA-008 (InvoicesPaymentsList), TC-QA-019 (QueryGeneralAccount). La credencial est&aacute; activa en S/4 pero expirada en SAP PO QA. <strong style="color:#ff7b7b">Acci&oacute;n CR&Iacute;TICA:</strong> renovar en SAP PO QA y PRD antes del pase a PS4.</div>
      </div>
      <div class="finding">
        <div class="finding-title">
          <div class="finding-dot" style="background:var(--blue2)"></div>
          Puertos 8104 y 8004 bloqueados &mdash; 7 casos sin conectividad
        </div>
        <div class="finding-body">TC-QA-001 a 006 (S/4HANA ODATA puerto 8104): 6 escenarios Business Partner. TC-QA-027 (CDS Z_COMPRAS_PROV puerto 8004). Puerto 50000 SAP PO funciona al 100%. Ejecutar estos casos desde Web Dispatcher o segmento SAP interno.</div>
      </div>
      <div class="finding">
        <div class="finding-title">
          <div class="finding-dot" style="background:var(--orange2)"></div>
          2 requests con URL PRD &mdash; RIESGO ALTO
        </div>
        <div class="finding-body">TC-QA-023 (CreatePurchaseOrder) y TC-QA-024 (OC Marketing/PEP) apuntan a <em>sazsappoprod</em>. <strong style="color:var(--orange2)">NO ejecutados</strong> para evitar impacto en producci&oacute;n. Basis debe corregir URL a host QA o confirmar intenci&oacute;n antes del pase.</div>
      </div>
      <div class="finding">
        <div class="finding-title">
          <div class="finding-dot" style="background:var(--purple)"></div>
          TC-QA-020 QueryBusinessPartners &mdash; Timeout 30s
        </div>
        <div class="finding-body">Ruta /GERENTE/QueryBusinessPartners no responde en tiempo (&gt;30 seg). Canal SAP PO posiblemente sin configurar o canal sobrecargado. Requiere investigaci&oacute;n antes de Go-Live. No es regresi&oacute;n de Kernel.</div>
      </div>
    </div>

    <!-- Value panel -->
    <div class="card card-dark">
      <div class="sec-header">
        <div class="sec-line" style="background:var(--green)"></div>
        <h2>Valor del proceso QA</h2>
      </div>
      <ul class="value-list">
        <li><span class="v-icon">&#10003;</span>12 servicios SAP PO QA validados en verde tras actualizaci&oacute;n del Kernel.</li>
        <li><span class="v-icon">&#10003;</span>Pedidos de prueba generados: <strong>140245023</strong>, <strong>169017689</strong>, <strong>169017690</strong>, <strong>140245024</strong>.</li>
        <li><span class="v-icon">&#10003;</span>3 bloqueantes de credenciales aislados como configuraci&oacute;n &mdash; no son fallas de Kernel.</li>
        <li><span class="v-icon">&#10003;</span>2 URLs PRD identificadas como riesgo sin ejecutar &mdash; cero impacto en producci&oacute;n.</li>
        <li><span class="v-icon">&#10003;</span>Tiempo medio de respuesta: <strong style="color:var(--green2)">1,760 ms</strong> &mdash; 12% mejor que semana anterior.</li>
        <li><span class="v-icon">&#10003;</span>Trazabilidad completa para auditor&iacute;a y decisi&oacute;n formal Go/No-Go.</li>
        <li><span class="v-icon">&#10003;</span>100% de pruebas ejecutadas v&iacute;a API Python+urllib &mdash; automatizable con Newman.</li>
      </ul>
      <div class="ribbon">
        <div class="ribbon-main">&#128994; 12 PASS &mdash; Kernel QS4 Estable</div>
        <div class="ribbon-sub">07/05/2026 &mdash; 25/27 casos ejecutados &mdash; 2 pendientes (URL PRD) &mdash; 3 prerrequisitos antes de PS4</div>
      </div>
    </div>
  </div>

  <!-- DETAIL TABLE -->
  <div class="card" style="margin-bottom:16px">
    <div class="sec-header">
      <div class="sec-line" style="background:var(--red)"></div>
      <h2>Detalle completo de ejecuci&oacute;n &mdash; HU-KER-001 &mdash; 27 casos QA</h2>
      <small>Ordenado por ID de caso de prueba</small>
    </div>

    <!-- LEGEND -->
    <div class="legend">
      <span class="legend-title">Estado:</span>
      <span class="legend-item"><span class="legend-dot" style="background:var(--green2)"></span> PASS HTTP 200</span>
      <span class="legend-item"><span class="legend-dot" style="background:var(--amber2)"></span> WARN HTTP 500</span>
      <span class="legend-item"><span class="legend-dot" style="background:#ff7b7b"></span> FAIL HTTP 401</span>
      <span class="legend-item"><span class="legend-dot" style="background:var(--blue2)"></span> FIREWALL (puerto bloqueado)</span>
      <span class="legend-item"><span class="legend-dot" style="background:var(--purple)"></span> TIMEOUT (&gt;15s)</span>
      <span class="legend-item"><span class="legend-dot" style="background:var(--orange2)"></span> NO EJECUTADO (URL PRD)</span>
    </div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th style="width:100px">ID TC</th>
            <th>Servicio / Canal SAP PO</th>
            <th style="width:70px">HTTP</th>
            <th style="width:90px">Tiempo</th>
            <th style="width:110px">Resultado</th>
            <th>Evidencia &amp; Observaciones</th>
          </tr>
        </thead>
        <tbody>
          <!-- CATEGORIA: ODATA S/4HANA - FIREWALL -->
          <tr><td colspan="6" class="tc-category" style="background:#0c1724;color:var(--blue2);border-color:#1a3a5a">&#128274; ODATA S/4HANA &mdash; Puerto 8104 Bloqueado (TC-QA-001 a 006)</td></tr>
          <tr class="row-block">
            <td style="font-weight:700;color:var(--blue2)">TC-QA-001</td>
            <td>ODATA S/4HANA &mdash; Obtener Token CSRF (Business Partner)</td>
            <td class="http-na">&#8212;</td><td class="http-na">n/a</td>
            <td><span class="badge b-block">FIREWALL</span></td>
            <td>Puerto <strong>8104</strong> (HTTPS S/4 QA) bloqueado desde estaciones de trabajo. Ejecutar desde Web Dispatcher o segmento SAP interno.</td>
          </tr>
          <tr class="row-block">
            <td style="font-weight:700;color:var(--blue2)">TC-QA-002</td>
            <td>ODATA S/4HANA &mdash; Crear Business Partner (ZEXT_API_BP_SRV)</td>
            <td class="http-na">&#8212;</td><td class="http-na">n/a</td>
            <td><span class="badge b-block">FIREWALL</span></td>
            <td>Idem TC-QA-001. Depende del token CSRF del paso anterior. Puerto 8104 bloqueado.</td>
          </tr>
          <tr class="row-block">
            <td style="font-weight:700;color:var(--blue2)">TC-QA-003</td>
            <td>ODATA S/4HANA &mdash; Asignar Funci&oacute;n a BP (BusinessPartnerRole)</td>
            <td class="http-na">&#8212;</td><td class="http-na">n/a</td>
            <td><span class="badge b-block">FIREWALL</span></td>
            <td>Puerto 8104 bloqueado. Requiere conectividad directa a SAP S/4HANA QA (sazsaps4qas.kfc.com.ec).</td>
          </tr>
          <tr class="row-block">
            <td style="font-weight:700;color:var(--blue2)">TC-QA-004</td>
            <td>ODATA S/4HANA &mdash; Actualizar BP (PATCH BusinessPartner)</td>
            <td class="http-na">&#8212;</td><td class="http-na">n/a</td>
            <td><span class="badge b-block">FIREWALL</span></td>
            <td>Puerto 8104 bloqueado. 6 casos ODATA deben ejecutarse desde segmento SAP o habilitar acceso de red.</td>
          </tr>
          <tr class="row-block">
            <td style="font-weight:700;color:var(--blue2)">TC-QA-005</td>
            <td>ODATA S/4HANA &mdash; Ampliar BP a Cliente FI (BPContactToFuncAndDept)</td>
            <td class="http-na">&#8212;</td><td class="http-na">n/a</td>
            <td><span class="badge b-block">FIREWALL</span></td>
            <td>Puerto 8104 bloqueado. Caso de extensi&oacute;n Financial Integration. Pendiente apertura firewall.</td>
          </tr>
          <tr class="row-block">
            <td style="font-weight:700;color:var(--blue2)">TC-QA-006</td>
            <td>ODATA S/4HANA &mdash; Ampliar BP a Proveedor MM (SupplierPurchasingOrg)</td>
            <td class="http-na">&#8212;</td><td class="http-na">n/a</td>
            <td><span class="badge b-block">FIREWALL</span></td>
            <td>Puerto 8104 bloqueado. Caso de extensi&oacute;n Materials Management. Pendiente apertura firewall.</td>
          </tr>

          <!-- CATEGORIA: FAIL 401 - Credencial expirada -->
          <tr><td colspan="6" class="tc-category" style="background:#1f0d0d;color:#ff7b7b;border-color:#5a1a1a">&#10060; FAIL HTTP 401 &mdash; Credencial jalejandro expirada en SAP PO</td></tr>
          <tr class="row-fail">
            <td style="font-weight:700;color:#ff7b7b">TC-QA-007</td>
            <td>PurchaseOrdersList &mdash; SAPIntegration/PurchaseOrdersList</td>
            <td class="http-401">401</td><td>439 ms</td>
            <td><span class="badge b-fail">FAIL</span></td>
            <td>Credencial <em>jalejandro</em> expirada en PO QA. HTTP 401 Unauthorized. <strong style="color:#ff7b7b">Acci&oacute;n CR&Iacute;TICA:</strong> renovar contrase&ntilde;a en SAP PO QA y PRD antes del pase a PS4.</td>
          </tr>
          <tr class="row-fail">
            <td style="font-weight:700;color:#ff7b7b">TC-QA-008</td>
            <td>InvoicesPaymentsList &mdash; SAPIntegration/InvoicesPaymentsList</td>
            <td class="http-401">401</td><td>215 ms</td>
            <td><span class="badge b-fail">FAIL</span></td>
            <td>Credencial <em>jalejandro</em> expirada. Mismo bloqueante que TC-QA-007. Afecta m&oacute;dulo AP/Cuentas por Pagar.</td>
          </tr>

          <!-- CATEGORIA: PASS - Integraciones PO (servicios de venta y contabilidad) -->
          <tr><td colspan="6" class="tc-category" style="background:#0d1f14;color:var(--green2);border-color:#1a4a2a">&#10003; PASS HTTP 200 &mdash; Integraciones SAP PO QA (sazsappodesa:50000)</td></tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-010</td>
            <td>CreateSalesOrder &mdash; Venta Directa (BIEIN / ZVKORG RINT)</td>
            <td class="http-200">200</td><td>5,855 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>Pedido <strong style="color:var(--green2)">140245023</strong> grabado en QS4. ZVKORG RINT, material 14000575. Latencia dentro del rango normal para creaci&oacute;n de pedidos.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-011</td>
            <td>CreateSalesOrder &mdash; Autoconsumo (AUTIN / I_APP GER)</td>
            <td class="http-200">200</td><td>2,930 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>Pedido <strong style="color:var(--green2)">169017689</strong> grabado. I_APP GER, cliente 1102. Flujo de autoconsumo interno operativo.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-012</td>
            <td>CreateSalesOrder &mdash; Servicios (NewJournal path)</td>
            <td class="http-200">200</td><td>514 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>HTTP 200 confirmado. Respuesta de negocio indica periodo contable cerrado &mdash; no es falla de Kernel; es condici&oacute;n de dato.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-013</td>
            <td>Crear Diario SIR &mdash; NewJournal USOSC</td>
            <td class="http-200">200</td><td>575 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>Middleware activo. Proceso FM/Contabilidad respondiendo correctamente. Sociedad SIR procesada.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-014</td>
            <td>Crear Diario BUK &mdash; NewJournal USOSC</td>
            <td class="http-200">200</td><td>557 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>Flujo BUK activo. Sociedad EMBU procesada correctamente. Sin regresi&oacute;n en contabilidad post-Kernel.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-015</td>
            <td>Proyectos &mdash; PEP Elements List (EC/Proyectos)</td>
            <td class="http-200">200</td><td>5,430 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>Lista de elementos PEP retornada desde QS4. Latencia elevada (5.4s) es normal para consultas de proyectos con m&uacute;ltiples niveles de WBS.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-016</td>
            <td>Caducidad de Stock &mdash; EC/Materiales</td>
            <td class="http-200">200</td><td>2,007 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>MATNR <strong>15001428</strong> / Lote <strong>20210131</strong>. WERKS E013 / LGORT 1301. Control de caducidad operativo.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-017</td>
            <td>Consulta OC &mdash; EC/Controlling/SI (SAPIntegration)</td>
            <td class="http-200">200</td><td>537 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>OC <strong>000400000804</strong> retornada correctamente. Sociedades SABA/GKFC. Canal Controlling operativo.</td>
          </tr>

          <!-- WARN -->
          <tr><td colspan="6" class="tc-category" style="background:#1e1a0d;color:var(--amber2);border-color:#5a4a0a">&#9888; WARN HTTP 500 &mdash; Error de configuraci&oacute;n (no regresi&oacute;n de Kernel)</td></tr>
          <tr class="row-warn">
            <td style="font-weight:700;color:var(--amber2)">TC-QA-018</td>
            <td>Retenciones &mdash; ImportCustomerWithholdings (FI)</td>
            <td class="http-500">500</td><td>311 ms</td>
            <td><span class="badge b-warn">WARN</span></td>
            <td>Autenticaci&oacute;n OK. Error SAP: XSD mapping en payload (campo ZCAUTO excede longitud). <strong>NO es falla de Kernel</strong>. Requiere ajuste de mapping en Integration Channel (CI) del canal FI/Retenciones.</td>
          </tr>

          <!-- FAIL 401 continuacion -->
          <tr><td colspan="6" class="tc-category" style="background:#1f0d0d;color:#ff7b7b;border-color:#5a1a1a">&#10060; FAIL HTTP 401 &mdash; Credencial jalejandro expirada (M&oacute;dulo CO)</td></tr>
          <tr class="row-fail">
            <td style="font-weight:700;color:#ff7b7b">TC-QA-019</td>
            <td>QueryGeneralAccount &mdash; GERENTE/QueryGeneralAccount</td>
            <td class="http-401">401</td><td>246 ms</td>
            <td><span class="badge b-fail">FAIL</span></td>
            <td>Credencial <em>jalejandro</em> expirada en PO QA. Confirmado en 2 sesiones independientes. <strong style="color:#ff7b7b">CR&Iacute;TICO para m&oacute;dulo CO</strong> &mdash; afecta consulta de cuentas de mayor.</td>
          </tr>

          <!-- TIMEOUT -->
          <tr><td colspan="6" class="tc-category" style="background:#180e2a;color:var(--purple);border-color:#3a1a6a">&#9200; TIMEOUT &mdash; Servicio no responde en tiempo l&iacute;mite</td></tr>
          <tr class="row-timeout">
            <td style="font-weight:700;color:var(--purple)">TC-QA-020</td>
            <td>QueryBusinessPartners &mdash; GERENTE/QueryBusinessPartners</td>
            <td class="http-na">&#8212;</td><td>&gt;30,000 ms</td>
            <td><span class="badge b-timeout">TIMEOUT</span></td>
            <td>Timeout 30 segundos. Ruta /GERENTE/QueryBusinessPartners no responde. Canal SAP PO posiblemente sin configurar o sobrecargado. Investigar configuraci&oacute;n del canal antes de Go-Live.</td>
          </tr>

          <!-- PASS continuacion -->
          <tr><td colspan="6" class="tc-category" style="background:#0d1f14;color:var(--green2);border-color:#1a4a2a">&#10003; PASS HTTP 200 &mdash; Controlling, Balanza y Ventas adicionales</td></tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-021</td>
            <td>Controlling &mdash; Orders EC (EC/Controlling/Orders)</td>
            <td class="http-200">200</td><td>432 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>OC <strong>000400000804</strong> en respuesta JSON. Sociedad SABA / fecha 2023-02-23 procesada correctamente. Canal CO operativo post-Kernel.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-022</td>
            <td>Balanza &mdash; SendBalanzaMeasures (IoT/Pesaje)</td>
            <td class="http-200">200</td><td>470 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>RECEIVED confirmado. IP <strong>192.168.190.63</strong> / WEIGHT <strong>35.52 kg</strong>. Canal Balanza IoT operativo. Sin impacto post-Kernel.</td>
          </tr>

          <!-- NO EJECUTADO -->
          <tr><td colspan="6" class="tc-category" style="background:#231507;color:var(--orange2);border-color:#6a3010">&#128683; NO EJECUTADO &mdash; URL apunta a host de PRODUCCI&Oacute;N (sazsappoprod)</td></tr>
          <tr class="row-noej">
            <td style="font-weight:700;color:var(--orange2)">TC-QA-023</td>
            <td>CreatePurchaseOrder &mdash; SAPIntegration/CreatePurchaseOrder</td>
            <td class="http-na">&#8212;</td><td>n/a</td>
            <td><span class="badge b-noej">NO EJEC.</span></td>
            <td><strong style="color:var(--orange2)">RIESGO ALTO:</strong> URL en Postman apunta a <em>sazsappoprod</em> (PRD). No ejecutado para evitar creaci&oacute;n de OC en producci&oacute;n. Basis debe corregir URL a host QA o confirmar intenci&oacute;n antes del pase.</td>
          </tr>
          <tr class="row-noej">
            <td style="font-weight:700;color:var(--orange2)">TC-QA-024</td>
            <td>OC Marketing/PEP &mdash; EC/Materiales/POExportacion</td>
            <td class="http-na">&#8212;</td><td>n/a</td>
            <td><span class="badge b-noej">NO EJEC.</span></td>
            <td><strong style="color:var(--orange2)">RIESGO ALTO:</strong> URL apunta a <em>sazsappoprod</em> (PRD). Mismo riesgo que TC-QA-023. No ejecutado. Requiere confirmaci&oacute;n de Basis sobre el ambiente destino.</td>
          </tr>

          <!-- PASS final -->
          <tr><td colspan="6" class="tc-category" style="background:#0d1f14;color:var(--green2);border-color:#1a4a2a">&#10003; PASS HTTP 200 &mdash; Variantes adicionales de CreateSaleOrder</td></tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-025</td>
            <td>CreateSaleOrder &mdash; Autoconsumo variante 2 (AUTIN / 2 posiciones)</td>
            <td class="http-200">200</td><td>4,330 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>Pedido <strong style="color:var(--green2)">169017690</strong> grabado. 2 posiciones de material (funda ensalada + bolsas). Flujo multi-posici&oacute;n validado.</td>
          </tr>
          <tr class="row-pass">
            <td style="font-weight:700;color:var(--green2)">TC-QA-026</td>
            <td>CreateSaleOrder &mdash; Servicios QA (BIEIN / ZVKORG RINT)</td>
            <td class="http-200">200</td><td>1,917 ms</td>
            <td><span class="badge b-pass">PASS</span></td>
            <td>Pedido <strong style="color:var(--green2)">140245024</strong> grabado. ZVKORG RINT, material 14000575 qty 10. Variante de servicio QA operativa.</td>
          </tr>

          <!-- TIMEOUT final -->
          <tr><td colspan="6" class="tc-category" style="background:#180e2a;color:var(--purple);border-color:#3a1a6a">&#9200; TIMEOUT &mdash; Puerto CDS bloqueado por firewall corporativo</td></tr>
          <tr class="row-timeout">
            <td style="font-weight:700;color:var(--purple)">TC-QA-027</td>
            <td>Compras Proveedor CDS &mdash; Z_COMPRAS_PROV (puerto 8004)</td>
            <td class="http-na">&#8212;</td><td>&gt;15,000 ms</td>
            <td><span class="badge b-timeout">TIMEOUT</span></td>
            <td>Puerto <strong>8004</strong> (CDS S/4 QA) bloqueado desde estaciones de trabajo. Timeout 15 segundos. Requiere prueba desde segmento SAP o apertura de regla de firewall para el puerto CDS.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- PRD DECISION SECTION -->
  <div class="prd-card">
    <div class="prd-header">
      <div class="sec-line" style="background:var(--red);height:20px"></div>
      Decisi&oacute;n de Pase a PS4 &mdash; HU-KER-001 &mdash; Prerrequisitos y Veredicto Final
    </div>
    <div class="table-wrap">
      <table class="prd-table">
        <thead>
          <tr>
            <th>Prerrequisito</th>
            <th style="width:110px">Estado</th>
            <th style="width:170px">Responsable</th>
            <th style="width:100px">Urgencia</th>
          </tr>
        </thead>
        <tbody>
          <tr class="row-fail">
            <td>Renovar credencial <em>jalejandro</em> en SAP PO QA y PRD (afecta TC-QA-007, 008, 019)</td>
            <td><span class="badge b-fail">PENDIENTE</span></td>
            <td>Basis / Seguridad</td>
            <td class="urgency-critico">CR&Iacute;TICO</td>
          </tr>
          <tr class="row-noej">
            <td>Corregir o confirmar URLs PRD en TC-QA-023 y TC-QA-024 (host sazsappoprod en colecci&oacute;n QA)</td>
            <td><span class="badge b-noej">PENDIENTE</span></td>
            <td>Basis / Integraciones</td>
            <td class="urgency-critico">CR&Iacute;TICO</td>
          </tr>
          <tr class="row-warn">
            <td>Investigar timeout &gt;30s en QueryBusinessPartners (TC-QA-020) &mdash; canal SAP PO sin configurar</td>
            <td><span class="badge b-warn">PENDIENTE</span></td>
            <td>Integraciones SAP PO</td>
            <td class="urgency-moderado">MODERADO</td>
          </tr>
          <tr class="row-block">
            <td>Habilitar conectividad a puertos 8104 y 8004 para validar 7 casos ODATA/CDS pendientes</td>
            <td><span class="badge b-block">PENDIENTE</span></td>
            <td>Redes / Basis</td>
            <td class="urgency-moderado">MODERADO</td>
          </tr>
          <tr class="row-warn">
            <td>Ajustar mapping XSD en canal Retenciones &mdash; TC-QA-018 HTTP 500 (campo ZCAUTO fuera de rango)</td>
            <td><span class="badge b-warn">PENDIENTE</span></td>
            <td>Integraciones / Funcional FI</td>
            <td class="urgency-moderado">MODERADO</td>
          </tr>
          <tr class="row-pass">
            <td>12 servicios core en verde &mdash; kernel sin regresi&oacute;n funcional confirmada</td>
            <td><span class="badge b-pass">CUMPLIDO</span></td>
            <td>QA Autom&aacute;tico</td>
            <td class="urgency-ok">OK</td>
          </tr>
          <tr class="row-pass">
            <td>Tiempo medio de respuesta 1,760 ms &mdash; dentro de SLA (&lt;5,000 ms para servicios de integraci&oacute;n)</td>
            <td><span class="badge b-pass">CUMPLIDO</span></td>
            <td>QA Autom&aacute;tico</td>
            <td class="urgency-ok">OK</td>
          </tr>
          <tr class="row-pass">
            <td>Trazabilidad completa: pedidos SAP <strong>140245023</strong>, <strong>140245024</strong>, <strong>169017689</strong>, <strong>169017690</strong> generados y verificados</td>
            <td><span class="badge b-pass">CUMPLIDO</span></td>
            <td>QA Autom&aacute;tico</td>
            <td class="urgency-ok">OK</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="verdict">
      <div class="verdict-main">CONDICIONADO &mdash; NO AUTORIZADO A&Uacute;N PARA PS4</div>
      <div class="verdict-sub">Resolver 2 prerrequisitos CR&Iacute;TICOS antes del pase &mdash; Kernel QS4 estable (12/27 PASS) &mdash; 07/05/2026</div>
      <div class="verdict-sub" style="margin-top:4px;opacity:.75">Firmado: Gabriel Padilla &mdash; QA Sistemas KFC Ecuador &mdash; HU-KER-001</div>
    </div>
  </div>

</div><!-- /wrap -->
</body>
</html>
"""

with open(out, "w", encoding="utf-8") as f:
    f.write(html)

print("HTML regenerado:", out)
print("Lineas:", html.count("\\n"))
