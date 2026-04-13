from __future__ import annotations

from .configuracion import ConfiguracionCanales
from .proveedores import ProveedorArchivo, ProveedorEnvio, ProveedorSMTP, ProveedorTwilioSMS


def crear_proveedor_email(configuracion: ConfiguracionCanales) -> ProveedorEnvio:
    if configuracion.proveedor_email == "smtp":
        return ProveedorSMTP(
            host=configuracion.smtp_host,
            puerto=configuracion.smtp_port,
            usuario=configuracion.smtp_usuario,
            password=configuracion.smtp_password,
            remitente=configuracion.smtp_remitente,
            usar_tls=configuracion.smtp_tls,
        )
    return ProveedorArchivo(configuracion.ruta_salidas)


def crear_proveedor_sms(configuracion: ConfiguracionCanales) -> ProveedorEnvio:
    if configuracion.proveedor_sms == "twilio":
        return ProveedorTwilioSMS(
            account_sid=configuracion.twilio_account_sid,
            auth_token=configuracion.twilio_auth_token,
            phone_number=configuracion.twilio_phone_number,
        )
    return ProveedorArchivo(configuracion.ruta_salidas)


def crear_proveedor_push(configuracion: ConfiguracionCanales) -> ProveedorEnvio:
    return ProveedorArchivo(configuracion.ruta_salidas)
