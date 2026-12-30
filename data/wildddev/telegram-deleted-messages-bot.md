# wildddev/telegram-deleted-messages-bot

## Resumen

`wildddev/telegram-deleted-messages-bot` no es un modelo de lenguaje, sino un repositorio publicado en Hugging Face cuyo contenido es una demostración técnica en Python (`aiogram 3` + `sqlite3`) sobre el uso de la API oficial de bots de Telegram 10.0 para el seguimiento de mensajes eliminados y editados en chats personales mediante el modo `business_connection` («Automatización de chats»). El autor, `wildddev`, lo distribuye con licencia MIT y etiquetas de idioma ruso e inglés.

El propósito del repositorio es mostrar, con un script de unas 85 líneas (`bot.py`), cómo registrar mensajes entrantes y reconstruir el historial «antes / después» de las ediciones, así como enviar copias de mensajes borrados a partir de la base de datos local. La demos se apoya en la apertura del modo de automatización de chats para cuentas sin Telegram Premium, anunciada por Telegram el 7 de mayo de 2026.

Es relevante ahora porque documenta el comportamiento real de la API (qué actualizaciones llegan y con qué contenido: `business_message`, `edited_business_message` y `deleted_business_messages`) y aclara las limitaciones prácticas del mecanismo, como que los mensajes eliminados antes de conectar el bot no se pueden recuperar. No se dispone de información sobre arquitectura de red neuronal, parámetros, ni contexto, ya que no es un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: aplicación en Python con `aiogram 3.x` y `sqlite3` sobre la API oficial de bots de Telegram 10.0+ |
| Parametros totales | No procede (no es un modelo de lenguaje) |
| Parametros activos | No procede |
| Longitud de contexto | No procede (el límite lo impone la API de Telegram, no disponible en la ficha) |
| Tipos de cuantizacion | No procede |
| Idiomas soportados | Ruso (ru) e inglés (en), segun las etiquetas y la documentación del repositorio |
| Licencia | MIT |
| Formato de pesos | No procede (código fuente Python en el repositorio y una imagen Docker) |

## Arquitectura y entrenamiento

No se aplica entrenamiento ni arquitectura neuronal. El repositorio contiene un bot de Telegram escrito en Python que utiliza `aiogram 3` para recibir actualizaciones mediante polling o webhook y almacenarlas en una base de datos SQLite local. Los eventos que maneja son `business_connection`, `business_message`, `edited_business_message` y `deleted_business_messages`, emitidos por la API oficial de bots de Telegram cuando un usuario conecta el bot a la «Automatización de chats».

El flujo descrito en la model card es: guardar los mensajes entrantes por su identificador; al recibir una edición (que solo trae el texto nuevo), comparar con la versión almacenada para generar una tarjeta «antes / después»; al recibir un borrado (que solo aporta `chat_id` y una lista de `message_ids`, sin texto ni archivos), recuperar la copia desde la base de datos. También se documenta que los mensajes de un solo uso (foto, vídeo, nota de voz o «círculo» con `has_protected_content=True`) llegan dentro de `reply_to_message` si el propietario responde antes de abrir el mensaje. No se menciona el uso de modelos de IA, embeddings ni modelos de lenguaje en ninguna parte del material.

## Capacidades

- Seguimiento de mensajes entrantes en chats personales mediante `business_message`.
- Registro del historial de ediciones generando tarjetas «antes / después» a partir de `edited_business_message`.
- Recuperación de mensajes eliminados desde la base de datos local al recibir `deleted_business_messages`.
- Detección de mensajes de un solo uso (TTL) mediante `has_protected_content` y respuesta a los mismos.
- Funcionamiento sin Telegram Premium y sin userbots (`Pyrogram`, `Telethon`) según la documentación del propio repositorio.
- Ejecución local con SQLite o mediante Docker.
- No dispone de generación de texto, razonamiento, código, visión, tool calling genérico ni modo «pensamiento»; su funcionalidad se limita a los eventos expuestos por la API de Telegram.

## Casos de uso

