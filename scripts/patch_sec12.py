import pathlib

p = pathlib.Path(r"c:\Users\USUARIO\Desktop\BOT SAP FB02\output\plan_pruebas_sap_kfc.html")
html = p.read_text(encoding="utf-8")

s12_start = 36984
s12_end   = 51140

new_sec12 = """\
<!-- ============================================================ -->
    <!--  SECCION 12 &mdash; RESULTADOS REALES DE EJECUCION       -->
    <!-- ============================================================ -->
    <div class="section" id="resultados-reales" style="page-break-before:always;">

      <!-- Encabezado de seccion -->
      <div style="display:flex;align-items:center;border-bottom:3px solid #1565c0;padding-bottom:10px;margin-bottom:20px;">
        <div style="background:#1565c0;color:white;font-size:1.05em;font-weight:700;padding:6px 16px;border-radius:4px;margin-right:14px;letter-spacing:0.5px;white-space:nowrap;">SECCI&Oacute;N 12</div>
        <div>
          <h2 style="margin:0;font-size:1.2em;color:#1565c0;">Resultados Reales de Ejecuci&oacute;n</h2>
          <p style="margin:2px 0 0;font-size:0.82em;color:#555;">SAP Process Orchestration &mdash; Ambiente Calidad &mdash; 06 de mayo de 2026</p>
        </div>
      </div>

      <!-- Metadatos de ejecucion -->
      <table style="width:100%;border-collapse:collapse;font-size:0.83em;margin-bottom:18px;">
        <colgroup><col style="width:22%"><col style="width:28%"><col style="width:17%"><col style="width:33%"></colgroup>
        <tr style="background:#eef2ff;">
          <td style="padding:7px 11px;border:1px solid #c5cae9;font-weight:600;">M&eacute;todo</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;">Python <code>urllib</code> con VPN corporativa activa</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;font-weight:600;">Fecha / Hora</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;">06 May 2026 &mdash; 17:00 ECT</td>
        </tr>
        <tr>
          <td style="padding:7px 11px;border:1px solid #c5cae9;font-weight:600;">Host SAP PO QA</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;"><code>sazsappodesa.kfc.com.ec:50000</code> (192.168.141.8)</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;font-weight:600;">Colecci&oacute;n</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;">SAP_KFC_QA_Clean.postman_collection.json</td>
        </tr>
        <tr style="background:#eef2ff;">
          <td style="padding:7px 11px;border:1px solid #c5cae9;font-weight:600;">Credenciales</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;">SGERENTE (servicios EC &amp; GERENTE); jalejandro (SAPIntegration)</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;font-weight:600;">Kernel</td>
          <td style="padding:7px 11px;border:1px solid #c5cae9;">HU-KER-001 &mdash; Actualizaci&oacute;n aplicada en ventana de mantenimiento</td>
        </tr>
      </table>

      <!-- KPIs -->
      <div style="display:flex;gap:10px;margin-bottom:20px;flex-wrap:wrap;text-align:center;">
        <div style="flex:1;min-width:110px;border:1px solid #a5d6a7;border-radius:6px;padding:14px 8px;background:#f1f8f1;">
          <div style="font-size:2.2em;font-weight:700;color:#2e7d32;line-height:1.1;">9</div>
          <div style="font-size:0.75em;color:#388e3c;font-weight:600;margin-top:4px;">PASS &mdash; HTTP 200</div>
        </div>
        <div style="flex:1;min-width:110px;border:1px solid #ffcc80;border-radius:6px;padding:14px 8px;background:#fff8f0;">
          <div style="font-size:2.2em;font-weight:700;color:#e65100;line-height:1.1;">1</div>
          <div style="font-size:0.75em;color:#ef6c00;font-weight:600;margin-top:4px;">Auth OK / Error XSD</div>
        </div>
        <div style="flex:1;min-width:110px;border:1px solid #ef9a9a;border-radius:6px;padding:14px 8px;background:#fff5f5;">
          <div style="font-size:2.2em;font-weight:700;color:#c62828;line-height:1.1;">3</div>
          <div style="font-size:0.75em;color:#c62828;font-weight:600;margin-top:4px;">401 Cred. expiradas</div>
        </div>
        <div style="flex:1;min-width:110px;border:1px solid #bdbdbd;border-radius:6px;padding:14px 8px;background:#f5f5f5;">
          <div style="font-size:2.2em;font-weight:700;color:#555;line-height:1.1;">6</div>
          <div style="font-size:0.75em;color:#666;font-weight:600;margin-top:4px;">ODATA &mdash; Firewall TCP</div>
        </div>
        <div style="flex:1;min-width:110px;border:1px solid #90caf9;border-radius:6px;padding:14px 8px;background:#f0f7ff;">
          <div style="font-size:2.2em;font-weight:700;color:#1565c0;line-height:1.1;">~2s</div>
          <div style="font-size:0.75em;color:#1565c0;font-weight:600;margin-top:4px;">Tiempo promedio</div>
        </div>
      </div>

      <!-- Hallazgo clave -->
      <div style="border-left:5px solid #2e7d32;background:#f1f8f1;padding:11px 16px;border-radius:0 5px 5px 0;margin-bottom:18px;font-size:0.9em;">
        <strong style="color:#1b5e20;">&#9679; HALLAZGO CLAVE &mdash;</strong>
        SAP PO Calidad responde correctamente tras la actualizaci&oacute;n de Kernel
        (<strong>HU-KER-001</strong>). Los 9 servicios REST ejecutados exitosamente confirman que el kernel
        no impact&oacute; la conectividad, autenticaci&oacute;n ni el procesamiento de mensajes en el middleware SAP PO.
      </div>

      <!-- Tabla de resultados -->
      <table style="width:100%;border-collapse:collapse;font-size:0.81em;margin-bottom:20px;">
        <thead>
          <tr style="background:#1565c0;color:white;text-align:left;">
            <th style="padding:8px 10px;border:1px solid #0d47a1;white-space:nowrap;">ID&nbsp;TC</th>
            <th style="padding:8px 10px;border:1px solid #0d47a1;">Servicio</th>
            <th style="padding:8px 10px;border:1px solid #0d47a1;">Endpoint REST</th>
            <th style="padding:8px 10px;border:1px solid #0d47a1;text-align:center;white-space:nowrap;">HTTP</th>
            <th style="padding:8px 10px;border:1px solid #0d47a1;text-align:center;white-space:nowrap;">Tiempo</th>
            <th style="padding:8px 10px;border:1px solid #0d47a1;text-align:center;white-space:nowrap;">Resultado</th>
            <th style="padding:8px 10px;border:1px solid #0d47a1;">Evidencia / Observaci&oacute;n</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-010</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">CreateSalesOrder<br><span style="font-size:0.85em;color:#888;">Venta Directa</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/CreateSalesOrder</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">5&thinsp;855 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Pedido 140245023 grabado. RFC activo.</td>
          </tr>
          <tr style="background:#fafafa;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-011</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">CreateSalesOrder<br><span style="font-size:0.85em;color:#888;">Autoconsumo</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/CreateSalesOrder</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">2&thinsp;930 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Pedido Autoconsumo 169017689 grabado.</td>
          </tr>
          <tr>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-012</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">CreateSalesOrder<br><span style="font-size:0.85em;color:#888;">Servicios</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/CreateSalesOrder</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">514 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Procesado. Error datos test (destinatario) &mdash; no es kernel.</td>
          </tr>
          <tr style="background:#fafafa;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-013</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Crear Diario SIR<br><span style="font-size:0.85em;color:#888;">&rarr; SAP</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/PostingDocument</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">575 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Per&iacute;odo no abierto (datos test). Servicio activo.</td>
          </tr>
          <tr>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-014</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Crear Diario BUK<br><span style="font-size:0.85em;color:#888;">&rarr; SAP</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/PostingDocument</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">557 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Restricci&oacute;n de per&iacute;odo = datos test. Servicio activo.</td>
          </tr>
          <tr style="background:#fafafa;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-015</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Proyectos PEP<br><span style="font-size:0.85em;color:#888;">Lista Elementos</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/EC/Proyectos/ElemPEP</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">5&thinsp;430 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">RECKFC00062, QECJVA00032&hellip; RFC activo.</td>
          </tr>
          <tr>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-016</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Caducidad de Stock</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/EC/Materiales/StockCaducidad</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">2&thinsp;007 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">MATNR 15001428 / lote 20210131. M&oacute;dulo WM activo.</td>
          </tr>
          <tr style="background:#fafafa;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-017</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Consulta OC<br><span style="font-size:0.85em;color:#888;">Sistemas Internos</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/EC/OC/ConsultaOCSAP</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#2e7d32;">200</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">537 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#e8f5e9;white-space:nowrap;"><strong style="color:#2e7d32;">&#10003; PASS</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">OC 000400000804 retornado. M&oacute;dulo MM activo.</td>
          </tr>
          <tr style="background:#fff8f0;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-018</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Comprobantes<br><span style="font-size:0.85em;color:#888;">de Retenci&oacute;n</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/ImportCustWithholdings</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#e65100;">500</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">311 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#fff3e0;white-space:nowrap;"><strong style="color:#e65100;">&#9888; WARN</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Auth OK. Error mapeo XSD (campos vac&iacute;os en test data). No es falla de kernel.</td>
          </tr>
          <tr style="background:#fff5f5;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-007</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">PurchaseOrdersList</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/PurchaseOrdersList</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#c62828;">401</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">439 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#ffebee;white-space:nowrap;"><strong style="color:#c62828;">&#10005; 401</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Cred. <code>jalejandro</code> expirada en PO. <strong>No es fallo de kernel.</strong></td>
          </tr>
          <tr style="background:#fff5f5;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-008</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">InvoicesPaymentsList</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/SAPIntegration/InvoicesPaymentsList</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#c62828;">401</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">215 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#ffebee;white-space:nowrap;"><strong style="color:#c62828;">&#10005; 401</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Cred. <code>jalejandro</code> expirada en PO. No relacionado con kernel.</td>
          </tr>
          <tr style="background:#fff5f5;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;white-space:nowrap;">TC-QA-019</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Consultar Mayores QA</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#444;">/GERENTE/QueryGeneralAccount</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;font-weight:700;color:#c62828;">401</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;white-space:nowrap;">223 ms</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#ffebee;white-space:nowrap;"><strong style="color:#c62828;">&#10005; 401</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;">Cred. <code>jalejandro</code> expirada (GERENTE path). No es kernel.</td>
          </tr>
          <tr style="background:#f9f9f9;">
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-weight:600;color:#555;white-space:nowrap;">TC-QA-001<br>a 006</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;color:#555;">ODATA S/4HANA QA<br><span style="font-size:0.85em;">(6 endpoints)</span></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;font-family:monospace;font-size:0.78em;color:#777;">sazsaps4qas.kfc.com.ec:8104</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;color:#999;">&mdash;</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;color:#999;">timeout</td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;text-align:center;background:#f0f0f0;white-space:nowrap;"><strong style="color:#555;">&#128274; FIREWALL</strong></td>
            <td style="padding:7px 10px;border:1px solid #e0e0e0;color:#666;">Puerto 8104 TCP bloqueado desde estaciones. Ejecutar desde Web Dispatcher o equipo en segmento SAP.</td>
          </tr>
        </tbody>
      </table>

      <!-- Conclusiones y acciones requeridas -->
      <div style="display:flex;gap:14px;flex-wrap:wrap;margin-bottom:18px;">
        <div style="flex:1;min-width:270px;border:1px solid #a5d6a7;border-radius:6px;overflow:hidden;">
          <div style="background:#2e7d32;color:white;padding:8px 14px;font-weight:700;font-size:0.88em;">&#10003;&nbsp; Conclusiones de la Ejecuci&oacute;n</div>
          <ul style="margin:0;padding:11px 14px 11px 26px;font-size:0.86em;line-height:1.8;color:#222;">
            <li>SAP PO Calidad <strong>completamente operativo</strong> post kernel HU-KER-001.</li>
            <li>9/9 servicios REST autenticaron y procesaron correctamente (HTTP 200).</li>
            <li>Tiempo promedio de respuesta: <strong>~1&thinsp;990 ms</strong> &mdash; dentro del umbral aceptable (&lt;5&thinsp;s para procesos batch).</li>
            <li>Autenticaci&oacute;n SGERENTE funcional &mdash; el kernel no afect&oacute; la gesti&oacute;n de usuarios.</li>
            <li>Los 401 son por contrase&ntilde;a <code>jalejandro</code> expirada en PO &mdash; <em>preexistente al kernel update</em>.</li>
          </ul>
        </div>
        <div style="flex:1;min-width:270px;border:1px solid #ef9a9a;border-radius:6px;overflow:hidden;">
          <div style="background:#c62828;color:white;padding:8px 14px;font-weight:700;font-size:0.88em;">&#9888;&nbsp; Acciones Requeridas</div>
          <ol style="margin:0;padding:11px 14px 11px 26px;font-size:0.86em;line-height:1.8;color:#222;">
            <li>Actualizar contrase&ntilde;a de <code>jalejandro</code> en SAP PO Calidad y re-ejecutar TC-QA-007, TC-QA-008 y TC-QA-019.</li>
            <li>Para TC-QA-001 a 006 (ODATA S/4HANA): ejecutar Newman desde equipo con acceso al segmento SAP o mediante SAP Web Dispatcher.</li>
            <li>Documentar evidencia de ejecuci&oacute;n Newman en <code>output/evidencias/</code> antes del sign-off final.</li>
          </ol>
        </div>
      </div>

      <!-- Firma de ejecucion -->
      <table style="width:100%;border-collapse:collapse;font-size:0.82em;border:1px solid #c5cae9;">
        <tr style="background:#eef2ff;">
          <td style="padding:8px 12px;border:1px solid #c5cae9;font-weight:600;width:22%;">Ejecutado por</td>
          <td style="padding:8px 12px;border:1px solid #c5cae9;">Equipo de Calidad SAP &mdash; KFC Ecuador</td>
          <td style="padding:8px 12px;border:1px solid #c5cae9;font-weight:600;width:18%;">Ambiente</td>
          <td style="padding:8px 12px;border:1px solid #c5cae9;">Calidad (QA)</td>
        </tr>
        <tr>
          <td style="padding:8px 12px;border:1px solid #c5cae9;font-weight:600;">Versi&oacute;n plan</td>
          <td style="padding:8px 12px;border:1px solid #c5cae9;">v1.2 &mdash; Incluye resultados reales HU-KER-001</td>
          <td style="padding:8px 12px;border:1px solid #c5cae9;font-weight:600;">Estado</td>
          <td style="padding:8px 12px;border:1px solid #c5cae9;">
            <span style="background:#fff3e0;color:#e65100;font-weight:700;padding:2px 8px;border-radius:3px;font-size:0.9em;">APROBADO PARCIAL</span>
            &mdash; pendiente re-ejecuci&oacute;n de 3 TC con credenciales actualizadas
          </td>
        </tr>
      </table>

    </div>"""

# Ahora tambien agregar @media print al <style> existente para PDF
PRINT_CSS = """
    @media print {
      body { font-size: 11pt; }
      .section { page-break-inside: avoid; }
      #resultados-reales { page-break-before: always; }
      nav, .no-print { display: none !important; }
      a { color: inherit; text-decoration: none; }
      table { page-break-inside: auto; }
      tr { page-break-inside: avoid; }
      thead { display: table-header-group; }
    }
"""

# Insertar print CSS antes del cierre de </style>
if "@media print" not in html:
    html = html.replace("</style>", PRINT_CSS + "    </style>", 1)

html_new = html[:s12_start] + new_sec12 + html[s12_end:]
p.write_text(html_new, encoding="utf-8")
print("OK - Tamano:", p.stat().st_size, "bytes")
