# SamuelHus/Laya-V-BM1688-CosmoEdge

## Resumen

Laya-V-BM1688-CosmoEdge es un build comunitario del modelo de vision-lenguaje Laya-V (base `henilchopada/laya-v`) empaquetado para ejecutarse dentro del motor CosmoEdge sobre un acelerador Sophon BM1688. Lo publica el usuario SamuelHus en Hugging Face y su proposito es llevar un VLM de pregunta-respuesta visual a hardware de borde (edge) con NPU dedicada, en lugar de a GPUs de centro de datos.

El modelo no esta pensado para generar descripciones abiertas, sino para responder preguntas acotadas sobre un fotograma, una region de interes (ROI) o una alerta de detector: juicios estructurados de si/no y de eleccion multiple (por ejemplo, "hay casco en esta zona" o "hay persona en la entrada"). Es relevante porque demuestra un flujo completo de despliegue en NPU con grafos precompilados, verificacion de integridad por SHA-256 y escenas de ejemplo listas para importar en la interfaz web de CosmoEdge.

El repositorio ocupa 1,3 GB e incluye los archivos de modelo y escenas en formato tar.gz, sin SDK, drivers, runtime ni firmware. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-lenguaje) de la familia Laya-V, compilado a grafos para NPU Sophon BM1688; arquitectura interna del backbone no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el build usa grafos precompilados para BM1688; no se detallan precisiones) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos compilados dentro de `laya-v-bm1688-7200001-v1.tar.gz` (no se especifica safetensors ni GGUF); escenas en `laya-scenes-bm1688-v1.tar.gz` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del backbone de Laya-V ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el empaquetado de despliegue: el modelo se distribuye como tres grafos compilados que se ejecutan sobre el runtime BMRT de Sophon BM1688, con identificador de modelo `7200001` y version `V1`.

El entorno de referencia probado es libsophon 0.4.11, con el motor CosmoEdge cargando `libbmrt.so.1.0` desde la revision `f53a51db` y firmware integrado `f82bc96e`. El autor advierte explicitamente de que dispositivos con el mismo chip o version de aplicacion pueden cargar librerias distintas, por lo que recomienda comparar la libreria cargada con el digest publicado en el informe de rendimiento y, si el runtime o el firmware difieren, recompilar localmente con un toolchain compatible siguiendo la guia `REBUILD.md`.

## Capacidades

- Pregunta-respuesta visual (visual question answering) sobre imagenes y fotogramas de video.
- Juicios estructurados de si/no y de eleccion multiple sobre regiones de interes (ROI) definidas por el usuario.
- Analisis por regiones multiples: el ejemplo `Laya Image ROI` divide la imagen en mitades izquierda y derecha con preguntas distintas por region (por ejemplo, `helmet` y `person` a la izquierda, `person` a la derecha).
- Procesamiento de video con muestreo configurable (el ejemplo `Laya Video ROI` muestrea a 0,1 FPS; `Laya River Debris` analiza el fotograma completo cada 10 segundos).
- Revision de alertas de detectores: la escena `Laya Helmet Review` cruza alertas de modelos de detector independientes (pedestrian `1001003` y helmet `2001036`) con la revision del VLM.
- Soporte multilingue limitado a ingles y chino; el ejemplo de deteccion de residuos flotantes en un rio usa prompt en chino.
- Integracion con API autenticada de CosmoEdge (`POST /gtw/cwai/event/LayaReviewPage`) con formato `typed-v1` y trazabilidad por `requestId` o `eventId`.
- No se documentan capacidades de generacion de texto abierta, codigo, matematicas, tool calling ni modo de razonamiento extendido; el autor indica que para descripciones abiertas se use un modelo generativo.

## Casos de uso

- Seguridad laboral en zonas de obra: el modelo responde si hay casco y si hay persona en una ROI concreta del fotograma, lo que permite automatizar comprobaciones de equipamiento de proteccion individual sin enviar video a la nube.
- Revision de alertas de deteccion en borde: la escena `Laya Helmet Review` enlaza cada evento del detector con una revision del VLM, de modo que un operador puede confirmar o descartar falsos positivos desde el centro de eventos de CosmoEdge.
- Vigilancia medioambiental de rios: el ejemplo `Laya River Debris` analiza el fotograma completo cada 10 segundos con un prompt en chino para detectar residuos flotantes, un caso tipico de camara fija con baja frecuencia de muestreo.
- Control de accesos y presencia: preguntas del tipo "hay persona en la entrada" sobre una region delimitada permiten construir un contador de presencia con hardware de bajo consumo.
- Analisis de video multi-region: el ejemplo `Laya Video ROI` aplica dos regiones con preguntas distintas a un flujo muestreado a 0,1 FPS, util para monitorizar varias zonas de una misma escena con un solo modelo.
- Despliegue en dispositivos sin GPU: al ejecutarse sobre Sophon BM1688 con grafos precompilados, encaja en instalaciones de campo donde no hay GPU y la inferencia debe ocurrir localmente por latencia o privacidad.
- Verificacion de integridad en produccion: el flujo de instalacion con `SHA256SUMS` y comprobacion de hashes de los dos archivos tar.gz y de las licencias sirve como patron para despliegues auditables en flotas de dispositivos.

