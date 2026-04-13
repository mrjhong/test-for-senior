from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
import smtplib
from email.message import EmailMessage

from .modelos import Notification


class ProveedorEnvio(ABC):
    @abstractmethod
    def enviar(self, destino: str, notification: Notification, nombre_canal: str) -> bool:
        raise NotImplementedError


class ProveedorArchivo(ProveedorEnvio):
    def __init__(self, ruta_base: Path) -> None:
        self.ruta_base = ruta_base
        self.ruta_base.mkdir(parents=True, exist_ok=True)

    def enviar(self, destino: str, notification: Notification, nombre_canal: str) -> bool:
        ruta_archivo = self.ruta_base / f"{nombre_canal}.log"
        contenido = (
            f"destino={destino}\n"
            f"titulo={notification.titulo}\n"
            f"mensaje={notification.mensaje}\n"
            f"metadata={notification.metadata}\n"
            "---\n"
        )
        with ruta_archivo.open("a", encoding="utf-8") as archivo:
            archivo.write(contenido)
        return True


class ProveedorSMTP(ProveedorEnvio):
    def __init__(
        self,
        host: str,
        puerto: int,
        usuario: str,
        password: str,
        remitente: str,
        usar_tls: bool = True,
    ) -> None:
        self.host = host
        self.puerto = puerto
        self.usuario = usuario
        self.password = password
        self.remitente = remitente
        self.usar_tls = usar_tls

    def enviar(self, destino: str, notification: Notification, nombre_canal: str) -> bool:
        del nombre_canal
        mensaje = EmailMessage()
        mensaje["Subject"] = notification.titulo
        mensaje["From"] = self.remitente
        mensaje["To"] = destino
        mensaje.set_content(notification.mensaje)

        with smtplib.SMTP(self.host, self.puerto, timeout=15) as servidor:
            if self.usar_tls:
                servidor.starttls()
            if self.usuario:
                servidor.login(self.usuario, self.password)
            servidor.send_message(mensaje)
        return True


class ProveedorTwilioSMS(ProveedorEnvio):
    def __init__(self, account_sid: str, auth_token: str, phone_number: str) -> None:
        from twilio.rest import Client

        self.phone_number = phone_number
        self.cliente = Client(account_sid, auth_token)

    def enviar(self, destino: str, notification: Notification, nombre_canal: str) -> bool:
        del nombre_canal
        self.cliente.messages.create(
            body=notification.mensaje,
            from_=self.phone_number,
            to=destino,
        )
        return True
