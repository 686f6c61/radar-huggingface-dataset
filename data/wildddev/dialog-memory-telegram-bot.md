# wildddev/dialog-memory-telegram-bot

## Resumen

Dialog Memory es un bot de Telegram de código abierto (licencia MIT) desarrollado por wildddev que registra mensajes eliminados, historial de ediciones (texto antes y después) y medios de visualización única en chats privados. Se apoya en la API oficial de Chat Automation de Telegram (`business_connection`), disponible para cuentas personales desde mayo de 2026 sin necesidad de Telegram Premium, y sustituye a userbots no oficiales como Pyrogram o Telethon.

Técnicamente no es un modelo de lenguaje: el repositorio de Hugging Face contiene documentación técnica y una referencia mínima en Python (`aiogram 3` + `sqlite3`) para construir el bot. El sistema encadena la recepción de actualizaciones `business_message`, `edited_business_message` y `deleted_business_messages`, cachea los mensajes entrantes por identificador y compara versiones para reconstruir diferencias antes/después. Los mensajes guardados se cifran en reposo con AES-256-GCM, con retención fija de 7 días (plan gratuito) y 30 días (plan Pro), y borrado mediante `/forget` o al desconectar.

Su relevancia radica en que resuelve un problema real (recuperar mensajes borrados o editados en Telegram) sin pedir número de teléfono, código de inicio de sesión ni sesión de cuenta, y con todos los permisos de Chat Automation desactivados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: software bot (aiogram 3.x + sqlite3); no es un modelo neuronal |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en` según metadatos) |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay pesos; el repositorio contiene documentación y referencia en Python) |

## Arquitectura y entrenamiento

No existe fase de entrenamiento ni pesos: se trata de un bot que consume la Telegram Bot API 10.0+ mediante long polling o webhook. El flujo de datos es el siguiente: cada mensaje entrante genera un update `business_message` que el bot cachea por `message_id`; una edición llega como `edited_business_message` con el texto nuevo únicamente, por lo que la comparación con la copia cacheada produce el diff antes/después; un borrado llega como `deleted_business_messages` con solo `chat_id` y `message_ids`, sin texto ni metadatos de medios.

Los medios de visualización única (foto, vídeo o nota de voz) no generan un update al llegar; el usuario debe responder al mensaje antes de abrirlo para que la referencia del archivo llegue al bot dentro de `reply_to_message` y se pueda guardar una copia. La persistencia se realiza en SQLite con cifrado AES-256-GCM en reposo.

## Capacidades

- Registro de mensajes entrantes de texto y metadatos de adjuntos (`file_id`) en chats privados seleccionados explícitamente.
- Historial de ediciones con comparación antes/después mediante diff contra la copia cacheada.
- Notificación de mensajes eliminados para ambos lados con la copia guardada por el bot.
- Guardado de medios de visualización única (foto, vídeo, nota de voz) mediante respuesta previa a la apertura.
- Funcionamiento con todos los permisos de Chat Automation desactivados (sin envío, borrado ni edición de perfil).
- Cifrado AES-256-GCM y retención configurable (7 días gratis, 30 días Pro).
- Comando `/forget` y borrado de datos al desconectar la conexión.
- Exclusión de grupos, canales y chats secretos; los mensajes propios del usuario no se guardan.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales propias.

## Casos de uso

- Recuperación de mensajes borrados en conversaciones privadas: el bot entrega una copia guardada cuando llega el update `deleted_business_messages`, útil como registro personal frente a borrados accidentales o ajenos.
- Auditoría de ediciones en contextos comerciales: el diff antes/después permite documentar cambios de condiciones, precios o acuerdos en chats con clientes.
- Custodia de medios efímeros: una foto o nota de voz de visualización única se conserva respondiendo al mensaje antes de abrirlo, lo que resulta útil para evidencias que de otro modo desaparecerían.
- Automatización de atención en Telegram Business: el flujo `business_connection` se integra en el bot con aiogram 3 para registrar interacciones sin aparecer en el chat del contacto.
- Integración en un pipeline interno con SQLite: los mensajes cachés pueden volcarse a una base de datos propia para análisis posteriores, con cifrado en reposo y política de retención.
- Despliegue en servidor propio para equipos que no quieren pasar por el bot alojado `@dialog_memory_bot`: el repositorio incluye la referencia `aiogram 3` + `sqlite3` para self-hosting.
- Cumplimiento de minimización de datos: la opción de mantener desactivados todos los permisos y borrar con `/forget` encaja en entornos donde no se puede compartir sesión de cuenta con terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; no es un modelo de inferencia.
- CPU: cualquier servidor capaz de ejecutar Python 3 con `aiogram 3` y SQLite; un VPS de 1 vCPU y 512 MB de RAM es suficiente para cargas moderadas.
- GPU: no requerida.
- Almacenamiento: crece con los mensajes guardados; los medios se referencian por `file_id`, aunque las copias guardadas consumen espacio local.
- Opciones de despliegue: proceso Python con long polling o webhook detrás de un servidor HTTP; SQLite embebido.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la infraestructura y de los límites de la Bot API.

## Comparativa con modelos similares

| Alternativa | Funciona en iPhone | Historial de ediciones | Medios borrados y visualización única | Acceso a cuenta |
|---|---|---|---|---|
| Bot con Chat Automation (Dialog Memory) | Sí | Sí | Sí (plan Pro) | Ajuste oficial de Telegram, permisos desactivados |
| Historial de notificaciones de Android | No (solo Android) | No | No | Ajuste del sistema; omite chats abiertos o silenciados |
| Clientes de Telegram modificados | No hay app iOS oficial | Variable | Variable | Inicio de sesión completo en app no oficial |
| Exportación de Telegram Desktop | Solo escritorio | No | Captura manual puntual | App oficial |
| Sitios de "recuperación" que piden código | No | No | No | Alto riesgo de robo de cuenta |

## Limitaciones y advertencias

- No puede recuperar mensajes borrados antes de conectar el bot: Telegram los elimina de sus servidores y solo llegan copias de mensajes posteriores a la conexión.
- El update de borrado no incluye texto ni medios, por lo que la recuperación depende enteramente de la caché previa del bot.
- Los medios de visualización única no generan update al llegar: si el usuario abre el mensaje sin responder antes, no hay copia.
- Sin acceso a grupos, canales ni chats secretos; los mensajes propios del usuario no se guardan.
- El repositorio no contiene pesos ni modelo de lenguaje: no debe evaluarse como un LLM pese a la etiqueta `dialog-memory`.
- Licencia MIT: permite uso comercial y modificación, con la obligación de conservar el aviso de copyright y la licencia.
- La retención limitada (7 o 30 días) implica que el historial no es permanente aunque se cifre.
- Metadatos en inglés (`en`): la documentación y la interfaz del bot alojado están redactadas en inglés.
- Uso de la Bot API oficial: sujeto a sus límites de tasa y a los cambios de Telegram en la API de Chat Automation.

## Enlaces

- Hugging Face: https://huggingface.co/wildddev/dialog-memory-telegram-bot
- Bot de Telegram: https://t.me/dialog_memory_bot?start=en_hf
- Sitio oficial y guías para iPhone y Android: https://dialogmemory.com/
- Seguridad: https://dialogmemory.com/security/
- Comparativa de métodos: https://dialogmemory.com/compare/
- Guía de visualización única: https://dialogmemory.com/view-once
