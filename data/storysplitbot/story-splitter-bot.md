# storysplitbot/story-splitter-bot

## Resumen

El repositorio `storysplitbot/story-splitter-bot` no contiene un modelo de lenguaje, sino una aplicación empaquetada como Hugging Face Space de tipo Docker (`sdk: docker`, `app_port: 7860`) que implementa un bot de Telegram mediante webhook. Su función declarada es dividir una foto en fragmentos del tamano de una historia (1080x1920 píxeles en JPEG) para su publicación en redes sociales.

El autor publica el bot bajo el identificador `storysplitbot` y expone la lógica de negocio a través de una ruta `POST /hook/<token>`, donde el token del bot viaja como primer segmento de la ruta en lugar de almacenarse en el repositorio. El Space incluye endpoints de salud (`GET /` y `GET /hook/<token>`) y de diagnóstico (`/diag`, con parámetros `burst`, `split`, `preview` y `fetch`).

Es relevante para desarrolladores que quieran desplegar un bot de Telegram autocontenido en Hugging Face Spaces sin gestionar infraestructura propia, aunque el repositorio no documenta arquitectura de modelo, entrenamiento, pesos ni licencia. La información disponible no permite evaluarlo como modelo de IA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicación Docker (bot de Telegram), no es un modelo de IA |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se publican pesos; el Space ejecuta un contenedor) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red neuronal ni sobre un proceso de entrenamiento. La model card describe únicamente un servicio HTTP desplegado como Space Docker que recibe peticiones de Telegram en `POST /hook/<token>`, procesa una foto recibida y devuelve fragmentos JPEG de 1080x1920 píxeles. No se documenta qué biblioteca de procesamiento de imagen se emplea, ni el tamaño del contenedor, ni las dependencias del proyecto.

Tampoco se especifica si el bot utiliza algún modelo de visión o de lenguaje subyacente; la información disponible no permite confirmarlo ni descartarlo. Los únicos detalles técnicos explícitos son el puerto de la aplicación (7860) y la existencia de endpoints de diagnóstico con parámetros `burst`, `split`, `preview` y `fetch`.

## Capacidades

- Recepción de imágenes mediante webhook de Telegram en la ruta `POST /hook/<token>`.
- División de una foto en piezas con formato de historia, de 1080x1920 píxeles en JPEG.
- Gestión del token del bot por segmento de URL, sin almacenarlo en el repositorio.
- Endpoints de salud en `GET /` y `GET /hook/<token>`.
- Endpoints de diagnóstico: `/diag`, `/diag?burst=-6`, `/diag?split=9`, `/diag?preview=15` y `/diag?fetch=1`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Publicación de fotos en historias de Instagram o TikTok: el bot recibe la imagen por Telegram y devuelve las piezas ya recortadas a 1080x1920 JPEG, listas para subir sin edición manual.
- Automatización de perfiles de contenido: un equipo puede enviar fotos al bot desde el móvil y reenviar las piezas generadas a un programador de publicaciones.
- Prototipado rápido sin servidor propio: al desplegarse como Space Docker en Hugging Face, el webhook queda expuesto sin configurar máquinas virtuales ni certificados.
- Diagnóstico y pruebas de integración: los endpoints `/diag` con parámetros `burst`, `split`, `preview` y `fetch` permiten verificar el comportamiento del recorte y de la descarga de imágenes antes de poner el bot en producción.
- Monitorización del servicio: las rutas `GET /` y `GET /hook/<token>` sirven como comprobación de salud para alertas externas.
- Flujos internos de previsualización de maquetación: el parámetro `preview=15` permite generar vistas previas para revisar cómo quedará la foto dividida antes de publicarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica VRAM de GPU: se trata de un Space Docker con procesamiento de imagen en CPU.
- No se documenta el consumo de RAM ni el tamaño del contenedor.
- No se especifican GPU recomendadas ni compatibilidad con GPU consumer.
- El despliegue previsto es Hugging Face Spaces con SDK Docker en el puerto 7860; no se documentan opciones alternativas como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este proyecto.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y la información proporcionada no incluye alternativas comparables.

## Limitaciones y advertencias

- El repositorio no incluye licencia, por lo que no se concede permiso explícito de uso comercial ni de redistribución.
- No se especifican idiomas soportados ni la localización de los mensajes del bot.
- El token del bot viaja en la ruta de la petición (`/hook/<token>`), lo que puede quedar registrado en logs de acceso del proxy o de la plataforma; conviene revisar la exposición de logs antes de usarlo en producción.
- No hay información sobre sesgos, riesgo de alucinación ni límites de contexto porque no existe un modelo de lenguaje implicado.
- La documentación no detalla manejo de errores, límites de tamaño de imagen ni políticas de privacidad de las fotos procesadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento ni de comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/storysplitbot/story-splitter-bot
