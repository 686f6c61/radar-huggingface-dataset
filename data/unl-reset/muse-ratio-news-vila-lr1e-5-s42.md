# unl-reset/muse-ratio-news-vila-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-vila-lr1e-5-s42` es un checkpoint experimental de tipo "merged" (pesos fusionados) derivado de `muse-bench/MUSE-news_target`, un modelo de la familia Llama con 6.738.415.616 parámetros. Lo publica el usuario `unl-reset` como parte de los experimentos del benchmark MUSE-News, orientado a evaluar técnicas de *machine unlearning* (borrado selectivo de conocimiento) sobre modelos de lenguaje.

El modelo no es un asistente generalista ni un lanzamiento de producción: es un artefacto de investigación pensado para reproducir un ajuste concreto (learning rate 1e-5, 1 epoch, semilla 42) sobre el modelo base y medir su comportamiento en el benchmark MUSE-News. La model card indica explícitamente que se seleccionó de forma retrospectiva sobre el benchmark, que no existe un split de validación independiente y que no se garantiza el borrado de ningún dato específico.

Su relevancia es metodológica: permite a investigadores en unlearning comparar checkpoints con distintos hiperparámetros y ratios de retención dentro del mismo marco experimental, siempre que se acepten sus limitaciones de evaluación y su licencia Llama 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de `muse-bench/MUSE-news_target`); detalles internos no disponibles |
| Parametros totales | 6.738.415.616 (~6,74 mil millones) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un *merge* independiente ("standalone merged checkpoint") obtenido a partir del modelo base `muse-bench/MUSE-news_target`, que a su vez pertenece a la familia Llama (etiqueta `llama` en el Hub, 6,74 mil millones de parámetros, compatible con `transformers` y `text-generation-inference`). No se dispone de información sobre la arquitectura interna concreta (número de capas, dimensiones, mecanismo de atención) más allá de lo que implica la familia Llama.

El entrenamiento descrito en la model card es mínimo: ajuste sobre el dataset `muse-bench/MUSE-News` con learning rate 1e-5 durante 1 epoch, semilla 42, y fusión posterior de pesos. La model card señala que se cumple el umbral de retención (*retain threshold satisfied: True*) y que la selección fue retrospectiva sobre el benchmark, sin split de validación independiente. No se documentan datos de RLHF, DPO, número de tokens de entrenamiento ni composición del dataset más allá de su nombre.

## Capacidades

- Generación de texto autoregresiva en el marco de la familia Llama.
- Evaluación de *machine unlearning* sobre el benchmark MUSE-News (objetivo principal del checkpoint).
- Integración con `transformers` y con `text-generation-inference` (endpoints compatibles según las etiquetas del Hub).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de unlearning: cargar el checkpoint con `transformers` y ejecutar el protocolo de evaluación de MUSE-News para verificar el umbral de retención y el comportamiento del modelo tras el ajuste.
- Comparación de hiperparámetros: usar este checkpoint (lr=1e-5, semilla 42) junto con otros checkpoints de `unl-reset` para aislar el efecto del learning rate y la semilla en las métricas del benchmark.
- Estudio de degradación de capacidades: medir cómo un ajuste de 1 epoch sobre MUSE-News afecta a tareas generales de generación de texto respecto al modelo base `muse-bench/MUSE-news_target`.
- Investigación metodológica sobre evaluación retrospectiva: analizar el sesgo de seleccionar checkpoints sobre el propio benchmark sin split independiente, usando este modelo como caso de estudio.
- Referencia para pipelines de fusión de pesos: validar flujos de *merge* de checkpoints en entornos con `text-generation-inference` y comprobar la compatibilidad de los safetensors resultantes.
- Base para experimentos de cuantización: servir de punto de partida para generar versiones cuantizadas (GGUF, AWQ) y estudiar el impacto de la cuantización en las métricas de retención, dado que el repo publica pesos en safetensors de 13,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara que el umbral de retención se cumple (`Retain threshold satisfied: True`) y que la selección fue retrospectiva sobre el benchmark MUSE-News, sin valores numéricos ni comparaciones públicas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 13,5 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 16-24 GB de VRAM.
- VRAM estimada con cuantización de 8 bits: en torno a 7-8 GB; con 4 bits, en torno a 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue con vLLM/TGI; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Compatibilidad con GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16; en GPUs de 8-12 GB solo mediante cuantización.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` presente), vLLM y llama.cpp/Ollama tras conversión a GGUF (no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-vila-lr1e-5-s42` | 6,74 B | no disponible | sin benchmarks publicados (umbral de retención cumplido) | llama2 | Hugging Face (0 descargas, 0 likes) |
| `muse-bench/MUSE-news_target` (modelo base) | no disponible en la informacion | no disponible | referencia del benchmark MUSE-News | no disponible | Hugging Face |
| Llama 2 7B (familia de referencia) | ~6,74 B | 4.096 tokens (referencia de familia) | benchmarks públicos de Llama 2 | llama2 | Hugging Face / Meta |

La comparación directa con modelos generalistas no es significativa: este checkpoint está optimizado para una tarea de evaluación de unlearning, no para rendimiento general.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es experimental y no garantiza el borrado de ningún dato específico.
- Selección retrospectiva sobre el benchmark y ausencia de split de validación independiente: las métricas pueden estar sesgadas y no son extrapolables.
- Licencia Llama 2: restricciones de uso comercial y obligaciones de atribución según los términos de Meta; revisar antes de cualquier despliegue.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingües.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un ajuste de 1 epoch sobre un dataset específico, el comportamiento fuera de dominio es incierto.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.
- No se publican cuantizaciones ni recetas de despliegue; el uso en producción requeriría validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-vila-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Benchmark MUSE: https://huggingface.co/muse-bench
