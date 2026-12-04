# nishadva/automotive_maintenance_results

## Resumen

`nishadva/automotive_maintenance_results` es un modelo de clasificación de texto obtenido mediante fine-tuning de DistilBERT-base-uncased sobre un conjunto de datos no especificado, presumiblemente relacionado con mantenimiento de automóviles. Lo publica el usuario nishadva en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo pequeño (66,9 millones de parámetros) con una ventana de contexto heredada de DistilBERT (512 tokens) y una arquitectura transformer encoder de 6 capas.

El modelo es relevante únicamente como artefacto de experimentación: sus métricas de evaluación son muy bajas (accuracy de 0,1818 y F1 macro de 0,1146 sobre un conjunto de evaluación no documentado), lo que sugiere un entrenamiento con muy pocos pasos (25 pasos totales, 5 épocas con batch size 8) y probablemente un dataset muy reducido o mal etiquetado. No se trata de un modelo listo para producción.

La model card está generada automáticamente por el Trainer de Hugging Face y no incluye descripción del dataset, casos de uso previstos ni limitaciones declaradas por el autor. Cualquier evaluación rigurosa debe partir de la premisa de que la información disponible es mínima y que el rendimiento declarado es deficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilación de BERT-base) |
| Parametros totales | 66.959.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es inglés; el fine-tuning no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. DistilBERT reduce el tamaño de BERT-base en aproximadamente un 40 % manteniendo alrededor del 97 % del rendimiento en tareas de comprensión del lenguaje, y utiliza tokenización WordPiece con vocabulario de 30.522 tokens en inglés no case-sensitive.

El entrenamiento se realizó con el Trainer de Hugging Face durante 5 épocas, con un total de 25 pasos (lo que implica un dataset de entrenamiento de apenas 40 ejemplos con batch size 8), learning rate 2e-05, optimizador AdamW fused, scheduler lineal, seed 42 y precisión mixta nativa AMP. No se documenta el dataset, no hay información sobre composición, número de tokens, etiquetas ni proceso de anotación. No se menciona RLHF, DPO ni ninguna técnica de alineación. Las versiones de framework declaradas son Transformers 4.57.6, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.22.2.

## Capacidades

- Clasificación de texto multietiqueta o multiclase (la model card no especifica el número de clases ni su naturaleza).
- Codificación de frases para tareas downstream (el encoder puede usarse para extracción de embeddings, aunque no está optimizado para ello).
- No soporta generación de texto: es un modelo encoder-only.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- Capacidades multilingües: no disponibles; el modelo base es monolingüe en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación experimental de tickets de mantenimiento: podría emplearse para etiquetar descripciones de averías en categorías predefinidas, pero el accuracy declarado (0,18) hace inviable su uso sin reentrenamiento.
- Prototipado rápido de pipelines de clasificación: sirve como ejemplo de código para montar un flujo de fine-tuning con Trainer y safetensors, no como modelo funcional.
- Baseline de comparación: útil como referencia inferior en experimentos que evalúen otras aproximaciones sobre el mismo dominio.
- Extracción de embeddings para clustering exploratorio: el encoder DistilBERT puede generar representaciones de frases para agrupar textos de mantenimiento, aunque sin garantías de calidad dado el fine-tuning deficiente.
- Docencia y demostración: ejemplo de model card autogenerada y de los riesgos de publicar modelos sin validación.
- Pruebas de integración con Text Embeddings Inference (el tag `text-embeddings-inference` está presente) para verificar el despliegue de clasificadores en infraestructura de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no documentado):

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 2,0785 |
| Accuracy | 0,1818 |
| F1 macro | 0,1146 |

Evolución durante el entrenamiento:

| Epoca | Paso | Validation loss | Accuracy | F1 macro |
|---|---|---|---|---|
| 1 | 5 | 2,0995 | 0,0909 | 0,0208 |
| 2 | 10 | 2,0910 | 0,1818 | 0,0903 |
| 3 | 15 | 2,0850 | 0,1818 | 0,0938 |
| 4 | 20 | 2,0803 | 0,1818 | 0,1146 |
| 5 | 25 | 2,0785 | 0,1818 | 0,1146 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El model-index del autor está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (66,9 M × 4 bytes) más activaciones; en la práctica cabe en cualquier GPU con 1 GB o más.
- VRAM estimada en fp16: alrededor de 135 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 1 GB de VRAM, e incluso en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers (PyTorch), Text Embeddings Inference (tag presente), ONNX Runtime, y exportación a GGUF mediante herramientas externas no documentadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto (cientos o miles de inferencias por segundo en GPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| nishadva/automotive_maintenance_results | 66,9 M | 512 | Apache 2.0 | Accuracy 0,1818; F1 macro 0,1146 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Apache 2.0 | GLUE y benchmarks estándar publicados por el autor original | Hugging Face |
| bert-base-uncased | 110 M | 512 | Apache 2.0 | Benchmarks GLUE publicados | Hugging Face |
| roberta-base | 125 M | 512 | MIT | Benchmarks GLUE publicados | Hugging Face |

La comparación relevante es con el modelo base sin fine-tuning: `distilbert-base-uncased` ofrece un rendimiento genérico verificado, mientras que este fine-tuning degrada las capacidades del encoder para el dominio específico sin demostrar mejora alguna. Frente a BERT-base y RoBERTa-base, este modelo es más pequeño pero su rendimiento en la tarea declarada es claramente inferior.

## Limitaciones y advertencias

- Rendimiento muy bajo: accuracy de 0,1818 y F1 macro de 0,1146 indican que el modelo no ha aprendido la tarea de forma útil; probablemente predice una clase mayoritaria o está mal entrenado.
- Dataset de entrenamiento no documentado: se desconoce el dominio real, el número de clases, el equilibrio de etiquetas y la calidad de las anotaciones.
- Riesgo elevado de alucinación en sentido amplio: al ser un clasificador, el riesgo se traduce en predicciones erróneas sistemáticas sin señal de confianza calibrada.
- Limitación de contexto: 512 tokens, insuficiente para descripciones largas de averías o historiales completos.
- Limitación de idioma: el modelo base es inglés; no se declara soporte para castellano ni otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo hace desaconsejable cualquier despliegue en producción sin reentrenamiento y validación.
- Model card autogenerada sin revisión: no hay información sobre sesgos, limitaciones ni casos de uso previstos por parte del autor.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nishadva/automotive_maintenance_results
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
