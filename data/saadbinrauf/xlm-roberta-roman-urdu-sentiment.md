# saadbinrauf/xlm-roberta-roman-urdu-sentiment

## Resumen

El modelo `saadbinrauf/xlm-roberta-roman-urdu-sentiment` es un clasificador de sentimiento de tres clases (`negative`, `neutral`, `positive`) obtenido mediante ajuste fino de `FacebookAI/xlm-roberta-base` sobre texto real code-mixed en roman urdu e ingles. Lo publica el usuario de Hugging Face saadbinrauf como version de produccion (v1).

El problema que resuelve es el analisis de sentimiento en roman urdu, una variante del urdu escrita con alfabeto latino que aparece mezclada con ingles en redes sociales y comentarios. Es relevante porque los modelos habituales de sentimiento entrenados en ingles o en urdu nativo tienen dificultades con este registro, y porque el autor ha publicado el checkpoint junto con la demo y las metricas de evaluacion sobre un conjunto de test etiquetado.

Arquitectura transformer encoder basada en XLM-RoBERTa con cabeza de clasificacion secuencial de tres clases. Cuenta con 278.045.955 parametros segun los metadatos del Hub, un repo de 4,5 GB en formato safetensors y una licencia no disponible. No se especifica longitud maxima de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con cabeza de clasificacion secuencial |
| Parametros totales | 278.045.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (base XLM-RoBERTa: 512 tokens, segun el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur, en (ademas, roman urdu code-mixed, segun el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/xlm-roberta-base |
| Pipeline | text-classification |
| Etiquetas de salida | negative, neutral, positive |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingue, y anade una cabeza de clasificacion para tres clases de sentimiento. El ajuste fino se realizo sobre el dataset `junaid008/pak_roman_urdu_sentiment`, con aproximadamente 30.000 muestras reales de texto code-mixed en roman urdu e ingles. El autor indica que se entreno sin label smoothing para evitar la compresion de probabilidades y obtener salidas de confianza de forma natural.

La model card no detalla hiperparametros (learning rate, batch size, epocas, precision numerica), composicion exacta del split de entrenamiento ni si hubo tecnicas adicionales de regularizacion. Si se documentan las metricas finales sobre el conjunto de test: accuracy 0,7379, F1 macro 0,7320, F1 ponderado 0,7368 y perdida de test 0,7514.

## Capacidades

- Clasificacion de sentimiento en tres clases: `negative`, `neutral` y `positive`.
- Manejo de texto code-mixed roman urdu e ingles escrito en alfabeto latino.
- Devuelve etiquetas con puntuaciones de probabilidad al estilo de los modelos de `text-classification` de Hugging Face.
- Orientado a textos cortos, propios de redes sociales y comentarios.
- No se documenta soporte de tool calling, generacion de texto, matematicas, vision, audio, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de agente ni de razonamiento multi-step.

## Casos de uso

- Analisis de sentimiento en redes sociales: clasificar comentarios y publicaciones en roman urdu e ingles mezclado para medir el tono de conversaciones sobre una marca o evento. El entrenamiento sobre aproximadamente 30.000 muestras reales del dominio social es adecuado para este uso.
- Monitorizacion de reputacion online: procesar grandes volumenes de menciones en roman urdu para alertar cuando dominan las categorias `negative`.
- Atencion al cliente automatizada: etiquetar el sentimiento de tickets y mensajes de clientes antes de enrutarlos o priorizar los negativos. Funciona como modelo de triaje, no como modelo generativo.
- Analisis de mercados y opinion publica: clasificar respuestas abiertas de encuestas o foros en roman urdu para generar indicadores agregados por clase.
- Filtrado de contenido y moderacion: detectar mensajes claramente negativos como primera etapa de pipelines de moderacion, con revision humana posterior dado el accuracy de alrededor del 74%.
- Investigacion en NLP code-mixed: usar el checkpoint y el dataset como referencia para estudios comparativos sobre analisis de sentimiento en roman urdu.
- Clasificacion en lotes para informes: procesar exportaciones de comentarios de apps o marketplace en roman urdu y agregar resultados por periodo o producto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (3.041 muestras):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7379 |
| F1 macro | 0,7320 |
| F1 ponderado | 0,7368 |
| Test loss | 0,7514 |

Detalle por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| negative | 0,73 | 0,79 | 0,76 | 1.051 |
| neutral | 0,71 | 0,64 | 0,67 | 843 |
| positive | 0,76 | 0,76 | 0,76 | 1.147 |
| weighted avg | 0,74 | 0,74 | 0,74 | 3.041 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo de pesos (278 millones de parametros); en fp16/bf16, unos 0,56 GB, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para inferencia en precision reducida; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM en fp16 y con unos 4-6 GB en fp32 considerando el framework.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Inferencia serverless de Hugging Face, y servidores tipo TGI o vLLM si se quiere exponer como API. Para entornos sin GPU, llama.cpp no es aplicable al no haber versiones GGUF publicadas; CPU con `transformers` es posible con latencia mayor.
- Latencia y throughput: no disponibles. El repo ocupa 4,5 GB, pero los pesos del modelo son de 278 millones de parametros; el tamano del repo probablemente incluye otros ficheros no detallados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saadbinrauf/xlm-roberta-roman-urdu-sentiment | 278 M | no disponible | accuracy 0,7379 en test propio | no disponible | Hub (80 descargas, 0 likes) |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | modelo base sin tarea; no aplica | MIT (modelo original) | Hub |
| otsed/roman-urdu-sentiment (alternativas de terceros) | no disponible | no disponible | no disponible | no disponible | no verificado en esta busqueda |

No se dispone de modelos comparables evaluados en el mismo conjunto de test ni de resultados publicados para hacer una comparacion cuantitativa; las alternativas de la misma categoria no se han verificado en la informacion proporcionada.

## Limitaciones y advertencias

- Accuracy de aproximadamente 74%: los errores son significativos, especialmente en la clase `neutral`, con recall de 0,64, la mas debil del conjunto.
- Riesgo de sesgo de dominio: entrenado sobre el dataset `junaid008/pak_roman_urdu_sentiment`, probablemente orientado a roman urdu paquistani; el rendimiento puede caer en otros registros o variantes.
- No es un modelo generativo: solo asigna una de tres etiquetas. No debe usarse para extraer explicaciones ni para texto libre.
- Longitud de entrada limitada por el modelo base (512 tokens); los textos mas largos requeriran truncado o segmentacion.
- Riesgo de alucinacion no aplica como tal en un clasificador, pero si son posibles falsos positivos y falsos negativos de clasificacion.
- Licencia no disponible: no se confirma el permiso para uso comercial. Antes de producción hay que verificar la licencia con el autor.
- Repo con 80 descargas y 0 likes: poca validacion externa.
- Sin informacion sobre cuantizacion ni sobre ficheros GGUF.
- El aviso de que se entreno sin label smoothing puede dar salidas de alta confianza que no estan calibradas; conviene aplicar calibracion de temperatura o validacion sobre datos propios antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saadbinrauf/xlm-roberta-roman-urdu-sentiment
- Demo Space (Gradio): https://huggingface.co/spaces/saadbinrauf/roman-urdu-sentiment-analyzer
- Dataset de entrenamiento: https://huggingface.co/datasets/junaid008/pak_roman_urdu_sentiment
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
