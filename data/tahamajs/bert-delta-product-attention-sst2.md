# tahamajs/bert-delta-product-attention-sst2

## Resumen

`tahamajs/bert-delta-product-attention-sst2` es un modelo de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, en el que las 12 capas de atención multi-cabeza estándar se han sustituido por el mecanismo `delta_product_attention` de la librería NeuralOps. El autor es Taha Majlesi (vinculado a Hoosha AI) y el modelo se publica bajo licencia MIT con código personalizado (`trust_remote_code`).

El modelo se ha destilado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilación en dos etapas con caché offline de representaciones, ejecutado en una RTX 3090. La relevancia técnica está en que sirve como banco de pruebas para evaluar mecanismos de atención subcuadrática sobre un backbone BERT estándar, no como un clasificador de sentimiento listo para producción: la accuracy reportada en validación es del 49,08 %, idéntica a la del estudiante antes de la destilación y muy por debajo del 91,63 % del profesor.

El contexto de uso es, por tanto, experimental: validar la integración de `delta_product_attention` en BERT, medir el coste de sustituir atención estándar por atención subcuadrática y reproducir el pipeline de destilación de NeuralOps. El repositorio ocupa 0,5 GB y tiene 39 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base con atención `delta_product_attention` (subcuadrática) en las 12 capas |
| Parametros totales | no disponible (derivado de bert-base-uncased, aproximadamente 110 M en el backbone original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio PyTorch con `custom_code`, tamaño 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza los 12 bloques de Multi-Head Attention por el mecanismo `delta_product_attention` de NeuralOps, una atención de complejidad subcuadrática etiquetada como `subquadratic-attention` y `delta_product_attention`. El resto del backbone (embeddings, capas feed-forward, normalización y cabeza de clasificación de secuencia) se mantiene según la arquitectura BERT-base. El modelo requiere `trust_remote_code=True` porque la implementación de la atención no está en `transformers` estándar.

El entrenamiento consiste en una destilación de conocimiento sobre GLUE SST-2 con el protocolo "NeuralOps 2-Stage Cached Representation Distillation", que cachea las representaciones del profesor en disco para no mantenerlo en VRAM. La etapa 1 alinea representaciones ocultas con similitud coseno y MSE de subespacio; la etapa 2 aplica KL sobre logits de secuencia más entropía cruzada de la tarea. La destilación se ejecutó en una NVIDIA RTX 3090 de 24 GB (clúster HPC Sharif) durante 69,5 s, con 10 pasos, 1178,4 tokens/s de throughput y un pico de VRAM de 13512 MB.

## Capacidades

- Clasificación de sentimiento binaria en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto de una sola frase.
- Integración con `transformers` mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga alternativa mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- Atención subcuadrática como mecanismo experimental para reducir el coste cuadrático en secuencias largas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Investigación sobre atención subcuadrática: usar el modelo como punto de comparación frente a `bert-base-uncased` para medir el impacto de `delta_product_attention` en precisión y coste computacional con el mismo backbone y tokenizador.
- Reproducción del pipeline de destilación: el protocolo de dos etapas con caché offline de representaciones permite reproducir la destilación en una única GPU de 24 GB, útil para validar implementaciones propias de destilación de representaciones.
- Benchmark de integración con `transformers`: sirve para probar el flujo `trust_remote_code=True` y la carga de pesos personalizados en entornos de CI antes de adoptar mecanismos de atención no estándar.
- Evaluación de la API NeuralOps: el modelo es un ejemplo funcional de `load_pretrained_bert` y `load_surgeried_model`, útil para desarrolladores que integren la librería en sus propios proyectos.
- Docencia y experimentación en NLP: permite ilustrar cómo se sustituye un bloque de atención en un transformer preentrenado y qué efectos tiene sobre la tarea SST-2.
- Análisis de fallos de destilación: con una accuracy del 49,08 % (equivalente a azar en clasificación binaria), el modelo es un caso de estudio de destilación que no converge, útil para depurar currículos de destilación y tasas de aprendizaje.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (baseline) | Estudiante pre-KD | Modelo destilado | Delta vs pre-KD |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 49,08 % | 49,08 % | +0,00 % |
| Validation loss | 0,2428 | no disponible | 0,7012 | no disponible |

Telemetría de entrenamiento reportada por el autor:

| Metrica | Valor |
|---|---|
| Hardware | NVIDIA GeForce RTX 3090 24 GB (Sharif HPC Cluster) |
| Duracion | 69,5 s |
| Pasos de destilacion | 10 |
| Throughput | 1178,4 tokens/s |
| Pico de VRAM | 13512 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB y el backbone BERT-base ronda los 110 M de parámetros, por lo que la inferencia en fp32 debería caber en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para inferencia; el autor usó una RTX 3090 de 24 GB para la destilación.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para inferencia; el throughput de 1178,4 tokens/s corresponde a la fase de destilación, no a serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-delta-product-attention-sst2` | no disponible (base BERT-base) | no disponible | 49,08 % (validacion) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor reportado) | aproximadamente 110 M | 512 tokens (BERT estandar) | 91,63 % (baseline reportado) | Apache 2.0 | Hugging Face, `transformers` estandar |
| Alternativas de atención subcuadrática sobre BERT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: la accuracy del 49,08 % en SST-2 equivale prácticamente a clasificación aleatoria en una tarea binaria; el modelo no es apto para uso en producción como clasificador de sentimiento.
- La destilación no produjo mejora medible respecto al estudiante pre-KD (delta de +0,00 %) con solo 10 pasos, lo que sugiere un currículo de destilación insuficiente o mal ajustado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo.
- Solo soporta inglés y clasificación de sentimiento binaria; no tiene capacidades generativas, de razonamiento ni de tool calling.
- No se documentan sesgos específicos, pero al derivar de `bert-base-uncased` hereda los sesgos del corpus de preentrenamiento en inglés.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas sistemáticas dado el bajo rendimiento.
- La licencia MIT permite uso comercial, pero el estado experimental del modelo desaconseja cualquier despliegue productivo.
- El repositorio mezcla referencias a dos organizaciones (`tahamajs` y `Hooshaai`) y dos citas distintas, lo que puede dificultar la trazabilidad de la versión.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-delta-product-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
