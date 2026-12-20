# root4k/Muse-Glimmer-1.5-30B-oQ4e-BF16-vision

## Resumen

Muse-Glimmer-1.5-30B-oQ4e-BF16-vision es una conversión independiente a formato MLX del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario root4k para su uso con oMLX en Apple Silicon. El modelo base es un modelo de imagen-a-texto (image-text-to-text) de 30.000 millones de parámetros, y esta conversión aplica cuantización mixta oQ4e (4, 5 y 6 bits) al modelo de lenguaje mientras mantiene la torre de visión, el adaptador y el proyector en BF16 original.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 30B en hardware Apple Silicon con un peso total de 20,56 GB, algo imposible con los pesos BF16 completos. No se realizó ningún ajuste fino: los pesos de visión se verificaron byte a byte contra la revisión fijada de Meta, y el repositorio conserva la licencia Apache 2.0 y la política de uso originales.

Se trata de una conversión no oficial de Meta, orientada a desarrolladores que necesitan inferencia local multimodal en Mac con chip M-series, y no de un modelo nuevo con entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo transformer; detalles de arquitectura no especificados en la información proporcionada) |
| Parametros totales | 30B (según el nombre del modelo base; recuento de parámetros no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card indica que la longitud máxima de contexto no se probó en esta conversión) |
| Tipos de cuantizacion | oQ4e mejorado: pesos MLX afines mixtos de 4, 5 y 6 bits, grupo base de 64; torre de visión, adaptador y proyector en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cinco shards, 20,56 GB), más tokenizer y ficheros de procesador |

Datos adicionales de la conversión: cuantizador oMLX 0.8.7, checkpoint fuente Meta BF16 (revisión `4bc2b405`), pesos obtenidos del espejo de Unsloth (`a3695f98`) con verificación SHA-256 de cada shard contra la revisión fijada de Meta. Los 809 tensores de visión se verificaron byte a byte.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal de imagen-a-texto. Esta conversión no implica entrenamiento ni ajuste fino: es una cuantización del checkpoint BF16 de Meta mediante oMLX 0.8.7 con el esquema oQ4e mejorado, que asigna precisión mixta (4, 5 y 6 bits) a los pesos del modelo de lenguaje y calibra con el corpus multilingüe de código integrado en la herramienta. La torre de visión, el adaptador y el proyector conservan sus pesos BF16 originales sin modificar.

Como innovación técnica destacable, el repositorio documenta el soporte opcional de DFlash2, un mecanismo de decodificación especulativa que requiere descargar por separado el modelo asistente BF16 de Meta (`Muse-Glimmer-1.5-30B-assistant`). En la configuración probada, el asistente se cuantiza a 4 bits en tiempo de carga (grupo de 64, verificación adaptativa), y oMLX mantiene el checkpoint BF16 en disco sin cambios. El informe de calibración está en `oq_imatrix_report.json`.

## Capacidades

- Generación de texto y reconocimiento de imágenes: el pipeline es image-text-to-text y acepta entrada de texto e imagen.
- Razonamiento configurable: soporta el parámetro `reasoning_effort: high` para tareas de programación complejas, con etiquetas think internas que consumen tokens de salida.
- Generación de código: verificado en tareas de programación con pruebas automáticas (7/7 en dos tareas de ejemplo).
- Decodificación especulativa opcional mediante DFlash2 con el modelo asistente de Meta.
- Muestreo recomendado por Meta: `temperature: 1.0`, `top_p: 0.95`, `top_k: 64`.
- Capacidades multilingües: no disponibles (el calibrador usa un corpus multilingüe de código, pero no se documentan los idiomas soportados).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Vídeo: no probado en esta conversión.

## Casos de uso

