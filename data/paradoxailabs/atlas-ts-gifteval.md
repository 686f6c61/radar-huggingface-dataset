# PARADOXAIlabs/atlas-ts-gifteval

## Resumen

Atlas-TS es un conjunto de modelos de prediccion de series temporales desarrollado por ParadoxAI Lab y publicado en el repositorio `PARADOXAIlabs/atlas-ts-gifteval`. Se trata de un forecaster de tamano reducido (entre 1,07 y 1,96 millones de parametros por modelo, por debajo del limite de 10 millones impuesto por el benchmark) entrenado desde cero sobre el split de entrenamiento de cada configuracion del benchmark GIFT-Eval, sin preentrenamiento ni datos externos.

El objetivo del modelo es proporcionar predicciones cuantiles calibradas en 97 configuraciones del benchmark GIFT-Eval, cubriendo dominios como energia, transporte, salud, naturaleza, ventas y operaciones web/cloud. La prediccion final de cada configuracion es la media de los cuantiles producidos por tres modelos entrenados con semillas distintas.

Su relevancia radica en que demuestra que modelos muy pequenos, entrenados de forma aislada por configuracion y sin fuga de datos, pueden superar a la linea base Seasonal Naive en la mayoria de configuraciones: el modelo obtiene un MASE relativo de 0,810 y un CRPS relativo de 0,559 en el conjunto de las 97 configuraciones (valores inferiores a 1,0 indican mejora sobre Seasonal Naive).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting de series temporales en PyTorch; no se especifica si es transformer, MLP o hibrida) |
| Parametros totales | 1,07M - 1,96M por modelo (uno por configuracion de GIFT-Eval) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de cada configuracion de GIFT-Eval) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio PyTorch, 1,7 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si emplea un transformer, una red MLP, un modelo hibrido o un enfoque estadistico aprendido. Lo que si se documenta es el regimen de entrenamiento: cada modelo se entrena desde cero exclusivamente sobre el split de entrenamiento de su configuracion de GIFT-Eval, sin preentrenamiento, sin datos externos y sin acceso a datos del periodo de test (`testdata_leakage: No`, tipo de leaderboard `deep-learning`). El tamano de cada modelo queda acotado entre 1,07 y 1,96 millones de parametros, respetando el limite de 10 millones del benchmark.

