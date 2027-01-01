# nokkela-ai/chronos-3-base

## Resumen

Chronos-3 es una familia de modelos fundacionales de prediccion de series temporales desarrollada por Amazon Science, de la que este repositorio es una copia independiente ("fork") publicada por Nokkela.AI bajo el identificador `nokkela-ai/chronos-3-base`. El modelo base, `amazon/chronos-3-base`, tiene 473,4 millones de parametros y se distribuye en formato safetensors con licencia Apache 2.0. Resuelve el problema de la prediccion de series temporales en modo zero-shot, sin necesidad de reentrenamiento especifico por dominio.

La familia Chronos-3 incluye cinco tamanos (de 25M a 1,5B de parametros) y soporta prediccion univariante, multivariante y con covariables, con una longitud de contexto maxima de 32.768 pasos y 103 niveles de cuantil para prediccion probabilistica. Su novedad principal frente a Chronos-2 es la capacidad de "guiar" los pronosticos mediante texto en lenguaje natural y de predecir agregados (suma, maximo, minimo) sobre el horizonte de prediccion. Segun la model card, alcanza el estado del arte en precision zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME.

La relevancia actual radica en que incluso el modelo mas pequeno de la familia supera en precision a Chronos-2, y la version base ofrece una precision cercana a la mejor de la familia con aproximadamente la mitad del coste computacional de la version large, lo que la hace adecuada para despliegues en produccion con requisitos de GPU moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de prediccion de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 473.358.766 (473,4M) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico; admite direccionamiento por texto mediante un traductor LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 0,9 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer ni el numero de tokens de entrenamiento. Se trata de un modelo fundacional preentrenado para prediccion de series temporales, con soporte para series univariantes, multivariantes y con covariables informativas, y una ventana de contexto maxima de 32.768 pasos, cuatro veces mayor que los 8.192 de Chronos-2. Genera pronosticos probabilisticos en 103 niveles de cuantil (de 0,001 a 0,999), frente a los 21 niveles de su predecesor.

El preentrenamiento utiliza un conjunto de datasets publicos: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica en la informacion disponible si se emplearon tecnicas de RLHF o DPO. Como innovaciones destacables, Chronos-3 incorpora la prediccion directa de agregados (suma, maximo, minimo) sobre el horizonte de prediccion y el direccionamiento mediante texto: un LLM externo traduce una descripcion en lenguaje natural de eventos futuros (por ejemplo, el retorno de trafico tras un failover) a enunciados que el modelo lee en la fase de prediccion. La model card indica que el ajuste fino (fine-tuning) no esta disponible en el momento de publicacion.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables informativas.
- Pronostico probabilistico con 103 niveles de cuantil (de 0,001 a 0,999).
- Prediccion directa de agregados sobre el horizonte: suma, maximo y minimo de la serie.
- Direccionamiento de pronosticos mediante texto en lenguaje natural, en dos pasos: un LLM traduce el texto y `predict_df` predice con el resultado (requiere `pip install "chronos-forecasting[text]"` y credenciales de AWS; el ejemplo de la model card usa Claude en Amazon Bedrock).
- Gestion de multiples series en una misma llamada mediante columnas de identificador y marca temporal (`id_column`, `timestamp_column`, `target`).
- Integracion con el ecosistema pandas mediante la API `predict_df`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio ni tool calling; el modelo opera sobre datos numericos de series temporales.

## Casos de uso

