# Ejercicio 1 - Sistema de notificaciones

## Instalacion

```bash
pip install -r requirements.txt
```

Opcionalmente crea un archivo `.env` basado en `.env.example`.

## Como ejecutar

```bash
python notification_system.py
```

La ejecucion genera archivos reales en la carpeta `salidas/` por canal. En el ejemplo, `sms` se omite por la regla de quiet hours y los canales `email` y `push` escriben su salida en logs.

## Estructura

- `src/notificaciones/modelos.py`: entidades del dominio.
- `src/notificaciones/canales.py`: jerarquia de canales.
- `src/notificaciones/proveedores.py`: adaptador de envio.
- `src/notificaciones/configuracion.py`: carga de variables de entorno.
- `src/notificaciones/fabrica_proveedores.py`: seleccion de proveedor por canal.
- `src/notificaciones/filtros.py`: filtros extensibles.
- `src/notificaciones/servicio.py`: orquestacion del servicio.
- `notification_system.py`: punto de entrada.

## Variables de entorno

```env
PROVEEDOR_EMAIL=archivo
PROVEEDOR_SMS=archivo
PROVEEDOR_PUSH=archivo
RUTA_SALIDAS=./salidas

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USUARIO=
SMTP_PASSWORD=
SMTP_REMITENTE=
SMTP_TLS=true

TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=
```

## Como funciona el envio

El servicio no conoce detalles de Twilio ni de SMTP. `NotificationService` solo recorre canales y aplica filtros. Cada canal delega el envio a un proveedor.

- `EmailChannel` usa `ProveedorSMTP` si `PROVEEDOR_EMAIL=smtp`; si no, usa `ProveedorArchivo`.
- `SMSChannel` usa `ProveedorTwilioSMS` si `PROVEEDOR_SMS=twilio`; si no, usa `ProveedorArchivo`.
- `PushChannel` hoy usa `ProveedorArchivo`, porque no hay un proveedor push real definido en la prueba.

Eso permite cambiar la integracion sin tocar la logica central.

## Twilio para SMS

Sí: Twilio es la opcion mas directa para un ejercicio de este tipo porque ya resuelve envio, autenticacion y manejo del numero emisor. Para activarlo:

1. instala dependencias con `pip install -r requirements.txt`
2. copia `.env.example` a `.env`
3. configura `PROVEEDOR_SMS=twilio`
4. completa `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN` y `TWILIO_PHONE_NUMBER`
5. ejecuta `python notification_system.py`

Cuando el filtro de quiet hours permita el envio, `ProveedorTwilioSMS` llama `client.messages.create(...)` con el numero origen de Twilio, el numero destino del usuario y el mensaje de la notificacion.

## Correo por SMTP

Para correo no hace falta una libreria externa: Python ya trae `smtplib`. Para activarlo:

1. configura `PROVEEDOR_EMAIL=smtp`
2. completa `SMTP_HOST`, `SMTP_PORT`, `SMTP_USUARIO`, `SMTP_PASSWORD` y `SMTP_REMITENTE`
3. ejecuta `python notification_system.py`

El proveedor arma un `EmailMessage`, abre conexion SMTP, negocia TLS si corresponde, hace login y envia el correo.

## Decisiones de diseno

Use una jerarquia centrada en `NotificationChannel` y `NotificationFilter` porque separa dos responsabilidades distintas:

- cada canal sabe como enviar y si esta habilitado para un usuario;
- cada filtro decide si un envio esta permitido;
- `NotificationService` solo orquesta.

Eso mantiene SRP por clase y permite extender filtros sin tocar el servicio, cumpliendo OCP. Tambien conserva Liskov porque cualquier canal concreto respeta la misma interfaz publica.

## Filtros elegidos

- `ChannelEnabledFilter`: evita enviar por canales que el usuario desactivo.
- `DestinationAvailableFilter`: evita intentar envios sin email, telefono o token.
- `QuietHoursFilter`: punto extra del enunciado, configurable por zona horaria con `zoneinfo`.

## Manejo de errores

Si un canal falla, el servicio registra el error y continua con los demas canales. Eso evita que una falla puntual bloquee toda la notificacion.
