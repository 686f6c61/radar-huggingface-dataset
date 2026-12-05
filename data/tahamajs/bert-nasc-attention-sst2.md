# tahamajs/bert-nasc-attention-sst2

## Resumen

BERT-nasc-attention-sst2 es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased`, publicado por Taha Majlesi (usuario `tahamajs`) dentro del proyecto NeuralOps Attention Zoo. El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer BERT por el mecanismo `nasc_attention`, una atención subcuadrática de complejidad efectiva O(N) u O(N log N), y se afina sobre la tarea SST-2 del benchmark GLUE mediante destilación de representaciones en dos etapas.

La relevancia del checkpoint no reside en su rendimiento bruto (91,51 % de accuracy en SST-2, apenas 0,12 puntos por debajo del profesor BERT-base), sino en su formato de publicación: solo se distribuyen los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga mediante código remoto. Esto convierte al modelo en una demostración práctica de serialización modular y eficiencia paramétrica.

El modelo está pensado como referencia de investigación para evaluar mecanismos de atención alternativos en tareas de comprensión de lenguaje, no como un clasificador de producción de propósito general. Su licencia es MIT y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `nasc_attention` (sustituye la MHA softmax en las 12 capas) |
| Parametros totales | ~110 M (BERT-base completo); pesos distribuidos en el repo: ~55 MB en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (único formato publicado: `attention_weights.safetensors`) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (atención + cabeza de clasificación en FP16); pesos base cargados desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110 M de parámetros) y reemplaza en todas las capas el mecanismo de multi-head attention estándar por `nasc_attention`, definido en la librería NeuralOps. Según la model card, este mecanismo reduce la complejidad operativa de O(N²) a O(N) u O(N log N), lo que en teoría permite secuencias más largas con menor coste computacional, aunque no se documentan mediciones de latencia o memoria para secuencias largas.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol en dos etapas: primero una alineación de subespacio oculto (Stage 1) y después una destilación de logits por KL más entropía cruzada de la tarea (Stage 2). Se ejecutó en una única NVIDIA RTX 3090 de 24 GB, con 108 pasos de optimización, 48,7 segundos de duración total, throughput de 18.182,7 tokens/s y un pico de VRAM de 23.021 MB. La destilación usa caché offline de representaciones del profesor, de modo que este no ocupa VRAM durante el entrenamiento. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés.
- Inferencia sobre secuencias de entrada tipo BERT con tokenizer `bert-base-uncased`.
- Carga modular: reconstruye el BERT base congelado y aplica los pesos de atención destilados en tiempo de carga.
- Compatible con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Compatible con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` y `load_surgeried_model`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio ni generación de texto libre.
- Sin capacidades multilingües declaradas (solo inglés).

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo etiqueta textos cortos en inglés como positivos o negativos con una accuracy de referencia del 91,51 % en SST-2, suficiente para filtrado automático de opiniones en catálogos.
- Moderación de comentarios en foros angloparlantes: permite clasificar el tono de mensajes entrantes y derivar los negativos a revisión humana, con un coste de inferencia bajo (55 MB de pesos de atención).
- Investigación en mecanismos de atención eficiente: sirve como punto de comparación reproducible frente a BERT-base estándar para medir el impacto de la atención subcuadrática en tareas GLUE.
- Docencia y experimentación con destilación: el protocolo de dos etapas y las telemetrías publicadas (pasos, throughput, VRAM) permiten replicar el entrenamiento en una sola GPU de consumo.
- Análisis de opinión en encuestas abiertas: clasificación por lotes de respuestas de texto libre en inglés para agregar sentimiento a nivel de pregunta.
- Prueba de integración de pesos modulares: útil para validar pipelines que cargan solo adaptadores de atención sobre un backbone congelado, reduciendo el tamaño de artefacto en un registro de modelos.
- Evaluación de robustez de clasificadores destilados: al estar a 0,12 puntos del profesor, permite estudiar la degradación de calibración (cross-entropy 0,2953 frente a 0,2428 del profesor).

## Benchmarks y rendimiento

Evaluación publicada en el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nasc_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 90,37 % | 91,51 % | +1,15 % vs. pre-KD |
| Cross-entropy de validación | 0,2428 | no calibrado | 0,2953 | convergido |

Telemetría de entrenamiento: 108 pasos, 48,7 s, 18.182,7 tokens/s, pico de VRAM 23.021 MB en RTX 3090. No se publican resultados en otros subconjuntos de GLUE (MNLI, QQP, CoLA, etc.) ni comparaciones con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM de inferencia: el checkpoint distribuido ocupa ~55 MB en FP16, pero al cargar el BERT base completo se requiere aproximadamente 0,4-0,5 GB en FP32 o ~0,2-0,3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se hizo en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para lotes pequeños.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`), y potencialmente ONNX Runtime si se exporta el modelo reconstruido. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo se documenta el throughput de entrenamiento (18.182,7 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nasc-attention-sst2` | ~110 M (55 MB publicados) | no disponible | 91,51 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | ~110 M | 512 tokens | 91,63 % (profesor) | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face, estándar |
| `roberta-base` (fine-tuned SST-2) | ~125 M | 512 tokens | ~94-95 % (referencia habitual) | MIT | Hugging Face, estándar |

La comparación con DistilBERT y RoBERTa se basa en cifras de referencia ampliamente citadas para SST-2, no en una evaluación directa publicada por el autor de este checkpoint.

## Limitaciones y advertencias

- Solo se ha evaluado en SST-2; no hay evidencia de rendimiento en otras tareas GLUE ni en dominios fuera de reseñas de cine.
- El modelo solo declara inglés; el comportamiento en otros idiomas no está caracterizado.
- La cross-entropy de validación (0,2953) es superior a la del profesor (0,2428), lo que sugiere peor calibración de probabilidades aunque la accuracy sea similar; no usar los logits directamente como probabilidades sin recalibración.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en producción.
- El checkpoint no incluye los pesos base de BERT; depende de la disponibilidad de `bert-base-uncased` en el Hub para reconstruirse.
- Sesgos: hereda los sesgos del corpus de preentrenamiento de BERT-base (texto web en inglés) y del dataset SST-2 (reseñas de cine), por lo que puede fallar en otros dominios o registros.
- Riesgo de alucinación: bajo en sentido estricto, ya que es un clasificador; el riesgo real es de clasificación errónea en textos ambiguos, sarcásticos o fuera de dominio.
- Licencia MIT permite uso comercial, pero el modelo base BERT-base-uncased está bajo Apache 2.0, que también lo permite; no obstante, la procedencia de los datos de destilación y del protocolo NeuralOps no está auditada de forma independiente.
- El proyecto tiene 112 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-nasc-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
