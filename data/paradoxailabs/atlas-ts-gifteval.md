# PARADOXAIlabs/atlas-ts-gifteval

## Resumen

Atlas-TS es una familia de modelos de predicción de series temporales desarrollada por ParadoxAI Lab y publicada bajo el identificador `PARADOXAIlabs/atlas-ts-gifteval`. Cada configuración del benchmark GIFT-Eval cuenta con su propio modelo entrenado desde cero exclusivamente con el split de entrenamiento de esa configuración, sin preentrenamiento, sin datos externos y sin acceso al periodo de test. Los modelos tienen entre 1,07 y 1,96 millones de parámetros, muy por debajo del límite de 10 millones establecido por el benchmark.

El repositorio contiene los pesos exactos de la ejecución enviada al leaderboard de GIFT-Eval (pull request #293 de `SalesforceAIResearch/gift-eval`, en revisión), junto con los registros de entrenamiento y los ficheros de resultados. La predicción de cada configuración es la media de los cuantiles de tres modelos entrenados con semillas distintas, lo que proporciona una distribución predictiva en lugar de una única trayectoria puntual. El interés actual radica en que demuestra que modelos de menos de 2 millones de parámetros, entrenados de forma aislada por configuración, superan a la línea base Seasonal Naive en la mayoría de las 97 configuraciones del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de predicción de series temporales, implementada en PyTorch) |
| Parametros totales | 1,07M–1,96M por modelo (tres modelos por configuración) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo numérico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 1,7 GB, `library_name: pytorch`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (tipo de capas, mecanismo de atención, diseño del decodificador de cuantiles). Sí especifica el régimen de entrenamiento: cada uno de los 97 modelos se entrena desde cero únicamente con el split de entrenamiento de su configuración de GIFT-Eval, sin preentrenamiento, sin datos externos y sin datos del periodo de test, lo que corresponde al tipo de leaderboard `deep-learning` con `testdata_leakage: No`. La salida es una distribución predictiva construida como media de los cuantiles de tres modelos con semillas distintas.

La evaluación sigue los splits oficiales, las longitudes de predicción y las ventanas de test rodantes del benchmark; los datasets multivariantes se predicen variable a variable. Las métricas se calculan con `evaluate_model(..., axis=None, mask_invalid_label=True, allow_nan_forecast=False)` y se expresan de forma relativa a Seasonal Naive mediante media geométrica sobre configuraciones (1,0 equivale a Seasonal Naive, valores menores son mejores).

## Capacidades

- Predicción de series temporales univariantes y multivariantes (estas últimas variable a variable).
- Generación de predicciones probabilísticas mediante cuantiles, agregados como media de tres modelos con semillas distintas.
- Cobertura de horizontes cortos, medios y largos según las configuraciones de GIFT-Eval.
- Evaluación en siete dominios: Econ/Fin, Energy, Healthcare, Nature, Sales, Transport y Web/CloudOps.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agentes ni soporte multilingüe.

## Casos de uso

- Predicción de demanda eléctrica: los modelos de las configuraciones `electricity/*` obtienen ratios MASE/SN entre 0,706 y 0,935 y CRPS/SN entre 0,540 y 0,823, por lo que son adecuados para previsión de carga a horizontes de 15 minutos, hora, día y semana en planificación de red.
- Monitorización de infraestructura cloud: las configuraciones `bitbrains_fast_storage`, `bitbrains_rnd`, `bizitobs_l2c` y `bizitobs_service` cubren métricas de almacenamiento y aplicación; el modelo permite anticipar picos de uso, aunque en `bitbrains_fast_storage` y `bitbrains_rnd` el MASE relativo supera 1,0 y conviene validar antes de usarlo como única señal.
- Previsión meteorológica local: `jena_weather` alcanza ratios MASE/SN de 0,449 a 1,057 y CRPS/SN de 0,189 a 0,389, lo que lo hace útil para predicción probabilística de variables meteorológicas a 10 minutos, hora y día.
- Gestión de tráfico y transporte: `loop_seattle` y `kdd_cup_2018` presentan ratios MASE/SN entre 0,574 y 0,817, adecuados para previsión de ocupación viaria y flujos de tráfico en ventanas de 5 minutos a diarias.
- Planificación sanitaria: las configuraciones de Healthcare obtienen un MASE relativo agregado de 0,523 y un CRPS relativo de 0,488, los mejores del benchmark por dominio; sirven para previsión de ingresos hospitalarios y mortalidad (`hospital/M/short`, `covid_deaths/D/short`).
- Previsión de ventas jerárquicas: `hierarchical_sales/D/short` y `hierarchical_sales/W/short` logran ratios MASE/SN de 0,719 y 0,723, útiles para planificación de inventario a nivel diario y semanal.
- Investigación reproducible en forecasting: al incluir los pesos exactos, los registros de entrenamiento y los ficheros de resultados del envío al leaderboard, el repositorio sirve como referencia para replicar y auditar resultados de GIFT-Eval.

## Benchmarks y rendimiento

Resultados oficiales de GIFT-Eval, ratios relativos a Seasonal Naive (media geométrica sobre configuraciones; menor es mejor, 1,0 = Seasonal Naive):

| Subconjunto | Configuraciones | MASE (rel.) | CRPS (rel.) |
|---|---|---|---|
| Todos | 97 | 0,810 | 0,559 |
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

El modelo supera a Seasonal Naive en MASE en 77 de las 97 configuraciones y en CRPS en 94 de 97. Los peores casos documentados incluyen `ett2/W/short` (MASE/SN 5,098; CRPS/SN 2,529), `bitbrains_rnd/5T/short` (MASE/SN 1,323) y `ett2/D/short` (MASE/SN 1,339). No se han publicado comparaciones con otros modelos del leaderboard en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,07–1,96 millones de parámetros por modelo y tres modelos por configuración, el peso en memoria es del orden de decenas de megabytes en precisión de entrenamiento, por lo que la inferencia cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: no se documentan; el repositorio usa PyTorch (`library_name: pytorch`), sin referencias a vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El tamaño del repositorio (1,7 GB) corresponde al conjunto de pesos de las 97 configuraciones, no a un único modelo.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con otros modelos del leaderboard GIFT-Eval. Como referencia interna, la línea base del benchmark es Seasonal Naive, frente a la cual Atlas-TS obtiene ratios agregados de 0,810 en MASE y 0,559 en CRPS. No se dispone de datos de alternativas como Chronos, TimesFM o Moirai en la información proporcionada.

## Limitaciones y advertencias

- Los modelos están entrenados de forma aislada por configuración: no existe un modelo único generalista que cubra las 97 configuraciones, sino 97 modelos independientes cuyos pesos se distribuyen en el repositorio.
- El entrenamiento se limita al split de entrenamiento de cada configuración, sin datos externos; el rendimiento fuera de la distribución de esos datasets no está caracterizado.
- En 20 de las 97 configuraciones el MASE es peor que Seasonal Naive, con casos severos como `ett2/W/short` (5,098 veces Seasonal Naive) y `ett2/D/short` (1,339).
- El envío al leaderboard está en revisión (pull request #293); los resultados no están confirmados oficialmente en el momento de redactar esta ficha.
- La arquitectura interna, la longitud de contexto y los detalles de entrenamiento no están documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre el rendimiento en producción ni sobre sesgos en los datasets de origen.
- El repositorio no registra descargas ni likes, y no se documentan demos ni servicios alojados.

## Enlaces

- Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-ts-gifteval
- Pull request de GIFT-Eval: https://github.com/SalesforceAIResearch/gift-eval/pull/293
