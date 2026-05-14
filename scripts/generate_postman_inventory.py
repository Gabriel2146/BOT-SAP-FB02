"""Genera una colección Postman y un environment a partir del inventario Excel."""

from __future__ import annotations

import json
import re
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from openpyxl import load_workbook


ROOT_DIR = Path(__file__).resolve().parent.parent
INVENTORY_PATH = ROOT_DIR / "Inventario Interfaces KFC Estatus.xlsx"
OUTPUT_DIR = ROOT_DIR / "output"
COLLECTION_PATH = OUTPUT_DIR / "postman_collection_kfc_interfaces.json"
ENVIRONMENT_PATH = OUTPUT_DIR / "postman_environment_kfc_interfaces.json"
SUMMARY_PATH = OUTPUT_DIR / "postman_summary_kfc_interfaces.md"

HTTP_ADAPTERS = ("REST", "SOAP", "SOAP/XI", "SOAPXI", "ODATA")
FOLDER_ORDER = ("SIR", "ODATA", "Sistemas Internos", "Plantas / Balanzas")


@dataclass
class InterfaceRow:
    row_number: int
    escenario: str
    sender: str
    sender_adapter: str
    sistema_sender: str
    sender_url: str
    receiver: str
    receiver_adapter: str
    sistema_receiver: str
    receiver_url: str
    service_interface: str
    used_by: str


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def load_inventory_rows(path: Path) -> list[InterfaceRow]:
    workbook = load_workbook(path, data_only=True)
    sheet = workbook["Interfaces PRD"]
    rows: list[InterfaceRow] = []
    for row_number, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
        values = list(row) + [""] * (11 - len(row))
        rows.append(
            InterfaceRow(
                row_number=row_number,
                escenario=normalize_text(values[0]),
                sender=normalize_text(values[1]),
                sender_adapter=normalize_text(values[2]),
                sistema_sender=normalize_text(values[3]),
                sender_url=normalize_text(values[4]),
                receiver=normalize_text(values[5]),
                receiver_adapter=normalize_text(values[6]),
                sistema_receiver=normalize_text(values[7]),
                receiver_url=normalize_text(values[8]),
                service_interface=normalize_text(values[9]),
                used_by=normalize_text(values[10]),
            )
        )
    return rows


def is_http_adapter(adapter: str) -> bool:
    adapter_upper = adapter.upper()
    return any(token in adapter_upper for token in HTTP_ADAPTERS)


def has_usable_endpoint(url: str) -> bool:
    if not url:
        return False
    lowered = url.lower()
    if "inactivo" in lowered:
        return False
    if "usuario:" in lowered and "http" not in lowered and not url.startswith("/"):
        return False
    return True


def choose_exposed_endpoint(row: InterfaceRow) -> tuple[str, str, str]:
    sender_is_http = is_http_adapter(row.sender_adapter) and has_usable_endpoint(row.sender_url)
    receiver_is_http = is_http_adapter(row.receiver_adapter) and has_usable_endpoint(row.receiver_url)

    if sender_is_http:
        return "sender", row.sender_adapter, row.sender_url
    if receiver_is_http:
        return "receiver", row.receiver_adapter, row.receiver_url

    if has_usable_endpoint(row.sender_url):
        return "sender", row.sender_adapter, row.sender_url
    if has_usable_endpoint(row.receiver_url):
        return "receiver", row.receiver_adapter, row.receiver_url
    return "none", "", ""


def classify_type(adapter: str, endpoint: str, row: InterfaceRow) -> str:
    haystack = " ".join(
        [adapter, endpoint, row.escenario, row.service_interface, row.used_by]
    ).lower()
    if "odata" in haystack or "/sap/opu/odata" in haystack:
        return "ODATA"
    if "rest" in adapter.upper() or endpoint.startswith("/") or endpoint.lower().startswith("http"):
        return "REST"
    if "soap" in adapter.upper():
        return "PO"
    if "idoc" in haystack:
        return "IDoc"
    return "PO"