- **Auditoría personal de conversaciones:** el bot guarda cada mensaje y su historial de ediciones, de modo que un usuario puede revisar qué texto original se modificó y cuándo, útil para mantener un registro fiable de acuerdos por chat.
- **Recuperación de mensajes eliminados por error:** si un contacto borra un mensaje para ambos en un chat personal, el bot puede reenviar la copia almacenada en SQLite (siempre que el bot estuviese conectado antes del borrado).
- **Respaldo de mensajes de un solo uso:** responders antes de abrir una foto o nota de voz con TTL permite que el bot descargue y reenvíe la copia, un caso documentado por el propio autor.
- **Documentación de soporte y atención al cliente:** en un chat business, el histórico «antes / después» ayuda a reconstruir cambios en pedidos, direcciones o condiciones comunicadas por el cliente.
- **Integración en flujos de automatización con IA:** los mensajes guardados en SQLite pueden servir como fuente para un pipeline posterior (extracción, resumen o búsqueda), aunque el repositorio no incluye esa parte.
- **Prototipo de producto con el modo `business_connection`:** sirve como base de código mínima para desarrolladores que quieran construir un bot de gestión de chats sin depender de librerías no oficiales.
- **Pruebas de integración contra la API de Telegram 10.0:** el script de ~85 líneas permite verificar en local qué actualizaciones emite realmente la API antes de implementar una solución completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Este repositorio no es un modelo de IA y no se acompaña de evaluaciones cuantitativas; las métricas presentes en la model card son de comportamiento de la API (qué actualización se recibe para cada tipo de evento), no de rendimiento del bot.

## Requisitos de hardware

- **VRAM:** no aplica; el bot no ejecuta modelos y funciona con CPU y memoria RAM básica para Python y SQLite.
- **GPU recomendadas:** ninguna; no se requiere GPU.
- **GPU de consumo:** no procede.
- **Despliegue:** ejecución local con `pip install -r requirements.txt` y `BOT_TOKEN=... python bot.py`, o mediante imagen Docker (`docker build` / `docker run`). La conexión con Telegram puede hacerse por polling o webhook según la implementación de `aiogram 3`.
- **Latencia y throughput:** no disponibles; dependen del hosting del bot y del mecanismo (polling o webhook).

## Comparativa con modelos similares

| Herramienta | Tipo | Dependencia de API oficial | Requiere userbot | Licencia indicada | Disponibilidad |
|---|---|---|---|---|---|
| `wildddev/telegram-deleted-messages-bot` | Demostración en Python (aiogram 3 + SQLite) | Sí (Telegram Bot API 10.0+, modo business) | No | MIT | Hugging Face y Telegram (`@dialog_memory_bot`) |
| `Pyrogram` | Librería cliente (userbot) no oficial de Telegram | No (usa API de cliente) | Sí | No disponible en esta ficha | Repositorio público |
| `Telethon` | Librería cliente (userbot) no oficial de Telegram | No (usa API de cliente) | Sí | No disponible en esta ficha | Repositorio público |
| Bot genérico de archivado de chat | Bot de Telegram | Depende del permiso de lectura del chat | No | No disponible | No disponible |

## Limitaciones y advertencias

- Los mensajes eliminados **antes** de conectar el bot no se pueden recuperar: la API solo envía `chat_id` y la lista de `message_ids` de los nuevos borrados, sin texto ni archivos.
- `edited_business_message` llega únicamente con el texto nuevo, sin el texto anterior; el bot reconstruye el «antes» desde su propia base de datos.
- Los mensajes de un solo uso con `has_protected_content=True` solo se reciben dentro de `reply_to_message` si el propietario responde antes de abrirlos.
- El mecanismo depende del modo de «Automatización de chats» de Telegram, cuyo funcionamiento y disponibilidad pueden cambiar por parte de la plataforma.
- La model card indica que el repositorio es una *demostración técnica mínima* (~85 líneas) y que muchas funciones (multimedia eliminado, TTL, hilos por interlocutor, cifrado AES-256-GCM, borrado con `/forget`) solo están disponibles en el bot alojado `@dialog_memory_bot`, no en este código.
- La documentación del repositorio está escrita principalmente en ruso; la página en inglés completo no está disponible en la ficha.
- Licencia MIT: permite uso comercial y modificación con atribución; conviene revisar los términos de Telegram sobre el uso de la API de bots y sobre el tratamiento de contenido de los usuarios.
- El repositorio no incluye modelos de IA, por lo que no se debe interpretar como un componente de inferencia ni como una solución de moderación o análisis de contenido.
- La ficha menciona 0 descargas y 1 valoración en Hugging Face al momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wildddev/telegram-deleted-messages-bot
- Bot en Telegram: https://t.me/dialog_memory_bot?start=site_hf
- Sitio web del autor: https://dialog-memory.ru/
- Guía sobre mensajes de un solo uso: https://dialog-memory.ru/odnorazovoe-foto/
- Repositorio citado en la model card: `bot.py` (incluido en el propio repositorio de Hugging Face)
- Documentación de la API de bots de Telegram y de `aiogram`: no figuran enlaces explícitos en la información proporcionada.
