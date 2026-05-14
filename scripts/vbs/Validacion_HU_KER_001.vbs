Option Explicit

Dim orders, fiDocs
orders = Array("140245023", "169017689", "169017690", "140245024")
fiDocs = Array( _
  Array("4200000287", "RHOR", "2026"), _
  Array("4200000288", "RHOR", "2026"), _
  Array("4200000289", "RHOR", "2026") _
)

Dim application, connection, session, sapGuiAuto
Set session = Nothing

Dim defaultReportPath
defaultReportPath = "C:\Users\USUARIO\Desktop\BOT SAP FB02\output\validacion_funcional_sap_gui_hu_ker_001.txt"

On Error Resume Next
Set sapGuiAuto = GetObject("SAPGUI")
If Err.Number = 0 Then
  Set application = sapGuiAuto.GetScriptingEngine
End If
Err.Clear

If Not application Is Nothing Then
  Dim i, j
  For i = 0 To application.Children.Count - 1
    Set connection = application.Children(i)
    For j = 0 To connection.Children.Count - 1
      Set session = connection.Children(j)
      If Not session Is Nothing Then Exit For
    Next
    If Not session Is Nothing Then Exit For
  Next
End If

If session Is Nothing Then
  Dim fsoFail, repFail
  Set fsoFail = CreateObject("Scripting.FileSystemObject")
  Set repFail = fsoFail.CreateTextFile(defaultReportPath, True, False)
  repFail.WriteLine "VALIDACION FUNCIONAL SAP GUI - HU-KER-001"
  repFail.WriteLine "Fecha/Hora: " & Now
  repFail.WriteLine "ERROR: No se pudo obtener una sesion SAP GUI por scripting."
  repFail.WriteLine "Verifica que SAP GUI Scripting este habilitado en cliente y servidor, y que exista una sesion activa en QS4."
  repFail.Close
  WScript.Echo "ERROR: No se encontro una sesion SAP GUI accesible por scripting."
  WScript.Echo "Se genero diagnostico en: " & defaultReportPath
  WScript.Quit 1
End If

session.findById("wnd[0]").maximize

Dim reportPath, fso, report
reportPath = defaultReportPath
Set fso = CreateObject("Scripting.FileSystemObject")
Set report = fso.CreateTextFile(reportPath, True, False)

WriteLine report, "VALIDACION FUNCIONAL SAP GUI - HU-KER-001"
WriteLine report, "Fecha/Hora: " & Now
WriteLine report, "Sistema: QS4 [10.20.2.48]"
WriteLine report, String(72, "-")

ValidateSalesOrders session, orders, report
ValidatePurchaseOrderReference session, "000400000804", report
ValidateFiDocuments session, fiDocs, report

WriteLine report, String(72, "-")
WriteLine report, "Fin de validacion."
report.Close

MsgBox "Validacion completada. Revisa: " & reportPath, vbInformation, "HU-KER-001"

Sub ValidateSalesOrders(ByRef ses, ByRef docList, ByRef rep)
  Dim i, doc, statusType, statusText
  WriteLine rep, "[VA03] Pedidos de prueba"

  For i = 0 To UBound(docList)
    doc = CStr(docList(i))
    RunTx ses, "/nVA03"

    On Error Resume Next
    ses.findById("wnd[0]/usr/ctxtVBAK-VBELN").Text = doc
    ses.findById("wnd[0]").sendVKey 0

    statusType = SafeGet(ses, "wnd[0]/sbar", "MessageType")
    statusText = SafeGet(ses, "wnd[0]/sbar", "Text")

    If statusType = "E" Then
      WriteLine rep, "  - " & doc & " -> NO ENCONTRADO / ERROR: " & statusText
    Else
      WriteLine rep, "  - " & doc & " -> OK (abierto en VA03)"
    End If
  Next

  WriteLine rep, ""
End Sub

Sub ValidatePurchaseOrderReference(ByRef ses, ByVal poNumber, ByRef rep)
  Dim statusType, statusText
  WriteLine rep, "[ME23N] Referencia de OC usada en pruebas"

  RunTx ses, "/nME23N"
  On Error Resume Next
  ses.findById("wnd[0]/usr/ctxtRM06E-BSTNR").Text = poNumber
  ses.findById("wnd[0]").sendVKey 0

  statusType = SafeGet(ses, "wnd[0]/sbar", "MessageType")
  statusText = SafeGet(ses, "wnd[0]/sbar", "Text")

  If statusType = "E" Then
    WriteLine rep, "  - " & poNumber & " -> NO ENCONTRADA / ERROR: " & statusText
  Else
    WriteLine rep, "  - " & poNumber & " -> OK (abierta en ME23N)"
  End If

  WriteLine rep, ""
End Sub

Sub ValidateFiDocuments(ByRef ses, ByRef docs, ByRef rep)
  Dim i, belnr, bukrs, gjahr, statusType, statusText
  WriteLine rep, "[FB03] Documentos FI de resultados.csv"

  For i = 0 To UBound(docs)
    belnr = CStr(docs(i)(0))
    bukrs = CStr(docs(i)(1))
    gjahr = CStr(docs(i)(2))

    RunTx ses, "/nFB03"
    On Error Resume Next
    ses.findById("wnd[0]/usr/txtRF05L-BELNR").Text = belnr
    ses.findById("wnd[0]/usr/ctxtRF05L-BUKRS").Text = bukrs
    ses.findById("wnd[0]/usr/txtRF05L-GJAHR").Text = gjahr
    ses.findById("wnd[0]").sendVKey 0

    statusType = SafeGet(ses, "wnd[0]/sbar", "MessageType")
    statusText = SafeGet(ses, "wnd[0]/sbar", "Text")

    If statusType = "E" Then
      WriteLine rep, "  - " & belnr & " (" & bukrs & "/" & gjahr & ") -> NO ENCONTRADO / ERROR: " & statusText
    Else
      WriteLine rep, "  - " & belnr & " (" & bukrs & "/" & gjahr & ") -> OK (abierto en FB03)"
    End If
  Next

  WriteLine rep, ""
End Sub

Sub RunTx(ByRef ses, ByVal tx)
  On Error Resume Next
  ses.findById("wnd[0]/tbar[0]/okcd").Text = tx
  ses.findById("wnd[0]").sendVKey 0
End Sub

Function SafeGet(ByRef ses, ByVal id, ByVal prop)
  On Error Resume Next
  Dim obj, value
  Set obj = ses.findById(id)
  If Err.Number <> 0 Then
    Err.Clear
    SafeGet = ""
    Exit Function
  End If

  Select Case prop
    Case "Text"
      value = obj.Text
    Case "MessageType"
      value = obj.MessageType
    Case Else
      value = ""
  End Select

  SafeGet = CStr(value)
End Function

Sub WriteLine(ByRef fileObj, ByVal text)
  fileObj.WriteLine text
End Sub