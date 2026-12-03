# optimumPride/out-roberta-wikiToxic-full-3e-05

## Resumen

out-roberta-wikiToxic-full-3e-05 es un modelo de clasificación de texto obtenido mediante fine-tuning de FacebookAI/roberta-base, publicado por el usuario optimumPride en Hugging Face. El nombre sugiere que se ha entrenado sobre datos relacionados con toxicidad en Wikipedia ("wikiToxic"), aunque la model card no documenta explícitamente el conjunto de datos utilizado. El modelo resuelve una tarea de clasificación de secuencias (text-classification) y devuelve etiquetas sobre el texto de entrada.

Se trata de un transformer encoder de tipo RoBERTa en su variante base, con 124.647.170 parámetros y un repositorio de 0,5 GB en formato safetensors. El entrenamiento se realizó durante 3 épocas con un learning rate de 3e-05, batch de 32, optimizador AdamW y precisión mixta nativa (AMP), alcanzando en el conjunto de evaluación una pérdida de 0,2756, un Macro F1 de 0,9157 y una accuracy de 0,9687.

La relevancia de esta ficha es limitada pero concreta: es un ejemplo de modelo pequeño, ligero y desplegable en CPU o GPU consumer para tareas de moderación de contenido o clasificación binaria/multiclase de toxicidad, con licencia MIT que permite uso comercial. No obstante, la documentación es mínima y el autor no ha publicado información sobre el dataset, las etiquetas ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch y ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/roberta-base, un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y 125M de parámetros, preentrenado por Facebook AI sobre corpus de texto en inglés. Sobre esta base se ha añadido una cabeza de clasificación de secuencias y se ha realizado un fine-tuning supervisado durante 3 épocas completas (11.787 pasos de entrenamiento con batch de 32), con un scheduler lineal, warmup de 1.414 pasos y precisión mixta nativa.

No se documenta el dataset de entrenamiento, la composición de las etiquetas, el número de tokens vistos ni si hubo técnicas de RLHF o DPO (no aplicables en un encoder de clasificación). Tampoco se especifica si se aplicó alguna técnica de aumento de datos o balanceo de clases. La única innovación técnica reseñable es el uso de AMP y un warmup relativamente largo (1.414 pasos) para estabilizar el fine-tuning.

## Capacidades

- Clasificación de texto: asigna una etiqueta a una secuencia de entrada, presumiblemente relacionada con toxicidad en textos tipo Wikipedia.
- Detección de contenido tóxico u ofensivo (inferido del nombre del modelo, no confirmado en la model card).
- Inferencia rápida en CPU y GPU gracias a su tamaño reducido (124M de parámetros).
- Compatible con la pipeline `text-classification` de Transformers.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no documentadas; el modelo base es principalmente inglés.

## Casos de uso

- Moderación de comentarios en foros y wikis: el modelo puede clasificar cada mensaje como tóxico o no tóxico antes de publicarse, con una accuracy reportada de 0,9687 en evaluación, lo que permite filtrar en tiempo real con latencia baja en CPU.
- Pre-filtrado en pipelines de anotación humana: usar el modelo como primera pasada para priorizar los textos que requieren revisión manual, reduciendo el volumen de trabajo de los moderadores.
- Detección de vandalismo o lenguaje ofensivo en ediciones de Wikipedia: dado el nombre "wikiToxic", encaja en flujos de control de calidad de contribuciones colaborativas.
- Clasificación por lotes de grandes volúmenes de texto: con 124M de parámetros y soporte de safetensors, se puede ejecutar en GPU consumer o incluso CPU con throughput alto para procesar miles de documentos por hora.
- Integración en APIs de contenido generado por usuarios: desplegado con Text Embeddings Inference o un endpoint compatible, puede servir como microservicio de clasificación en arquitecturas de moderación.
- Investigación sobre sesgos y toxicidad: al ser un modelo pequeño y de licencia MIT, es adecuado como baseline reproducible en estudios académicos sobre detección de toxicidad y análisis de errores.
- Filtrado previo en datasets de entrenamiento: para limpiar corpus web antes de usarlos en el entrenamiento de modelos generativos, descartando documentos con alta probabilidad de toxicidad.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card (conjunto de evaluación no especificado). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de clasificación.

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 (final) |
|---|---|---|---|
| Training loss | 0,2193 | 0,1755 | 0,0930 |
| Validation loss | 0,2367 | 0,2004 | 0,2756 |
| Macro F1 | 0,9077 | 0,9143 | 0,9157 |
| Accuracy | 0,9647 | 0,9675 | 0,9687 |

El model-index oficial no contiene resultados adicionales (`results: []`). No se han publicado resultados de benchmarks en la información disponible más allá de los de la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB; en fp16: aproximadamente 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia en lote.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090 o A100 solo serían necesarias para throughput muy alto en producción.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (tag oficial), ONNX Runtime, TorchScript, o servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| out-roberta-wikiToxic-full-3e-05 | 124,6M | hasta 512 tokens (RoBERTa base) | Clasificación de texto (toxicidad, inferido) | MIT | Hugging Face |
| FacebookAI/roberta-base | 125M | 512 tokens | Modelo base (MLM) | MIT | Hugging Face |
| unitary/toxic-bert | ~110M | 512 tokens | Clasificación de toxicidad | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-offensive | ~125M | 512 tokens | Clasificación de lenguaje ofensivo | MIT | Hugging Face |

La comparativa se basa en categorías y tamaños conocidos; no se dispone de resultados de benchmarks comparables publicados para este modelo concreto, por lo que no se puede establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset, las etiquetas ni el dominio de aplicación; el uso en producción requiere validación propia.
- Riesgo de alucinación no aplicable (es un clasificador, no un generador), pero sí riesgo de falsos positivos y falsos negativos en la clasificación.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de género, raza, religión u origen.
- Idiomas soportados no documentados; el modelo base es principalmente inglés, por lo que el rendimiento en castellano es incierto.
- La validation loss aumenta en la tercera época (de 0,2004 a 0,2756) mientras la accuracy mejora ligeramente, lo que sugiere cierto sobreajuste; conviene validar con datos propios.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El nombre del modelo sugiere un uso específico (toxicidad en Wikipedia) que no está confirmado en la documentación; no asumir ese dominio sin verificación.
- Solo 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimumPride/out-roberta-wikiToxic-full-3e-05
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Documentación de Transformers (text-classification): https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
