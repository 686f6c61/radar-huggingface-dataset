# tahamajs/bert-rala-attention-sst2

## Resumen

`tahamajs/bert-rala-attention-sst2` es un checkpoint de BERT-Base (110 millones de parámetros, `bert-base-uncased`) en el que el autor, Taha Majlesi, ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `rala_attention` de su librería NeuralOps. El modelo se ha afinado y destilado para clasificación binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE, con un objetivo claro: demostrar que es posible reducir la complejidad operativa de la atención de O(N²) a un régimen subcuadrático (O(N) u O(N log N)) manteniendo una precisión razonable en una tarea de clasificación estándar.

La relevancia del checkpoint no está en su rendimiento absoluto —un 77,52 % de accuracy en SST-2 queda muy por debajo del 91,63 % del profesor BERT-Base original— sino en su planteamiento de ingeniería: serialización modular de solo los pesos de atención en FP16 (~55 MB), destilación con caché offline de representaciones del profesor (sin asignar VRAM al teacher durante el entrenamiento) y un protocolo reproducible ejecutado en una única RTX 3090. Es, por tanto, una pieza de investigación sobre eficiencia atencional más que un modelo listo para producción.

El repositorio se publicó en noviembre de 2026, tiene 88 descargas y ninguna interacción social, y se distribuye bajo licencia MIT. La información disponible sobre composición del dataset de entrenamiento, hiperparámetros completos y detalles del mecanismo `rala_attention` es limitada: la model card describe resultados y protocolo de destilación, pero no la formulación matemática de la atención ni el volumen de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `rala_attention` subcuadrática en las 12 capas |
| Parametros totales | 110 M (base BERT-Base) + cabeza de clasificación; el repo solo almacena pesos de atención y cabeza (~55 MB FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-Base estándar: 512 tokens; la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serialización modular attention-only) + código remoto `modeling_neuralops_bert.py` |
| Librería | `neuralops` (con `trust_remote_code=True` en Transformers) |
| Tarea | Clasificación de texto binaria (sentimiento, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` (congelado, se descarga aparte) |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` congelado y reemplaza la atención multi-cabeza estándar por `rala_attention`, un mecanismo de la Attention Zoo de NeuralOps que, según la model card, ofrece complejidad efectiva O(N) u O(N log N) frente a la O(N²) de la atención softmax cuadrática. La model card no detalla la formulación interna del mecanismo (si es lineal, con kernel aproximado, sparse o híbrido), por lo que ese dato queda como no disponible. Los pesos se serializan de forma modular: el repositorio solo contiene los parámetros de atención entrenados y la cabeza de clasificación en FP16 (~55 MB), y el código remoto reconstruye el modelo completo inicializando las capas congeladas desde `bert-base-uncased` en tiempo de carga. Esta decisión reduce el peso de descarga frente a los ~450 MB del BERT-Base completo.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, en dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits del profesor más entropía cruzada sobre la tarea. La destilación se hizo con caché offline de representaciones del profesor, de modo que este no ocupa VRAM durante el entrenamiento (pico de 8714 MB en una RTX 3090 de 24 GB). El proceso completo duró 49,3 segundos, con 211 pasos de optimización y un throughput efectivo de 35.035,4 tokens por segundo. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de la tarea SST-2 de GLUE.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos de una sola secuencia, con salida de logits vía `AutoModelForSequenceClassification`.
- Extracción de representaciones contextuales de BERT-Base a través de las capas con atención `rala_attention`, útil para tareas derivadas de sentence classification.
- Inferencia con complejidad atencional subcuadrática, lo que en teoría permite manejar secuencias largas con menor coste que la atención cuadrática (no se aportan mediciones concretas de escalado).
- Carga modular mediante `neuralops.hub.load_pretrained_bert` y `load_surgeried_model`, que reconstruyen el modelo aplicando solo los pesos de atención destilados.
- Compatibilidad con la API estándar de Transformers usando `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios en inglés: el modelo clasifica secuencias en positivo o negativo; su tamaño reducido (~55 MB de pesos descargables) lo hace adecuado para entornos con almacenamiento limitado, aunque su precisión del 77,52 % en SST-2 limita su uso a escenarios donde un baseline rápido es suficiente.
- Investigación sobre eficiencia atencional: sirve como punto de comparación reproducible para estudiar el impacto de sustituir atención cuadrática por mecanismos subcuadráticos en tareas GLUE, con protocolo de destilación documentado y hardware de referencia (RTX 3090).
- Prototipado de pipelines de clasificación con requisitos de latencia: al ejecutarse en una única GPU consumer y con pesos mínimos, puede integrarse en pruebas de concepto de moderación de contenido o filtrado de feedback antes de escalar a un modelo mayor.
- Docencia y experimentación con destilación de conocimiento: el protocolo de dos etapas con caché offline de representaciones del profesor es un ejemplo práctico de destilación sin asignar VRAM al teacher, replicable en un solo equipo.
- Benchmarking de la Attention Zoo de NeuralOps: permite evaluar el mecanismo `rala_attention` frente a otras variantes de la misma librería sobre la misma tarea y split de validación.
- Generación de features para clasificadores posteriores: las representaciones contextuales del encoder pueden alimentar modelos ligeros en tareas de NLP en inglés donde no se requiera el estado del arte.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria), según la model card:

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`rala_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 72,59 % | 77,52 % | +4,93 % |
| Cross-entropy de validación | 0,2428 | No calibrada | 0,5185 | Convergida |

Telemetría de entrenamiento (clúster Sharif HPC, RTX 3090 24 GB):

| Métrica | Valor |
|---|---|
| Duración del entrenamiento | 49,3 s |
| Pasos de optimización | 211 |
| Throughput efectivo | 35.035,4 tokens/s |
| VRAM pico | 8714 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el modelo completo (BERT-Base de 110 M de parámetros más cabeza) ocupa del orden de 220-250 MB de pesos; con activaciones y overhead de runtime, cabe holgadamente en cualquier GPU con 2 GB o más. Los pesos descargables son solo ~55 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) es sobrada; el propio autor entrenó y evaluó en una RTX 3090.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con soporte CUDA de los últimos años; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al requerir código remoto personalizado la integración con servidores de inferencia estándar no está garantizada.
- Latencia y throughput: no se publican mediciones de latencia de inferencia; solo se documenta el throughput de entrenamiento (35.035,4 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-rala-attention-sst2` | 110 M (base) + atención modular | No disponible | 77,52 % | MIT | Hugging Face, requiere `neuralops` y código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, Transformers estándar |
| `distilbert-base-uncased` | 66 M | 512 tokens | ~90-91 % (referencia pública habitual) | Apache 2.0 | Hugging Face, Transformers estándar |

La comparación con DistilBERT se ofrece como referencia de categoría (encoder destilado para clasificación), pero el dato de SST-2 de DistilBERT no proviene de la información proporcionada en esta ficha y debe verificarse en su model card original. En términos de eficiencia atencional, no se dispone de comparaciones directas con otros mecanismos subcuadráticos (Linformer, Performer, Longformer) en la información disponible.

## Limitaciones y advertencias

- Precisión notablemente inferior al profesor: 77,52 % frente a 91,63 % en SST-2, una brecha de más de 14 puntos que lo aleja del estado del arte para clasificación de sentimiento.
- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; no se documenta comportamiento multilingüe.
- Solo clasificación binaria de sentimiento: la cabeza está especializada en SST-2; no es un modelo generativo ni soporta instrucciones, tool calling ni agentes.
- Dependencia de código remoto: requiere `trust_remote_code=True` y la librería `neuralops`, lo que añade riesgo de seguridad y de mantenimiento a largo plazo en producción.
- Reconstrucción en carga: el repositorio no contiene los pesos completos del encoder; el shim descarga `bert-base-uncased` por separado, lo que introduce una dependencia externa y posibles fallos si el modelo base cambia o no está disponible.
- Documentación técnica incompleta: no se detalla la formulación de `rala_attention`, la composición del dataset de entrenamiento, el número de tokens vistos ni los hiperparámetros completos, lo que dificulta la reproducibilidad rigurosa.
- Riesgo de alucinación no aplicable en sentido generativo (es un clasificador), pero sí hay riesgo de calibración pobre: la cross-entropy de validación (0,5185) es más del doble que la del profesor (0,2428).
- Adopción mínima: 88 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación independiente.
- Licencia MIT permisiva para uso comercial, pero la licencia del modelo base (`bert-base-uncased`, Apache 2.0) debe respetarse igualmente al reconstruir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-rala-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Perfil del autor en Hugging Face: https://huggingface.co/tahamajs
