# Sassa3/imdb-roberta-sentiment

## Resumen

`Sassa3/imdb-roberta-sentiment` es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino (*fine-tuning*) de `roberta-base` sobre el conjunto de datos IMDB de reseñas cinematográficas (`stanfordnlp/imdb`). Lo publica el usuario Sassa3 en Hugging Face y su tarea es la clasificación binaria de sentimiento: asignar a cada reseña la etiqueta `negative` o `positive`.

El modelo tiene 124.647.170 parámetros (aproximadamente 125 millones), la arquitectura propia de RoBERTa-base, y una longitud máxima de secuencia de 512 tokens durante el entrenamiento. Su relevancia es práctica: ofrece una línea base lista para usar en análisis de sentimiento en inglés, con pesos en safetensors y también en ONNX (float32 e int8), lo que permite ejecutarlo tanto en servidores con PyTorch como en navegador mediante Transformers.js.

El autor reporta una precisión del 95,52 % sobre las 25.000 reseñas de test de IMDB. No se ha publicado información sobre la licencia, los datos exactos de preentrenamiento ni benchmarks adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`, 2 etiquetas) |
| Parámetros totales | 124.647.170 (aproximadamente 125 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantización | float32 (ONNX) e int8 (ONNX cuantizado, aproximadamente 125 MB); los pesos PyTorch se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | `model.safetensors`, `onnx/model.onnx` (float32), `onnx/model_quantized.onnx` (int8) |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base`, un transformer encoder con atención bidireccional, y le añade una cabeza de clasificación de secuencias con dos clases (`negative`, `positive`). El ajuste fino se realizó sobre 25.000 reseñas de entrenamiento de IMDB, de las cuales 2.000 se reservaron como validación durante el entrenamiento. La configuración reportada es de 3 épocas, tamaño de lote 16, longitud máxima de secuencia 512 y tasa de aprendizaje 2e-5.

No se documenta en la model card el número de tokens del preentrenamiento de RoBERTa, la composición del corpus original ni el uso de técnicas de alineación como RLHF o DPO, que no son habituales en un modelo de clasificación de este tipo. Tampoco se describe ninguna innovación técnica adicional más allá del propio ajuste fino supervisado.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés.
- Clasificación de secuencias de hasta 512 tokens, adecuada para reseñas y documentos de longitud media.
- Devuelve etiquetas y puntuaciones de confianza mediante el pipeline `text-classification` de Transformers.
- Ejecución en navegador mediante ONNX y Transformers.js (versiones float32 e int8).
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles, según las etiquetas del Hub.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Análisis de opiniones en tiendas online: clasificación automática de reseñas de producto en inglés para calcular puntuaciones agregadas de satisfacción y detectar reseñas negativas que requieran atención.
- Monitorización de reputación en medios y redes: procesar menciones de marca en inglés (hasta 512 tokens) y separar comentarios positivos de negativos para paneles de seguimiento.
- Filtrado de reseñas para moderación: detectar automáticamente reseñas claramente negativas o positivas antes de la revisión humana, reduciendo el volumen a revisar.
- Investigación en procesamiento del lenguaje natural: línea base reproducible con precisión reportada (95,52 %) sobre IMDB para comparar experimentos de clasificación de sentimiento.
- Clasificación en el navegador: uso de las variantes ONNX (incluida la int8 de unos 125 MB) con Transformers.js en aplicaciones web que deban procesar reseñas sin enviar datos a un servidor.
- Enrutamiento de tickets o comentarios: preclasificación de mensajes de clientes en inglés para dirigirlos a los equipos o flujos adecuados según el tono.
- Extracción de señales para sistemas de recomendación: incorporar la polaridad de reseñas como característica adicional en pipelines de ranking o de calidad de catálogo.

## Benchmarks y rendimiento

Datos reportados por el autor sobre las 25.000 reseñas de test de IMDB:

| Métrica | Valor |
|---|---|
| Accuracy | 95,52 % |
| Accuracy de validación (épocas 1-3) | 94,77 % / 95,14 % / 95,52 % |
| Matriz de confusión (TN / FP / FN / TP) | 11.892 / 608 / 513 / 11.987 |

No se han publicado resultados adicionales de benchmarks (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un clasificador) en la información disponible. No hay comparaciones oficiales con otros modelos en la model card.

## Requisitos de hardware

- Inferencia en precisión completa: aproximadamente 0,5 GB de memoria para los pesos float32 (125 M de parámetros), más el estado de activaciones según la longitud de secuencia.
- Variante ONNX int8: unos 125 MB de pesos, apta para equipos con poca memoria y para el navegador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en tarjetas de consumo como GTX 1660, RTX 3060 o superiores, así como en A100 o H100 sin aprovechamiento intensivo de su capacidad.
- Cabe en GPU de consumo y también en CPU, con latencias mayores.
- Opciones de despliegue: PyTorch con Transformers, ONNX Runtime, Transformers.js, Text Embeddings Inference y endpoints compatibles indicados en las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sassa3/imdb-roberta-sentiment | 124,6 M | 512 tokens | 95,52 % accuracy en IMDB test | no disponible | Hugging Face |
| `roberta-base` sin ajustar | 124,6 M | 512 tokens | no disponible (no es clasificador de sentimiento) | no disponible en la información | Hugging Face |
| Otros clasificadores de sentimiento en IMDB | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Entrenado únicamente en inglés: no se debe esperar buen rendimiento en castellano ni en otros idiomas.
- Dominio restringido a reseñas cinematográficas de IMDB; el rendimiento fuera de ese dominio (opiniones de producto, redes sociales, texto técnico) no está validado.
- Límite de 512 tokens: las reseñas o documentos más largos se truncan, lo que puede perder información relevante.
- Riesgo de alucinación en el sentido de falsos positivos o negativos: la matriz de confusión muestra 608 falsos positivos y 513 falsos negativos sobre 25.000 ejemplos.
- Sesgos no documentados: no se ha publicado análisis de sesgos por género, origen o tipo de película.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o revisar el repositorio antes de usarlo en producción.
- Modelo pequeño y de un solo autor, con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia de revisión por la comunidad ni de mantenimiento continuado.
- No se documenta el proceso de validación fuera de IMDB ni pruebas de robustez frente a texto adversarial u ortografía informal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sassa3/imdb-roberta-sentiment
- Demo en navegador (Space): https://huggingface.co/spaces/Sassa3/imdb-sentiment-demo
- Conjunto de datos IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
