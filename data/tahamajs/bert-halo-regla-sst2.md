# tahamajs/bert-halo-regla-sst2

## Resumen

bert-halo-regla-sst2 es un checkpoint de clasificación de sentimiento derivado de google-bert/bert-base-uncased, publicado por Taha Majlesi (tahamajs) dentro del proyecto NeuralOps. El modelo sustituye los doce bloques de atención softmax cuadrática del BERT original por el mecanismo `halo_regla`, una atención subcuadrática de complejidad efectiva O(N) u O(N log N) que forma parte del llamado Attention Zoo de NeuralOps. El checkpoint resultante se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE.

La relevancia del modelo es fundamentalmente metodológica: demuestra que es posible reemplazar la atención estándar de un transformer preentrenado por una variante subcuadrática y recuperar el rendimiento del profesor mediante destilación de representaciones en caché, con una pérdida de accuracy de solo 0,57 puntos porcentuales respecto a bert-base-uncased. Todo el proceso se ejecutó en una única RTX 3090 de 24 GB en 49,6 segundos y 178 pasos de optimización.

El repositorio sigue una especificación de serialización modular: solo se publican los pesos de atención y la cabeza de clasificación en FP16 (aproximadamente 55 MB), mientras que los pesos congelados de BERT base se inicializan en tiempo de carga desde el modelo original. El modelo tiene 117.861.778 parámetros totales, licencia MIT y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención subcuadrática `halo_regla` en las 12 capas |
| Parametros totales | 117.861.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de bert-base-uncased, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB) más código remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased (12 capas, 768 dimensiones ocultas, 110M de parámetros) y reemplaza en cada capa el bloque de multi-head attention cuadrática por el mecanismo `halo_regla`, que reduce la complejidad operativa efectiva de O(N²) a O(N) u O(N log N). El resto de la arquitectura (embeddings, feed-forward, normalización, cabeza de clasificación binaria) se mantiene. Los pesos base de BERT permanecen congelados y solo se entrenan y serializan los parámetros de atención y la cabeza de tarea.

El entrenamiento emplea el NeuralOps Cached Representation Distillation Protocol, un esquema de destilación en dos etapas: primero una alineación de subespacio oculto (Stage 1 Subspace Hidden Alignment) y después una combinación de KL sobre logits y entropía cruzada de tarea (Stage 2 Logit KL + Task CE). La destilación usa caché offline de representaciones del profesor, lo que elimina la necesidad de mantener el profesor en VRAM. Se ejecutó sobre una NVIDIA RTX 3090 de 24 GB (clúster Sharif HPC), con 178 pasos de optimización, 49,6 segundos de duración, throughput efectivo de 29.393,1 tokens por segundo y un pico de VRAM de 10.736 MB.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, tarea SST-2 de GLUE.
- Atención subcuadrática que reduce el coste computacional y de memoria frente a la atención cuadrática en secuencias largas.
- Carga modular: reconstruye el modelo base desde bert-base-uncased y aplica los pesos de atención destilados en tiempo de ejecución.
- Compatible con la API estándar de Hugging Face Transformers (`AutoModelForSequenceClassification` con `trust_remote_code=True`).
- Compatible con la API de alto nivel de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica opiniones binarias en inglés con una accuracy cercana a la de BERT base, adecuado para pipelines de moderación o análisis de opinión a escala.
- Investigación en atención eficiente: sirve como referencia reproducible para comparar mecanismos de atención subcuadrática frente a softmax estándar sobre una tarea GLUE concreta.
- Destilación con recursos limitados: el protocolo de caché offline permite reproducir el entrenamiento en una única GPU de consumo (RTX 3090), útil para laboratorios con hardware restringido.
- Prototipado rápido de clasificadores: la carga modular de solo 55 MB acelera la iteración frente a descargar checkpoints completos de 450 MB.
- Evaluación de mecanismos de atención en producción: permite medir el impacto real de sustituir la atención cuadrática por una subcuadrática en latencia y memoria sin reentrenar desde cero.
- Base para experimentos de sustitución de atención en otros transformers: el enfoque de pesos modulares y código remoto puede extenderse a otros modelos preentrenados del zoo.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (halo_regla) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 91,74 % | 91,17 % | -0,57 % |
| Entropía cruzada de validación | 0,2428 | Sin calibrar | 0,3172 | Convergido |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero la carga completa requiere reconstruir bert-base-uncased (~450 MB en FP32, ~220 MB en FP16); en la práctica, la inferencia cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060 en adelante); el entrenamiento documentado se ejecutó en una RTX 3090 de 24 GB con un pico de 10.736 MB.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 4 GB de VRAM para inferencia.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: throughput de entrenamiento documentado de 29.393,1 tokens por segundo en RTX 3090; no se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-halo-regla-sst2 | 117,9M | No disponible | 91,17 % | MIT | Hugging Face (modular, ~55 MB) |
| bert-base-uncased (profesor) | 110M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| Modelos de atención eficiente comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos de atención subcuadrática en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para clasificación binaria de sentimiento en inglés (SST-2); no es un modelo generativo ni de propósito general.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero puede producir predicciones erróneas en dominios alejados de SST-2 (reseñas de películas).
- La longitud de contexto no se documenta explícitamente; se asume la de bert-base-uncased, pero no está confirmada en la model card.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica revisar el código antes de usarlo en producción.
- Depende de la disponibilidad de bert-base-uncased en el Hub para reconstruir los pesos base; si el modelo base cambia o se retira, la carga puede fallar.
- La licencia MIT permite uso comercial, pero el modelo base bert-base-uncased tiene su propia licencia (Apache 2.0) que debe respetarse.
- El modelo tiene 0 likes y 127 descargas, lo que indica validación comunitaria limitada; conviene tratarlo como experimental.
- No se documentan sesgos específicos, pero al derivar de bert-base-uncased hereda los sesgos de su corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-halo-regla-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
