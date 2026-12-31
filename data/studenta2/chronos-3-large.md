# studenta2/chronos-3-large

## Resumen
Chronos-3 es una familia de modelos fundacionales preentrenados para predicción de series temporales desarrollada por Amazon Science, publicada en el Hub bajo el identificador `amazon/chronos-3-*` (esta ficha corresponde a la variante `chronos-3-large`, replicada en el repositorio `studenta2/chronos-3-large`). Resuelve el problema del forecasting zero-shot: predice directamente sobre series nunca vistas sin reentrenamiento, cubriendo escenarios univariantes, multivariantes y con covariables.

La versión large tiene 1.507.479.406 parámetros (aproximadamente 1,5B) y un tamaño de repositorio de 3,0 GB en formato safetensors. Frente a Chronos-2 amplía la longitud máxima de contexto de 8.192 a 32.768 pasos, eleva el número de niveles de cuantil de 21 a 103 (de 0,001 a 0,999) e incorpora agregación de pronósticos (suma, máximo, mínimo) y guiado mediante texto en lenguaje natural.

Su relevancia actual radica en que, según la model card, alcanza el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y que incluso el modelo más pequeño de la familia (25M) supera a Chronos-2 en precisión. La familia completa abarca cinco tamaños: tiny (25M), mini (46M), small (156M), base (473M) y large (1,5B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.507.479.406 (1,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precisión completa; no se mencionan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (el modelo opera sobre series numéricas; el guiado por texto delega la traducción en un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,0 GB |
| Libreria | chronos-forecasting (>= 3.0) |
| Pipeline | time-series-forecasting |
| Niveles de cuantil | 103 (0,001 a 0,999) |
| Modalidades de prediccion | univariante, multivariante y con covariables |

## Arquitectura y entrenamiento
La model card no describe en detalle la arquitectura interna del modelo (tipo de backbone, mecanismo de atención o esquema de tokenización de series). Sí especifica las capacidades funcionales: predicción zero-shot univariante, multivariante y con covariables, ventana de contexto de hasta 32.768 pasos, salida probabilística con 103 niveles de cuantil y agregación directa de pronósticos (suma, máximo y mínimo sobre el horizonte de predicción).

El preentrenamiento utiliza los siguientes conjuntos de datos declarados en los metadatos: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica el número total de tokens, la composición porcentual del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. Una innovación destacable es el guiado mediante texto: un LLM externo (en el ejemplo de la documentación, Claude en Amazon Bedrock) traduce una descripción en lenguaje natural de eventos futuros a enunciados que el modelo lee durante la predicción. La model card indica además que el fine-tuning no está disponible en esta versión ("coming soon").

## Capacidades
- Predicción zero-shot de series temporales sin reentrenamiento sobre datos nuevos.
- Forecasting univariante, multivariante y con covariables (pasadas y futuras).
- Pronóstico probabilístico con 103 niveles de cuantil entre 0,001 y 0,999.
- Agregación de pronósticos: predicción directa de la suma, el máximo o el mínimo de la serie sobre el horizonte.
- Guiado mediante texto en lenguaje natural para incorporar eventos conocidos (por ejemplo, retornos de tráfico tras un failover).
- Ventana de contexto de hasta 32.768 pasos, adecuada para series largas y de alta frecuencia.
- API basada en pandas (`predict_df`) con soporte de múltiples series identificadas por columna de id y marca temporal.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio: es un modelo especializado exclusivamente en series temporales.

## Casos de uso
- Predicción de demanda en retail: el modelo puede pronosticar ventas por tienda y producto usando el contexto histórico y covariables como promociones o calendario, con cuantiles para dimensionar stock de seguridad; datasets como FreshRetailNet-50K forman parte de su preentrenamiento.
- Monitorización de infraestructura y capacidad: con 32.768 pasos de contexto puede modelar métricas de CPU, memoria o tráfico a alta frecuencia y anticipar saturación; el guiado por texto permite incorporar eventos operativos conocidos, como el retorno de tráfico tras un failover.
- Previsión de precios de energía: la documentación incluye un ejemplo con datos de precios de electricidad; el modelo puede generar pronósticos horarios con intervalos de credibilidad y predecir directamente el precio máximo del día mediante agregación `max`.
- Planificación financiera y presupuestaria: forecasting de ingresos o gastos mensuales con bandas de incertidumbre (cuantiles 0,1 y 0,9) para escenarios conservador y optimista.
- Detección temprana de anomalías: comparar las observaciones reales con los intervalos de predicción del modelo; desviaciones fuera de los cuantiles extremos (0,001 o 0,999) señalan comportamientos anómalos.
- Evaluación comparativa de modelos de forecasting: al ser un modelo fundacional zero-shot, sirve como baseline fuerte en pipelines de investigación y en los leaderboards GIFT-Eval, fev-bench y TIME sin necesidad de entrenamiento por serie.

## Benchmarks y rendimiento
La model card publica la habilidad probabilística en porcentaje relativo al baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 57,0 | 48,3 |
| `chronos-3-base` | 53,1 | 56,5 | 48,1 |
| `chronos-3-small` | 52,6 | 55,9 | 47,8 |
| `chronos-3-mini` | 51,2 | 55,0 | 46,9 |
| `chronos-3-tiny` | 49 (valor truncado en la información disponible) | no disponible | no disponible |

La model card afirma que la familia logra el estado del arte zero-shot en fev-bench, GIFT-Eval y TIME, y que incluso el modelo tiny supera a Chronos-2. No se proporcionan resultados de benchmarks de modelos competidores en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa: el repositorio ocupa 3,0 GB en safetensors, por lo que se necesitan aproximadamente 3-4 GB de VRAM para los pesos, más memoria para activaciones y el contexto (hasta 32.768 pasos), que puede incrementar el consumo de forma significativa.
- La model card recomienda GPU para la variante large ("requires a GPU"); las variantes tiny, mini y small están orientadas a CPU y dispositivos edge.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs consumer con 8 GB o más (por ejemplo, RTX 3070/4060 en adelante) y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Opciones de despliegue: la librería oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; el guiado por texto requiere el extra `chronos-forecasting[text]` y credenciales de AWS para Amazon Bedrock. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Guiado por texto | Fine-tuning | Licencia |
|---|---|---|---|---|---|---|
| chronos-3-large | 1,5B | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| chronos-3-base | 473M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| chronos-3-mini | 46M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| chronos-3-tiny | 25M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| Chronos-2 (predecesor) | 28M y 120M | 8.192 | 21 | No | Si | no disponible en la informacion |

Dentro de la familia, large ofrece la mejor precisión (53,5 / 57,0 / 48,3) a cambio de requerir GPU, mientras que base queda muy cerca (53,1 / 56,5 / 48,1) con un tercio de los parámetros. No se dispone de comparativas con otros modelos fundacionales de series temporales ajenos a la familia Chronos en la información proporcionada.

## Limitaciones y advertencias
- El fine-tuning no está disponible en esta versión de Chronos-3 (la model card lo marca como "coming soon"), lo que limita la adaptación a dominios específicos.
- La variante large requiere GPU; su despliegue en entornos sin acelerador no es viable según las recomendaciones del autor.
- El guiado mediante texto depende de un LLM externo (Claude en Amazon Bedrock en el ejemplo oficial) y de credenciales de AWS, lo que añade dependencias y coste.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo numérico, el riesgo principal es la sobreconfianza en los intervalos de predicción ante regímenes no vistos.
- La información sobre idiomas no está disponible; el modelo no procesa texto de forma nativa salvo a través del traductor externo.
- El repositorio consultado (`studenta2/chronos-3-large`) es una réplica con 0 descargas y 1 like; para producción conviene usar el repositorio oficial `amazon/chronos-3-large`.
- La ventana de contexto de 32.768 pasos puede elevar el consumo de memoria en inferencia; no se han publicado cifras de latencia o throughput.

## Enlaces
- Repositorio en Hugging Face (réplica): https://huggingface.co/studenta2/chronos-3-large
- Repositorio oficial de la variante large: https://huggingface.co/amazon/chronos-3-large
- Documentación: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