def classify_folder(row: InterfaceRow, request_type: str) -> str:
    haystack = " ".join(
        [
            row.escenario,
            row.sender,
            row.receiver,
            row.sistema_sender,
            row.sistema_receiver,
            row.service_interface,
            row.used_by,
        ]
    ).lower()
    if "sir" in haystack or "gerente" in haystack:
        return "SIR"
    if request_type == "ODATA":
        return "ODATA"
    if any(token in haystack for token in ("balanza", "planta", "plantas", "bascula")):
        return "Plantas / Balanzas"
    return "Sistemas Internos"


def infer_method(row: InterfaceRow, endpoint: str, request_type: str) -> tuple[str, bool]:
    haystack = " ".join([row.escenario, row.sender, row.receiver, row.service_interface, row.used_by, endpoint]).lower()
    if request_type == "ODATA":
        if any(token in haystack for token in ("query", "list", "consulta", "consulta", "get", "read")):
            return "GET", True
        return "POST", True
    if any(token in haystack for token in ("query", "list", "lista", "consult", "stock", "poinfo", "flujo", "documentflow", "measures", "get_", "get", "salesinvoiceslist", "purchaseorderslist", "invoicespaymentslist", "projectspepelementslist")):
        return "GET", True
    if any(token in haystack for token in ("update", "actualizar")):
        return "PUT", True
    if any(token in haystack for token in ("delete", "eliminar", "remove", "cancel")):
        return "DELETE", True
    return "POST", True


def detect_missing_data(row: InterfaceRow, endpoint: str, method: str) -> list[str]:
    missing: list[str] = []
    if not endpoint:
        missing.append("endpoint/URL")
    elif "inactivo" in endpoint.lower():
        missing.append("endpoint activo")
    if method in {"POST", "PUT", "DELETE"}:
        missing.append("payload")
    if not row.sender_adapter and not row.receiver_adapter:
        missing.append("tipo de integración")
    return sorted(set(missing))


def build_priority(folder: str, row: InterfaceRow) -> str:
    haystack = " ".join([row.escenario, row.used_by, row.sistema_sender, row.sistema_receiver]).lower()
    if folder in {"SIR", "Plantas / Balanzas"} or "brasil" in haystack:
        return "CRITICO"
    if folder == "ODATA":
        return "MEDIO"
    return "ALTO"


def extract_postman_url(endpoint: str) -> tuple[str, str]:
    if not endpoint or "inactivo" in endpoint.lower():
        return "{{base_url}}/pendiente-definir", endpoint

    cleaned = endpoint.split(" / usuario:", 1)[0].strip()
    cleaned = cleaned.split(" / ClientID", 1)[0].strip()
    cleaned = cleaned.split(" /ClientID", 1)[0].strip()

    if cleaned.startswith("http://") or cleaned.startswith("https://"):
        parsed = urlsplit(cleaned)
        path = parsed.path or "/"
        if parsed.query:
            path = f"{path}?{parsed.query}"
        return f"{{{{base_url}}}}{path}", cleaned
    if cleaned.startswith("/"):
        return f"{{{{base_url}}}}{cleaned}", cleaned
    return "{{base_url}}/pendiente-definir", cleaned


def collect_parameters(endpoint: str) -> list[str]:
    if not endpoint:
        return []
    return sorted(set(re.findall(r"\{([^{}]+)\}", endpoint)))


