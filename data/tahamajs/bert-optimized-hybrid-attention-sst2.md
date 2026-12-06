# tahamajs/bert-optimized-hybrid-attention-sst2

## Resumen

`bert-optimized-hybrid-attention-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que el autor, Taha Majlesi, ha sustituido los bloques de atención softmax cuadrática de las 12 capas del encoder por un mecanismo propietario denominado `optimized_hybrid_attention`, distribuido a través de la librería NeuralOps. El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE y se publica con licencia MIT.

La propuesta técnica es la serialización modular: el repositorio no contiene los pesos completos de BERT-Base (unos 110 M de parámetros, ~450 MB en FP32), sino únicamente los pesos de atención especializados y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, ~55 MB). El código remoto (`modeling_neuralops_bert.py`) reconstruye el modelo base congelado desde `bert-base-uncased` y aplica encima los parámetros destilados en tiempo de carga.

El interés del checkpoint es fundamentalmente metodológico: sirve como demostración reproducible de que un mecanismo de atención subcuadrático (complejidad efectiva O(N) u O(N log N)) puede igualar la precisión del profesor cuadrático en una tarea de clasificación de secuencias cortas, con un coste de destilación de 59,4 segundos en una RTX 3090. No es un modelo generativo ni un modelo de propósito general: es un clasificador binario de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención sustituida por `optimized_hybrid_attention` (subcuadrática) |
| Parametros totales | ~110 M (BERT-Base); el repo solo publica ~55 MB de pesos de atención y cabeza en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16), con código remoto Python (`trust_remote_code`) |
| Tarea | clasificación de secuencias binaria (SST-2: negativo/positivo) |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de evaluación | GLUE SST-2 (split de validación, 872 muestras) |
| Librería | neuralops |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base (12 capas, 768 de dimensión oculta, 12 cabezas de atención, ~110 M de parámetros) y reemplaza en cada capa el bloque de multi-head attention estándar por `optimized_hybrid_attention`, un mecanismo que el autor describe como de complejidad operativa O(N) u O(N log N) frente a la O(N²) de la atención softmax tradicional. El resto del encoder (embeddings, feed-forward, normalizaciones) se mantiene congelado desde el checkpoint original de Google.

El entrenamiento sigue el protocolo "Cached Representation Distillation" de NeuralOps, con dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits más entropía cruzada sobre la tarea. La destilación se ejecutó de forma offline (sin asignar VRAM al profesor en el momento del entrenamiento), con 185 pasos de optimización, 59,4 segundos de duración total y un throughput efectivo de 25.534,7 tokens/s sobre una NVIDIA RTX 3090 de 24 GB, con un pico de 9.664 MB de VRAM. El dataset de ajuste es SST-2 (GLUE), con etiquetas binarias de sentimiento.

No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del corpus más allá de SST-2, ni detalles del esquema de regularización o del optimizador empleado.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre frases y textos cortos.
- Inferencia con atención subcuadrática, lo que en teoría permite procesar secuencias más largas con menor coste computacional que BERT-Base estándar, aunque no se documenta experimentación más allá de la longitud típica de SST-2.
- Carga modular: solo se descargan los pesos de atención y la cabeza; el backbone se reconstruye desde `bert-base-uncased`.
- Compatible con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Integración con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- No hay modo "thinking" ni etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica en positivo/negativo reseñas cortas en inglés con una precisión del 91,63% en validación SST-2, adecuado para pipelines de moderación o análisis de opinión a escala.
- Monitorización de reputación en redes sociales: clasificación por lotes de menciones y comentarios en inglés para detectar polaridad, con un footprint de descarga mínimo (~55 MB) que facilita el despliegue en entornos con almacenamiento limitado.
- Filtrado previo en pipelines de atención al cliente: etiquetar tickets o mensajes entrantes como positivos o negativos para enrutarlos a colas distintas antes de un modelo generativo más costoso.
- Investigación en mecanismos de atención eficiente: sirve como baseline reproducible para comparar `optimized_hybrid_attention` frente a atención softmax en tareas de clasificación, gracias a la modularidad de los pesos y al protocolo de destilación documentado.
- Evaluación de técnicas de destilación con profesor offline: el protocolo Cached Representation Distillation permite reproducir el experimento en una sola GPU de consumo (RTX 3090) en menos de un minuto, útil para docencia o validación de métodos.
- Clasificación de sentimiento en entornos edge o con recursos restringidos: al publicarse solo los pesos de atención en FP16 y reconstruirse el backbone desde caché, el coste de almacenamiento y transferencia es reducido frente a un checkpoint completo.
- Benchmarking de serialización modular de pesos: caso de estudio para evaluar el formato `attention_only_fp16` y el shim de código remoto en flujos de despliegue con Hugging Face Hub.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63% | 91,63% | 91,63% | +0,00% |
| Cross-entropy de validación | 0,2428 | sin calibrar | 0,3081 | convergido |

Telemetría de entrenamiento (RTX 3090, 24 GB):

| Métrica | Valor |
|---|---|
| Duración del entrenamiento | 59,4 s |
| Pasos de optimización | 185 |
| Throughput efectivo | 25.534,7 tokens/s |
| Pico de VRAM | 9.664 MB |
| Asignación de VRAM al profesor | 0 MB (destilación offline) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero al reconstruirse el backbone BERT-Base completo (~110 M de parámetros) el consumo real en memoria ronda los 400-500 MB en FP16 y ~900 MB en FP32, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor validó el entrenamiento en una RTX 3090, pero la inferencia cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), y potencialmente `text-classification` pipeline de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no se publican cifras de inferencia; el dato de 25.534,7 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-optimized-hybrid-attention-sst2` | ~110 M (55 MB publicados) | no disponible | 91,63% | MIT | Hugging Face, código remoto |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | ~110 M | 512 tokens | ~92-93% (referencia típica GLUE) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | ~91% (referencia típica) | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned SST-2 | ~125 M | 512 tokens | ~94-95% (referencia típica) | MIT | Hugging Face |

