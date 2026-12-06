# Shiftedx/MiniCPM-V-4.7-35B-A3B-Attention8-BF16Recurrence-MLX-MTPLX

## Resumen

MiniCPM-V-4.7-35B-A3B-Attention8-BF16Recurrence-MLX-MTPLX es una conversión cuantizada en formato MLX del modelo multimodal MiniCPM-V 4.7 35B-A3B, publicado originalmente por OpenBMB. La desarrolla el usuario Shiftedx y está pensada para ejecución local en hardware Apple Silicon mediante la librería MLX. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de imagen, vídeo y texto, y esta conversión aplica una mezcla de cuantización afín de 8 y 4 bits para reducir el peso a 22,17 GiB manteniendo las proyecciones recurrentes y los tensores de visión en BF16.

El interés de esta ficha radica en que demuestra una ruta práctica para desplegar un modelo multimodal de 35.212.875.824 parámetros totales en un equipo de consumo con 64 GiB de memoria unificada, como un MacBook Pro con M4 Max. La conversión incluye un runtime propio (MTPLX) con decodificación especulativa mediante un draft model separado (DSpark) y un modo autoregresivo nativo, y publica mediciones de rendimiento y fidelidad frente a los pesos BF16 originales.

La licencia declarada es Apache-2.0, heredada del modelo base, lo que facilita el uso comercial. No obstante, conviene señalar que se trata de una conversión de terceros, no oficial, con 86 descargas y 1 like en el momento de la consulta, y que parte de su comportamiento (benchmarks, fidelidad) está documentado únicamente por el autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con proyecciones recurrentes; conversión MLX con cuantización mixta afín |
| Parametros totales | 35.212.875.824 (35,2 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible (el autor evalúa ventanas de hasta 131.072 tokens, pero no declara el máximo oficial) |
| Tipos de cuantizacion | Mixta: 8 bits en atención, routers, embedding/head y los ocho MLP compartidos finales; 4 bits en expertos enrutados y MLP compartidos anteriores; BF16 en 60 proyecciones recurrentes de entrada y 453 tensores de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 23,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo MoE con atención y capas recurrentes, orientado a entrada image-text-to-text. Esta conversión concreta no reentrena ni modifica la arquitectura: aplica una cuantización afín mixta sobre los pesos BF16 del publicador (commit 355f97c3). La atención, los routers, el embedding/head y los ocho MLP compartidos finales se guardan en 8 bits; los expertos enrutados y los MLP compartidos anteriores, en 4 bits; y se preservan en BF16 las 60 proyecciones recurrentes de entrada y los 453 tensores de visión. El checkpoint no contiene capas MTP nativas (cero), por lo que la decodificación especulativa se delega a un draft model externo.

El autor documenta una fidelidad media de KL de 0,000834 nats frente a los pesos BF16 en 11 casos con teacher forcing, lo que indica que la pérdida por cuantización es pequeña en esas pruebas. El runtime MTPLX 2.12.2 (parcheado) soporta dos motores: DSpark, con decodificación especulativa por bloques de tamaño 8, y mtplx-ar, autoregresivo puro sobre el modelo objetivo. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en modalidad image-text-to-text.
- Comprensión de imágenes: el endpoint HTTP del runtime acepta imágenes y el autor reporta 10/10 en pruebas de imágenes vía SDK, AR y DSpark.
- Comprensión de vídeo: se ofrece un script dedicado (`runtime/video_example.py`) y el autor reporta 2/2 en pruebas de vídeo.
- Soporte de tool calling: el autor reporta 6/6 en la categoría Tools de su benchmark.
- Comportamiento agéntico multi-paso: 2/2 en la categoría Agentic.
- Modo thinking desactivable: las pruebas se realizaron con thinking off.
- Decodificación especulativa con draft model DSpark (bloques de 8) y modo autoregresivo nativo.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Asistente multimodal local en Apple Silicon: desplegar el modelo con el runtime MTPLX en un Mac con 64 GiB de memoria unificada para conversaciones con imagen y texto sin depender de la nube, gracias al peso de 22,17 GiB y al soporte MLX.
- Análisis de documentos escaneados o capturas: enviar imágenes al endpoint HTTP del runtime para extraer y razonar sobre su contenido, aprovechando los tensores de visión preservados en BF16.
- Procesamiento de vídeo puntual: usar el script de vídeo incluido para resumir o describir clips cortos, con la cautela de que las ventanas largas de contexto no superaron las pruebas del autor.
- Automatización con herramientas: integrar el tool calling (6/6 en el benchmark del autor) en flujos que requieran consultar APIs o ejecutar funciones desde un asistente local.
- Prototipado de agentes multi-paso: emplear la categoría Agentic validada por el autor para construir pipelines que encadenen razonamiento y acciones, con decodificación DSpark para reducir latencia.
- Evaluación de cuantización en investigación: comparar la fidelidad KL (0,000834 nats) y el rendimiento de esta conversión mixta 8/4 bits frente a los pesos BF16 para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Generación de código y lógica en local: el autor reporta 3/3 en ejecución de código y 8/10 en código y lógica duros con presupuestos de salida ampliados, útil para asistentes de programación en el dispositivo.

## Benchmarks y rendimiento

Resultados publicados por el autor con Shiftedx Bench v0.5.1 sobre M4 Max (64 GiB), MTPLX 2.12.2, thinking off y precisión KV original:

| Categoría | Resultado |
|---|---|
| Quality | 5/10 |
| Tools | 6/6 |
| Agentic | 2/2 |
| Vision | 4/4 |
| Long context | 10/15 |

| Tokens de prompt | 4.096 | 16.384 | 65.536 | 131.072 |
|---|---:|---:|---:|---:|
| Casos de contexto superados | 3/3 | 7/10 | 0/1 | 0/1 |

| Comprobación local | Resultado |
|---|---|
| Fidelidad a BF16 (11 casos teacher-forced) | KL media 0,000834 nats |
| Ejecución de código / código y lógica duros | 3/3 · 8/10 con presupuestos ampliados |
| Imágenes / vídeo vía SDK, AR y DSpark | 10/10 · 2/2 |
| DSpark en caliente, 3 cargas × 3 repeticiones, 128 tokens de salida | Mediana 191,80 tok/s generación · 110,16 tok/s extremo a extremo |
| Microbenchmark AR nativo | Mediana 73,66 tok/s |
| Prefill AR nativo a 32.755 tokens | 1.253 tok/s · 24,62 GiB de asignación MLX máxima |

El autor indica que las dos pruebas centinela de contexto largo devolvieron respuestas incorrectas, aunque una prueba de recuperación AR nativa independiente pasó a 8.185 y 32.755 tokens de prompt. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el repo ocupa 23,8 GB y el autor midió una asignación MLX máxima de 24,62 GiB durante el prefill a 32.755 tokens; se recomienda un equipo con al menos 32 GiB de memoria unificada y, para contexto largo, 64 GiB.
- Hardware validado: Apple Silicon; el autor ejecutó las pruebas en un M4 Max con 64 GiB.
- GPU NVIDIA: no disponible; el formato MLX está orientado a Apple Silicon y no se documenta soporte CUDA.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA o AMD; en Apple Silicon cabe en configuraciones de gama alta con memoria unificada suficiente.
- Despliegue: runtime MTPLX propio (motores `dspark` y `mtplx-ar`), con servidor HTTP que acepta imágenes y script de vídeo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 191,80 tok/s de generación con DSpark en caliente y 73,66 tok/s en AR nativo; prefill de 1.253 tok/s a 32.755 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta conversión (Shiftedx) | 35,2 mil millones | no disponible (evaluado hasta 131.072) | Quality 5/10; Tools 6/6; 191,80 tok/s con DSpark en M4 Max | Apache-2.0 | MLX, Apple Silicon |
| openbmb/MiniCPM-V-4.7-35B-A3B (base) | 35,2 mil millones | no disponible | Pesos BF16 de referencia; fidelidad KL 0,000834 nats respecto a esta conversión | Apache-2.0 | safetensors BF16, multiplataforma |
| openbmb/MiniCPM-V-4.7-35B-A3B-DSpark (draft) | no disponible | no disponible | Modelo borrador para decodificación especulativa | Apache-2.0 | safetensors |

No se dispone de datos de benchmarks estándar ni de otras conversiones comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión de terceros no oficial: los benchmarks, la fidelidad y el rendimiento están documentados únicamente por el autor (Shiftedx), no por OpenBMB; conviene validarlos de forma independiente antes de producción.
- Contexto largo: las dos pruebas centinela a 65.536 y 131.072 tokens devolvieron respuestas incorrectas, por lo que no se recomienda fiarse de ventanas muy largas sin verificación propia.
- Calidad general moderada en el benchmark del autor (5/10 en Quality), lo que sugiere limitaciones en tareas de razonamiento abierto.
- La cuantización mixta 8/4 bits introduce una desviación medible (KL 0,000834 nats) respecto a BF16; en tareas sensibles a precisión puede ser preferible el modelo base.
- El checkpoint no incluye capas MTP nativas; la decodificación especulativa depende de un draft model externo que debe descargarse por separado.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no hay ruta documentada para CUDA.
- Licencia Apache-2.0 heredada del modelo base; el código del runtime incluye componentes con licencias MIT y Apache-2.0 que deben respetarse según el fichero NOTICE.
- Riesgo de alucinación y sesgos del modelo base: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/MiniCPM-V-4.7-35B-A3B-Attention8-BF16Recurrence-MLX-MTPLX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Pesos BF16 de referencia (commit): https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B/tree/355f97c3da689a4ff51ab3b84acf2be58ead1b94
- Draft model DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark/tree/5facb75c251ffd524524a544c1f5fd97ba0d6c5c
- Pesos de la conversión usados en benchmarks (commit): https://huggingface.co/Shiftedx/MiniCPM-V-4.7-35B-A3B-Attention8-BF16Recurrence-MLX-MTPLX/tree/5ec49aa0f69e263e41d29ca0c64c4535c83d91ba
- Dataset de benchmarks del autor: https://huggingface.co/datasets/Shiftedx/shiftedx-bench/tree/9a43027a84dc4a4a283220f58314b5768245ec58
