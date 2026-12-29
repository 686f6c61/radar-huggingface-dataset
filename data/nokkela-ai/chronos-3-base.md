# nokkela-ai/chronos-3-base

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science, publicada en el Hub bajo la cuenta `nokkela-ai` (variante `chronos-3-base`). La versión base cuenta con 473,4 millones de parámetros (repo de 0,9 GB en safetensors) y está orientada a forecasting zero-shot univariante, multivariante y con covariables, sin necesidad de entrenamiento específico por dominio. Su relevancia actual radica en que alcanza el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y en que introduce una novedad diferencial: la posibilidad de guiar (steering) los pronósticos mediante descripciones en lenguaje natural de eventos futuros conocidos.

Frente a su predecesor Chronos-2, Chronos-3 amplía la longitud máxima de contexto de 8.192 a 32.768 pasos, eleva el número de niveles de cuantiles de 21 a 103 (de 0,001 a 0,999), añade pronósticos agregados (suma, máximo y mínimo sobre el horizonte) y ofrece cinco tamaños desde 25M hasta 1,5B de parámetros. La versión base se posiciona como el punto de equilibrio entre precisión y coste: según la propia documentación, queda a unos pocos puntos porcentuales de `chronos-3-large` con aproximadamente la mitad del coste computacional, y requiere GPU para inferencia.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y se consume mediante la librería `chronos-forecasting` (versión 3.0 o superior), con API basada en pandas/parquet para facilitar su integración en pipelines de datos existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de forecasting de series temporales; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 473.358.766 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales); el texto opcional de steering se procesa mediante un LLM traductor externo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

Datos adicionales: versión del modelo `chronos-3`, pipeline `time-series-forecasting`, librería `chronos-forecasting`, región `eu` en metadatos, 103 niveles de cuantiles (0,001 a 0,999), 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de Chronos-3 (tipo de transformer, mecanismo de tokenización de series, etc.). Sí se especifica que el modelo ofrece forecasting probabilístico mediante 103 niveles de cuantiles, pronósticos agregados (suma, máximo y mínimo sobre el horizonte de predicción) y soporte para entrada textual de steering: un LLM traductor (por ejemplo, Claude mediante Amazon Bedrock) convierte una descripción en lenguaje natural de eventos futuros en declaraciones que el modelo consume junto al histórico y las covariables.

