# tahamajs/bert-svd-attention-sst2

## Resumen

`tahamajs/bert-svd-attention-sst2` es un checkpoint experimental de clasificación de sentimiento en inglés construido sobre `google-bert/bert-base-uncased` (110M parámetros, encoder transformer de 12 capas). Su particularidad es que sustituye los bloques de atención softmax cuadrática (O(N²)) de las 12 capas por el mecanismo `svd_attention` de la librería NeuralOps, con complejidad efectiva subcuadrática (O(N) u O(N log N)).

El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento, 872 muestras de validación) mediante el protocolo "Cached Representation Distillation" de NeuralOps, ejecutado en una única RTX 3090 de 24 GB en 51,3 segundos y 185 pasos de optimización.

Su relevancia es acotada y hay que leerla con cautela: se publica como sonda de investigación para validar que la atención SVD puede reconstruirse y destilarse de forma modular, no como un clasificador listo para producción. La precisión alcanzada en SST-2 es del 50,80%, es decir, prácticamente el azar en una tarea binaria, muy lejos del 91,63% del profesor `bert-base-uncased`. El repositorio ocupa 0,1 GB y solo contiene los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), no el modelo base completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer, 12 capas) con atención `svd_attention` subcuadrática |
| Parámetros totales | ~110M (base `bert-base-uncased`); solo se publican los pesos de atención y la cabeza de clasificación |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, ~55 MB) con código remoto (`modeling_neuralops_bert.py`) |
| Librería | `neuralops` (con soporte vía `transformers` usando `trust_remote_code=True`) |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las 12 capas del encoder la atención multi-cabeza estándar por `svd_attention`, un mecanismo basado en descomposición en valores singulares que el autor describe con complejidad operativa efectiva O(N) u O(N log N) frente a la O(N²) de la atención softmax. El repositorio sigue una especificación de serialización modular: no se re-sube el modelo base de 450 MB, sino únicamente los parámetros de atención especializados y la cabeza de clasificación en FP16 (~55 MB). El código remoto inicializa los pesos congelados desde `bert-base-uncased` y aplica encima los pesos destilados.

El entrenamiento se realizó con el protocolo "NeuralOps Cached Representation Distillation", que evita reservar VRAM para el profesor cacheando offline las representaciones del docente. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) durante 51,3 segundos con 185 pasos de optimización, en dos fases: alineamiento de subespacio oculto (Stage 1) y combinación de KL sobre logits más entropía cruzada de la tarea (Stage 2). El throughput efectivo reportado es de 29 559,2 tokens/s y el pico de VRAM de 8 013 MB. No se especifican el número de tokens de entrenamiento del dataset SST-2 utilizados ni detalles del optimizador o la tasa de aprendizaje.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) en inglés, salida de 2 clases (0 = negativo, 1 = positivo).
- Atención subcuadrática `svd_attention` como mecanismo experimental con escalado O(N) u O(N log N).
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y vía `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Destilación de representaciones con caché offline que reduce la VRAM necesaria durante el entrenamiento.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Validación de investigación de mecanismos de atención subcuadrática: sirve como sonda reproducible para comprobar que un bloque de atención SVD puede sustituir al de BERT-base y reconstruirse en carga, comparando el coste de complejidad frente a la atención estándar.
- Experimentos de destilación con presupuesto de VRAM reducido: el protocolo de representaciones cacheadas permite reproducir el pipeline en una GPU consumer (RTX 3090, 8 013 MB de pico) sin mantener el profesor en memoria, útil para pruebas de destilación en entornos de recursos limitados.
- Benchmarking de la librería NeuralOps: se puede integrar en pipelines de evaluación para medir paridad funcional de la API (`load_surgeried_model`, pesos modulares) frente a checkpoints equivalentes de `transformers`.
- Reproducibilidad de resultados GLUE/SST-2 en el subconjunto de 872 muestras de validación: el par de cifras (50,80% de precisión, 0,7065 de entropía cruzada) permite seguir la evolución de las variantes de atención del zoo.
- Pruebas de serialización modular de pesos: sirve para validar el flujo de pesos "solo atención" de ~55 MB que se apilan sobre un backbone congelado, útil si se quiere portar el patrón a otros modelos base.
- Docencia y demostraciones de destilación: el tamaño pequeño del artefacto y el tiempo de entrenamiento (51,3 s) facilitan reproducir un ciclo completo de distillación en una sesión práctica.
- No debe emplearse en producción como clasificador de sentimiento real: la precisión del 50,80% lo hace inadecuado para cualquier tarea de clasificación fiable.

## Benchmarks y rendimiento

Evaluado sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`svd_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Precisión SST-2 | 91,63% | 48,85% | 50,80% | +1,95% |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,7065 | Convergió (según autor) |