La prediccion combina tres modelos entrenados con semillas diferentes: la salida final es la media de los cuantiles de los tres. Esta agregacion por ensembling de semillas actua como tecnica de reduccion de varianza en la prediccion probabilistica. El repositorio almacena los pesos exactos de la ejecucion enviada al leaderboard de GIFT-Eval (PR #293, en revision), junto con el log de entrenamiento y los ficheros de resultados.

## Capacidades

- Prediccion probabilistica de series temporales mediante cuantiles, evaluada con CRPS.
- Forecasting univariante y multivariante (en los datasets multivariantes se predice variate a variate).
- Soporte de horizontes cortos, medios y largos segun las configuraciones de GIFT-Eval (55 configuraciones short, 21 medium y 21 long).
- Cobertura de multiples frecuencias temporales: 5 minutos, 10 minutos, 15 minutos, horaria, diaria, semanal y mensual.
- Evaluacion sobre 7 dominios: Econ/Fin, Energy, Healthcare, Nature, Sales, Transport y Web/CloudOps.
- Sin capacidades de generacion de texto, codigo, vision, tool calling ni agentes: es un modelo puramente numerico de forecasting.

## Casos de uso

- Prediccion de demanda electrica: el modelo obtiene un MASE relativo de 0,706-0,935 en las configuraciones de `electricity`, por lo que es adecuado para planificacion de carga a horizontes de 15 minutos, hora, dia y semana en operadores de red.
- Monitorizacion de infraestructura cloud: en el dominio Web/CloudOps (20 configuraciones, MASE relativo 0,784, CRPS relativo 0,511) el modelo sirve para anticipar consumo de almacenamiento y carga en clusters tipo BitBrains.
- Prevision de trafico urbano: en las configuraciones de `loop_seattle` (sensores de autopista) el MASE relativo oscila entre 0,574 y 0,802, util para sistemas de gestion de trafico y peajes dinamicos.
- Planificacion sanitaria: el dominio Healthcare presenta el mejor rendimiento relativo (MASE 0,523, CRPS 0,488), adecuado para prevision de ocupacion hospitalaria (`hospital`) y mortalidad por COVID (`covid_deaths`).
- Prevision de ventas jerarquicas: en `hierarchical_sales` el MASE relativo es 0,719-0,723, aplicable a planificacion de inventario y reposicion en retail.
- Prediccion meteorologica a corto plazo: en `jena_weather` el CRPS relativo llega a 0,189-0,389, util para ajuste de modelos de demanda dependiente del clima.
- Investigacion reproducible en benchmarking: al publicar los pesos exactos y los logs de la ejecucion enviada a GIFT-Eval, permite replicar y auditar resultados en el leaderboard.

## Benchmarks y rendimiento

Resultados oficiales sobre las 97 configuraciones de GIFT-Eval. Metricas relativas a Seasonal Naive (media geometrica; menor es mejor; 1,0 = Seasonal Naive):

| Subconjunto | Configuraciones | MASE (rel.) | CRPS (rel.) |
|---|---|---|---|
| Todas | 97 | 0,810 | 0,559 |
| Short | 55 | 0,771 | 0,579 |
| Medium | 21 | 0,827 | 0,520 |
| Long | 21 | 0,900 | 0,547 |

Por dominio:

| Dominio | Configuraciones | MASE (rel.) | CRPS (rel.) |
|---|---|---|---|
| Econ/Fin | 6 | 0,832 | 0,781 |
| Energy | 32 | 0,971 | 0,701 |
| Healthcare | 5 | 0,523 | 0,488 |
| Nature | 15 | 0,812 | 0,421 |
| Sales | 4 | 0,737 | 0,440 |
| Transport | 15 | 0,672 | 0,501 |
| Web/CloudOps | 20 | 0,784 | 0,511 |

El modelo supera a Seasonal Naive en MASE en 77 de 97 configuraciones y en CRPS en 94 de 97. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por modelo (1,07M-1,96M de parametros en precision completa ocupan unos pocos MB; el repositorio de 1,7 GB incluye los pesos de todas las configuraciones y sus ficheros de log/resultados).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para inferencia dado el tamano.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (la libreria indicada en el repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos de forecasting en la informacion disponible. El benchmark GIFT-Eval sirve como marco comun de evaluacion, pero la ficha no incluye resultados de terceros para contrastar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas-TS (este modelo) | 1,07M-1,96M por configuracion | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de GIFT-Eval | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cada modelo se entrena de forma aislada por configuracion: no es un modelo fundacional de proposito general y no se garantiza su transferencia a series temporales fuera de las 97 configuraciones de GIFT-Eval.
- El rendimiento relativo empeora en horizontes largos (MASE relativo 0,900 frente a 0,771 en short).
- Algunas configuraciones presentan un rendimiento claramente inferior a Seasonal Naive, como `ett2/W/short` (MASE relativo 5,098, CRPS relativo 2,529) o `ett2/D/short` (MASE relativo 1,339).
- El dominio Energy es el mas debil en agregado (MASE relativo 0,971), practicamente a la par de la linea base.
- La arquitectura interna y los detalles de entrenamiento (datos, hiperparametros, funcion de perdida) no estan documentados en la model card, lo que limita la evaluacion tecnica y la reproducibilidad completa.
- El PR #293 del leaderboard de GIFT-Eval figura como "under review", por lo que los resultados aun no han sido validados de forma definitiva por el mantenedor del benchmark.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales relevantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-ts-gifteval
- Pull request en el leaderboard de GIFT-Eval: https://github.com/SalesforceAIResearch/gift-eval/pull/293
