# tahamajs/bert-preconditioned-gdn-attention-sst2

## Resumen
`tahamajs/bert-preconditioned-gdn-attention-sst2` es un checkpoint experimental publicado por el usuario tahamajs (citado en la model card como Hoosha AI) dentro del proyecto NeuralOps. Consiste en una versión de `bert-base-uncased` (110 millones de parámetros) en la que los bloques de atención softmax cuadrática de las 12 capas del transformer han sido sustituidos por el mecanismo `preconditioned_gdn_attention`, una atención subcuadrática de complejidad efectiva O(N) u O(N log N). Se ha afinado para clasificación binaria de sentimiento en la tarea SST-2 del benchmark GLUE y distribuido con pesos parciales en FP16 de aproximadamente 55 MB.

El modelo es relevante por su enfoque de serialización modular y destilación off-line: solo se publican los pesos de atención entrenados y la cabeza de clasificación, mientras que los pesos congelados de base BERT se reconstruyen al cargar el modelo desde la librería `neuralops`. La model card documenta el proceso de entrenamiento en una RTX 3090 (24 GB), con 13 pasos de optimización y 61,2 segundos de duración total.

El resultado empírico es, sin embargo, muy limitado: la precisión en SST-2 es del 49,08 %, prácticamente equivalente a clasificación aleatoria, frente al 91,63 % del profesor `bert-base-uncased`. La propia model card describe el estado de destilación como "Subquadratic Probe", por lo que debe considerarse una prueba de concepto de investigación y no un modelo apto para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `preconditioned_gdn_attention` en las 12 capas |
| Parámetros totales | 110 M (base BERT) más cabeza de clasificación; pesos de atención serializados: ~55 MB en FP16 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (base BERT: 512 tokens) |
| Tipos de cuantización | no disponible; pesos publicados en FP16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, solo atención y cabeza), carga con `trust_remote_code=True` |

## Arquitectura y entrenamiento
El modelo parte de `bert-base-uncased` (12 capas, codificador bidireccional) y sustituye la atención multi-cabeza con softmax cuadrática por el mecanismo `preconditioned_gdn_attention`, propuesto dentro de la librería NeuralOps. La model card indica complejidad efectiva de O(N) o O(N log N) frente a O(N²) del MHA estándar, aunque no detalla la formulación interna del mecanismo ni los hiperparámetros de atención.

El entrenamiento emplea el "NeuralOps Cached Representation Distillation Protocol", una destilación en dos etapas (alineamiento de representaciones ocultas y luego KL sobre logits más entropía cruzada de tarea) con caché offline de las representaciones del profesor para no reservar VRAM del docente. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif), con 13 pasos de optimización, 61,2 s, 1740,5 tokens/s y un pico de VRAM de 7419 MB. El conjunto de evaluación es SST-2 (872 muestras de validación).

## Capacidades
- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo).
- Carga e inferencia mediante la API modular de `neuralops` (`load_pretrained_bert`, `load_surgeried_model`) o mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Atención subcuadrática para secuencias largas, según la model card, aunque la precisión obtenida no respalda por ahora el uso efectivo a longitudes mayores.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Investigación sobre atención subcuadrática: punto de partida para validar que un mecanismo lineal o cuasi-lineal puede montarse sobre BERT y sustituir el MHA a bajo coste de entrenamiento (menos de 2 minutos en una GPU de consumo).
- Estudio de destilación con caché de representaciones: ejemplo reproducible de destilación de dos etapas con cero VRAM de profesor, útil para calibrar metodologías de KD en entornos universitarios.
- Benchmarking de serialización modular: referencia práctica para arquitecturas con pesos parciales (~55 MB) que reconstruyen el base congelado en tiempo de carga, reduciendo el tamaño de los repositorio de modelos.
- Prototipado de pipelines de clasificación con `neuralops`: prueba de API de carga unificada antes de integrar checkpoints reales en producción.
- Evaluación de cuantización y compresión: al ser un modelo pequeño (55 MB de pesos entrenados sobre 110 M de parámetros base), sirve como banco de pruebas para medir pérdida de precisión al cuantizar sólo bloques de atención.
- Docencia sobre mecanismos de atención: ilustra de forma cuantitativa la brecha entre atención cuadrática (91,63 % de precisión) y atención subcuadrática sin entrenamiento suficiente (49,08 %).

## Benchmarks y rendimiento

| Métrica | Profesor `bert-base-uncased` | Estudiante pre-KD | Modelo destilado |
|---|---|---|---|
| Precisión GLUE SST-2 (872 muestras) | 91,63 % | 49,08 % | 49,08 % |
| Entropía cruzada de validación | 0,2428 | no disponible | 0,8858 |
| Variación de precisión respecto al profesor | — | — | -42,55 puntos |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM: inferior a 1 GB para inferencia en FP16, dado que el modelo registrado ocupa ~55 MB y el base congelado de BERT (110 M de parámetros, unos 440 MB en FP32) se reconstruye en carga.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una RTX 3090 con un pico de 7419 MB.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, la API `neuralops.hub`; vLLM, llama.cpp, Ollama y TGI no están soportados de forma nativa porque el modelo no es generativo y requiere código personalizado.
- Latencia y rendimiento: se reporta una velocidad de entrenamiento de 1740,5 tokens/s en RTX 3090 durante 13 pasos; no hay cifras de latencia de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-preconditioned-gdn-attention-sst2` | 110 M base + ~55 MB atención FP16 | no disponible | 49,08 % | MIT | Hugging Face (41 descargas, 0 likes) |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92,7 % | Apache 2.0 | Hugging Face, transformers estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91,3 % | Apache 2.0 | Hugging Face, transformers estándar |
| Mamba/S4 y otras SSM para clasificación de texto | variable | variable | no disponible | variable | Hugging Face / GitHub |

El modelo actual es de dos a tres órdenes de magnitud inferior en precisión a los BERT SST-2 estándar, por lo que su única ventaja real es el interés técnico del mecanismo de atención, no el rendimiento.

## Limitaciones y advertencias
- Precisión cercana al azar: 49,08 % frente al 91,63 % del profesor. La propia model card lo etiqueta como "Subquadratic Probe"; no debe usarse para clasificación real.
- Entropía cruzada de 0,8858, muy superior a la 0,2428 del profesor, con logits evidentemente mal calibrados.
- Solo inglés; el tokenizador y el vocabulario corresponden a `bert-base-uncased`.
- Depende de `trust_remote_code=True` y del paquete `neuralops`; no es cargable en transformadores estándar sin código de terceros.
- Riesgo de deriva por cambios en `bert-base-uncased` aguas arriba: los pesos se completaron al vuelo desde el base congelado, así que cualquier cambio de revisión del base puede afectar a la carga.
- No se han publicado datos de sesgos, pero al derivar de BERT inglés y estar entrenado 13 pasos, la calibración y las representaciones pueden ser inestables.
- Licencia MIT permitida para uso comercial, pero irrelevante dado el estado experimental del checkpoint.
- La model card contiene enlaces y citas a repositorios con nombres ambiguos (Hoosha AI, `tahamajs/NeuralOps`), que deben verificarse antes de citar el trabajo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-preconditioned-gdn-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps (citado en la model card): https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- Dataset GLUE/SST-2: https://huggingface.co/datasets/glue
