# open-edge-platform/internvl2-1B-int4-ov-dls-sample

## Resumen

InternVL2-1B INT4 (OpenVINO) es una distribucion precuantizada del modelo vision-lenguaje InternVL2-1B de OpenGVLab, empaquetada por Intel (open-edge-platform) para su ejecucion en el runtime OpenVINO GenAI. El modelo original combina un codificador visual con un modelo de lenguaje para tareas de comprension imagen-texto; esta variante concreta se orienta a la descripcion en lenguaje natural de video procedente de camaras de trafico en entornos de ciudad inteligente.

La relevancia de esta ficha radica en su caracter de despliegue en el borde (edge): los pesos se distribuyen como representacion intermedia (IR) de OpenVINO ya comprimida a INT4 mediante NNCF, con un tamano de tan solo 761 MB, lo que permite ejecutarlo directamente en CPU o GPU de Intel sin pasos adicionales de exportacion ni cuantizacion local. No se soporta NPU.

El modelo hereda la arquitectura y capacidades del InternVL2-1B original de OpenGVLab, pero esta especializado en el caso de uso de descripcion de escenas urbanas (vehiculos, peatones, flujo de trafico) a partir de prompts en lenguaje natural. Se distribuye con licencia MIT y solo declara soporte para el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (InternVL2), transformer multimodal; empaquetado como IR de OpenVINO |
| Parametros totales | 1B (modelo base InternVL2-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del artefacto | 761 MB (IR INT4) |
| Motor de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Tarea (pipeline) | image-text-to-text |
| Framework origen | PyTorch (Transformers) |

## Arquitectura y entrenamiento

El modelo base es InternVL2-1B de OpenGVLab, un modelo vision-lenguaje que acopla un codificador de vision con un modelo de lenguaje para tareas de comprension conjunta imagen-texto. Esta distribucion concreta no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos detalles corresponden a la model card del modelo base original, no incluida en la informacion proporcionada.

La innovacion tecnica de esta variante es el empaquetado para despliegue en el borde: los pesos se convierten a representacion intermedia de OpenVINO y se comprimen a INT4 con NNCF, de modo que el artefacto final (761 MB) se carga directamente en OpenVINO GenAI. El ejemplo de uso procesa fotogramas de video (con un stride configurable, por defecto 15) y genera descripciones de escena de forma periodica, superponiendo el texto sobre el video. No se documentan en la informacion disponible innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de descripciones en lenguaje natural de contenido visual (imagenes y fotogramas de video).
- Comprension de escenas urbanas: vehiculos, peatones, flujo de trafico, intersecciones y pasos de peatones.
- Respuesta a prompts en lenguaje natural (descripcion libre condicionada por instruccion).
- Procesamiento de video mediante muestreo de fotogramas (frame stride configurable).
- Ejecucion en CPU y GPU mediante OpenVINO GenAI, con cache de compilacion en GPU.
- Integracion con Intel DLStreamer para pipelines de video.
- Soporte multilingue: solo ingles declarado.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Videovigilancia de ciudad inteligente: el modelo recibe fotogramas de camaras de trafico y genera subtitulos continuos describiendo vehiculos, peatones y actividad, adecuado por su bajo consumo (761 MB en INT4) para despliegue en el borde.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en la calle para alertar a operadores, aprovechando la generacion de texto libre condicionada por prompt.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de peatones a partir de secuencias de video.
- Asistencia a operadores: respuesta visual conversacional sobre feeds de camara en directo, con prompts en lenguaje natural para consultar el contenido de la escena.
- Pipelines de video con DLStreamer: integracion del modelo en cadenas de procesamiento de video de Intel para anadir capas de descripcion semantica sobre la deteccion existente.
- Prototipado en hardware de borde sin GPU dedicada: al ejecutarse en CPU con OpenVINO, permite desplegar descripcion visual en equipos sin acelerador, util para pruebas de concepto y validacion.
- Generacion de metadatos para archivado de video: etiquetado automatico en lenguaje natural de clips de vigilancia para busqueda y recuperacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto INT4 ocupa 761 MB; el consumo real de memoria depende del runtime y del tamano de los fotogramas procesados (no disponible con precision).
- Hardware soportado: CPU y GPU de Intel; NPU no soportado.
- GPU recomendadas: no se especifican modelos concretos en la informacion; el ejemplo usa el dispositivo "GPU" de OpenVINO (graficas Intel integradas o discretas compatibles).
- Cabe en hardware de consumo: si, dado el tamano de 761 MB y el soporte de CPU, es viable en equipos de consumo con OpenVINO.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline), Intel DLStreamer; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo limita la generacion a 40 tokens nuevos por fotograma y procesa uno de cada 15 fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL2-1B INT4 (OpenVINO) | 1B | no disponible | OpenVINO IR INT4 / OpenVINO GenAI | MIT | Hugging Face (open-edge-platform) |
| InternVL2-1B (OpenGVLab) | 1B | no disponible | PyTorch / Transformers | no disponible en esta ficha | Hugging Face (OpenGVLab) |
| OpenVINO/InternVL2-1B-int4-ov | 1B | no disponible | OpenVINO IR INT4 | no disponible en esta ficha | Hugging Face (OpenVINO) |

La comparativa se limita a las variantes del mismo modelo base referenciadas en la informacion; no se dispone de datos de benchmarks ni de otros modelos comparables para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte para ingles; las descripciones y prompts en otros idiomas pueden degradarse.
- No se soporta NPU; el despliegue queda restringido a CPU y GPU.
- Modelo de 1B parametros: capacidad de razonamiento y conocimiento limitados frente a modelos mayores; riesgo de descripciones genericas o imprecisas en escenas complejas.
- Riesgo de alucinacion: al ser un modelo generativo, puede describir objetos o eventos no presentes en el fotograma.
- La cuantizacion INT4 puede introducir perdida de precision respecto al modelo en punto flotante original.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base InternVL2-1B de OpenGVLab y de los artefactos de terceros referenciados.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion proporcionada.
- El ejemplo de codigo procesa un fotograma de cada 15 y limita la salida a 40 tokens, lo que condiciona la granularidad temporal y la extension de las descripciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/internvl2-1B-int4-ov-dls-sample
- Modelo base InternVL2-1B (OpenGVLab): https://huggingface.co/OpenGVLab/InternVL2-1B
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/InternVL2-1B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