- Prediccion de precios de electricidad: la model card incluye un ejemplo con el dataset de precios de electricidad y covariables futuras; el modelo puede generar pronosticos de 24 pasos con intervalos de cuantil, adecuado para planificacion energetica.
- Prediccion de picos de demanda: mediante la agregacion `max`, se puede pronosticar directamente el precio o la demanda maxima del dia siguiente, util para mercados de energia y gestion de capacidad.
- Gestion de capacidad en infraestructura cloud: el ejemplo de failover de la model card demuestra como guiar el pronostico de demanda de CPU con texto ("el trafico retorna el 31 de enero a las 12:00 durante unas 3 horas"), util para planificacion de recuperacion ante desastres.
- Planificacion de inventario en retail: los datasets de entrenamiento incluyen FreshRetailNet-50K, orientado a retail perecedero; el modelo puede predecir demanda con covariables y cuantiles para fijar niveles de stock.
- Deteccion de anomalias basada en desviaciones del pronostico: al disponer de cuantiles extremos (0,001 y 0,999) y contexto de 32.768 pasos, el modelo permite construir bandas de prediccion amplias y marcar observaciones fuera de rango.
- Monitorizacion de metricas de aplicaciones: el dataset Datadog/BOOM sugiere aplicaciones de observabilidad; el modelo puede pronosticar metricas de sistema y guiar la prediccion con texto ante eventos conocidos (despliegues, mantenimientos).
- Pronostico multivariante con multiples series: la API `predict_df` procesa varias series identificadas por `id_column` en una sola llamada, adecuado para paneles de cientos de series de negocio.

## Benchmarks y rendimiento

La model card afirma que Chronos-3 alcanza la mejor precision zero-shot en fev-bench, GIFT-Eval y TIME, y que incluso el modelo mas pequeno supera a Chronos-2, pero no se proporcionan cifras numericas de benchmarks en la informacion disponible.

| Benchmark | Chronos-3 | Comparativa |
|---|---|---|
| fev-bench | No se han publicado resultados numericos en la informacion disponible | Estado del arte zero-shot segun la model card |
| GIFT-Eval | No se han publicado resultados numericos en la informacion disponible | Estado del arte zero-shot segun la model card |
| TIME | No se han publicado resultados numericos en la informacion disponible | Estado del arte zero-shot segun la model card |

## Requisitos de hardware

- VRAM estimada: el modelo pesa 947 MB (473M de parametros) en safetensors; en inferencia en GPU se necesita aproximadamente 1-2 GB de VRAM segun el lote y la longitud de contexto. La model card indica que `chronos-3-base` "requiere una GPU".
- GPU recomendadas: la documentacion no especifica modelos concretos. Una RTX 4090, A100 o H100 son opciones sobradas dado el tamano; el modelo cabe con holgura en cualquier GPU consumer de 4 GB o mas.
- Despliegue: la libreria oficial es `chronos-forecasting>=3.0` (API `Chronos3Pipeline`), con soporte de `device_map="cuda"` via `from_pretrained`. La model card no menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda `chronos-3-base` frente a `large` por ofrecer precision cercana a la mitad del coste de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantiles | Guiado por texto | Agregados | Licencia |
|---|---|---|---|---|---|---|
| chronos-3-base (este) | 473M | 32.768 | 103 | Si | Si | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | Si | Si | Apache 2.0 |
| chronos-3-large | 1,5B | 32.768 | 103 | Si | Si | Apache 2.0 |
| chronos-3-tiny | 25M | 32.768 | 103 | Si | Si | Apache 2.0 |
| chronos-3-mini | 46M | 32.768 | 103 | Si | Si | Apache 2.0 |
| Chronos-2 | 28M / 120M | 8.192 | 21 | No | No | no disponible en la informacion |

Segun la model card, incluso el modelo chronos-3 mas pequeno (tiny, 25M) supera en precision a Chronos-2. No se dispone de resultados numericos de los benchmarks para comparar directamente.

## Limitaciones y advertencias

- Ceaveat de distribucion: este repositorio es un "fork" independiente de `amazon/chronos-3-base` publicado por Nokkela.AI, no el repositorio oficial de Amazon. Para codigo de produccion conviene validar el repositorio original.
- Ajuste fino no disponible: la model card indica explicitamente que el fine-tuning de Chronos-3 no esta disponible todavia ("coming soon"), a diferencia de Chronos-2.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en todo modelo generador de pronosticos, las predicciones deben tratarse con sus intervalos de cuantil, no como valores deterministas.
- Idiomas: no aplica a datos numericos; el direccionamiento por texto depende de un LLM traductor externo y requiere credenciales de AWS.
- La direccion de texto utiliza Claude en Amazon Bedrock en el ejemplo de la model card, lo que introduce una dependencia de servicio externo de pago.
- No se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la cadena de atribucion respecto al modelo original de Amazon.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/nokkela-ai/chronos-3-base
- Modelo original: https://huggingface.co/amazon/chronos-3-base
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
