# open-edge-platform/qwen3.5-4B-int4-ov-dls-sample

## Resumen

Qwen3.5-4B INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje Qwen3.5-4B de Alibaba, empaquetada por el equipo open-edge-platform de Intel para su ejecucion con OpenVINO GenAI. El repositorio no contiene los pesos originales en formato PyTorch, sino una representacion intermedia (IR) de OpenVINO en INT4 con pesos comprimidos mediante NNCF, lista para descargar y ejecutar sin pasos adicionales de exportacion o cuantizacion local. El modelo base es un transformer multimodal de 4.000 millones de parametros orientado a comprension de imagen y video, con capacidades destacadas de OCR de alta precision, grounding espacial y comprension de escenas.

El caso de uso que motiva esta distribucion es la descripcion automatica de video en entornos de ciudad inteligente: dada una secuencia de una camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos que describen vehiculos, peatones y flujo de trafico. Se proporcionan dos muestras de referencia que procesan el mismo video de Pexels y superponen los subtitulos sobre los fotogramas: una basada en OpenVINO GenAI y otra en Intel DLStreamer mediante el elemento `gvagenai`.

La relevancia de esta ficha es practica: demuestra un patron de despliegue de un VLM multimodal en hardware Intel (CPU y GPU, sin soporte de NPU) con un peso de descarga de 3,33 GB, lo que lo hace viable en equipos de borde y estaciones de trabajo sin GPU de datacenter. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (modelo base Qwen3.5-4B de Alibaba); detalles internos de la arquitectura no disponibles |
| Parametros totales | 4.000 millones (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); unica precision soportada en esta distribucion |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), con tokenizer y detokenizer convertidos a formato OpenVINO; no se distribuyen safetensors ni GGUF |
| Framework de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU; NPU no soportado |
| Tamano de descarga del IR | 3,33 GB |
| Pipeline | image-text-to-text |
| Tarea | Descripcion de video en texto libre mediante prompt en lenguaje natural |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B (número de capas, dimensiones, mecanismo de atencion, encoder visual o estrategia de fusion multimodal). Lo que si se documenta es la cadena de transformacion aplicada: el modelo parte de PyTorch/Transformers, se exporta a OpenVINO IR y se comprime a INT4 mediante NNCF (Neural Network Compression Framework), dando como resultado el artefacto `OpenVINO/Qwen3.5-4B-int4-ov` que este repositorio consume. No se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base recibio RLHF o DPO.

La innovacion tecnica relevante en esta distribucion es de despliegue, no de modelado: el IR INT4 se ejecuta directamente con OpenVINO GenAI sin exportacion ni cuantizacion local, y se integra en pipelines de video mediante DLStreamer a traves del elemento `gvagenai`. La model card advierte de un detalle operativo concreto: si el tokenizer incluido es mas reciente que el runtime de OpenVINO activo, es necesario reconvertir `openvino_tokenizer` y `openvino_detokenizer` con la version activa del paquete OpenVINO Tokenizers; de lo contrario, el elemento `gvagenai` falla al cargar el tokenizer. Los ficheros originales se conservan en `qwen3_5_4b_int4_ov/original_tokenizer/`.

## Capacidades

