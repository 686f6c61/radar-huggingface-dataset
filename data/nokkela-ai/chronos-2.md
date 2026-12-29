# nokkela-ai/chronos-2

## Resumen

Chronos-2 es un modelo fundacional de predicción de series temporales de 120 millones de parámetros, desarrollado originalmente por Amazon Science (AutoGluon) y distribuido en el Hub como copia independiente por nokkela-ai. Se trata de un modelo encoder-only inspirado en el encoder de T5, entrenado para realizar pronóstico zero-shot sobre series temporales sin necesidad de reentrenamiento por tarea.

Su relevancia radica en que unifica en una sola arquitectura el pronóstico univariante, el multivariante y el informado por covariables (pasadas y futuras, reales y categóricas), algo que las versiones anteriores (Chronos y Chronos-Bolt) no cubrían de forma nativa. Además, amplía la ventana de contexto a 8192 pasos y el horizonte de predicción a 1024 pasos, y produce pronósticos cuantílicos multi-paso.

El modelo declara precisión state-of-the-art en zero-shot entre los modelos públicos en fev-bench, GIFT-Eval y Chronos Benchmark II, y una eficiencia de más de 300 pronósticos por segundo en una única GPU A10G, con soporte tanto de inferencia en GPU como en CPU. El autor recomienda migrar a Chronos-3 (amazon/chronos-3-base), lanzado en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only inspirado en T5, con mecanismo de group attention |
| Parámetros totales | 119.477.664 (~120M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 pasos |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica / no disponible (modelo numérico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0.5 GB) |

## Arquitectura y entrenamiento

Chronos-2 es un encoder-only de tipo T5 de aproximadamente 120M de parámetros. Genera pronósticos cuantílicos multi-paso y emplea un mecanismo de group attention que permite el aprendizaje en contexto (in-context learning) de forma eficiente entre series relacionadas y covariables. La arquitectura soporta de forma nativa pronóstico univariante, multivariante y con covariables pasadas y futuras, tanto reales como categóricas. El contexto máximo es de 8192 pasos y el horizonte máximo de predicción de 1024 pasos (frente a 2048/64 en Chronos-Bolt y 512/64 en Chronos).

El entrenamiento combina datos del mundo real y datasets sintéticos a gran escala. La model card cita como fuentes un subconjunto de Chronos Datasets (autogluon/chronos_datasets) y Salesforce/GiftEvalPretrain. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. El informe técnico de referencia es arXiv:2510.15821.

## Capacidades

- Pronóstico zero-shot de series temporales univariantes.
- Pronóstico multivariante dentro de una misma arquitectura.
- Soporte nativo de covariables pasadas (reales y categóricas) y futuras (reales y categóricas), incluyendo efectos a lo largo del tiempo.
- Aprendizaje cruzado entre ítems (cross-learning across items), ausente en Chronos y Chronos-Bolt.
- Generación de pronósticos probabilísticos mediante niveles cuantílicos configurables (por ejemplo, 0.1, 0.5, 0.9).
- Pronóstico multi-paso con horizonte de hasta 1024 pasos y contexto de hasta 8192 pasos.
- Inferencia tanto en GPU como en CPU.
- API de pandas (Chronos2Pipeline.predict_df) con columnas de identificador, timestamp y target, y soporte de múltiples series en un mismo dataframe.
- Despliegue gestionado en Amazon SageMaker mediante JumpStart (model_id: pytorch-forecasting-chronos-2).

## Casos de uso

- Pronóstico de demanda energética: usar contexto histórico de consumo eléctrico junto con covariables futuras (precio, calendario, temperatura) para generar pronósticos cuantílicos a 24 pasos, aprovechando el soporte nativo de covariables futuras que Chronos y Chronos-Bolt no ofrecen.
- Predicción de precios de electricidad: el ejemplo de la model card carga train.parquet y test.parquet de un dataset de precios de electricidad y produce pronósticos probabilísticos con quantile_levels, útil para planificación de compra/venta con intervalos de confianza.
- Planificación de inventario y supply chain: aplicar cross-learning entre miles de SKUs relacionados en un mismo dataframe, de modo que series con poco historial se beneficien del patrón aprendido en series análogas.
- Monitorización de infraestructura y SRE: predecir métricas (latencia, uso de CPU, tráfico) con contexto largo de hasta 8192 pasos para detectar desviaciones y planificar capacidad con antelación.
- Pronóstico financiero y de series de negocio: generación de escenarios cuantílicos (p10/p50/p90) para presupuestos y previsiones de ingresos, integrable en pipelines de pandas existentes.
- Despliegue en producción en AWS: publicar el modelo como endpoint en SageMaker JumpStart (instancia ml.g5.2xlarge) y servir predicciones vía JSON, adecuado para equipos que ya operan en el ecosistema AWS.
- Inferencia en entornos sin GPU: ejecutar el pipeline en CPU para prototipado, batch offline o entornos edge donde no hay acelerador disponible.
- Evaluación comparativa de modelos de forecasting: usar el modelo como baseline zero-shot en benchmarks internos, dado que declara SOTA en fev-bench, GIFT-Eval y Chronos Benchmark II.

## Benchmarks y rendimiento

La model card declara precisión state-of-the-art en zero-shot en fev-bench, GIFT-Eval y Chronos Benchmark II, pero no incluye cifras numéricas concretas en la información proporcionada. Tampoco se han publicado tablas de métricas (por ejemplo, MASE, WQL o CRPS) en los datos disponibles.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~120M de parámetros en safetensors (repo de 0.5 GB), la huella en memoria es reducida y cabe con holgura en GPUs de consumo.
- GPU de referencia del autor: A10G, con más de 300 pronósticos por segundo en una sola GPU.
- GPU recomendadas: A10G (referencia), ml.g5.2xlarge en SageMaker JumpStart; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 4090) debería ser suficiente, aunque el autor no publica cifras específicas para ellas.
- Cabe en GPU consumer: sí, por el tamaño del modelo (~120M de parámetros); no se detallan cifras de VRAM por cuantización.
- Opciones de despliegue: paquete chronos-forecasting (>=2.0) con Chronos2Pipeline, inferencia local en GPU o CPU, y Amazon SageMaker JumpStart para producción.
- Latencia y throughput: más de 300 series temporales por segundo en una única A10G; no se publican cifras de latencia por petición ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto máx. | Horizonte máx. | Multivariante | Covariables futuras nativas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Chronos-2 | ~120M | 8192 | 1024 | Sí | Sí | Apache 2.0 | Hugging Face (amazon/chronos-2 y fork nokkela-ai/chronos-2) |
| Chronos-Bolt | No disponible | 2048 | 64 | No | No (vía regresores externos) | No disponible | Hugging Face |
| Chronos | No disponible | 512 | 64 | No | No (vía regresores externos) | No disponible | Hugging Face |
| Chronos-3 (amazon/chronos-3-base) | No disponible | Mayor que Chronos-2 (según la model card) | No disponible | No disponible | Condicionamiento opcional en texto | No disponible | Hugging Face |

