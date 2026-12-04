# theophilusowiti/AfrimBert-QA-pruned-ffn-distilled

## Resumen

AfrimBert-QA-pruned-ffn-distilled es un modelo de question answering extractivo (QA) derivado de `theophilusowiti/AfrimBert-QA`, desarrollado por el usuario theophilusowiti. Se trata de un BERT afinado para responder preguntas extrayendo el fragmento de respuesta de un pasaje de contexto, orientado al dominio de lenguas africanas y entrenado sobre el dataset AfriQuAD. El modelo publicado es el resultado de aplicar poda estructural sobre las capas feed-forward y una recuperacion posterior mediante destilacion de conocimiento, con el objetivo de reducir el tamano del modelo manteniendo una calidad razonable en la tarea de QA.

La arquitectura es un transformer encoder tipo BERT con 174.903.554 parametros totales, frente a los 177.264.386 del modelo original, lo que supone una reduccion del 1,332% de parametros. El proceso de poda afecta a los bloques FFN de las capas 11 y 1 del encoder, seguido de una fase de recuperacion combinando entropia cruzada de spans y destilacion KL durante 150 pasos con una tasa de aprendizaje de 3e-5.

Es relevante en el contexto de la eficiencia de modelos para lenguas de bajos recursos: muestra un intento de comprimir un modelo QA multilingue afinado para lenguas africanas, aunque los resultados de evaluacion publicados indican que la destilacion no logra recuperar el rendimiento del modelo base, con una caida notable en EM y F1 respecto al baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BertForQuestionAnswering) |
| Parametros totales | 174.903.554 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a lenguas africanas segun tags) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `theophilusowiti/AfrimBert-QA`, un BERT afinado para QA extractivo sobre el dataset `amidblue/AfriQuAD`. Sobre esa base se aplica una poda estructural de canales en las capas feed-forward: se eliminan filas de salida de `intermediate.dense` y columnas de entrada de `output.dense` en los bloques con menor puntuacion, concretamente en `bert.encoder.layer.11` y `bert.encoder.layer.1`. Tras la poda, se realiza una recuperacion mediante destilacion combinando la perdida de entropia cruzada sobre los spans (start/end) y una perdida KL contra el modelo profesor, durante 150 pasos de entrenamiento con learning rate de 3e-5.

El modelo resultante conserva la cabeza de QA (`start_logits` y `end_logits`) y se usa mediante `AutoModelForQuestionAnswering` de Transformers. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset AfriQuAD ni si se aplicaron tecnicas adicionales de regularizacion o RLHF.

## Capacidades

- Question answering extractivo: dado un pasaje de contexto y una pregunta, devuelve los indices de inicio y fin del fragmento que responde.
- Soporte multilingue orientado a lenguas africanas (segun tags del modelo; idiomas exactos no disponibles).
- Inferencia ligera: tamano de repo de 0,7 GB y 174,9 M de parametros, adecuado para despliegue en CPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No es un modelo generativo: no produce texto libre, solo extrae spans del contexto proporcionado.

## Casos de uso

- Busqueda de respuestas sobre documentacion: dado un corpus de documentos y una pregunta del usuario, el modelo localiza el fragmento exacto que responde, util para sistemas de FAQ sobre textos largos.
- Extraccion de informacion en pipelines de procesamiento de documentos: integrado como etapa de reading comprehension para extraer campos concretos (fechas, nombres, cifras) de contratos o formularios.
- Asistencia en lenguas africanas de bajos recursos: aplicable a tareas de QA en idiomas cubiertos por AfriQuAD, donde los modelos multilingues genericos rinden peor.
- Despliegue en entornos con recursos limitados: con 174,9 M de parametros y 0,7 GB de pesos, puede ejecutarse en CPU o GPUs de gama baja, util para prototipos y entornos sin aceleradores.
- Componente de sistemas RAG (retrieval-augmented generation): combinado con un retriever, el modelo extrae la respuesta del pasaje recuperado sin necesidad de un LLM generativo.
- Evaluacion de tecnicas de compresion de modelos: sirve como referencia para estudiar el impacto de la poda FFN y la destilacion en tareas de QA extractivo sobre lenguas africanas.

## Benchmarks y rendimiento

Evaluacion sobre `max_samples=200` segun la model card:

| Variante | EM | F1 | StartCos | EndCos |
|---|---|---|---|---|
| baseline | 50,00% | 58,65% | - | - |
| pruned_zero_shot | 45,50% | 53,75% | 0,9965 | 0,9963 |
| pruned_distilled | 38,50% | 45,34% | 0,9607 | 0,9621 |

El modelo publicado (pruned_distilled) obtiene 38,50% EM y 45,34% F1, por debajo tanto del baseline como de la variante podada sin destilar. La destilacion aplicada no recupera el rendimiento perdido por la poda y de hecho lo empeora respecto a la variante zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 (tamano de los pesos); en fp16 alrededor de 0,35 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y tambien en GPUs integradas.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, TorchScript; no se han publicado pesos GGUF ni integracion con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EM / F1 (max_samples=200) | Licencia |
|---|---|---|---|---|
| AfrimBert-QA-pruned-ffn-distilled | 174,9 M | no disponible | 38,50% / 45,34% | no disponible |
| AfrimBert-QA (baseline) | 177,3 M | no disponible | 50,00% / 58,65% | no disponible |
| pruned_zero_shot (misma poda, sin destilar) | ~174,9 M | no disponible | 45,50% / 53,75% | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base: la destilacion no recupera la calidad, con una caida de 11,5 puntos de EM y 13,3 puntos de F1 respecto al baseline.
- Solo QA extractivo: no genera texto, no razona y no responde preguntas cuya respuesta no este literalmente en el contexto.
- Sesgos conocidos: no documentados; al entrenar sobre AfriQuAD puede heredar sesgos del dataset.
- Riesgo de alucinacion: bajo en el sentido generativo (solo extrae spans), pero puede seleccionar fragmentos incorrectos del contexto.
- Limitaciones de idioma: los idiomas exactos no estan documentados; el rendimiento fuera de las lenguas de AfriQuAD es incierto.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse con el autor antes de usarlo en produccion.
- Contexto maximo no documentado: se desconoce la longitud maxima de secuencia soportada.
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/theophilusowiti/AfrimBert-QA-pruned-ffn-distilled
- Modelo base: https://huggingface.co/theophilusowiti/AfrimBert-QA
- Dataset AfriQuAD: https://huggingface.co/datasets/amidblue/AfriQuAD