No se han publicado otros resultados de benchmarks (MNLI, QQP, QNLI, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: el artefacto deserializado (~55 MB en FP16) se monta sobre el backbone `bert-base-uncased` congelado (~110M parámetros); en FP16 la inferencia a batch pequeño cabe en menos de 1 GB de VRAM. El pico reportado durante el entrenamiento fue de 8 013 MB en una RTX 3090.
- GPUs recomendadas: cualquier GPU con capacidad compute para FP16 es suficiente en inferencia (RTX 3060 y superiores). Para reproducir el entrenamiento, la referencia es una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos ~4-6 GB de VRAM para inferencia en FP16, incluidos modelos de gama media.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el código remoto `modeling_neuralops_bert.py`), o la API de NeuralOps (`neuralops.hub`). No se menciona soporte para vLLM, TGI, llama.cpp u Ollama, y al no requerir formato GGUF ni servidor estándar, estos no están confirmados.
- Latencia y throughput: en entrenamiento, el autor reporta 29 559,2 tokens/s en una RTX 3090. No se publican latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-svd-attention-sst2` | ~110M (base) | No disponible | 50,80% | MIT | Hugging Face + NeuralOps |
| `google-bert/bert-base-uncased` (profesor, fine-tuning SST-2) | 110M | 512 tokens | 91,63% (según el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` u otros finetunes SST-2 estándar | 110M | 512 tokens | ~92-93% (referencia pública) | Apache 2.0 | Hugging Face |
| DistilBERT SST-2 | 66M | 512 tokens | ~91% (referencia pública) | Apache 2.0 | Hugging Face |

La comparativa deja claro el contexto: el checkpoint es una sonda experimental, no un clasificador competitivo. Frente a los finetunes SST-2 estándar de BERT hay una brecha de más de 40 puntos de precisión.

## Limitaciones y advertencias

- Precisión en SST-2 de 50,80%, equivalente al azar en una tarea binaria: no es utilizable en aplicaciones reales de clasificación de sentimiento.
- El entrenamiento fue de solo 185 pasos y 51,3 s; la destilación no ha convergido a un rendimiento útil y el propio autor lo describe como "subquadratic probe", no como modelo final.
- Solo inglés y solo tarea SST-2; no transferible a otras tareas de GLUE sin reentrenamiento.
- Requiere `trust_remote_code=True` y código remoto (`modeling_neuralops_bert.py`); esto añade un riesgo de seguridad y de mantenimiento frente a modelos estándar de `transformers`.
- Dependencia de la librería `neuralops` y de pesos modulares: si cambia la API de la librería o el checkpoint base, la carga puede romperse.
- No hay datos publicados sobre longitud de contexto efectiva ni sobre el comportamiento de `svd_attention` con secuencias largas.
- Sesgos del modelo base `bert-base-uncased` heredados (sesgos de género, raza, etc. presentes en sus datos de entrenamiento) y no mitigados.
- Riesgo de alucinación no aplica como generador, pero sí de predicciones mal calibradas: la entropía cruzada de 0,7065 indica una calibración pobre.
- Licencia MIT del repositorio, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; hay que respetar ambas condiciones en redistribución.
- El repositorio es de un autor individual con 29 descargas y 0 likes: sin comunidad, sin issues resueltos y sin mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-svd-attention-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