- Inferencia multimodal local en Mac: ejecutar un modelo de 30B con entrada de imagen y texto en un Mac Studio M4 Max de 128 GB mediante oMLX, sin depender de la nube. La conversión reduce el peso a 20,56 GB, lo que lo hace viable en memoria unificada de Apple Silicon.
- Asistencia de programación con razonamiento: usar `reasoning_effort: high` para tareas de código complejas (planes de dependencias, algoritmos, refactorizaciones), dejando suficientes tokens de salida para el razonamiento y la respuesta final. Las pruebas del autor muestran 7/7 en tests de código en dos tareas.
- Reconocimiento de imágenes en flujos de trabajo documentales: el modelo acepta imágenes y texto, y la torre de visión se conserva en BF16 sin pérdida de precisión respecto al original, lo que lo hace adecuado para tareas de descripción o extracción de información de imágenes.
- Prototipado de aplicaciones de visión y lenguaje en local: desarrolladores que quieran validar pipelines image-text-to-text en Apple Silicon antes de desplegar en infraestructura GPU, aprovechando la licencia Apache 2.0.
- Servicio local con decodificación acelerada: habilitar DFlash2 con el asistente de Meta cuantizado a 4 bits para reducir la latencia de decodificación; el autor midió entre 50 y 55 tokens por segundo en tareas de código.
- Evaluación comparativa de cuantizaciones: usar este repositorio como referencia para medir el impacto de oQ4e frente a BF16 en tareas de visión y código, dado que los tensores de visión se verificaron byte a byte y el modelo de lenguaje usa precisión mixta documentada.
- Integración en herramientas de desarrollo para macOS: servir el modelo con `omlx serve --model-dir ./models` y consumirlo desde aplicaciones locales que requieran entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo documenta mediciones locales de latencia y velocidad de decodificación en un Mac Studio M4 Max de 128 GB con oMLX 0.8.7, sin aciertos de caché de prefijo y con el asistente BF16 cuantizado a 4 bits en carga:

| Tarea | Tiempo total | Velocidad de decodificación | Tokens de borrador aceptados | Tests de código |
|---|---:|---:|---:|---:|
| Merge closed intervals | 27,1 s | 55,1 tok/s | 86,5 % | 7/7 |
| Dependency build plan | 39,9 s | 50,2 tok/s | 86,4 % | 7/7 |

El propio autor advierte de que son mediciones locales y no un benchmark exhaustivo de calidad; la latencia extremo a extremo varía con el prompt, el contexto y el número de tokens de razonamiento.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 20,56 GB en disco; en Apple Silicon la memoria unificada debe cubrir los pesos más la caché KV y el contexto, por lo que se recomienda al menos 32 GB y, para contexto largo o el asistente DFlash2, 64-128 GB.
- Hardware verificado: Mac Studio M4 Max con 128 GB de memoria unificada, con oMLX 0.8.7 nativo.
- GPU NVIDIA: no aplicable; el formato MLX está orientado a Apple Silicon y no se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se proporcionan datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX (librería `mlx`, comando `omlx serve --model-dir ./models`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 50,2-55,1 tok/s de decodificación con DFlash2 activado y asistente cuantizado a 4 bits, según las mediciones del autor.
- Requisito adicional para DFlash2: descargar por separado el asistente BF16 de Meta (`Muse-Glimmer-1.5-30B-assistant`), que oMLX cuantiza a 4 bits en carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4e-BF16-vision (esta conversión) | 30B (no verificado) | No disponible | MLX safetensors, 20,56 GB | Apache 2.0 | Hugging Face, 118 descargas |
| meta-models/Muse-Glimmer-1.5-30B (original BF16) | 30B | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (modelo base oficial) |
| unsloth/Muse-Glimmer-1.5-30B (espejo) | 30B | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (espejo del original) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (asistente para DFlash2) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal de esta conversión frente al original es el formato MLX y la cuantización oQ4e, que reduce el peso a 20,56 GB para ejecución en Apple Silicon, a costa de una posible pérdida de precisión en el modelo de lenguaje no cuantificada en benchmarks públicos.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Meta; el autor es root4k y el repositorio contiene pesos modificados y metadatos de servicio.
- Calidad no evaluada con benchmarks: solo hay mediciones locales de dos tareas de código; no se ha medido el impacto de la cuantización oQ4e en visión, matemáticas, multilingüismo ni razonamiento general.
- Longitud máxima de contexto no probada en esta conversión, según la propia model card.
- Vídeo no probado.
- Idiomas soportados no documentados; el rendimiento multilingüe es desconocido.
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU convencional sin reconversión.
- DFlash2 requiere descargar el asistente por separado y consume memoria adicional; el autor no incluye el borrador en el repositorio.
- Riesgo de alucinación: no se documenta evaluación de fiabilidad; como cualquier modelo generativo, puede producir contenido incorrecto, especialmente en tareas de visión no verificadas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar la política de uso de Muse Glimmer incluida en el repositorio (`USAGE_POLICY.md`) y la model card original de Meta para usos previstos y limitaciones.
- El recuento de parámetros de 30B proviene del nombre del modelo y no está verificado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/root4k/Muse-Glimmer-1.5-30B-oQ4e-BF16-vision
- Modelo base oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión fijada del checkpoint fuente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Espejo de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B/tree/a3695f989bc94d62ae63c59293f28e53c0a186de
- Asistente para DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Ajustes de muestreo recomendados por Meta: https://dev.meta.ai/docs/muse-glimmer/settings
