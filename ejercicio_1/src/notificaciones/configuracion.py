from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    def load_dotenv() -> bool:
        return False


load_dotenv()


@dataclass(slots=True)
class ConfiguracionCanales:
    proveedor_email: str
    proveedor_sms: str
    proveedor_push: str
    ruta_salidas: Path
    smtp_host: str
    smtp_port: int
    smtp_usuario: str
    smtp_password: str
    smtp_remitente: str
    smtp_tls: bool
    twilio_account_sid: str
    twilio_auth_token: str
    twilio_phone_number: str


def _obtener_booleano(nombre_variable: str, valor_por_defecto: str) -> bool:
    return os.getenv(nombre_variable, valor_por_defecto).strip().lower() in {
        "1",
        "true",
        "si",
        "yes",
    }


def cargar_configuracion(ruta_base: Path) -> ConfiguracionCanales:
    return ConfiguracionCanales(
        proveedor_email=os.getenv("PROVEEDOR_EMAIL", "archivo"),
        proveedor_sms=os.getenv("PROVEEDOR_SMS", "archivo"),
        proveedor_push=os.getenv("PROVEEDOR_PUSH", "archivo"),
        ruta_salidas=Path(os.getenv("RUTA_SALIDAS", str(ruta_base / "salidas"))),
        smtp_host=os.getenv("SMTP_HOST", ""),
        smtp_port=int(os.getenv("SMTP_PORT", "587")),
        smtp_usuario=os.getenv("SMTP_USUARIO", ""),
        smtp_password=os.getenv("SMTP_PASSWORD", ""),
        smtp_remitente=os.getenv("SMTP_REMITENTE", ""),
        smtp_tls=_obtener_booleano("SMTP_TLS", "true"),
        twilio_account_sid=os.getenv("TWILIO_ACCOUNT_SID", ""),
        twilio_auth_token=os.getenv("TWILIO_AUTH_TOKEN", ""),
        twilio_phone_number=os.getenv("TWILIO_PHONE_NUMBER", ""),
    )
