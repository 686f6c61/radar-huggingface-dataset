# SafaaYaseer/roberta-sentiment-colab

## Resumen
`SafaaYaseer/roberta-sentiment-colab` es una copia derivada de `cardiffnlp/twitter-roberta-base-sentiment-latest`, un clasificador de sentimiento en tres clases (negativo, neutro, positivo) para texto informal en ingles. Lo publica Safaa Yaseer Anaam como trabajo de curso de Data Science / NLP realizado en Google Colab. No hay entrenamiento ni fine-tuning propios: los pesos son identicos a los del modelo original de Cardiff NLP y los unicos cambios son la conversion a `safetensors`, la publicacion en el Hub y anadir una copia ONNX cuantizada a 8 bits para una demo estatica en el navegador.

El modelo original se basa en una arquitectura RoBERTa-base con 124,6 millones de parametros, 12 capas, tamano oculto de 768 y 12 cabezas de atencion, con un vocabulario de 50.265 tokens BPE y una longitud maxima de 512 tokens. Segun sus autores se entreno sobre unos 124 millones de tweets y se ajusto en el benchmark TweetEval de sentimiento, por lo que su dominio natural es texto corto, coloquial y ruidoso de redes sociales.

Su relevancia practica es acotada: resulta util como ejemplo didactico de publicacion de un modelo en el Hub y de despliegue en navegador con ONNX, y como clasificador ligero de sentimiento en ingles cuando se necesita un modelo pequeno con licencia permisiva. Para evaluaciones de produccion, conviene usar directamente el modelo original de Cardiff NLP, que recibe mantenimiento y documentacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, `RobertaForSequenceClassification`), 12 capas, hidden size 768, 12 cabezas |
| Parametros totales | 124.647.939 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Copia ONNX cuantizada a 8 bits incluida en el repositorio; el resto de formatos no disponible |
| Idiomas soportados | Ingles (segun la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors; ONNX 8-bit |
| Vocabulario | 50.265 tokens (byte-level BPE) |
| Clases | 0 = negative, 1 = neutral, 2 = positive |
| Modelo base | cardiffnlp/twitter-roberta-base-sentiment-latest (relacion: quantized) |
| Libreria | transformers |
| Tamano del repositorio | 0,6 GB |
| Descargas / likes | 96 / 0 |

## Arquitectura y entrenamiento
El modelo es un RoBERTa-base con cabeza de clasificacion de secuencia para tres etiquetas. La configuracion declarada en la model card es de 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y 50.265 tokens en un vocabulario byte-level BPE, con longitud maxima de 512 tokens. Los 124.647.939 parametros corresponden a los pesos completos registrados en los metadatos del Hub.

No hay entrenamiento asociado a este repositorio: el autor indica explicitamente que no ha realizado fine-tuning y que los pesos son los del modelo de Cardiff NLP. Segun sus autores, el original se entreno con aproximadamente 124 millones de tweets y despues se ajusto en el benchmark TweetEval de analisis de sentimiento, con datos de `tweet_eval` (articulo asociado: arXiv 2202.03829, TimeLMs). Los cambios de este repositorio se limitan a guardar los pesos en `safetensors`, publicarlos en el Hub y anadir una exportacion ONNX cuantizada a 8 bits junto con una Space estatica que ejecuta el modelo en el navegador. No hay innovaciones tecnicas adicionales declaradas (ni decodificacion especulativa, ni atencion lineal, ni capas MoE).

## Capacidades
- Clasificacion de sentimiento en ingles en tres clases: negativo, neutro y positivo, con probabilidades por clase mediante `top_k=None`.
- Procesamiento de texto corto e informal propio de redes sociales (tweets y comentarios).
- Integracion directa con `transformers` (`pipeline("text-classification", ...)`), ademas de ejecucion con ONNX.
- Despliegue en el navegador mediante la copia ONNX 8-bit y la Space `SafaaYaseer/roberta-sentiment-analysis`.
- Compatibilidad con Text Embeddings Inference y con endpoints del Hub, segun las etiquetas del repositorio.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Monitorizacion de menciones en redes sociales: clasificar automaticamente tweets y comentarios en negativo, neutro y positivo para construir paneles de reputacion de marca, aprovechando que el modelo original se ajusto sobre el benchmark TweetEval.
- Analisis rapido de encuestas abiertas y feedback de usuarios: etiquetar respuestas de texto libre en productos digitales para agrupar quejas, neutrales y elogios antes de un analisis cualitativo mas profundo.
- Moderacion preliminar de comunidad: detectar comentarios claramente negativos o agresivos en foros y chats en ingles para priorizar la revision humana, con un modelo de solo 124 M de parametros que se ejecuta en CPU.
- Demo educativa de NLP en navegador: usar la exportacion ONNX 8-bit y la Space estatica como ejemplo reproducible de extremo a extremo (Cargar modelo, exportar, cuantizar y desplegar) en cursos de Data Science.
- Clasificacion en lotes sobre datasets de tweets: procesar grandes volumenes de texto corto con `safetensors` y `pipeline`, ya que el modelo cabe en memoria de GPU de consumo y admite ejecucion por lotes.
- Filtrado previo en pipelines de extraccion de informacion: etiquetar el sentimiento de comentarios antes de alimentar modelos mayores (resumen o generacion), reduciendo el numero de entradas que requieren procesamiento caro.
- Ejecucion en entornos sin GPU: la copia ONNX cuantizada a 8 bits permite inferencia en navegador y en dispositivos modestos, util para demos publicas sin infraestructura dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente remite al benchmark TweetEval del modelo original de Cardiff NLP y al articulo arXiv 2202.03829 (TimeLMs), sin cifras concretas para este repositorio ni comparaciones propias.

## Requisitos de hardware
- Inferencia en GPU: el modelo completo ocupa unos 0,5 GB en `safetensors` en precision completa (fp32) con 124,6 M de parametros y aproximadamente 0,25 GB en fp16/bf16; la copia ONNX 8-bit se situa en el orden de 0,12-0,15 GB.
- Caben con holgura en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso en GPU integrada, porque el uso de VRAM es inferior a 1 GB.
- En CPU: la inferencia sobre textos cortos es viable; el modelo se beneficia de ONNX para baja latencia en lotes pequenos.
- Despliegue: `transformers` (`pipeline`), ONNX Runtime, Text Embeddings Inference (etiqueta del Hub), endpoints compatibles y Spaces estaticos en navegador via ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; de forma estructural, con 12 capas y 512 tokens maximos, los costes son la de un transformer encoder pequeno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafaaYaseer/roberta-sentiment-colab | 124,6 M | 512 tokens | negative / neutral / positive | CC-BY-4.0 | Hub (96 descargas) |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | 512 tokens | negative / neutral / positive | CC-BY-4.0 | Hub, modelo original mantenido por Cardiff NLP |
| SafaaYaseer/saf-arabic-nlp-project | no disponible | no disponible | sentimiento en arabe (segun la model card) | no disponible | Hub, proyecto asociado del mismo autor |

La unica diferencia relevante frente al modelo original es la copia ONNX 8-bit y la Space de demo; el resto de parametros y la licencia son identicos. El repositorio de arabe del mismo autor se menciona en la model card como alternativa para ese idioma, pero no se aportan especificaciones tecnicas en la informacion disponible.

## Limitaciones y advertencias
- Solo ingles; la propia model card lo advierte y remite a un proyecto separado para arabe.
- Funciona mejor con texto corto e informal; el sarcasmo y las opiniones mixtas se clasifican con frecuencia de forma erronea.
- Riesgo de sesgo y de alucinacion de etiquetas: sin datos de calibracion ni evaluacion propia, la confianza mostrada por el modelo no esta validada en este repositorio.
- Sin fine-tuning: los pesos no incorporan ninguna adaptacion al dominio del autor, por lo que las diferencias frente al original son de formato y empaquetado, no de calidad.
- La licencia CC-BY-4.0 permite uso comercial siempre que se atribuya a los autores originales (Cardiff NLP); conviene verificar la procedencia al redistribuir.
- Aspectos de produccion: el modelo no tiene versionado ni mantenimiento garantizado (0 likes, 96 descargas, creado en noviembre de 2026 como trabajo academico); para produccion se recomienda usar el repositorio original de Cardiff NLP.
- La cuantizacion a 8 bits puede causar pequenas variaciones en las probabilidades respecto al modelo en fp32; no se documenta ninguna evaluacion de la perdida de precision.
- No debe citarse como un modelo entrenado por el autor: la model card indica explicitamente que los pesos son los del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SafaaYaseer/roberta-sentiment-colab
- Modelo original: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Space de demostracion: https://huggingface.co/spaces/SafaaYaseer/roberta-sentiment-analysis
- Proyecto de sentimiento en arabe del mismo autor: https://huggingface.co/SafaaYaseer/saf-arabic-nlp-project
- Articulo TimeLMs: https://arxiv.org/abs/2202.03829