Los datasets de entrenamiento declarados en la model card son `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica el número total de tokens ni si hubo fases de RLHF o DPO. La model card señala explícitamente que el fine-tuning no está soportado en esta versión ("coming soon"), a diferencia de Chronos-2.

## Capacidades

- Forecasting zero-shot univariante, multivariante y con covariables (pasadas y futuras).
- Forecasting probabilístico con 103 niveles de cuantiles entre 0,001 y 0,999.
- Pronósticos agregados sobre el horizonte: suma, máximo y mínimo de la serie.
- Steering con texto: guiado de predicciones mediante descripciones en lenguaje natural traducidas por un LLM externo.
- Contexto largo de hasta 32.768 pasos, útil para series de alta frecuencia o históricos extensos.
- Integración con pandas/parquet mediante `Chronos3Pipeline.predict_df`.
- No soporta fine-tuning en la versión 3.0.
- No se documentan capacidades multimodales, de audio ni de agente.

## Casos de uso

- Predicción de demanda minorista: con datos históricos de ventas y covariables como promociones o festivos, el modelo genera pronósticos por tienda y producto (`id_column`) con intervalos cuantílicos, y la agregación `max` permite estimar picos de stock por serie.
- Previsión de precios de electricidad: el ejemplo oficial de la model card usa series horarias de precio con covariables futuras; `chronos-3-base` con contexto de 32.768 pasos puede capturar patrones estacionales diarios y semanales sin entrenamiento específico.
- Gestión de capacidad en infraestructura cloud: el steering con texto permite incorporar eventos operativos conocidos (failover, migraciones) y prever la demanda de CPU con un horizonte de 576 pasos, como demuestra el caso de la model card.
- Planificación de producción industrial: forecasting multivariante con covariables de proceso (temperatura, turnos) para anticipar desviaciones y cuantificar incertidumbre con los cuantiles extremos 0,001 y 0,999.
- Mercados financieros y de materias primas: pronóstico probabilístico de series de precios y volúmenes para gestión de riesgo, usando los 103 cuantiles como distribución predictiva completa.
- Planificación de recursos hídricos o energéticos: el contexto largo de 32.768 pasos permite modelar series anuales e interanuales con estacionalidad múltiple y covariables meteorológicas.
- Evaluación e investigación en benchmarks: al estar disponible para los leaderboards GIFT-Eval, fev-bench y TIME, sirve como línea base zero-shot reproducible en estudios comparativos.

## Benchmarks y rendimiento

Habilidad de pronóstico probabilístico en porcentaje relativo a la línea base Seasonal Naive (mayor es mejor). Métrica SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 57,0 | 48,3 |
| `chronos-3-base` | 53,1 | 56,5 | 48,1 |
| `chronos-3-small` | 52,6 | 55,9 | 47,8 |
| `chronos-3-mini` | 51,2 | 55,0 | 46,9 |
| `chronos-3-tiny` | 49 (dato truncado en la información disponible) | no disponible | no disponible |

No se han proporcionado resultados de benchmarks frente a modelos de otras familias (por ejemplo, Chronos-2, TimeGPT o Moirai) en la información disponible; la model card solo afirma que incluso el modelo tiny supera a Chronos-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,9 GB en safetensors (precisión completa); en fp16 serían aproximadamente 1 GB, más memoria para el contexto de hasta 32.768 pasos y los tensores intermedios. La model card indica que `chronos-3-base` "requires a GPU", por lo que no se recomienda CPU.
- GPUs recomendadas: no se especifican modelos concretos; por tamaño, una GPU con al menos 8-16 GB de VRAM (RTX 3070/4080/4090, A10, L4, A100) debería ser suficiente para inferencia con batching moderado.
- Cabida en GPU de consumo: sí, es esperable que quepa en GPUs de consumo con 8 GB o más, aunque no hay cifras oficiales de consumo pico por longitud de contexto.
- Opciones de despliegue: librería oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Rendimiento (GIFT-Eval / fev-bench / TIME) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chronos-3-base` | 473M | 32.768 | 56,5 / 53,1 / 48,1 | Apache 2.0 | Hugging Face (repo `chronos-3-base`) |
| `chronos-3-small` | 156M | 32.768 | 55,9 / 52,6 / 47,8 | Apache 2.0 | Hugging Face |
| `chronos-3-large` | 1,5B | 32.768 | 57,0 / 53,5 / 48,3 | Apache 2.0 | Hugging Face |
| Chronos-2 | 28M y 120M | 8.192 | no disponible (inferior a `chronos-3-tiny` según la model card) | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento de otros modelos fundacionales de series temporales (TimeGPT, Moirai, TimesFM) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets de dominios concretos (retail, energía, telemetría), el rendimiento puede degradarse en dominios no representados.
- Riesgo de alucinación: en forecasting probabilístico, los pronósticos son distribuciones, no hechos; los cuantiles extremos (0,001 y 0,999) pueden ser inestables en series con cambios de régimen o anomalías.
- Limitación de contexto: aunque el contexto es de 32.768 pasos, series más largas requieren truncado o ventanas, lo que puede perder información de largo plazo.
- Idiomas: el modelo no procesa texto por sí mismo; el steering depende de un LLM traductor externo (por ejemplo, Claude en Bedrock), que añade latencia, coste y posibles errores de traducción.
- Licencia: Apache 2.0 permite uso comercial, pero el componente de steering requiere credenciales de AWS y un LLM de terceros sujeto a su propia licencia.
- Producción: no hay soporte de fine-tuning en esta versión, lo que limita la adaptación a dominios específicos; tampoco se documentan cuantizaciones ni despliegue con motores de alto rendimiento (vLLM, TGI).
- La model card indica que incluso `chronos-3-tiny` supera a Chronos-2, por lo que usar Chronos-2 en producción es una decisión subóptima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/chronos-3-base
- Modelo base oficial: https://huggingface.co/amazon/chronos-3-base
- Documentación: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
