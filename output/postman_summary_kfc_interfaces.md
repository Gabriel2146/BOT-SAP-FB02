# Resumen Postman

| Nombre | Endpoint | Método | Prioridad | Carpeta |
|---|---|---|---|---|
| [CRITICO] CS_BALANZA_GET_MEASURES - SI_OUTBOUND_BALANZA_MEASURES | {{base_url}}/balanza | GET | CRITICO | Plantas / Balanzas |
| [CRITICO] CS_BALANZA_RECEIVE_MEASURES - SI_OUTBOUND_BALANZA_MEASURES | {{base_url}}/SAPIntegration/ReceiveBalanzaMeasures | GET | CRITICO | Plantas / Balanzas |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_CARGAS_MASIVAS - SI_CARGASMASIVAS_In | {{base_url}}/cm/ctacontable | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_CARGAS_MASIVAS - SI_CM_CECO_CEBE_IN | {{base_url}}/cm/cecocebe | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_CL_FACTURACION - SI_OUTBOUND_FACTURACION_DOCUMENTO | {{base_url}}/ca4xml | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_CL_FACTURACION - SI_OUTBOUND_FACTURACION_RECHAZO | {{base_url}}/pendiente-definir | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_CL_FACTURACION - SI_OUTBOUND_FACTURACION_EVENTO | {{base_url}}/CL/Facturacion/SendEvent | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_CL_FACTURACION - SI_OUTBOUND_FACTURACION_RECEPCION_DOCUMENTO | {{base_url}}/CL/Facturacion/SendDocument | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_CL_GERENTE_CREAR_ACTIVO_FIJO - SI_OUTBOUND_CL_ACTIVO_FIJO | {{base_url}}/api/activosfijos | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_CL_GERENTE_CUSTOMER - SI_OUTBOUND_CL_CUSTOMER | {{base_url}}/api/clientesax | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_CL_GERENTE_VENDOR - SI_OUTBOUND_CL_GERENTE_VENDOR | {{base_url}}/api/proveedores | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_COMPROBANTES - SI_OUTBOUND_EMISION_COMPROBANTE | {{base_url}}/api/colombia.emisionComprobanteXmlOficina | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_COMPROBANTES - SI_OUTBOUND_RESPUESTA_COMPROBANTE | {{base_url}}/api/colombia.respuestaComprobanteXmlOficina?CUFE={CUFE}&SUSCRIPTOR={SUSCRIPTOR}&TOKEN={TOKEN}&PREFIJO={PREFIJO}&SECUENCIA={SECUENCIA}&TIPO_DOCUMENTO={TIPO_DOCUMENTO}&NIT={NIT} | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_CREAR_MATERIAL - SI_OUTBOUND_CREAR_MATERIAL | {{base_url}}/SAPIntegration/NewMaterial | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_CREATE_PURCHASE_ORDER - SI_OUTBOUND_CREATE_PURCHASE_ORDER | {{base_url}}/SAPIntegration/CreatePurchaseOrder | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_CREATE_PURCHASE_ORDER_ORDER_DEV - SI_OUTBOUND_CREATE_PURCHASE_ORDER | {{base_url}}/SAPIntegration/CreatePurchaseOrderDev | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_CREATE_SALE_ORDER - SI_OUTBOUND_CREATE_SALES_ORDER | {{base_url}}/SAPIntegration/CreateSaleOrder | POST | CRITICO | SIR |
| [ALTO] CS_ECUAPORK - SI_OUTBOUND_LIST_MAT | {{base_url}}/EC/Logistica/ListaMateriales | GET | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_ECUAPORK - SI_OUTBOUND_MOVIMIENTOS | {{base_url}}/EC/Logistica/Movimientos | POST | ALTO | Sistemas Internos |
| [ALTO] CS_ECUAPORK - SI_OUTBOUND_PO_INFO | {{base_url}}/EC/Logistica/POInfo | GET | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_DIRECC_CLIENTES | {{base_url}}/EmbuserMobileVendor/DireccionClientes | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_INVENTARIOS | {{base_url}}/EmbuserMobileVendor/Inventarios | POST | ALTO | Sistemas Internos |
| [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_LISTADO_CLIENTES | {{base_url}}/EmbuserMobileVendor/ListadoClientes | GET | ALTO | Sistemas Internos |
| [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_LISTADO_FACTURAS_VENTA | {{base_url}}/EmbuserMobileVendor/ListadoFacturasVenta | GET | ALTO | Sistemas Internos |
| [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_LISTADO_MATERIALES | {{base_url}}/EmbuserMobileVendor/ListadoMateriales | GET | ALTO | Sistemas Internos |
| [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_LISTADO_TEXTOS | {{base_url}}/EmbuserMobileVendor/ListadoTextos | GET | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_PEDIDO_VENTA | {{base_url}}/EmbuserMobileVendor/PedidosVenta | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_EMBUTSER_MOBILE_VENDOR - SI_OUTBOUND_POLITICAS_CLIENTES | {{base_url}}/EmbuserMobileVendor/PoliticasClientes | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_EXP_PO - SI_OUTBOUND_EXP_PO | {{base_url}}/EC/Materiales/POExportacion | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_FACTURACION_ELECTRONICA_V2 - SI_OUTBOUND_FACTURACION | {{base_url}}/seed-facturacion-electronica/ingresarComprobante | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_GERENTE_ACTIVO_FIJO - SI_OUTBOUND_ACTIVO_FIJO | {{base_url}}/GERENTE/UpdateFixedAssets | PUT | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_GERENTE_ASIENTOS_REST - SI_OUTBOUND_ASIENTO | {{base_url}}/SAPIntegration/NewJournal | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_GERENTE_CREAR_ACTIVO_FIJO - SI_OUTBOUND_ACTIVO_FIJO | {{base_url}}/api/activosfijos?location={location} | POST | CRITICO | SIR |
| [CRITICO] CS_GERENTE_CUENTA_MAYOR - SI_OUTBOUND_CUENTA_MAYOR | {{base_url}}/GERENTE/QueryGeneralAccount | GET | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_GERENTE_CUSTOMER - SI_OUTBOUND_CUSTOMER | {{base_url}}/api/clientesax?location={location} | POST | CRITICO | SIR |
| [CRITICO] CS_GERENTE_MATERIAL - SI_OUTBOUND_GERENTE_MATERIAL | {{base_url}}/GERENTE/QueryMaterials | GET | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_GERENTE_VENDOR - SI_OUTBOUND_GERENTE_VENDOR | {{base_url}}/api/proveedores | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_IMPORT_CUSTOMER_WITHHOLDINGS - SI_OUTBOUND_IMPORT_DOC | {{base_url}}/SAPIntegration/ImportCustomerWithholdings | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_IMPORT_INVOICES_WITHHOLDINGS - SI_OUTBOUND_IMPORT_DOC | {{base_url}}/SAPIntegration/ImportPurchInvoicesWithholdings | POST | CRITICO | SIR |
| [ALTO] CS_LIST_ISSUED_INVOICES - SI_OUTBOUND_LIST_SALES_INVOICES | {{base_url}}/SAPIntegration/SalesInvoicesList | GET | ALTO | Sistemas Internos |
| [ALTO] CS_LIST_PURCHASE_ORDERS - SI_OUTBOUND_LIST_PURCHASE_ORDERS | {{base_url}}/SAPIntegration/PurchaseOrdersList | GET | ALTO | Sistemas Internos |
| [ALTO] CS_LIST_FACTURAS_PAGOS - SI_OUTBOUND_LIST_INVOICES_PAYMENTS | {{base_url}}/SAPIntegration/InvoicesPaymentsList | GET | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_PETGOURMET - SI_OUTBOUND_PERGOURMET_SALES_DEV | {{base_url}}/EC/PedidosVenta/EnviarDevolucion | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_PETGOURMET - SI_OUTBOUND_PETGOURMET_PAYMENT | {{base_url}}/EC/PedidosVenta/Pago | POST | ALTO | Sistemas Internos |
| [ALTO] CS_PETGOURMET - SI_OUTBOUND_PETGOURMET_SALES_DOCUMENT_FLOW | {{base_url}}/EC/PedidosVenta/FlujoDocumento | GET | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_PETGOURMET - SI_OUTBOUND_PETGOURMET_SALES_ORDER | {{base_url}}/EC/PedidosVenta/EnviarPedido | POST | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_PM_CREAR_AVISO - SI_OUT_CREARAVISO | {{base_url}}/pm/crearaviso | POST | CRITICO | SIR |
| [ALTO] CS_PRY_PEP_LIST - SI_OUTBOUND_PRY_PEP_LIST | {{base_url}}/SAPIntegration/ProjectsPEPElementsList | GET | ALTO | Sistemas Internos |
| [CRITICO] CS_QUERY_BUSINESS_PARTNER - SI_OUTBOUND_BUSINESS_PARTNER | {{base_url}}/GERENTE/QueryBusinessPartners | GET | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_RECEPCION_AUTORIZACION - SI_OUTBOUND_RECEPCION_AUTORIZACION | {{base_url}}/SAPIntegration/DocumentsAutorization | POST | ALTO | Sistemas Internos |
| [CRITICO] CS_RECEPCION_BALANZA - SI_OUTBOUND_BALANZA_MEASURES | {{base_url}}/SAPIntegration/SendBalanzaMeasures | GET | CRITICO | Plantas / Balanzas |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_SEND_DELIVERY - SI_OUTBOUND_SEND_DELIVERY | {{base_url}}/api/guias-remision | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [ALTO] CS_SEND_POSTED_DOCS - SI_OUTBOUND_SEND_POSTED_DOCS | {{base_url}}/seed-comprobantes-recepcion-ws-co/rest/actualizarComprobante | PUT | ALTO | Sistemas Internos |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_SIR - SI_HANA_CO_ORDERS_OUTBOUND | {{base_url}}/EC/Controlling/Orders | POST | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_SIR - SI_OUTBOUND_MAT_STOCK_EXP | {{base_url}}/pendiente-definir | GET | CRITICO | SIR |
| ⚠️ INCOMPLETO - REVISAR - [CRITICO] CS_SIR_ENVIO_ENTREGAS - SI_OUTBOUND_ENVIAR_ENTREGA | {{base_url}}/api/activosfijos?location={location} | POST | CRITICO | SIR |