Chronos-2 amplía el contexto (8192 frente a 2048 y 512) y el horizonte (1024 frente a 64) respecto a Chronos-Bolt y Chronos, y añade soporte nativo de multivariante y covariables. El autor recomienda Chronos-3 por mayor precisión, eficiencia y contexto, además de condicionamiento opcional en texto.

## Limitaciones y advertencias

- Es un fork independiente: nokkela-ai/chronos-2 es una copia de autogluon/chronos-2; para producción conviene verificar la procedencia y la sincronización con el modelo original.
- El autor recomienda migrar a amazon/chronos-3-base; Chronos-2 se considera una versión anterior.
- No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO.
- No se publican cifras numéricas de benchmarks en la información disponible; las afirmaciones de SOTA deben validarse en el informe técnico y en los leaderboards.
- Riesgo de alucinación en el sentido de pronósticos mal calibrados fuera de la distribución de entrenamiento: no hay información sobre dominios de aplicación no cubiertos ni sobre degradación con contextos muy largos.
- No se especifican sesgos conocidos ni comportamiento en series con valores atípicos, huecos o frecuencias irregulares.
- No aplica el multilingüismo: es un modelo numérico de series temporales, no de texto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia antes de redistribuir.
- El pipeline reporta 0 descargas y 0 likes en el Hub en el momento de la ficha, lo que indica una adopción aún mínima del fork.
- Fechas y metadatos del repo son recientes (creado el 2026-12-29), por lo que conviene comprobar actualizaciones y posibles errores de empaquetado.

## Enlaces

- Hugging Face (fork): https://huggingface.co/nokkela-ai/chronos-2
- Modelo base en Hugging Face: https://huggingface.co/autogluon/chronos-2
- Versión recomendada: https://huggingface.co/amazon/chronos-3-base
- Documentación: https://amazon-science.github.io/chronos-forecasting/latest/
- Guía de despliegue en AWS: https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/deploy-to-aws/
- Informe técnico: https://arxiv.org/abs/2510.15821
- Paper de Chronos Benchmark II: https://arxiv.org/abs/2403.07815
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de ejemplo: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-2-quickstart.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-2-from-univariate-to-universal-forecasting
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Dataset Chronos: https://huggingface.co/datasets/autogluon/chronos_datasets
- Tutorial de AutoGluon con covariables: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html#incorporating-the-covariates