def build_description(
    row: InterfaceRow,
    exposed_side: str,
    request_type: str,
    endpoint: str,
    original_endpoint: str,
    method_inferred: bool,
    missing_data: list[str],
) -> str:
    params = collect_parameters(original_endpoint)
    lines = [
        "Contexto QA: validación de integraciones tras actualización de Kernel SAP S/4.",
        f"Fila inventario: {row.row_number}",
        f"Interfaz: {row.escenario}",
        f"Service Interface: {row.service_interface or 'No informado'}",
        f"Tipo identificado: {request_type}",
        f"Lado expuesto utilizado para prueba: {exposed_side or 'No identificado'}",
        f"Sistema origen: {row.sistema_sender or 'No informado'}",
        f"Sistema destino: {row.sistema_receiver or 'No informado'}",
        f"Endpoint original inventario: {original_endpoint or 'No informado'}",
        f"Uso funcional: {row.used_by or 'No informado'}",
        "Objetivo QA: disponibilidad, integridad de datos, respuestas correctas y manejo de errores.",
    ]
    if method_inferred:
        lines.append("Metodo HTTP inferido por heurística, porque el Excel no lo informa explícitamente.")
    if params:
        lines.append(f"Parámetros detectados en URL: {', '.join(params)}")
    if missing_data:
        lines.append(f"Datos faltantes o pendientes: {', '.join(missing_data)}")
    if endpoint == "{{base_url}}/pendiente-definir":
        lines.append("La URL ejecutable quedó pendiente porque el inventario no expone un endpoint HTTP utilizable.")
    return "\n".join(lines)


def build_headers(request_type: str) -> list[dict[str, str]]:
    content_type = "application/json"
    if request_type == "PO":
        content_type = "text/xml"
    return [
        {"key": "Authorization", "value": "Bearer {{auth_token}}", "type": "text"},
        {"key": "Content-Type", "value": content_type, "type": "text"},
        {"key": "X-Client", "value": "{{client}}", "type": "text"},
        {"key": "X-Company-Code", "value": "{{company_code}}", "type": "text"},
    ]


def build_body(method: str, request_type: str) -> dict[str, Any] | None:
    if method == "GET":
        return None
    if request_type == "PO":
        return {
            "mode": "raw",
            "raw": "<Envelope>\n  <!-- Payload no definido en el inventario -->\n</Envelope>",
            "options": {"raw": {"language": "xml"}},
        }
    return {
        "mode": "raw",
        "raw": "{}",
        "options": {"raw": {"language": "json"}},
    }


def build_test_script() -> list[dict[str, Any]]:
    return [
        {
            "listen": "test",
            "script": {
                "type": "text/javascript",
                "exec": [
                    'pm.test("Status 200", () => pm.response.to.have.status(200));',
                    'pm.test("Response time < 2000ms", () => pm.expect(pm.response.responseTime).to.be.below(2000));',
                    'pm.test("Response has body", () => pm.response.to.have.body());',
                    'pm.test("Handle error codes", () => pm.expect(pm.response.code).to.be.oneOf([200,201,400,500]));',
                ],
            },
        }
    ]


def build_request_name(row: InterfaceRow, priority: str, missing_data: list[str]) -> str:
    base_name = f"[{priority}] {row.escenario}"
    if row.service_interface:
        base_name += f" - {row.service_interface}"
    if missing_data:
        return f"⚠️ INCOMPLETO - REVISAR - {base_name}"
    return base_name


def build_postman_item(row: InterfaceRow) -> tuple[str, dict[str, Any], dict[str, str]]:
    exposed_side, adapter, endpoint = choose_exposed_endpoint(row)
    request_type = classify_type(adapter, endpoint, row)
    folder = classify_folder(row, request_type)
    priority = build_priority(folder, row)
    method, method_inferred = infer_method(row, endpoint, request_type)
    missing_data = detect_missing_data(row, endpoint, method)
    postman_url, original_endpoint = extract_postman_url(endpoint)
    request_name = build_request_name(row, priority, missing_data)
    description = build_description(
        row=row,
        exposed_side=exposed_side,
        request_type=request_type,
        endpoint=postman_url,
        original_endpoint=original_endpoint,
        method_inferred=method_inferred,
        missing_data=missing_data,
    )

    request: dict[str, Any] = {
        "name": request_name,
        "request": {
            "method": method,
            "header": build_headers(request_type),
            "auth": {
                "type": "bearer",
                "bearer": [{"key": "token", "value": "{{auth_token}}", "type": "string"}],
            },
            "url": postman_url,
            "description": description,
        },
        "response": [],
        "event": build_test_script(),
    }

    body = build_body(method, request_type)
    if body is not None:
        request["request"]["body"] = body

    summary_row = {
        "Nombre": request_name,
        "Endpoint": postman_url,
        "Método": method,
        "Prioridad": priority,
        "Carpeta": folder,
    }
    return folder, request, summary_row


