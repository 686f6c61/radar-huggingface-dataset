# tareenmj/learn_hf_food_not_food_text_classifier_distilbert

## Resumen

`learn_hf_food_not_food_text_classifier_distilbert` es un clasificador binario de texto obtenido mediante fine-tuning de DistilBERT-base-uncased, publicado por el usuario tareenmj en Hugging Face. El modelo resuelve una tarea muy concreta: determinar si un texto está relacionado con comida o no, un clasificador de dominio pensado para filtrar o enrutar contenido en pipelines de datos. Se trata de un modelo derivado de un ejercicio formativo (el prefijo "learn_hf" sugiere un contexto de aprendizaje), no de un modelo de propósito general.

Arquitectura DistilBERT con 66.955.010 parámetros totales (aproximadamente 66 millones en el encoder y una cabeza de clasificación de dos clases), licencia Apache 2.0 y pesos en formato safetensors. El repositorio ocupa 0,8 GB, coherente con el tamaño del checkpoint en fp32. La model card es automática, generada por el Trainer de Hugging Face, y no documenta el dataset de entrenamiento ni los usos previstos.

Su relevancia es limitada fuera del nicho para el que fue entrenado: sirve como ejemplo de fine-tuning de un encoder pequeño para clasificación binaria y como componente ligero en pipelines de filtrado. No es un modelo generativo y no soporta tool calling, agentes ni razonamiento multi-paso. La información disponible sobre datos, idiomas y evaluación es mínima, lo que condiciona cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), fine-tuning para clasificación de secuencias |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT-base-uncased; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización a int8/fp16 vía herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el dataset de fine-tuning es desconocido) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer destilado a partir de BERT-base que reduce el número de capas y parámetros manteniendo una fracción del rendimiento original. Sobre ese encoder se añade una cabeza de clasificación con dos etiquetas (comida / no comida) y se entrena con el Trainer de Hugging Face. El tamaño de 66.955.010 parámetros corresponde a los 66 millones del encoder más la proyección de clasificación.

Los hiperparámetros documentados son: learning rate 1e-4, batch de entrenamiento y evaluación de 32, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 3 épocas. Solo se ejecutaron 21 pasos de entrenamiento (7 por época), lo que indica un dataset muy reducido. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO (no aplica en un clasificador). No hay innovaciones técnicas destacables: es un fine-tuning estándar sin decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación binaria de texto en dos clases (comida / no comida), con salida de logits por etiqueta.
- No genera texto: es un modelo encoder-only, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el modelo base es uncased en inglés, por lo que el rendimiento en castellano es incierto.
- No tiene modo thinking, visión ni audio.
- Adecuado para inferencia de baja latencia gracias a su tamaño reducido.

## Casos de uso

- Filtrado de reseñas en plataformas gastronómicas: clasificar en tiempo real si un texto entrante trata sobre comida para enrutarlo al módulo de análisis de sentimiento correspondiente; el modelo es lo bastante pequeño para procesar miles de peticiones por segundo en CPU.
- Enrutamiento en asistentes conversacionales: detectar si la consulta del usuario pertenece al dominio culinario antes de derivarla a un bot especializado, evitando cargar un LLM grande para consultas fuera de dominio.
- Moderación de contenido en foros de recetas: marcar automáticamente publicaciones no relacionadas con comida para su revisión manual, con un coste computacional mínimo.
- Etiquetado de datasets para entrenamiento: pre-anotar grandes volúmenes de texto con la etiqueta comida/no comida y reducir el trabajo de anotación humana a la revisión de discrepancias.
- Clasificación de titulares en agregadores de noticias: separar secciones de gastronomía del resto del feed en un pipeline batch nocturno sobre CPU.
- Prototipado y docencia: servir como ejemplo reproducible de fine-tuning de DistilBERT con el Trainer, útil en cursos de NLP y como plantilla para clasificadores de dominio propio.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados (`results: []`). La model card declara métricas del conjunto de evaluación, pero sin especificar el dataset:

| Metrica | Valor declarado |
|---|---|
| Loss (evaluacion) | 0,0092 |
| Accuracy | 1,0 |
| Training loss (epoca 1) | 0,3978 |
| Validation loss (epoca 1) | 0,0839 |
| Training loss (epoca 2) | 0,0506 |
| Validation loss (epoca 2) | 0,0143 |
| Training loss (epoca 3) | 0,0136 |

La accuracy de 1,0 con solo 21 pasos de entrenamiento sugiere un conjunto de evaluación muy pequeño o trivial; debe interpretarse con cautela y no como evidencia de rendimiento generalizable. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66 M de parámetros ocupan aproximadamente 268 MB); en fp16, unos 135 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso GPUs integradas; el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer y en la mayoría de entornos sin GPU; es viable en Raspberry Pi y contenedores pequeños.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (etiqueta `text-embeddings-inference`), ONNX Runtime, o exportación a GGUF para llama.cpp aunque no es el flujo habitual para encoders.
- Latencia y throughput: no disponibles de forma oficial; por tamaño, se espera latencia de milisegundos por lote en CPU y throughput de miles de muestras por segundo en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tareenmj/learn_hf_food_not_food_text_classifier_distilbert | 66,9 M | 512 (estándar DistilBERT) | Clasificación binaria comida/no comida | apache-2.0 | Hugging Face, 59 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Modelo base encoder (MLM) | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base encoder (MLM) | apache-2.0 | Hugging Face |

No se dispone de comparativas de rendimiento con otros clasificadores de dominio porque el autor no publica resultados en datasets estándar. Frente a BERT-base, este modelo tiene un 39 % menos de parámetros por la destilación, a costa de una pérdida de capacidad representacional que en tareas binarias simples suele ser tolerable.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset" y no documenta composición, tamaño ni procedencia, lo que impide evaluar sesgos y cobertura.
- Accuracy de 1,0 con 21 pasos de entrenamiento: señal de posible sobreajuste o de un conjunto de evaluación trivial; no debe tomarse como rendimiento real.
- Riesgo de alucinación no aplica (no genera texto), pero sí de falsos positivos y negativos en la clasificación fuera de la distribución de entrenamiento.
- Idiomas no documentados: el modelo base es uncased en inglés; el comportamiento en castellano u otros idiomas es incierto.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el dataset de fine-tuning traslada al usuario la responsabilidad de verificar el cumplimiento legal de los datos subyacentes.
- Solo dos clases: no distingue subcategorías culinarias ni intensidad de la relación con la comida.
- Sin mantenimiento aparente: 0 likes y 59 descargas indican un modelo de ejercicio, no un artefacto con soporte.
- No apto para decisiones de alto riesgo sin validación adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tareenmj/learn_hf_food_not_food_text_classifier_distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
