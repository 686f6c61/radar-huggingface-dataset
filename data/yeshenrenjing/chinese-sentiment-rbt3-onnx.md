# yeshenrenjing/chinese-sentiment-rbt3-onnx

## Resumen

`chinese-sentiment-rbt3-onnx` es un modelo de clasificación binaria de sentimiento en chino, publicado por el usuario yeshenrenjing en Hugging Face. Se trata de un ajuste fino (*fine-tuning*) del modelo `hfl/rbt3` sobre el conjunto de datos `seamew/ChnSentiCorp`, con etiquetas 0 para sentimiento negativo y 1 para positivo.

La particularidad del repositorio es que los pesos se distribuyen en formato ONNX, tanto en precisión FP32 como en una versión cuantizada a INT8, pensadas para la inferencia directa en navegador mediante Transformers.js. El modelo se etiqueta como compatible con Text Embeddings Inference y con endpoints compatibles, lo que facilita su despliegue en servidores sin necesidad de reexportar los pesos.

Con un tamaño de repositorio de 0,2 GB y una licencia Apache 2.0, el modelo está orientado a casos de uso ligeros de análisis de opiniones en chino, como la clasificación de reseñas o comentarios en aplicaciones web. El número de descargas registrado (28) y la ausencia de *likes* indican que es un proyecto reciente y de baja adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia `hfl/rbt3`, transformer encoder) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP32 y INT8 (cuantizacion dinamica) |
| Idiomas soportados | Chino (segun la model card; campo `languages` no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32 y `onnx/model_quantized.onnx` INT8); configuracion y tokenizador en JSON y `vocab.txt` |

## Arquitectura y entrenamiento

El modelo parte de `hfl/rbt3`, una variante de la arquitectura BERT de tres capas publicada por el grupo HFL (Hugging Face Labs / HIT), y se ha ajustado para clasificación binaria de sentimiento sobre `seamew/ChnSentiCorp`, un corpus de opiniones en chino ampliamente utilizado en tareas de análisis de sentimiento. La salida es una etiqueta binaria: 0 para negativo y 1 para positivo.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de técnicas como RLHF o DPO, ni hiperparámetros del ajuste fino. La innovación técnica destacable es la exportación a ONNX en dos variantes (FP32 e INT8 con cuantización dinámica), diseñada para ejecución en navegador con Transformers.js y para servir el modelo con infraestructura compatible con ONNX.

## Capacidades

- Clasificación binaria de sentimiento en texto en chino (negativo/positivo).
- Inferencia en navegador mediante Transformers.js con cuantización INT8.
- Despliegue en servidores compatibles con Text Embeddings Inference y endpoints compatibles.
- Procesamiento de entradas de texto cortas o medias propias de reseñas y comentarios.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de reseñas en aplicaciones web: el modelo clasifica opiniones de usuarios en chino directamente en el navegador con Transformers.js, evitando enviar datos a un servidor y reduciendo la latencia.
- Moderación de comentarios en plataformas sociales: permite filtrar automáticamente comentarios negativos en chino para su revisión, usando la versión INT8 para minimizar el coste de inferencia.
- Monitorización de opinión pública: integrado en un pipeline que recoge menciones en chino y agrega la polaridad para detectar cambios de tendencia.
- Enrutamiento de tickets de soporte: clasifica el sentimiento de las solicitudes entrantes para priorizar las negativas en la cola de atención.
- Análisis de encuestas abiertas: procesa respuestas de texto libre en chino y obtiene una métrica agregada de satisfacción.
- Clasificación en el cliente para aplicaciones móviles o de escritorio: al distribuirse en ONNX, puede ejecutarse localmente sin dependencia de servicios externos, útil en entornos con conectividad limitada o requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por el tamaño del repositorio (0,2 GB) y la arquitectura BERT de tres capas, la inferencia debería caber holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en navegador y en CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el reducido tamaño de los pesos.
- Opciones de despliegue: Transformers.js (navegador), Text Embeddings Inference, endpoints compatibles con ONNX y servidores que soporten el formato ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables, por lo que no es posible elaborar una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo se apoya en la arquitectura `hfl/rbt3` y en el corpus `seamew/ChnSentiCorp`, ambos públicos, pero no se han facilitado métricas que permitan contrastarlo con alternativas.

## Limitaciones y advertencias

- El modelo solo cubre chino; no se documenta soporte multilingüe.
- La clasificación es binaria (positivo/negativo), sin niveles intermedios ni categorías de emoción.
- No se han publicado métricas de evaluación (exactitud, F1, etc.), por lo que el rendimiento real es desconocido.
- Riesgo de alucinación no aplica de forma directa al ser un clasificador, pero sí puede haber errores de clasificación en textos ambiguos, irónicos o de dominio especializado.
- La cuantización INT8 puede degradar ligeramente la precisión respecto a la versión FP32; no se documenta la magnitud de esa degradación.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los modelos y datasets de origen (`hfl/rbt3` y `seamew/ChnSentiCorp`).
- El proyecto tiene muy baja adopción (28 descargas, 0 likes) y no se ha actualizado desde su creación, lo que supone un riesgo de mantenimiento.
- No se documenta la longitud máxima de secuencia soportada, lo que puede afectar a textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/yeshenrenjing/chinese-sentiment-rbt3-onnx
- Modelo base `hfl/rbt3`: https://huggingface.co/hfl/rbt3
- Dataset `seamew/ChnSentiCorp`: https://huggingface.co/datasets/seamew/ChnSentiCorp
- Transformers.js: https://huggingface.co/docs/transformers.js
