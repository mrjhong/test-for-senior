from __future__ import annotations

from .canales import NotificationChannel
from .filtros import NotificationFilter
from .modelos import Notification, User


class NotificationService:
    def __init__(
        self,
        channels: list[NotificationChannel],
        filters: list[NotificationFilter],
    ) -> None:
        self.channels = channels
        self.filters = filters

    def notify(self, user: User, notification: Notification) -> dict[str, list[str]]:
        resultado = {"enviados": [], "omitidos": [], "errores": []}

        for canal in self.channels:
            if not self._passes_filters(canal, notification, user):
                resultado["omitidos"].append(canal.nombre_canal)
                continue

            try:
                enviado = canal.send(notification)
            except Exception as error:  # noqa: BLE001
                resultado["errores"].append(f"{canal.nombre_canal}: {error}")
                continue

            if enviado:
                resultado["enviados"].append(canal.nombre_canal)
            else:
                resultado["errores"].append(
                    f"{canal.nombre_canal}: el canal devolvio False."
                )

        return resultado

    def _passes_filters(
        self,
        channel: NotificationChannel,
        notification: Notification,
        user: User,
    ) -> bool:
        return all(
            filtro.allows(channel, notification, user) for filtro in self.filters
        )
