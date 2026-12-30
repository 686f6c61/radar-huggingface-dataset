# Numaro/Muse-Glimmer-1.5-30B-NumaroQ-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por meta-models, distribuido en formato GGUF por Numaro bajo su esquema de cuantización NumaroQ. El modelo resuelve tareas de comprensión y generación conjunta de imagen, vídeo y texto, e incluye capacidades destacadas de coding y conversación, lo que lo hace adecuado para asistentes visuales, análisis de documentos con imágenes y agentes de código multimodal.

Con unos 27.850 millones de parámetros en los pesos completos, este release ofrece cuantizaciones K-quant estándar de llama.cpp (Q4_K_M y Q3_K_XL entre las documentadas) que caben en GPUs de consumo de 16 GB y 24 GB respectivamente. Según la model card, la cuantización Q4_K_M obtiene una KLD WT2 de 0,01137 y un top-1 del 95,82 % en WT2, mientras que la Q3_K_XL requiere 14,07 GB y mantiene un top-1 del 93,70 % en WT2 y 96,58 % en chat.

El release es relevante ahora porque combina soporte de visión y vídeo mediante ficheros mmproj con compatibilidad total con llama.cpp, LM Studio y Ollama, sin kernels personalizados, y se publica bajo licencia Apache 2.0, lo que facilita su integración en entornos de producción y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no detallada en la informacion) |
| Parametros totales | 27.854.794.240 (aprox. 27,85 B; denominado comercialmente 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF K-quant (Q4_K_M, Q3_K_XL, entre otras del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con ficheros mmproj para vision/video |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tamano del repo | 87,4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, mas alla de su naturaleza multimodal image-text-to-text con soporte de imagen y vídeo a traves de ficheros mmproj. El release de Numaro no modifica la arquitectura: son cuantizaciones GGUF estándar de un solo fichero, sin kernels personalizados ni forks del motor, compatibles con llama.cpp, LM Studio y cualquier runner GGUF. Tampoco se informa del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal del release reside en el esquema de cuantizacion NumaroQ, que segun los datos de la model card reduce la perdida de fidelidad frente a cuantizaciones comparables de Unsloth. En la tabla de benchmarks comparativos, NumaroQ-Q4_K_M (17,38 GB) logra una KLD WT2 de 0,01137 frente a 0,03428 de Unsloth UD-Q3_K_XL (14,12 GB), y un top-1 de 95,82 % / 97,93 % / 97,59 % (WT2 / Code / Chat) frente a 93,09 % / 96,93 % / 95,59 %. NumaroQ-Q3_K_XL (14,07 GB) mejora la KLD de Unsloth UD-IQ3_M (13,35 GB) en WT2 (0,02696 frente a 0,04409), en OOD Code (0,01505 frente a 0,02287) y en OOD Chat (0,01266 frente a 0,02613).

## Capacidades

- Generacion de texto conversacional multi-turno (tag "conversational").
- Comprension de imagen y texto (pipeline image-text-to-text).
- Soporte de video segun la model card ("full image and video support via the bundled mmproj files").
- Capacidades de programacion (tag "coding"), evaluadas en el benchmark como OOD Code.
- Compatibilidad con llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints estandar (tag "endpoints_compatible").
- Tool calling y function calling: no disponible en la informacion.
- Agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Thinking mode, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Asistentes visuales conversacionales: el modelo procesa imagen y texto en un mismo pipeline y mantiene conversaciones multi-turno, por lo que puede desplegarse como chatbot que responde preguntas sobre imagenes subidas por el usuario en LM Studio o llama.cpp.
- Analisis de documentos con imagenes escaneadas: con los ficheros mmproj, puede extraer e interpretar contenido de capturas, recibos o diagramas y generar resumenes textuales.
- Generacion y revision de codigo asistida por capturas de pantalla: al combinar la tag "coding" con vision, se puede usar para transcribir o corregir codigo mostrado en imagenes, o para revisar errores en capturas de consola.
- Procesamiento de video para etiquetado y descripcion: segun la model card, soporta video mediante mmproj, lo que permite generar descripciones o resumenes de clips.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion Q3_K_XL (14,07 GB) cabe en GPUs de 16 GB y la Q4_K_M (17,38 GB) en GPUs de 24 GB, permitiendo inferencia local sin infraestructura cloud.
- Integracion en pipelines de accesibilidad: generar descripciones textuales de imagenes para usuarios con discapacidad visual mediante un runner GGUF ligero.
- Evaluacion comparativa de cuantizaciones para investigacion: el release incluye metricas KLD y top-1 frente a alternativas, lo que sirve como referencia para estudiar el impacto de la cuantizacion en modelos multimodales.

## Benchmarks y rendimiento

La model card publica una comparativa de calidad de cuantizacion (KLD y top-1) y velocidad de inferencia entre las cuantizaciones NumaroQ y las de Unsloth. No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Release | Tamano | WT2 KLD | OOD Code KLD | OOD Chat KLD | Top-1 (WT2 / Code / Chat) | Velocidad (pp512 / tg128) |
|---|---|---|---|---|---|---|
| NumaroQ-Q4_K_M | 17,38 GB | 0,01137 | 0,00674 | 0,00826 | 95,82 % / 97,93 % / 97,59 % | 4.758 / 75,2 t/s |
| Unsloth UD-Q3_K_XL | 14,12 GB | 0,03428 | 0,01679 | 0,02206 | 93,09 % / 96,93 % / 95,59 % | 4.451 / 89,5 t/s |
| NumaroQ-Q3_K_XL | 14,07 GB | 0,02696 | 0,01505 | 0,01266 | 93,70 % / 97,16 % / 96,58 % | 5.096 / 90,1 t/s |
| Unsloth UD-IQ3_M | 13,35 GB | 0,04409 | 0,02287 | 0,02613 | no disponible en el extracto | no disponible en el extracto |

Nota: las cifras de velocidad dependen del hardware de la medicion, que no se especifica en la model card.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 17,38 GB en disco, por lo que requiere al menos 24 GB de VRAM para inferencia holgada; Q3_K_XL ocupa 14,07 GB y se recomienda para GPUs de 16 GB (segun la propia model card, "Rec. 16 GB").
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M; RTX 4080 (16 GB) o similar para Q3_K_XL; para despliegue en servidor, A100 o H100 con margen amplio para contexto largo y ficheros mmproj adicionales.
- Cabe en GPU de consumo: si, en RTX 4090 con la cuantizacion Q4_K_M y en GPUs de 16 GB con la Q3_K_XL.
- Opciones de despliegue: llama.cpp (upstream, sin kernels personalizados), LM Studio, Ollama, y runners compatibles con GGUF; los endpoints estan marcados como compatibles.
- Latencia y throughput estimados: segun la model card, Q4_K_M alcanza 4.758 t/s en prompt processing (pp512) y 75,2 t/s en generacion (tg128); Q3_K_XL alcanza 5.096 t/s en pp512 y 90,1 t/s en tg128. El hardware de la medicion no esta especificado.
- Advertencia: hay que anadir a la VRAM el espacio de los ficheros mmproj al procesar imagen o video, por lo que los margenes deben ser mayores que el tamano de los pesos GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cuantizacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NumaroQ-Q4_K_M (este release) | 27,85 B | no disponible | KLD WT2 0,01137; top-1 95,82 % | Apache 2.0 | Hugging Face |
| NumaroQ-Q3_K_XL (este release) | 27,85 B | no disponible | KLD WT2 0,02696; top-1 93,70 % | Apache 2.0 | Hugging Face |
| Unsloth UD-Q3_K_XL | no disponible | no disponible | KLD WT2 0,03428; top-1 93,09 % | no disponible | no disponible |
| Unsloth UD-IQ3_M | no disponible | no disponible | KLD WT2 0,04409 | no disponible | no disponible |

La comparativa disponible se limita a las cuantizaciones de Unsloth del mismo modelo base; no se proporcionan datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos de 27,85 B; la model card no reporta evaluaciones de veracidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion; no se debe asumir soporte multilingue amplio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion del modelo base meta-models/Muse-Glimmer-1.5-30B.
- Caveat para produccion: los benchmarks publicados miden calidad de cuantizacion frente a Unsloth, no rendimiento en tareas reales; faltan evaluaciones estandar como MMLU o HumanEval.
- El uso de imagen y video requiere los ficheros mmproj empaquetados y memoria adicional; el repo completo ocupa 87,4 GB, por lo que conviene descargar solo la cuantizacion necesaria.
- Las cifras de velocidad no especifican el hardware de medida, por lo que no son directamente transferibles a otros equipos.
- El modelo se denomina comercialmente 30B pero tiene 27,85 B parametros reales; hay que ajustar las estimaciones de memoria a la baja.

## Enlaces

- Hugging Face: https://huggingface.co/Numaro/Muse-Glimmer-1.5-30B-NumaroQ-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Web del autor: https://numaro.tech
