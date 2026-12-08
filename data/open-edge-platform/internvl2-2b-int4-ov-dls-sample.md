# open-edge-platform/internvl2-2B-int4-ov-dls-sample

## Resumen

InternVL2-2B INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje InternVL2-2B de OpenGVLab, empaquetada por Intel (open-edge-platform) como representacion intermedia (IR) de OpenVINO con pesos comprimidos a INT4 mediante NNCF. El modelo original combina un codificador visual con un modelo de lenguaje para tareas de comprension imagen-texto; esta version elimina la necesidad de exportar o cuantizar localmente, permitiendo su ejecucion directa con OpenVINO GenAI sobre CPU y GPU.

El caso de uso principal documentado por el autor es la descripcion automatica de video en entornos de ciudad inteligente: dada una secuencia de video de una camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos que describen vehiculos, peatones y flujo de trafico. Se integra tanto en muestras de OpenVINO GenAI como en Intel DLStreamer, con superposicion de subtitulos sobre los fotogramas.

El modelo esta pensado para despliegue en el borde (edge), con un peso de descarga de aproximadamente 1,44 GB en INT4, lo que lo hace viable en hardware modesto. La licencia es MIT y el unico idioma declarado es el ingles. No se detallan en la informacion disponible el numero exacto de parametros del LLM interno, la longitud de contexto ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (codificador visual + modelo de lenguaje); variante InternVL2-2B |
| Parametros totales | no disponible (el nombre indica 2B; desglose no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); precision unica distribuida |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), distribuido via OpenVINO GenAI |
| Entrada | Imagen (tensor RGB) + prompt de texto |
| Salida | Texto (descripcion / respuesta) |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Motor de inferencia | OpenVINO GenAI; tambien Intel DLStreamer |
| Tamano de descarga | ~1,44 GB (INT4 IR) |

## Arquitectura y entrenamiento

InternVL2-2B es un modelo vision-lenguaje de la familia InternVL2 de OpenGVLab, que acopla un codificador visual con un modelo de lenguaje para tareas de comprension conjunta imagen-texto. Esta distribucion concreta no reentrena el modelo: parte del checkpoint original en PyTorch (Transformers) y lo convierte a IR de OpenVINO, aplicando compresion de pesos INT4 con NNCF para reducir el coste computacional y de memoria en el borde.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos. La aportacion tecnica de esta ficha es el pipeline de despliegue: exportacion a IR, cuantizacion INT4 y ejecucion sin pasos adicionales mediante OpenVINO GenAI, con integracion en DLStreamer para procesamiento de video en tiempo real.

## Capacidades

- Descripcion de imagenes y fotogramas de video en lenguaje natural a partir de un prompt.
- Respuesta a preguntas visuales (visual question answering) sobre escenas urbanas.
- Generacion de subtitulos continuos sobre secuencias de video (captioning por fotograma con stride configurable).
- Comprension de escenas de trafico: vehiculos, peatones, cruces y flujo viario.
- Procesamiento integrado en pipelines de video (OpenVINO GenAI y DLStreamer).
- Ejecucion en CPU y GPU; no soporta NPU.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento multi-paso o thinking mode: no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa fotogramas de camaras de trafico y genera descripciones en lenguaje natural de la actividad en la via, aprovechando su tamano INT4 para ejecutarse en hardware de borde junto a la camara.
- Triaje y monitorizacion de incidentes: dado un flujo de video, se pueden generar descripciones periodicas que permitan a un operador detectar escenas anormales (aglomeraciones, accidentes) sin revisar el video manualmente.
- Analisis de trafico multimodal: el modelo produce registros textuales de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, utiles para explotacion posterior en bases de datos o dashboards.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre una senal de camara en directo, con prompts en lenguaje natural adaptados al operador.
- Etiquetado y anotacion de video: generacion automatica de descripciones para construir datasets de video anotados o para indexacion semantica de archivos de vigilancia.
- Prototipado rapido en el borde: al distribuirse como IR INT4 listo para OpenVINO GenAI, permite validar casos de uso de vision-lenguaje en CPU/GPU sin infraestructura de GPU de datacenter ni pasos de exportacion.
- Integracion en pipelines DLStreamer: superposicion de subtitulos generados por el modelo sobre el propio video, como en la muestra del autor con un video de rotonda urbana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso del modelo INT4 es de ~1,44 GB, por lo que la huella de pesos es reducida y el resto depende de las activaciones y del contexto.
- Hardware soportado segun el autor: CPU y GPU. NPU no soportado.
- GPU recomendadas: no se especifican modelos concretos; al ser INT4 y ~1,44 GB, es plausible en GPUs de consumo, aunque el autor no confirma modelos concretos.
- Cabe en GPU de consumo: probable por el tamano de pesos, pero no confirmado en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline) e Intel DLStreamer; el ejemplo usa OpenVINO Runtime con `openvino_genai.VLMPipeline` y cache en disco (`CACHE_DIR`).
- Latencia y throughput: no disponibles. El ejemplo usa `max_new_tokens = 40` y procesa un fotograma cada 15 (`FRAME_STRIDE = 15`), lo que sugiere inferencia no por fotograma sino periodica.
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el video de muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| InternVL2-2B INT4 (OpenVINO) | ~2B (nombre) | no disponible | OpenVINO IR INT4, CPU/GPU | MIT | Distribucion optimizada para edge; solo ingles |
| InternVL2-2B (OpenGVLab) | ~2B | no disponible | PyTorch / Transformers | no disponible en esta ficha | Modelo base original; requiere exportacion y cuantizacion |
| OpenVINO/InternVL2-2B-int4-ov | ~2B | no disponible | OpenVINO IR INT4 | no disponible en esta ficha | Build INT4 de referencia usado por esta distribucion |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- NPU no soportado: solo CPU y GPU.
- La cuantizacion INT4 puede degradar la calidad de las descripciones frente al modelo en mayor precision; no se documenta la perdida de accuracy.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje: puede describir objetos o eventos no presentes en la escena.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento original.
- El caso de uso esta orientado a descripcion de escenas urbanas; el rendimiento en otros dominios no esta validado.
- Licencia MIT: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base de OpenGVLab.
- Uso en vigilancia: implica consideraciones legales y eticas sobre privacidad y tratamiento de imagenes de personas en espacio publico.
- El ejemplo del autor procesa un fotograma cada 15 y limita la generacion a 40 tokens nuevos; no es un sistema de descripcion por fotograma en tiempo real estricto.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/internvl2-2B-int4-ov-dls-sample
- Modelo base InternVL2-2B (OpenGVLab): https://huggingface.co/OpenGVLab/InternVL2-2B
- Build INT4 de referencia: https://huggingface.co/OpenVINO/InternVL2-2B-int4-ov
- Documentacion OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
