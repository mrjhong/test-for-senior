from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from src.notificaciones import (
    ChannelEnabledFilter,
    DestinationAvailableFilter,
    Notification,
    NotificationService,
    QuietHoursFilter,
    User,
    cargar_configuracion,
    construir_canales_para_usuario,
    crear_proveedor_email,
    crear_proveedor_push,
    crear_proveedor_sms,
)


def main() -> None:
    ruta_base = Path(__file__).parent
    configuracion = cargar_configuracion(ruta_base)

    usuario = User(
        identificador=42,
        nombre="Ana",
        zona_horaria="America/Bogota",
        canales_habilitados={"email", "sms", "push"},
        email="ana@example.com",
        telefono="+573001112233",
        token_push="token-ana",
    )
    notificacion = Notification(
        titulo="Pedido enviado",
        mensaje="Tu pedido ya va en camino.",
        metadata={"pedido_id": 9152, "prioridad": "alta"},
        fecha_envio=datetime(2024, 1, 15, 23, 15, tzinfo=UTC),
    )

    servicio = NotificationService(
        channels=construir_canales_para_usuario(
            usuario,
            proveedor_email=crear_proveedor_email(configuracion),
            proveedor_sms=crear_proveedor_sms(configuracion),
            proveedor_push=crear_proveedor_push(configuracion),
        ),
        filters=[
            ChannelEnabledFilter(),
            DestinationAvailableFilter(),
            QuietHoursFilter(hora_inicio=22, hora_fin=8),
        ],
    )
    print(servicio.notify(usuario, notificacion))


if __name__ == "__main__":
    main()