## Benchmarks y rendimiento

El autor enlaza un informe de rendimiento (`BENCHMARK.md`) y un archivo de checksums (`SHA256SUMS`), pero los datos concretos de benchmarks (latencia, throughput, exactitud) no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: Sophon BM1688, modelo `7200001`, version `V1`. No se documenta soporte para GPU convencionales.
- Almacenamiento: al menos 4 GB libres en el dispositivo para staging y extraccion de los archivos tar.gz; el repositorio en Hugging Face ocupa 1,3 GB.
- Runtime: libsophon 0.4.11 en el dispositivo de prueba, con el motor CosmoEdge cargando `libbmrt.so.1.0` (revision `f53a51db`, firmware integrado `f82bc96e`).
- Software: integracion nativa de Laya en CosmoEdge (PR 219) y la interfaz web correspondiente; la release v1.2.0 se cita como referencia.
- VRAM estimada: no disponible (el destino es NPU, no GPU).
- Opciones de despliegue: motor CosmoEdge sobre BM1688 con importacion de modelo y escenas desde la interfaz web; para otros runtimes o firmware, compilacion local con toolchain compatible segun `REBUILD.md`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona que la primera carga de una configuracion puede tardar y devolver `configuration_preparing`, recomendando reintentar a los 30 segundos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones de parametros y contexto, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa de categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Laya-V-BM1688-CosmoEdge | no disponible | no disponible | Apache 2.0 | Build para NPU Sophon BM1688 en Hugging Face |
| henilchopada/laya-v (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas VLM de borde | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado para juicios acotados de si/no y eleccion multiple; no es adecuado para descripciones abiertas ni generacion libre, para lo que el autor recomienda un modelo generativo.
- La respuesta "completada" de una peticion solo confirma la ejecucion, no la correccion de la respuesta: el autor insiste en comparar las respuestas con la imagen manualmente y en que una persona revise las decisiones de seguridad.
- Dependencia fuerte de runtime y firmware: dispositivos con el mismo chip o version de aplicacion pueden cargar librerias distintas; si el runtime o el firmware no coinciden con el entorno probado, hay que recompilar y validar respuestas y latencia antes de activar tareas en vivo.
- El paquete no incluye SDK, drivers, runtime ni firmware, por lo que la puesta en marcha exige una instalacion de CosmoEdge compatible.
- Riesgo de colision de identificadores: antes de importar hay que comprobar si existen los IDs de escena 97200011 a 97200014 y hacer copia de seguridad de cualquier modelo previo con el mismo codigo y version.
- Comportamiento anomalo documentado en la API de imagen: enviar las mismas areas en la creacion y en la deteccion produjo recortes de tamano cero en el build probado; se recomienda crear la tarea sin areas y enviar la configuracion completa en el momento de la deteccion.
- Los IDs de pregunta deben mantenerse estables y su version incrementarse cuando cambie el significado; las coordenadas se normalizan al fotograma.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del build en entornos distintos al probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge
- Modelo base: https://huggingface.co/henilchopada/laya-v
- Guia en chino: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge/blob/main/README_zh.md
- Informe de rendimiento: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge/blob/main/BENCHMARK.md
- Checksums SHA-256: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge/blob/main/SHA256SUMS
- Atribucion: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge/blob/main/NOTICE
- Guia de compilacion local: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge/blob/main/REBUILD.md
- Archivo del modelo: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge/resolve/main/laya-v-bm1688-7200001-v1.tar.gz
- Archivo de escenas: https://huggingface.co/SamuelHus/Laya-V-BM1688-CosmoEdge/resolve/main/laya-scenes-bm1688-v1.tar.gz
- Integracion nativa de Laya en CosmoEdge (PR 219): https://github.com/cosmo-wander-ai/cosmo-edge/pull/219
- Release v1.2.0 de CosmoEdge: https://github.com/cosmo-wander-ai/cosmo-edge/releases/tag/v1.2.0
- Ejemplos de configuracion: `image-analysis.json`, `multi-roi.json`, `floating-object.json`, `helmet-review.json` (en el repositorio del modelo)
