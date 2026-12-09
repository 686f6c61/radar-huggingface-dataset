# temobot/temo-bot

## Resumen

Temo Bot (بوت تيمو) es un proyecto publicado en Hugging Face bajo el identificador `temobot/temo-bot` que, pese a su nombre y a su alojamiento en el Hub, no es un modelo de lenguaje entrenado sino el codigo fuente de un bot de WhatsApp. Su funcion es recibir videos cortos enviados por el usuario y devolver dos archivos listos para usar como sticker: un MP4 de 5 segundos a 512x512 con audio (el formato que espera WhatsApp para stickers de video) y un WebP animado.

El repositorio se distribuye con licencia MIT y se despliega como servicio web en Docker. La configuracion se realiza exclusivamente mediante variables de entorno (`WHATSAPP_TOKEN`, `PHONE_NUMBER_ID`, `VERIFY_TOKEN` y `APP_SECRET`), lo que lo hace dependiente de la WhatsApp Cloud API de Meta y del proceso de verificacion de firmas de webhooks de dicha plataforma.

Su relevancia es limitada para el publico habitual de fichas de modelos: no hay pesos, no hay arquitectura de red neuronal descrita, no hay tokenizador ni ventana de contexto. Se trata de una utilidad de conversion y mensajeria, no de un modelo generativo. La ficha se completa igualmente con los datos disponibles y se marcan explicitamente como no disponibles todos los campos propios de un modelo de IA que la model card no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion de servicio web) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente, no pesos) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal ni proceso de entrenamiento en la informacion disponible. El proyecto es una aplicacion de servidor que expone dos rutas HTTP: `GET /ping` como comprobacion de salud y `GET/POST /webhook` como punto de entrada de la WhatsApp Cloud API. La logica de negocio consiste en recibir un video, recortarlo a 5 segundos, reescalarlo a 512x512, conservar el audio y generar un MP4, ademas de producir un WebP animado a partir del mismo material.

La autenticacion de las peticiones entrantes se apoya en `APP_SECRET` para verificar las firmas de los webhooks de Meta, y el envio de respuestas utiliza `WHATSAPP_TOKEN` junto con `PHONE_NUMBER_ID`. El despliegue previsto es un servicio web en contenedor Docker. No hay innovaciones tecnicas de modelado que destacar; las decisiones tecnicas relevantes son de integracion (Cloud API, verificacion de firmas, formato de sticker de WhatsApp) y de procesado multimedia.

## Capacidades

- Recepcion de videos enviados a traves de la WhatsApp Cloud API mediante webhook.
- Conversion de video a MP4 de 5 segundos, 512x512 y con audio, ajustado al formato de sticker de video de WhatsApp.
- Generacion de un sticker WebP animado a partir del mismo video.
- Verificacion de firmas de webhook mediante `APP_SECRET`.
- Endpoint de salud (`GET /ping`) para monitorizacion del servicio.
- Despliegue reproducible en Docker con configuracion por variables de entorno.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision por computador entendida como modelo, tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Creacion de stickers de video para WhatsApp: el usuario envia un video al numero del bot y recibe un MP4 de 5 segundos a 512x512 con audio, listo para guardar como sticker en la aplicacion.
- Creacion de stickers animados en WebP: el mismo video se convierte a WebP animado para clientes o contextos donde se prefiera ese formato.
- Automatizacion de atencion en comunidades: un administrador puede desplegar el bot como servicio Docker para que los miembros de un grupo conviertan contenido audiovisual sin herramientas externas.
- Integracion en flujos de marketing: generacion rapida de piezas cortas y cuadradas (512x512) a partir de videos promocionales para su uso como stickers en campanas de mensajeria.
- Base para bots de mensajeria mas amplios: el esqueleto de webhook, verificacion de firmas y endpoints puede reutilizarse como punto de partida para anadir otras transformaciones multimedia.
- Monitorizacion de disponibilidad: el endpoint `GET /ping` permite integrar el servicio en sistemas de health checking y alertas de caida.
- Prototipado de integraciones con la WhatsApp Cloud API: sirve como ejemplo funcional de configuracion con `WHATSAPP_TOKEN`, `PHONE_NUMBER_ID`, `VERIFY_TOKEN` y `APP_SECRET`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto no es un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de modelo que cargar en GPU.
- GPU recomendadas: no aplica. El cuello de botella es la CPU durante la transcodificacion de video (recorte, escalado a 512x512 y empaquetado MP4/WebP).
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: contenedor Docker como servicio web, tal y como indica la model card; requiere exposicion de `GET /ping` y `GET/POST /webhook` y acceso saliente a la WhatsApp Cloud API.
- Latencia y throughput estimados: no disponibles. Dependeran del tiempo de transcodificacion por video, del hardware asignado al contenedor y de los limites de la Cloud API de Meta.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria, dado que el proyecto no es un modelo de IA sino una utilidad de mensajeria y conversion de video.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no debe evaluarse ni desplegarse como tal.
- Dependencia total de la WhatsApp Cloud API de Meta: sin `WHATSAPP_TOKEN`, `PHONE_NUMBER_ID`, `VERIFY_TOKEN` y `APP_SECRET` validos el bot no funciona.
- Requiere verificacion de firmas de webhook con `APP_SECRET`; una configuracion incorrecta expone el endpoint a peticiones no autenticadas.
- El formato de salida esta fijado a 5 segundos, 512x512 y MP4 con audio, mas WebP animado; no hay parametros documentados para cambiar duracion, resolucion o codec.
- No se documentan limites de tamano de entrada, politicas de retencion de archivos ni tratamiento de datos personales de los usuarios que envian videos.
- La licencia MIT permite uso comercial y modificacion, pero no cubre las condiciones de uso de la WhatsApp Cloud API ni de las librerias de transcodificacion que el codigo incorpore.
- No hay informacion sobre sesgos, alucinacion o comportamiento multilingue porque el proyecto no genera contenido textual.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado; la madurez y el mantenimiento del proyecto no pueden verificarse con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/temobot/temo-bot