def build_collection(rows: list[InterfaceRow]) -> tuple[dict[str, Any], list[dict[str, str]]]:
    folders: dict[str, list[dict[str, Any]]] = {name: [] for name in FOLDER_ORDER}
    summary_rows: list[dict[str, str]] = []

    for row in rows:
        folder, item, summary_row = build_postman_item(row)
        folders.setdefault(folder, []).append(item)
        summary_rows.append(summary_row)

    collection = {
        "info": {
            "_postman_id": str(uuid.uuid4()),
            "name": "KFC SAP S/4 Integrations QA",
            "description": "Colección generada desde Inventario Interfaces KFC Estatus.xlsx para pruebas QA post Kernel SAP S/4.",
            "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
        },
        "item": [{"name": folder, "item": folders.get(folder, [])} for folder in FOLDER_ORDER],
        "event": [
            {
                "listen": "prerequest",
                "script": {
                    "type": "text/javascript",
                    "exec": [
                        "pm.variables.set('qa_scope', 'post-kernel-s4');",
                    ],
                },
            }
        ],
        "variable": [
            {"key": "base_url", "value": "https://replace-me.example.com", "type": "string"},
            {"key": "auth_token", "value": "", "type": "string"},
            {"key": "client", "value": "", "type": "string"},
            {"key": "company_code", "value": "", "type": "string"},
        ],
    }
    return collection, summary_rows


def build_environment() -> dict[str, Any]:
    return {
        "id": str(uuid.uuid4()),
        "name": "KFC SAP S4 QA Environment",
        "values": [
            {"key": "base_url", "value": "https://replace-me.example.com", "enabled": True},
            {"key": "auth_token", "value": "", "enabled": True},
            {"key": "client", "value": "", "enabled": True},
            {"key": "company_code", "value": "", "enabled": True},
        ],
        "_postman_variable_scope": "environment",
        "_postman_exported_at": "2026-05-05T00:00:00.000Z",
        "_postman_exported_using": "GitHub Copilot GPT-5.4",
    }


def build_summary_markdown(summary_rows: list[dict[str, str]]) -> str:
    lines = [
        "# Resumen Postman",
        "",
        "| Nombre | Endpoint | Método | Prioridad | Carpeta |",
        "|---|---|---|---|---|",
    ]
    for row in summary_rows:
        lines.append(
            f"| {row['Nombre']} | {row['Endpoint']} | {row['Método']} | {row['Prioridad']} | {row['Carpeta']} |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = load_inventory_rows(INVENTORY_PATH)
    collection, summary_rows = build_collection(rows)
    environment = build_environment()
    summary_md = build_summary_markdown(summary_rows)

    COLLECTION_PATH.write_text(json.dumps(collection, indent=2, ensure_ascii=False), encoding="utf-8")
    ENVIRONMENT_PATH.write_text(json.dumps(environment, indent=2, ensure_ascii=False), encoding="utf-8")
    SUMMARY_PATH.write_text(summary_md, encoding="utf-8")

    print(f"Collection: {COLLECTION_PATH}")
    print(f"Environment: {ENVIRONMENT_PATH}")
    print(f"Summary: {SUMMARY_PATH}")
    print(f"Requests generated: {len(summary_rows)}")


if __name__ == "__main__":
    main()