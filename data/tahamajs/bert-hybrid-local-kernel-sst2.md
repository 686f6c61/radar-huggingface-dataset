# tahamajs/bert-hybrid-local-kernel-sst2

## Resumen

`tahamajs/bert-hybrid-local-kernel-sst2` es un checkpoint de BERT-Base (110 M de parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `hybrid_local_kernel` de la librería NeuralOps. El autor es Taha Majlesi (tahamajs), y el modelo está orientado a clasificación de sentimiento binaria sobre la tarea SST-2 del benchmark GLUE. Su relevancia radica en que demuestra empíricamente que es posible reemplazar la atención cuadrática por una variante subcuadrática (complejidad efectiva O(N) u O(N log N)) y recuperar gran parte del rendimiento mediante destilación de conocimiento, con un coste de entrenamiento muy bajo.

El modelo no se distribuye como un checkpoint completo, sino como un conjunto modular de pesos de atención y cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB). Los pesos congelados del BERT base se inicializan en tiempo de carga desde `bert-base-uncased` mediante un shim de código remoto (`modeling_neuralops_bert.py`). El entrenamiento se realizó con el protocolo de destilación por representaciones en caché de NeuralOps, sin asignar VRAM al profesor, sobre una única RTX 3090 de 24 GB.

El resultado principal es una accuracy de 80,85 % en el split de validación de SST-2, frente al 91,63 % del profesor original y al 51,03 % del estudiante antes de destilación. Es, por tanto, un artefacto de investigación sobre eficiencia atencional más que un modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `hybrid_local_kernel` (subcuadrática) en las 12 capas |
| Parámetros totales | 110 M (BERT-Base); se distribuyen solo los pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura parte de BERT-Base (`google-bert/bert-base-uncased`), un transformer encoder de 12 capas y 110 M de parámetros, pero reemplaza la atención multi-cabeza softmax estándar por el mecanismo `hybrid_local_kernel`, que combina atención local con una aproximación por kernel para lograr una complejidad operativa efectiva de O(N) u O(N log N) en lugar de O(N²). Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parámetros de atención y la cabeza de clasificación de la tarea.

El entrenamiento sigue el protocolo de destilación en dos etapas de NeuralOps: primero una alineación de subespacio oculto (Stage 1) y después una combinación de KL sobre logits y entropía cruzada de la tarea (Stage 2). El profesor se cachea offline, de modo que no ocupa VRAM durante el entrenamiento. Los datos son el split de entrenamiento de SST-2 (GLUE). La ejecución física se realizó en una NVIDIA GeForce RTX 3090 (24 GB), con una duración de 53,2 s, 173 pasos de optimización, un throughput efectivo de 26 642,3 tokens/s y un pico de VRAM de 10 983 MB.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) sobre texto en inglés, específicamente en el dominio de reseñas de SST-2.
- Clasificación de secuencias cortas en inglés con la cabeza de clasificación incluida.
- Inferencia con atención subcuadrática, lo que en teoría reduce el coste computacional en secuencias largas respecto a BERT estándar.
- Carga modular: reconstruye el modelo base desde `bert-base-uncased` y aplica los pesos de atención destilados en tiempo de carga.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible (solo inglés).
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o críticas: el modelo está entrenado y evaluado exactamente en SST-2, por lo que es directamente aplicable a frases cortas de opinión en inglés con una accuracy esperada de ~80,85 % en validación.
- Filtrado de comentarios en pipelines de moderación: puede usarse como clasificador binario rápido para separar tono positivo y negativo antes de un análisis más profundo, con un coste de inferencia muy bajo al ser un modelo de 110 M.
- Investigación en atención eficiente: sirve como checkpoint de referencia para comparar `hybrid_local_kernel` frente a atención softmax estándar en tareas GLUE, con métricas reproducibles publicadas.
- Destilación de conocimiento: el protocolo y los pesos permiten reproducir el experimento de destilación con profesor cacheado en una sola GPU consumer, útil para estudiar técnicas de KD.
- Prototipado de clasificadores BERT con atención subcuadrática: al cargar solo ~55 MB de pesos de atención, es un punto de partida ligero para experimentar con variantes de atención en BERT.
- Benchmarking de latencia y memoria: permite medir el impacto real de sustituir atención cuadrática por `hybrid_local_kernel` en un encoder de 110 M sobre secuencias de distinta longitud.
- Docencia y demostraciones: ejemplo compacto de cómo modularizar pesos de atención y reconstruir un modelo desde un shim de código remoto.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,03 % | 80,85 % | +29,82 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,4659 | Convergida |

Telemetría de entrenamiento (RTX 3090, 24 GB):

| Métrica | Valor |
|---|---|
| Duración del entrenamiento | 53,2 s |
| Pasos de optimización | 173 |
| Throughput efectivo | 26 642,3 tokens/s |
| Pico de VRAM | 10 983 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110 M de parámetros), más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- Pesos descargados: ~55 MB (solo atención y cabeza de clasificación en FP16); el BERT base congelado se descarga aparte (~450 MB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento original se realizó en una RTX 3090 de 24 GB con un pico de 10 983 MB.
- Cabe en GPU consumer: sí, en cualquier modelo con suficiente VRAM para BERT-Base (GTX 1660, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, o la API `neuralops.hub` (`load_surgeried_model`, `load_pretrained_bert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo requiere código remoto y no es generativo).
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (26 642,3 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hybrid-local-kernel-sst2` | 110 M (atención subcuadrática) | No disponible | 80,85 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| BERT-Base fine-tuned en SST-2 (típico) | 110 M | 512 tokens | ~92-93 % (valores habituales en la literatura) | Apache 2.0 | Amplia disponibilidad |

La comparativa se limita a BERT-Base y sus variantes fine-tuned porque la información disponible no incluye otros modelos de atención subcuadrática evaluados en SST-2 con los que contrastar directamente.

## Limitaciones y advertencias

- Rendimiento inferior al profesor: 80,85 % frente a 91,63 % en SST-2; una caída de casi 11 puntos de accuracy respecto a BERT-Base fine-tuned.
- Entropía cruzada de validación más alta (0,4659 frente a 0,2428), lo que indica peor calibración de las probabilidades.
- Entrenado exclusivamente en SST-2 en inglés; no se ha evaluado en otras tareas GLUE ni en otros dominios o idiomas.
- Solo inglés; sin capacidades multilingües.
- No es un modelo generativo: no sirve para generación de texto, código, matemáticas ni razonamiento.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica un riesgo de seguridad en entornos de producción.
- Depende de la librería NeuralOps y de la reconstrucción del modelo base desde `bert-base-uncased`; no es un checkpoint autocontenido.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2.
- Sesgos: no se documentan análisis de sesgo; al derivar de BERT-Base hereda los sesgos de su corpus de preentrenamiento.
- Licencia MIT, permisiva para uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0 y debe respetarse por separado.
- Longitud de contexto no documentada; no se especifica si mantiene los 512 tokens de BERT-Base.
- Modelo de investigación con 93 descargas y 0 likes; sin validación comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-hybrid-local-kernel-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
