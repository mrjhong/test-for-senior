from __future__ import annotations

from abc import ABC, abstractmethod

from .modelos import Notification, User
from .proveedores import ProveedorEnvio


class NotificationChannel(ABC):
    nombre_canal: str

    def __init__(self, proveedor: ProveedorEnvio, destinatario: str | None) -> None:
        self.proveedor = proveedor
        self.destinatario = destinatario

    @abstractmethod
    def send(self, notification: Notification) -> bool:
        raise NotImplementedError

    def is_enabled_for(self, user: User) -> bool:
        return self.nombre_canal in user.canales_habilitados


class EmailChannel(NotificationChannel):
    nombre_canal = "email"

    def send(self, notification: Notification) -> bool:
        if not self.destinatario:
            raise ValueError("El usuario no tiene email configurado.")
        return self.proveedor.enviar(self.destinatario, notification, self.nombre_canal)


class SMSChannel(NotificationChannel):
    nombre_canal = "sms"

    def send(self, notification: Notification) -> bool:
        if not self.destinatario:
            raise ValueError("El usuario no tiene telefono configurado.")
        return self.proveedor.enviar(self.destinatario, notification, self.nombre_canal)


class PushChannel(NotificationChannel):
    nombre_canal = "push"

    def send(self, notification: Notification) -> bool:
        if not self.destinatario:
            raise ValueError("El usuario no tiene token push configurado.")
        return self.proveedor.enviar(self.destinatario, notification, self.nombre_canal)


def construir_canales_para_usuario(
    user: User,
    proveedor_email: ProveedorEnvio,
    proveedor_sms: ProveedorEnvio,
    proveedor_push: ProveedorEnvio,
) -> list[NotificationChannel]:
    return [
        EmailChannel(proveedor=proveedor_email, destinatario=user.email),
        SMSChannel(proveedor=proveedor_sms, destinatario=user.telefono),
        PushChannel(proveedor=proveedor_push, destinatario=user.token_push),
    ]
