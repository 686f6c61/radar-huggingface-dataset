# rish-madan/chronos-3-mini

## Resumen

Chronos-3-mini es un modelo fundacional de predicción de series temporales de la familia Chronos-3, desarrollado por Amazon Science (el repositorio de este checkpoint concreto es un espejo subido por el usuario rish-madan). Resuelve el problema del forecasting zero-shot: predice valores futuros de series temporales sin necesidad de entrenamiento específico en el dominio, cubriendo escenarios univariantes, multivariantes y con covariables.

Con 46,4 millones de parámetros y un tamaño de fichero de aproximadamente 93 MB, es la segunda variante más pequeña de una familia de cinco tamaños (25M a 1,5B). Su relevancia actual radica en que amplía el contexto máximo a 32.768 pasos (frente a los 8.192 de Chronos-2), ofrece 103 niveles de cuantil para predicción probabilística y añade la capacidad de guiar los pronósticos con texto en lenguaje natural, manteniendo una precisión superior a Chronos-2 incluso en su versión más pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles de arquitectura no especificados en la información disponible) |
| Parametros totales | 46.430.990 (46,4M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales; la guía por texto depende de un LLM traductor externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención o tokenización de series temporales). Sí se especifica que pertenece a la familia Chronos-3 de Amazon Science, orientada a forecasting zero-shot univariante, multivariante y con covariables, con soporte para pronósticos agregados (suma, máximo y mínimo sobre el horizonte de predicción) y para guía mediante texto natural.

El entrenamiento se realizó sobre un conjunto de datasets públicos de series temporales, entre ellos autogluon/chronos_datasets, Salesforce/GiftEvalPretrain, Datadog/BOOM, Dingdong-Inc/FreshRetailNet-50K y hq-bench/quito-corpus. No se dispone de información sobre el número de tokens o pasos de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovación destacable, Chronos-3 introduce la posibilidad de "dirigir" el pronóstico con texto: un LLM traduce la descripción de eventos futuros a declaraciones que el modelo lee durante la predicción, aunque el modelo es preciso incluso sin esta función.

## Capacidades

- Predicción de series temporales zero-shot en modalidad univariante, multivariante y con covariables (pasadas y futuras).
- Predicción probabilística con 103 niveles de cuantil (de 0,001 a 0,999).
- Pronósticos agregados sobre el horizonte: suma, máximo y mínimo de la serie.
- Guía del pronóstico mediante texto en lenguaje natural (requiere un LLM traductor externo, por ejemplo Claude en Amazon Bedrock).
- Contexto largo de hasta 32.768 pasos, adecuado para series con estacionalidades largas o histórico extenso.
- API de alto nivel basada en pandas (`predict_df`) con soporte para múltiples series identificadas por columna de id y marca temporal.
- No dispone de fine-tuning en esta versión (la model card indica que llegará próximamente).

## Casos de uso

- Predicción de demanda eléctrica: el modelo puede pronosticar precios o consumo horario con covariables futuras (por ejemplo, calendario o temperatura prevista) gracias a su soporte de covariables y a su contexto de 32.768 pasos, que cubre varios años de histórico.
- Planificación de capacidad en infraestructura cloud: usando la guía por texto, se puede indicar un evento futuro (por ejemplo, el retorno de tráfico tras un failover) y obtener el pronóstico de demanda de CPU ajustado a ese escenario.
- Gestión de inventario y retail: con datasets como FreshRetailNet-50K en el entrenamiento, el modelo es adecuado para predecir ventas diarias por tienda y producto, incluyendo el pico máximo esperado mediante pronósticos agregados.
- Monitorización de métricas de observabilidad: para métricas tipo Datadog/BOOM, el modelo puede generar bandas de predicción con cuantiles extremos (0,001 y 0,999) que sirvan para definir umbrales de alerta dinámicos.
- Forecasting financiero y de series macroeconómicas: la capacidad multivariante permite modelar varias series correlacionadas simultáneamente sin entrenamiento específico.
- Despliegue en dispositivos edge: con 46M de parámetros y 93 MB en safetensors, puede ejecutarse en CPU con pocos núcleos para pronósticos de baja latencia en entornos con recursos limitados.
- Evaluación comparativa de modelos de forecasting: al estar integrado en los leaderboards fev-bench, GIFT-Eval y TIME, sirve como baseline reproducible en estudios de investigación.

## Benchmarks y rendimiento

Habilidad probabilística relativa a la baseline Seasonal Naive en porcentaje (mayor es mejor). Métrica SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 57,0 | 48,3 |
| chronos-3-base | 53,1 | 56,5 | 48,1 |
| chronos-3-small | 52,6 | 55,9 | 47,8 |
| chronos-3-mini | 51,2 | 55,0 | 46,9 |
| chronos-3-tiny | 49 (valor truncado en la información disponible) | no disponible | no disponible |

La model card indica que incluso el modelo más pequeño de la familia supera a Chronos-2, aunque no se incluyen los valores numéricos de Chronos-2 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 92,9 MB en safetensors; en fp32 serían aproximadamente 0,19 GB solo de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre, incluyendo el batching de múltiples series.
- GPU recomendadas: no requiere GPU; la model card lo recomienda para dispositivos edge y CPU con pocos núcleos. En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) es sobrada; para alto rendimiento en GPU se sugiere chronos-3-small o superior.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: librería `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")` o en CPU; la guía por texto requiere `chronos-forecasting[text]>=3.0` y credenciales de AWS para Bedrock. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto máx. | Cuantiles | Guía por texto | Fine-tuning | Licencia |
|---|---|---|---|---|---|---|
| chronos-3-mini | 46M | 32.768 | 103 | Sí | No (próximamente) | Apache 2.0 |
| chronos-3-tiny | 25M | 32.768 | 103 | Sí | No (próximamente) | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | Sí | No (próximamente) | Apache 2.0 |
| Chronos-2 | 28M y 120M | 8.192 | 21 | No | Sí | no disponible en la información |

En rendimiento, chronos-3-mini obtiene 51,2 en fev-bench, 55,0 en GIFT-Eval y 46,9 en TIME, por encima de chronos-3-tiny (49 en fev-bench) y por debajo de chronos-3-small (52,6 / 55,9 / 47,8). La model card afirma que toda la familia Chronos-3 supera a Chronos-2, pero no se aportan cifras concretas de Chronos-2.

## Limitaciones y advertencias

- Esta versión de Chronos-3 no soporta fine-tuning (la model card indica "coming soon"), lo que limita la adaptación a dominios muy específicos.
- La guía por texto depende de un LLM externo (Claude en Amazon Bedrock) y de credenciales de AWS; no es una capacidad autónoma del modelo.
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento en dominios fuera de los datasets de entrenamiento.
- El contexto máximo es de 32.768 pasos; series más largas requerirán truncado o ventanas deslizantes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datasets de entrenamiento si se redistribuye el modelo.
- El checkpoint consultado es un espejo subido por un usuario (rish-madan) con 0 descargas y 0 likes; para producción se recomienda usar el checkpoint oficial `amazon/chronos-3-mini`.
- No se especifican tipos de cuantización soportados ni requisitos de versiones de librerías más allá de `chronos-forecasting>=3.0`.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/rish-madan/chronos-3-mini
- Checkpoint oficial: https://huggingface.co/amazon/chronos-3-mini
- Documentación: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guía por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
