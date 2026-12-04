# omerdemir99/bert-base-uncased-finetuned-mrpc-run_1

## Resumen

`omerdemir99/bert-base-uncased-finetuned-mrpc-run_1` es un ajuste fino (fine-tuning) del modelo `google-bert/bert-base-uncased` para clasificación de texto, concretamente sobre la tarea de paráfrasis del corpus MRPC (Microsoft Research Paraphrase Corpus), inferida a partir del nombre del modelo. Lo publica el usuario `omerdemir99` mediante el flujo `Trainer` de Hugging Face y se distribuye con licencia Apache 2.0.

Se trata de un modelo encoder-only de la familia BERT, con 109.483.778 parámetros (aproximadamente 110 M, coherente con la configuración base de BERT: 12 capas, 768 dimensiones ocultas y 12 cabezas de atención). No es un modelo generativo ni conversacional: su salida es una etiqueta de clasificación, en este caso binaria (paráfrasis / no paráfrasis) si se confirma la tarea MRPC.

Su relevancia es limitada y de carácter experimental: el autor no ha publicado información sobre el dataset exacto, los usos previstos ni las limitaciones, y el modelo acumula cero descargas y cero likes en el momento de redactar esta ficha. Resulta útil únicamente como referencia de un ajuste fino estándar de BERT para clasificación de pares de frases, con una precisión declarada de 0,8480 en el conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización a int8/fp16 con herramientas estándar) |
| Idiomas soportados | no disponible (el modelo base es principalmente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a BERT base: un transformer encoder-only con 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y aproximadamente 110 M de parámetros. Sobre la cabeza preentrenada se añade una capa de clasificación para la tarea de destino. El modelo base `bert-base-uncased` fue preentrenado con los objetivos de masked language modeling y next sentence prediction sobre texto en inglés, con tokenización en minúsculas (uncased).

Según la model card, el ajuste fino se realizó durante 2 épocas con un learning rate de 2e-05, batch size de 16 (entrenamiento y evaluación), semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-08) y scheduler lineal. El autor no especifica el dataset de entrenamiento ("unknown dataset" en la model card), aunque por el nombre del modelo se deduce que se trata de MRPC. No se documenta ningún proceso de RLHF, DPO ni innovación técnica adicional; es un fine-tuning convencional supervisado.

## Capacidades

- Clasificación de pares de frases (text classification), presumiblemente para la tarea de paráfrasis de MRPC.
- Detección de similitud semántica entre dos oraciones de entrada.
- Procesamiento de texto en inglés (heredado del modelo base uncased).
- No soporta generación de texto, razonamiento libre ni respuestas conversacionales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento (thinking).
- Capacidades multilingües: no disponibles; el modelo base está orientado al inglés.

## Casos de uso

- Deduplicación de preguntas frecuentes: comparar pares de preguntas de un FAQ y clasificar si son equivalentes semánticamente, usando la salida binaria del clasificador para fusionar entradas duplicadas.
- Detección de duplicados en bases de conocimiento: pasar pares de títulos o descripciones de artículos y filtrar los que el modelo marque como paráfrasis.
- Agrupación de reseñas o tickets de soporte: identificar tickets que describen el mismo problema para consolidarlos antes de asignarlos a un agente humano.
- Evaluación de similitud en pipelines de búsqueda: como re-ranker ligero de pares consulta-documento, aprovechando su bajo coste computacional (110 M de parámetros) frente a modelos generativos.
- Filtrado de datasets de entrenamiento: detectar pares de frases casi idénticas en corpus de texto para eliminar redundancia antes de entrenar otros modelos.
- Prototipado académico de clasificación de pares de frases: servir como línea base reproducible (semilla 42, hiperparámetros documentados) para comparar con otros ajustes finos de BERT en tareas de paráfrasis.
- Clasificación de similitud en moderación de contenido: comparar mensajes de usuario con patrones conocidos para marcar duplicados o variantes de un mismo contenido.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados (`results: []`). Los únicos datos de evaluación publicados son los de la tabla de entrenamiento del autor:

| Metrica | Epoch 1 (step 230) | Epoch 2 (step 460) |
|---|---|---|
| Validation loss | 0,4106 | 0,3755 |
| Accuracy | 0,8113 | 0,8480 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (109,5 M de parámetros × 4 bytes), más overhead de activaciones; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0,22 GB para los pesos; en int8, alrededor de 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU con latencia aceptable para clasificación por lotes.
- Cabe holgadamente en GPU consumer e incluso en entornos con poca memoria.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), ONNX Runtime, y cuantización vía herramientas estándar. No se documenta compatibilidad explícita con vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU para clasificación por lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omerdemir99/bert-base-uncased-finetuned-mrpc-run_1 | 109,5 M | 512 tokens (estándar BERT) | Clasificación de pares (MRPC) | Apache 2.0 | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM/NSP) | Apache 2.0 | Hugging Face, muy extendido |
| textattack/bert-base-uncased-MRPC | 110 M | 512 tokens | Clasificación MRPC | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base (fine-tune MRPC) | 125 M | 512 tokens | Clasificación MRPC | MIT | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible, ya que el autor no publica métricas comparables más allá de la accuracy de validación (0,8480) sobre un conjunto de evaluación no documentado.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en descripción, usos previstos, limitaciones y datos de entrenamiento: no hay documentación sobre el dataset real empleado.
- El modelo se generó automáticamente con `Trainer` y la propia model card advierte de que debe revisarse y completarse antes de usarse.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en pares de frases ambiguos o de dominio distinto al de entrenamiento.
- Sesgos: no documentados; al derivar de `bert-base-uncased`, puede heredar sesgos del corpus de preentrenamiento en inglés.
- Limitación de idioma: orientado al inglés (modelo base uncased); el rendimiento en castellano no está evaluado ni es esperable.
- Limitación de contexto: 512 tokens como máximo por secuencia, suficiente para pares de frases cortas pero no para documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; al ser un modelo experimental con cero descargas, no hay evidencia de uso en producción.
- No es un modelo generativo: no debe emplearse para tareas de generación de texto, chat ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omerdemir99/bert-base-uncased-finetuned-mrpc-run_1
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentación de Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
