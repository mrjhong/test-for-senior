from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import UTC, datetime

from .canales import NotificationChannel
from .modelos import Notification, User
from .utilidades import obtener_zona_horaria


class NotificationFilter(ABC):
    @abstractmethod
    def allows(
        self,
        channel: NotificationChannel,
        notification: Notification,
        user: User,
    ) -> bool:
        raise NotImplementedError


class ChannelEnabledFilter(NotificationFilter):
    def allows(
        self,
        channel: NotificationChannel,
        notification: Notification,
        user: User,
    ) -> bool:
        del notification
        return channel.is_enabled_for(user)


class QuietHoursFilter(NotificationFilter):
    def __init__(
        self,
        hora_inicio: int,
        hora_fin: int,
        canales_restringidos: set[str] | None = None,
    ) -> None:
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin
        self.canales_restringidos = canales_restringidos or {"sms"}

    def allows(
        self,
        channel: NotificationChannel,
        notification: Notification,
        user: User,
    ) -> bool:
        if channel.nombre_canal not in self.canales_restringidos:
            return True

        instante_base = notification.fecha_envio or datetime.now(tz=UTC)
        if instante_base.tzinfo is None:
            instante_base = instante_base.replace(tzinfo=UTC)

        instante_local = instante_base.astimezone(obtener_zona_horaria(user.zona_horaria))
        hora_local = instante_local.hour

        if self.hora_inicio <= self.hora_fin:
            return not (self.hora_inicio <= hora_local < self.hora_fin)
        return not (hora_local >= self.hora_inicio or hora_local < self.hora_fin)


class DestinationAvailableFilter(NotificationFilter):
    def allows(
        self,
        channel: NotificationChannel,
        notification: Notification,
        user: User,
    ) -> bool:
        del notification
        if channel.nombre_canal == "email":
            return bool(user.email)
        if channel.nombre_canal == "sms":
            return bool(user.telefono)
        if channel.nombre_canal == "push":
            return bool(user.token_push)
        return True
