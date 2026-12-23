# open-edge-platform/gemma-4-e4b-it-int4-ov-dls

## Resumen

Gemma-4-E4B-it INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje gemma-4-E4B-it de Google, publicada por open-edge-platform (Intel) en formato OpenVINO Intermediate Representation (IR) con pesos comprimidos a INT4 mediante NNCF. Su proposito es ejecutar inferencia multimodal de imagen-texto sobre CPU y GPU sin requerir exportacion ni cuantizacion local, orientada a despliegues de borde en entornos de ciudad inteligente.

El caso de uso principal documentado es la descripcion en lenguaje natural de video procedente de camaras de trafico, generando subtitulos continuos sobre vehiculos, peatones y flujo circulatorio mediante OpenVINO GenAI y DLStreamer. El paquete incluye scripts de descarga, un video de ejemplo y codigo de muestra que superpone las leyendas generadas sobre los fotogramas.

Es relevante porque demuestra un flujo completo de VLM cuantizado a INT4 para hardware de borde Intel, con un peso de repositorio de modelo de 6,09 GB, sin soporte de NPU (solo CPU y GPU) y con licencia MIT para el artefacto distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) de la familia Gemma 4; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (la nomenclatura E4B sugiere variante de borde de 4B, dato no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); solo INT4 disponible en este repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (modelo pre-cuantizado INT4); tokenizer y detokenizer en formato OpenVINO Tokenizers |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base gemma-4-E4B-it ni los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Se indica unicamente que el modelo base es un vision-language model de Google, que el framework de origen es PyTorch (Transformers) y que la version distribuida aqui es una conversion a OpenVINO IR con pesos comprimidos a INT4 mediante NNCF.

La innovacion tecnica destacable de este artefacto no esta en el modelo en si, sino en el pipeline de despliegue: la cuantizacion INT4 se aplica en origen, de modo que el usuario descarga directamente un IR listo para OpenVINO GenAI sin pasos de exportacion ni cuantizacion local. El script de descarga re-convierte el tokenizer y el detokenizer con el paquete OpenVINO Tokenizers activo si el tokenizer incluido es mas nuevo que el runtime, evitando un fallo del elemento `gvagenai` al cargarlo. El repositorio incluye ademas un sample para Intel DLStreamer que procesa el mismo video de ejemplo y superpone las leyendas sobre los fotogramas.

## Capacidades

- Generacion de texto a partir de imagen y texto (pipeline image-text-to-text).
- Descripcion de video en lenguaje natural: subtitulos continuos de escenas de trafico con vehiculos, peatones y flujo circulatorio.
- Razonamiento visual profundo segun la model card ("deep visual reasoning") para cargas de trabajo en estaciones de borde.
- Procesamiento de flujos de video mediante muestreo de fotogramas (el sample usa un `FRAME_STRIDE` configurable, por defecto 15).
- Soporte de prompts en lenguaje natural para consultas de vision sobre la escena.
- Capacidad conversacional de pregunta-respuesta visual sobre camaras en directo, segun los casos de uso listados por el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de una camara de trafico y un prompt en lenguaje natural, y genera descripciones continuas de vehiculos, peatones y estado de la interseccion, adecuado para monitorizacion en tiempo real en hardware de borde sin GPU de datacenter.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en la via publica a partir del flujo de video, permitiendo a los operadores revisar resumenes textuales en lugar de visionar horas de grabacion.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes agregados de movilidad urbana.
- Asistencia al operador: respuesta conversacional sobre la escena visual de una camara en directo, con el operador formulando preguntas en lenguaje natural sobre lo que ocurre en la imagen.
- Despliegue en estaciones de borde Intel: al distribuirse como IR INT4 para OpenVINO GenAI, el modelo se ejecuta directamente sobre CPU o GPU integrada sin pasos de exportacion, lo que simplifica el aprovisionamiento de equipos en campo.
- Integracion en pipelines de video con DLStreamer: el sample de DLStreamer procesa el video y superpone las leyendas generadas sobre los fotogramas, sirviendo como base para pipelines GStreamer de analitica de video.
- Prototipado rapido de aplicaciones VLM: el repositorio incluye script de descarga, video de prueba y codigo Python de ejemplo, lo que permite validar el flujo completo en pocos pasos antes de adaptarlo a una aplicacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos soportados: CPU y GPU. NPU no esta soportado.
- Tamano del modelo descargado: 6,09 GB para el IR INT4 de `OpenVINO/gemma-4-E4B-it-int4-ov`.
- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del IR (6,09 GB) da una referencia del espacio de pesos en memoria.
- GPU recomendadas: no se especifican modelos concretos en la model card; el sample usa `DEVICE = "GPU"` por defecto y permite cambiar a `"CPU"`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer (elemento `gvagenai`).
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el video de ejemplo, y las guias de instalacion de OpenVINO GenAI y DLStreamer para Ubuntu.
- Latencia y throughput estimados: no disponibles. El sample configura `max_new_tokens = 40` y un `FRAME_STRIDE` de 15 fotogramas, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-edge-platform/gemma-4-e4b-it-int4-ov-dls | No disponible | No disponible | OpenVINO IR INT4 | MIT | Hugging Face (47 descargas) |
| OpenVINO/gemma-4-E4B-it-int4-ov | No disponible | No disponible | OpenVINO IR INT4 | No disponible | Hugging Face (modelo de referencia del que deriva este) |
| google/gemma-4-E4B-it | No disponible | No disponible | PyTorch / Transformers | No disponible | Hugging Face (modelo base) |

La informacion disponible no permite comparar rendimiento ni contexto con alternativas de la misma categoria; los tres artefactos listados pertenecen a la misma familia y se diferencian por el formato de distribucion y el caso de uso empaquetado.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues en este artefacto.
- No hay soporte de NPU: los despliegues deben limitarse a CPU y GPU.
- La cuantizacion INT4 puede degradar la precision respecto al modelo base en tareas de razonamiento visual fino; no se publican evaluaciones comparativas.
- Riesgo de alucinacion en descripciones de escenas: el modelo genera texto libre sobre el contenido visual y puede describir objetos o eventos no presentes.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del modelo base.
- La licencia MIT aplica al artefacto distribuido; el modelo base de Google puede tener condiciones adicionales no reflejadas en este repositorio, por lo que conviene revisar la licencia del modelo base antes de uso comercial.
- El sample depende de una pila de desarrollo RC1 y de versiones concretas de OpenVINO Tokenizers; una version de tokenizer mas nueva que el runtime provoca un fallo del elemento `gvagenai` si no se re-convierte.
- El repositorio tiene 0,0 GB de tamano declarado y 47 descargas, lo que indica un artefacto de muestra con validacion limitada por la comunidad.
- No se proporcionan datos de latencia, throughput ni consumo de memoria para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-e4b-it-int4-ov-dls
- Repositorio de muestra: https://huggingface.co/open-edge-platform/gemma-4-e4b-it-int4-ov-dls-sample
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- IR INT4 de referencia: https://huggingface.co/OpenVINO/gemma-4-E4B-it-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer para Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia generativa con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
