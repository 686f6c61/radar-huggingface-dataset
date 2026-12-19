# SafaaYaseer/roberta-sentiment-colab

## Resumen
`SafaaYaseer/roberta-sentiment-colab` es un modelo de clasificacion de sentimiento en ingles basado en RoBERTa-base, desarrollado por Safaa Yaseer Anaam como proyecto de curso de Data Science/NLP en Google Colab. Clasifica texto en tres etiquetas: negativo, neutro y positivo. El problema que resuelve es el analisis de sentimiento de texto corto e informal (opiniones, resenas, comentarios), tarea muy extendida en pipelines de monitorizacion de marca y atencion al cliente.

Tecnicamente es un `RobertaForSequenceClassification` de 12 capas, hidden size 768, 12 cabezas de atencion y vocabulario de 50.265 tokens con BPE a nivel de byte. Tiene 124.647.939 parametros y una longitud maxima de entrada de 512 tokens. El repo ocupa 0,6 GB e incluye pesos en `safetensors` y `onnx`. Su relevancia es limitada: es un modelo de estudiante con 52 descargas y sin metricas publicadas, pero sirve como ejemplo ligero y desplegable de clasificacion de sentimiento en entornos con recursos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (`RobertaForSequenceClassification`), transformer encoder |
| Parametros totales | 124.647.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

Detalles adicionales de la model card: 12 capas, hidden size 768, 12 cabezas de atencion, vocabulario de 50.265 tokens (byte-level BPE), etiquetas `0 negative`, `1 neutral`, `2 positive`.

## Arquitectura y entrenamiento
Se trata de un transformer encoder de la familia RoBERTa-base, con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, adaptado a clasificacion de secuencias mediante una cabeza de clasificacion sobre el token de pooling. La model card indica que el trabajo consistio en cargar el modelo y el tokenizador en Google Colab, probarlos con frases de ejemplo, guardar el modelo en `safetensors` y subirlo al Hub, ademas de construir un Space de Gradio.

No se documenta el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si hubo ajuste fino con RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal u otras). No hay informacion sobre hiperparametros, epocas, tasa de aprendizaje ni proceso de evaluacion.

## Capacidades
- Clasificacion de texto en ingles en tres clases de sentimiento: negativo, neutro y positivo.
- Salida con puntuacion de confianza por clase (la demo en Gradio muestra la probabilidad de cada etiqueta).
- Uso directo con `transformers` mediante `pipeline("text-classification")` y con `top_k=None` para obtener todas las etiquetas.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` segun los tags del Hub.
- Exportacion a ONNX disponible en el repositorio.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no; solo ingles.

## Casos de uso
- Analisis de resenas de producto: clasificar resenas cortas de comercio electronico en positivo, neutro o negativo para agregar puntuaciones por producto y detectar caidas de satisfaccion. Es adecuado por su tamano reducido y su latencia baja en CPU.
- Monitorizacion de redes sociales: procesar comentarios y menciones en ingles para medir el sentimiento de una marca a lo largo del tiempo, con un pipeline batch sobre textos de menos de 512 tokens.
- Enrutado de tickets de soporte: etiquetar el tono de los mensajes entrantes para priorizar los negativos hacia agentes humanos y automatizar los neutros.
- Analisis de encuestas abiertas (NPS): clasificar respuestas libres en ingles y calcular la proporcion de detractores y promotores sin revision manual.
- Filtrado previo en pipelines de moderacion: marcar contenido claramente negativo como senal auxiliar antes de un modelo de moderacion mas costoso.
- Demo interactiva y prototipado: desplegar el Space de Gradio para validar rapidamente la utilidad de la clasificacion de sentimiento antes de invertir en un modelo mayor.
- Etiquetado asistido en investigacion: preetiquetar corpus en ingles para acelerar la anotacion manual, revisando despues los casos de baja confianza.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, matriz de confusion ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,6 M de parametros) mas overhead de activaciones; en la practica cabe en cualquier GPU con 1 GB o mas.
- En fp16 o bf16, los pesos ocupan unos 0,25 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por frase. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer y tambien en entornos sin GPU (Colab CPU, portatiles).
- Opciones de despliegue: `transformers` con `pipeline`, ONNX Runtime (hay pesos ONNX en el repo), Text Embeddings Inference (tag `text-embeddings-inference`), Hugging Face Inference Endpoints (tag `endpoints_compatible`) y el Space de Gradio del autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| SafaaYaseer/roberta-sentiment-colab | 124,6 M | 512 tokens | ingles | MIT | no disponible |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | ingles | MIT | no consultado en esta ficha |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | ingles | Apache 2.0 | no consultado en esta ficha |
| nlptown/bert-base-multilingual-uncased-sentiment | ~178 M | 512 tokens | multilingue | MIT | no consultado en esta ficha |

Nota: los datos de los modelos comparables no proceden de la informacion proporcionada en esta busqueda; se incluyen solo como referencia de categoria y deberian verificarse en sus respectivas model cards.

## Limitaciones y advertencias
- Solo ingles: no procesa correctamente texto en otros idiomas, incluido el arabe (el autor remite a otro proyecto para arabe).
- Funciona mejor con texto corto e informal; el sarcasmo y las opiniones mixtas se clasifican mal con frecuencia, segun la propia model card.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de etiquetas erroneas con alta confianza en dominios distintos al de entrenamiento.
- No se documenta el dataset de entrenamiento ni el proceso de evaluacion, por lo que no hay garantia de calidad ni de ausencia de sesgos de dominio.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones adicionales conocidas.
- Modelo de estudiante con 52 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Longitud maxima de 512 tokens: los textos mas largos se truncan, lo que puede perder informacion relevante en resenas extensas.
- Para produccion se recomienda validar con un conjunto propio etiquetado y considerar modelos de sentimiento con metricas publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SafaaYaseer/roberta-sentiment-colab
- Space de demo: https://huggingface.co/spaces/SafaaYaseer/roberta-sentiment-analysis
- Proyecto de sentimiento en arabe del mismo autor: https://huggingface.co/SafaaYaseer/saf-arabic-nlp-project
