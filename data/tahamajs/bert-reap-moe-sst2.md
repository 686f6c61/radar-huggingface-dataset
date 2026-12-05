# tahamajs/bert-reap-moe-sst2

## Resumen

`bert-reap-moe-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que las 12 capas de atención softmax cuadrática del transformer original han sido sustituidas por el mecanismo `reap_moe`, perteneciente a la librería NeuralOps (attention zoo de atención subcuadrática). El modelo lo publica el autor independiente Taha Majlesi bajo licencia MIT y está especializado en la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento en inglés).

La relevancia del checkpoint es fundamentalmente metodológica: demuestra que es posible reemplazar la atención cuadrática O(N²) por una variante con complejidad efectiva O(N) u O(N log N) y recuperar el rendimiento del profesor mediante destilación de representaciones en caché (Cached Representation Distillation Protocol), sin asignar VRAM al profesor durante el entrenamiento. El resultado reportado es 91,74 % de accuracy en el split de validación de SST-2, frente al 91,63 % del BERT-base profesor.

El repositorio no redistribuye los pesos completos del modelo base (unos 450 MB), sino únicamente los pesos de atención destilados y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, ~55 MB). El código remoto (`modeling_neuralops_bert.py`) reconstruye el modelo inicializando los pesos congelados de `bert-base-uncased` y aplicando encima los parámetros de atención aprendidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `reap_moe` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (BERT-base); el repo solo almacena pesos de atención + cabeza (~55 MB FP16) |
| Parametros activos | No aplica (no es MoE disperso en el sentido habitual; `reap_moe` es el nombre del mecanismo de atención) |
| Longitud de contexto | No disponible (heredada de BERT-base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) + código remoto Python |
| Libreria | `neuralops` (con soporte vía `trust_remote_code=True` en Transformers) |
| Tarea | Clasificación de texto binaria (sentimiento) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluación | GLUE / SST-2 (872 muestras de validación) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas, ~110 M parámetros) y sustituye en cada capa el bloque de multi-head attention softmax estándar por el mecanismo `reap_moe` de NeuralOps, con complejidad operacional efectiva subcuadrática (O(N) u O(N log N) según la model card). Los pesos base de BERT permanecen congelados; solo se entrenan los parámetros de atención y la cabeza de clasificación, que se serializan de forma modular.

El entrenamiento emplea el Cached Representation Distillation Protocol de NeuralOps: una fase 1 de alineamiento de subespacio oculto y una fase 2 con KL sobre logits más entropía cruzada de la tarea. El profesor (BERT-base) se ejecuta offline y sus representaciones se cachean, de modo que durante el ajuste no ocupa VRAM. La ejecución física se realizó en una NVIDIA GeForce RTX 3090 (24 GB) del clúster Sharif HPC: 240 pasos de optimización, 49,5 segundos de duración total, throughput efectivo de 39 720,3 tokens/s y pico de VRAM de 8365 MB.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, especializada en el dominio de SST-2 (reseñas).
- Extracción de representaciones contextuales de frases en inglés mediante el encoder BERT modificado.
- Inferencia con atención subcuadrática, lo que reduce el coste computacional en secuencias largas frente a BERT-base estándar.
- Carga modular: reconstrucción sobre BERT-base congelado aplicando solo los pesos de atención destilados.
- Integración con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador discriminativo.

## Casos de uso

- Análisis de sentimiento de reseñas de producto o servicios en inglés: el modelo está ajustado específicamente sobre SST-2, por lo que es directamente aplicable a clasificación positiva/negativa de textos cortos con una accuracy reportada del 91,74 % en validación.
- Moderación de comentarios y filtrado de opiniones negativas a escala: al sustituir la atención cuadrática por `reap_moe`, el coste por secuencia se reduce en entradas largas, lo que abarata el procesamiento por lotes en pipelines de alto volumen.
- Investigación en eficiencia de transformers: sirve como checkpoint de referencia para comparar mecanismos de atención subcuadrática frente a MHA estándar manteniendo la precisión del profesor en una tarea GLUE.
- Destilación y experimentación con NeuralOps: el formato modular de pesos de atención permite intercambiar mecanismos de atención sobre el mismo BERT-base congelado y evaluar el impacto en accuracy.
- Clasificación de sentimiento como componente en un sistema mayor de NLP: al ser un modelo de 110 M parámetros con pesos de atención de ~55 MB, se puede desplegar como microservicio ligero de clasificación en CPU o GPU de gama baja.
- Benchmarking de hardware y frameworks: su tamaño reducido y su throughput documentado (39 720 tokens/s en RTX 3090 durante entrenamiento) lo hacen útil para pruebas de latencia y comparativas de despliegue con Transformers, vLLM u ONNX Runtime.
- Docencia y reproducción de experimentos: el coste de entrenamiento reportado (49,5 s en una RTX 3090) permite reproducir el pipeline de destilación en hardware de consumo.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | BERT-base profesor | Estudiante `reap_moe` pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,74 % | +0,11 % |
| Cross-entropy de validación | 0,2428 | no calibrado | 0,2696 | convergido |

Telemetría de entrenamiento (RTX 3090, clúster Sharif HPC):

| Métrica | Valor |
|---|---|
| Duración del entrenamiento | 49,5 s |
| Pasos de optimización | 240 |
| Throughput efectivo | 39 720,3 tokens/s |
| Pico de VRAM | 8365 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110 M parámetros × 2 bytes), más overhead de activaciones; en FP32, unos 440 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor validó el entrenamiento en una RTX 3090 (24 GB), pero la inferencia es viable en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI; al ser un clasificador BERT con código remoto, la integración más directa es Transformers u ONNX Runtime tras exportación.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (39 720,3 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-reap-moe-sst2` | 110 M (atención + cabeza ~55 MB) | no disponible | 91,74 % (validación) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~92 % (referencia habitual en la literatura, no verificada aquí) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual, no verificada aquí) | Apache 2.0 | Hugging Face |

La comparativa con alternativas de atención subcuadrática (por ejemplo, variantes Longformer, BigBird o Performer ajustadas a SST-2) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación binaria de sentimiento en inglés; no es un modelo generativo ni multilingüe.
- El rendimiento reportado (91,74 %) se mide solo sobre el split de validación de SST-2 (872 muestras); no hay evaluación en otros dominios ni en test oficial, por lo que la generalización fuera de reseñas es incierta.
- La carga requiere `trust_remote_code=True` y ejecuta código Python del repositorio (`modeling_neuralops_bert.py`); conviene auditar dicho código antes de usarlo en producción.
- Dependencia de la librería `neuralops` y de la descarga de los pesos congelados de `bert-base-uncased` desde el Hub; el repo no es autocontenido.
- No se documentan análisis de sesgos, robustez adversarial ni calibración más allá de la cross-entropy de validación (0,2696), superior a la del profesor (0,2428), lo que sugiere peor calibración de probabilidades.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de SST-2 (textos largos, ironía, dominios técnicos).
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0; conviene verificar el cumplimiento de ambas.
- No hay soporte documentado de cuantización (GGUF, GPTQ, AWQ) ni de despliegue en motores de inferencia de alto rendimiento.
- El checkpoint tiene 120 descargas y 0 likes en el momento de la consulta: es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-reap-moe-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