- Comprension de imagen y video con generacion de texto libre en ingles.
- Descripcion de escenas urbanas: vehiculos, peatones, cruces y flujo de trafico.
- OCR de alta precision sobre imagenes, segun la model card.
- Grounding espacial: localizacion de objetos y su posicion relativa en la escena.
- Comprension de escenas complejas y respuesta a prompts en lenguaje natural sobre el contenido visual.
- Procesamiento de flujo de video continuo con generacion periodica de subtitulos (la muestra usa un stride de 15 fotogramas y un maximo de 40 tokens nuevos por inferencia).
- Integracion en pipelines de video con DLStreamer y en aplicaciones Python con OpenVINO GenAI.
- Soporte de tool calling, function calling, agentes, modo thinking, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de camaras de trafico y genera descripciones en lenguaje natural de intersecciones y calles en tiempo real, lo que permite indexar y buscar eventos en video mediante texto.
- Triaje y monitorizacion de incidentes: al describir automaticamente escenas anormales en la via publica, un operador puede priorizar alertas sin revisar manualmente cada camara, usando el modelo como capa de resumen textual sobre el flujo de video.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, aprovechando la capacidad de grounding espacial para asociar descripciones con regiones de la imagen.
- Asistencia a operadores: pregunta-respuesta visual conversacional sobre alimentaciones de camara en directo, con el operador formulando preguntas en lenguaje natural sobre lo que ocurre en la escena.
- Despliegue en el borde: al ejecutarse en CPU y GPU con un IR INT4 de 3,33 GB y OpenVINO GenAI, es adecuado para equipos industriales o estaciones sin GPU de datacenter, incluidos escenarios de bajo consumo.
- Integracion en pipelines de video existentes: mediante el elemento `gvagenai` de Intel DLStreamer, el modelo se inserta en grafos de procesamiento de video GStreamer para anadir subtitulos generados sobre los fotogramas.
- Generacion de metadatos y accesibilidad: produccion automatica de descripciones textuales de video para archivo, auditoria o subtitulado, dado que el modelo genera texto libre a partir de un prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales (OCRBench, MMMU u otras), ni comparaciones numericas con modelos similares. Tampoco se documentan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el IR INT4 ocupa 3,33 GB en disco, por lo que la huella en memoria es del orden de esa cifra mas overhead de runtime y cache KV.
- GPU: se soporta GPU generica mediante OpenVINO; no se especifican modelos concretos (A100, H100, RTX 4090 u otros) en la informacion disponible.
- CPU: soportada como dispositivo de inferencia alternativo (la muestra permite cambiar `DEVICE` de `"GPU"` a `"CPU"`).
- NPU: no soportada.
- Cabe en GPU de consumo: no confirmado en la documentacion; el tamano del IR INT4 sugiere que es viable en GPU de consumo con memoria suficiente, pero no se aporta una lista de modelos validados.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline` en Python) e Intel DLStreamer (elemento `gvagenai`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato IR no es compatible con ellos sin conversion.
- Requisitos de software: Python 3.11 o superior, FFmpeg para transcodificar el video de muestra, y el stack de runtime OpenVINO indicado en la documentacion del repositorio (la validacion previa uso el stack de desarrollo RC1).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B INT4 (OpenVINO), este repositorio | 4B | no disponible | OpenVINO IR INT4 / OpenVINO GenAI, DLStreamer | MIT | Distribucion de Intel para CPU/GPU, orientada a video de ciudad inteligente |
| Qwen3.5-4B (modelo base, Alibaba) | 4B | no disponible | PyTorch / Transformers | no disponible en la informacion proporcionada | Modelo original sin cuantizar; requiere exportacion para OpenVINO |
| OpenVINO/Qwen3.5-4B-int4-ov | 4B | no disponible | OpenVINO IR INT4 | no disponible en la informacion proporcionada | Artefacto upstream del que este repositorio depende; sin las muestras de DLStreamer |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Hardware: NPU no soportada; solo CPU y GPU.
- Precision unica: esta distribucion solo ofrece INT4, sin alternativas en FP16, FP32 u otras precisiones; la perdida de calidad frente al modelo base no esta cuantificada en la informacion disponible.
- Dependencia de version del tokenizer: si el tokenizer incluido es mas reciente que el runtime de OpenVINO activo, el elemento `gvagenai` falla al cargar; hay que reconvertirlo con el paquete OpenVINO Tokenizers activo.
- Validacion limitada: la model card indica que la validacion previa uso el stack de desarrollo RC1, lo que implica que el comportamiento con versiones estables del runtime puede diferir.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad de las descripciones generadas; en un contexto de vigilancia o triaje de incidentes, una descripcion incorrecta puede inducir a error al operador.
- Sesgos: no se aporta informacion sobre sesgos demograficos, geograficos o de otro tipo en el modelo base ni en la cuantizacion.
- Uso comercial: la licencia MIT del repositorio permite uso comercial, pero la licencia del modelo base Qwen3.5-4B de Alibaba no se detalla en la informacion proporcionada y debe verificarse por separado antes de un despliegue en produccion.
- Madurez: el repositorio tiene 42 descargas y 0 likes, con un tamano de repo de 0,0 GB (los pesos se descargan mediante script desde el artefacto upstream), lo que indica un artefacto de muestra mas que un modelo de proposito general listo para produccion.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar cargas de video largas o conversaciones multi-turno extensas con garantias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-4B-int4-ov-dls-sample
- Modelo base Qwen3.5-4B (Alibaba): https://huggingface.co/Qwen/Qwen3.5-4B
- Artefacto INT4 OpenVINO upstream: https://huggingface.co/OpenVINO/Qwen3.5-4B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Documentacion de runtime y matriz de soporte de dispositivos: referenciadas en la model card como `../README.md#released-runtimes` y `../DEVICE_SUPPORT_MATRIX.md` dentro del repositorio de open-edge-platform (no se proporciona URL absoluta).
