# optimumPride/out-roberta-airline-full-3e-05

## Resumen

`optimumPride/out-roberta-airline-full-3e-05` es un modelo de clasificación de texto obtenido mediante fine-tuning de `FacebookAI/roberta-base` sobre un conjunto de datos no especificado por el autor (la model card indica "unknown dataset"). El nombre del repositorio sugiere un dominio de aerolíneas ("airline"), pero el autor no documenta la composición ni el origen de los datos de entrenamiento. El modelo tiene 124,6 millones de parámetros y un tamaño de repositorio de 0,5 GB, coherente con los pesos en safetensors de una arquitectura RoBERTa base.

El modelo se distribuye bajo licencia MIT y está etiquetado para `text-classification` con compatibilidad con `text-embeddings-inference` y endpoints. No dispone de descargas ni likes en el momento de la consulta, y la model card es la generada automáticamente por el `Trainer` de Hugging Face, por lo que carece de documentación sobre usos previstos, limitaciones o datos.

Por su naturaleza, es un modelo encoder-only de propósito específico: no genera texto ni mantiene conversaciones, sino que asigna una etiqueta a una secuencia de entrada. Resulta relevante únicamente como punto de partida para tareas de clasificación de dominios concretos (por ejemplo, intenciones de clientes en atención al cliente aeronáutica) o como referencia para reproducir el pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | 124.647.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa base admite hasta 512 tokens; el autor no lo declara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con un vocabulario BPE de aproximadamente 50.000 tokens. Sobre esa base se añade una cabeza de clasificación de secuencia. El entrenamiento se realizó con los siguientes hiperparámetros declarados: learning rate 3e-05, batch size de entrenamiento 32, batch size de evaluación 128, optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal con 115 pasos de warmup, 3 épocas y precisión mixta nativa (AMP). Se ejecutaron 963 pasos en total (321 por época).

No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo aumento de datos ni si se aplicó algún tipo de regularización adicional. Tampoco se documenta el número de clases ni la distribución de etiquetas del problema de clasificación. Las versiones de framework declaradas son Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto por secuencia: asigna una etiqueta a una entrada de texto completa.
- Extracción de embeddings contextuales de RoBERTa base (representación del token `[CLS]` o pooling medio), reutilizable para otras tareas.
- Fine-tuning adicional sobre el propio checkpoint para nuevas taxonomías de clasificación.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta visión, audio ni modalidades distintas de texto.
- Capacidades multilingües: no documentadas; el modelo base RoBERTa está entrenado principalmente en inglés, pero el autor no declara idiomas.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificación de intenciones en atención al cliente aeronáutica: el nombre del repositorio sugiere este dominio; el modelo puede etiquetar consultas entrantes (cambios de vuelo, equipaje, reembolsos) si la taxonomía coincide con la del entrenamiento.
- Enrutamiento de tickets de soporte: usar la etiqueta predicha para derivar cada mensaje al equipo adecuado dentro de un sistema de ticketing.
- Moderación o triaje de reseñas: clasificar opiniones de pasajeros en categorías predefinidas antes de un análisis más profundo.
- Filtrado previo en pipelines de datos: descartar o etiquetar grandes volúmenes de texto con un encoder de 124 M de parámetros, barato en cómputo frente a modelos generativos.
- Extracción de features para un clasificador descendente: congelar el encoder y usar sus embeddings como entrada de un modelo ligero (regresión logística, gradient boosting).
- Baseline de referencia en experimentos de clasificación: comparar nuevas aproximaciones contra un fine-tuning estándar de RoBERTa con hiperparámetros documentados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (el model-index oficial no contiene entradas; los datos provienen de la tabla de la model card):

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Validation loss | 0,7332 | 0,7397 | 0,8629 |
| Macro F1 | 0,8034 | 0,8143 | 0,8127 |
| Accuracy | 0,8506 | 0,8597 | 0,8566 |

El mejor punto en validación es la época 2 (loss 0,7397, macro F1 0,8143, accuracy 0,8597); la época 3 muestra sobreajuste (loss sube a 0,8629). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más activaciones; en fp16, alrededor de 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia por lotes pequeños (GTX 1650, RTX 3060, RTX 4090, A100, H100). Para entrenamiento, una RTX 3090 o superior con batch size 32 es suficiente.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con soporte CUDA de los últimos años.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (TEI), servidores de inferencia compatibles con endpoints, ONNX Runtime y TorchScript.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optimumPride/out-roberta-airline-full-3e-05 | 124,6 M | no disponible | Clasificación de texto | MIT | Hugging Face |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | Modelo base (MLM) | MIT | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |

La comparación es estructural: los tres alternativos son modelos base sin fine-tuning para clasificación, por lo que no son directamente comparables en accuracy sobre la tarea específica de este checkpoint. No se dispone de benchmarks cruzados publicados.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el dominio exacto, el número de clases y la distribución de etiquetas, lo que impide evaluar su generalización.
- Riesgo de sobreajuste: la pérdida de validación aumenta en la época 3 (0,8629 frente a 0,7397 en la época 2), por lo que el checkpoint final no es el óptimo en validación.
- Sesgos desconocidos: al no documentarse los datos, no es posible evaluar sesgos demográficos, geográficos o de otro tipo.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Idiomas no declarados: el modelo base RoBERTa está orientado al inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su calidad más allá de las métricas declaradas por el propio autor.
- La model card es autogenerada y contiene secciones "More information needed"; no debe tratarse como documentación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/optimumPride/out-roberta-airline-full-3e-05
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Documentación de Transformers: https://huggingface.co/docs/transformers