Nota: los valores de referencia de los modelos comparables son orientativos y proceden del conocimiento general del ecosistema GLUE, no de la información proporcionada por el autor; el único dato verificado en esta ficha es el 91,63% del modelo destilado.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación binaria de sentimiento en inglés; no es un modelo generativo ni de propósito general.
- Solo soporta inglés; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de cine), como textos técnicos, legales o con sarcasmo.
- La cross-entropy de validación del estudiante (0,3081) es superior a la del profesor (0,2428), lo que indica una calibración de probabilidades peor pese a igualar la accuracy; conviene no usar los logits como probabilidades fiables sin recalibración.
- La longitud de contexto no está documentada explícitamente; se hereda de BERT-Base, pero no se ha validado el comportamiento del mecanismo híbrido en secuencias largas.
- Requiere `trust_remote_code=True` y ejecuta código Python del autor al cargar el modelo; implica un riesgo de seguridad en entornos de producción y debe auditarse antes de desplegar.
- Depende de la librería NeuralOps y del shim `modeling_neuralops_bert.py`, lo que puede generar problemas de compatibilidad con versiones futuras de Transformers.
- El checkpoint solo contiene pesos de atención y cabeza; sin acceso a `bert-base-uncased` en caché o en el Hub, la carga fallará.
- Licencia MIT permite uso comercial, pero al derivar de `bert-base-uncased` (Apache 2.0) conviene revisar las obligaciones de atribución de la licencia base.
- Sin datos publicados sobre sesgos demográficos, de género o culturales; al entrenarse solo en SST-2, puede heredar los sesgos del corpus de reseñas de cine.
- No hay resultados de benchmarks más allá de SST-2, por lo que no se puede evaluar su robustez en otras tareas de clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-optimized-hybrid-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
