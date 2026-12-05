# tahamajs/bert-rpc-attention-sst2

## Resumen

`tahamajs/bert-rpc-attention-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que el autor, Taha Majlesi, ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `rpc_attention` de su librería NeuralOps. El objetivo declarado es demostrar que es posible reemplazar la atención estándar por una variante subcuadrática (complejidad efectiva O(N) u O(N log N)) manteniendo una precisión razonable tras un proceso de destilación de conocimiento desde el modelo profesor original.

El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE, con un protocolo de destilación por representaciones en caché que evita mantener el profesor en VRAM durante el entrenamiento. Según la model card, el resultado final alcanza un 81,88 % de accuracy en el split de validación de SST-2, frente al 91,63 % del profesor BERT-base y al 51,26 % del estudiante sin destilar. El entrenamiento se ejecutó íntegramente en una única RTX 3090 en 51,9 segundos y 230 pasos de optimización.

La relevancia del modelo es fundamentalmente metodológica: no compite con los BERT-base estándar en precisión, sino que sirve como referencia reproducible de cómo aplicar atención subcuadrática sobre un backbone preentrenado y qué coste en calidad supone. El repositorio distribuye únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), apoyándose en el código remoto para reconstruir el resto de BERT-base desde el hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención sustituida por `rpc_attention` (subcuadrática) |
| Parametros totales | ~110 M (backbone BERT-base) + pesos de atención y cabeza entrenados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, típicamente 512 tokens; la model card no lo especifica) |
| Tipos de cuantizacion | Pesos distribuidos en FP16 (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo atención y cabeza, FP16); el backbone se carga desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de BERT-base (12 capas, 768 dimensiones ocultas, ~110 M parámetros) y reemplaza la atención multi-cabeza estándar por `rpc_attention`, un mecanismo de la NeuralOps Attention Zoo que reduce la complejidad operativa de O(N²) a O(N) u O(N log N). El repositorio no incluye el backbone completo: el shim de código remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados de `bert-base-uncased` y aplica encima los parámetros de atención destilados, serializados en `attention_weights.safetensors` (~55 MB en FP16) junto con la cabeza de clasificación.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, con dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits y entropía cruzada sobre la tarea. El profesor se cachea offline, de modo que no ocupa VRAM durante el ajuste. La ejecución completa se realizó en una RTX 3090 de 24 GB con 230 pasos de optimización, 51,9 segundos de duración, throughput efectivo de 36 338,1 tokens/s y un pico de VRAM de 7 726 MB. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, específicamente ajustada a SST-2.
- Inferencia con atención subcuadrática, lo que en teoría reduce el coste computacional frente a BERT-base en secuencias largas.
- Carga modular: los pesos de atención pueden aplicarse sobre BERT-base congelado mediante `trust_remote_code=True` o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Compatible con `AutoModelForSequenceClassification` de Transformers para inferencia estándar.
- No soporta tool calling, function calling, agentes, visión, audio ni modos de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de etiquetas think ni de generación de texto libre.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o comentarios: el modelo está ajustado específicamente a SST-2, por lo que es directamente utilizable para etiquetar polaridad positiva/negativa en textos cortos en inglés con un accuracy esperado en torno al 81,88 %.
- Filtrado de opiniones en pipelines de moderación: puede actuar como primera etapa para descartar contenido negativo antes de un análisis más profundo, aprovechando su bajo coste de inferencia.
- Investigación sobre atención subcuadrática: sirve como checkpoint de referencia para comparar `rpc_attention` frente a atención softmax estándar en tareas de clasificación, con métricas reproducibles.
- Destilación de conocimiento sobre backbones preentrenados: el protocolo y los pesos publicados permiten replicar el experimento con otros mecanismos de atención de la zoo de NeuralOps.
- Prototipado rápido en entornos con VRAM limitada: al distribuir solo ~55 MB de pesos y cargar el backbone desde el hub, el modelo cabe en GPUs de consumo modestas y en CPU.
- Análisis de sentimiento en lotes grandes: la complejidad subcuadrática puede reducir el coste en secuencias largas dentro del límite de contexto de BERT-base, útil en pipelines de procesamiento masivo de texto.
- Docencia y experimentación con arquitecturas eficientes: ejemplo reproducible de sustitución de atención y destilación con telemetría detallada de hardware y tiempos.

## Benchmarks y rendimiento

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`rpc_attention`) | Modelo destilado |
|---|---|---|---|
| Accuracy GLUE SST-2 (validación, 872 muestras) | 91,63 % | 51,26 % | 81,88 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,5112 |
| Delta de accuracy vs. profesor | — | −40,37 pp | −9,75 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-base en FP32 ocupa aproximadamente 450 MB; en FP16, unos 220 MB. Sumando los ~55 MB de pesos de atención, la inferencia cabe holgadamente en GPUs con 2 GB o más.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor reporta entrenamiento en una RTX 3090 (24 GB) con pico de 7 726 MB, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para lotes pequeños.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de clasificación con código remoto personalizado.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta el throughput de entrenamiento (36 338,1 tokens/s) y el pico de VRAM (7 726 MB) en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-rpc-attention-sst2` | ~110 M (backbone) + atención | No disponible (heredado de BERT-base) | 81,88 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~92-93 % (referencia habitual en SST-2) | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face, estándar |

La comparativa se limita a modelos BERT de tamaño similar ajustados a SST-2; no se dispone de datos de otros modelos con atención subcuadrática en la información proporcionada.

## Limitaciones y advertencias

- Precisión notablemente inferior al profesor: 81,88 % frente a 91,63 %, una caída de casi 10 puntos porcentuales en SST-2.
- El estudiante pre-destilación alcanza solo 51,26 %, lo que indica que el mecanismo `rpc_attention` por sí solo no iguala a la atención estándar sin un proceso de destilación cuidadoso.
- Entropía cruzada de validación de 0,5112, más del doble que la del profesor (0,2428), lo que sugiere menor calibración de las probabilidades.
- Entrenamiento muy corto (230 pasos, 51,9 s) sobre una única tarea y un único split; no hay evidencia de generalización a otras tareas de GLUE ni a otros dominios.
- Solo inglés; no se documenta soporte multilingüe.
- Requiere `trust_remote_code=True` y depende de la librería NeuralOps y del código remoto del autor, lo que añade riesgo de mantenimiento y de seguridad en producción.
- El repositorio no incluye los pesos completos del backbone: depende de la disponibilidad continuada de `bert-base-uncased` en el hub.
- No se documentan sesgos específicos, pero al derivar de BERT-base y entrenarse solo en SST-2, hereda los sesgos del corpus de reseñas de películas y del preentrenamiento original.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de SST-2.
- Licencia MIT permite uso comercial, pero la dependencia de código remoto y de la librería NeuralOps debe auditarse antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-rpc-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
