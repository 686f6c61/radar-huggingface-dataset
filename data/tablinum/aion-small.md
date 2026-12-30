# tablinum/aion-small

## Resumen

AION-Small (`tablinum/aion-small`) es un ensemble de forecasting probabilístico zero-shot para series temporales desarrollado por tablinum. Forma parte de la familia AION, que se distribuye en cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`), cada uno anclado en el modelo correspondiente de `amazon/chronos-3`. El modelo no es una red neuronal entrenada desde cero: es un meta-modelo que combina de forma estrictamente causal las predicciones de un conjunto de expertos de codigo abierto con licencias Apache-2.0 y MIT.

Resuelve el problema de la prediccion de series temporales sin entrenamiento especifico por dominio: dado un historico, genera cuantiles de prediccion (entre 0,1 y 0,9) para un horizonte configurable. Su relevancia inmediata es la publicacion de resultados en la fase 116 de su investigacion sobre 295 tareas oficiales de los benchmarks de Chronos-3, donde declara superar la tarjeta oficial del ancla en GIFT-Eval, fev-bench y TIME.

La configuracion por defecto (`clean`, `config.json` v1.1) agrega cronos-2, T0-Gamma, Toto-2.0, NX-AI/TiRex-2-fevbench, Ridge-Fourier y Damped-Theta, con cero solapamiento de preentrenamiento con fev-bench. La arquitectura o el tamano en parametros del ensemble no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble causal de expertos de forecasting (ancla `amazon/chronos-3-small` mas expertos Apache-2.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de historico variable; no se especifica maximo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | config.json y metadatos de evaluacion; los pesos de los expertos se descargan automaticamente desde sus repositorios en Hugging Face (configuracion `full` ~14 GB) |

## Arquitectura y entrenamiento

AION es un ensemble de ponderacion causal: en lugar de entrenar un unico modelo, evalua cada experto sobre el prefijo reservado de la propia serie del usuario y asigna peso solo alli donde el experto mejora al ancla (`amazon/chronos-3-small`). El pool por defecto `clean` incluye Cronos-2, T0-Gamma, Toto-2.0, NX-AI/TiRex-2-fevbench (`TX2_fev`), Ridge-Fourier y Damped-Theta; el pool opcional `full` anade TimesFM-2.5, FlowState y PatchTST-FM (10 expertos en total). El repositorio no almacena los pesos de los expertos, sino la configuracion del ensemble y los metadatos de evaluacion.

No hay datos publicados sobre numero de tokens de entrenamiento ni sobre RLHF/DPO, ya que el meta-modelo no se entrena de forma convencional. La innovacion declarada es la evaluacion estrictamente causal sobre el prefijo reservado, que busca evitar fuga de informacion y ajustar pesos de forma adaptativa por serie. El pipeline expone `last_weights` para auditar que expertos se usaron y con que peso.

## Capacidades

- Forecasting probabilistico zero-shot de series temporales univariadas y multivariadas (multivariante solo en `predict_fev` con `cross_learning=True` sobre el ancla Chronos-3).
- Generacion de cuantiles de prediccion en el rango 0,1 a 0,9.
- Seleccion adaptativa y causal de expertos con pesos auditables mediante `last_weights`.
- Soporte de covariables futuras conocidas (`known_dynamic_columns`) en `pipeline.predict_fev(task)`.
- Integracion nativa con AutoGluon-TimeSeries mediante `AionAutoGluonModel`.
- Interfaz de linea de comandos (`aion-forecast input.csv --horizon 24 ...`).
- Requiere al menos 6 series relacionadas en una llamada para que la puerta causal juzgue a los expertos; con menos, devuelve la prediccion del Chronos-3 del mismo tamano sin cambios.
- No dispone de capacidades de generacion de texto, codigo, vision ni tool calling: es exclusivamente un modelo de series temporales.

## Casos de uso

- Prediccion de demanda en retail: con `predict_df` y `prediction_length` configurable, el ensemble produce cuantiles de demanda a 0,1/0,5/0,9 para planificar stock; la ponderacion causal ajusta el peso de cada experto a la estacionalidad de cada tienda.
- Planificacion de energia y carga electrica: el soporte de covariables futuras conocidas en `predict_fev` permite incorporar calendarios y temperaturas previstas para horizontes horarios o subdiarios.
- Monitorizacion de infraestructura y SRE: prevision de metricas (latencia, peticiones por segundo) para disparar alertas proactivas antes de superar umbrales, con bandas de incertidumbre derivadas de los cuantiles.
- Evaluacion comparativa de modelos de series temporales: el adaptador nativo de `autogluon/fev` y los benchmarks incluidos (GIFT-Eval, fev-bench, TIME) permiten reproducir la evaluacion en pipelines de investigacion.
- Integracion en AutoGluon-TimeSeries: uso como hiperparametro dentro de `TimeSeriesPredictor` junto a otros modelos, con metrica MASE, para entornos ya construidos sobre AutoGluon.
- Rellénos de datos y deteccion de anomalias: el forecasting probabilista permite marcar observaciones fuera de las bandas cuantilicas como anomalias o valores atipicos.
- Ajuste por lotes de previsiones financieras o de ventas multi-serie: el requisito de 6 series por llamada encaja con escenarios donde se predicen cientos de series relacionadas a la vez.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` del repositorio (no verificados externamente):

| Benchmark (tareas) | Metrica | Valor | Referencia declarada (tarjeta Chronos-3 small) | Diferencia declarada |
|---|---|---|---|---|
| GIFT-Eval (97, Phase 116) | MASE Skill (%) | 36,664 | 34,9 % | +5,05 % relativo |
| GIFT-Eval (97, Phase 116) | WQL Skill (%) | 56,982 | no disponible en el extracto | +2,45 % frente a C3 emparejado |
| fev-bench (100, Phase 116) | MASE Skill (%) | 43,814 | 41,9 % | +4,57 % relativo |
| fev-bench (100, Phase 116) | SQL Skill (%) | 53,915 | no disponible en el extracto | +2,77 % frente a C3 emparejado |
| TIME (98, Phase 116) | MASE Skill (%) | 37,823 | 37,7 % | +0,33 % relativo |
| TIME (98, Phase 116) | CRPS Skill (%) | 48,248 | no disponible en el extracto | +0,29 % frente a C3 emparejado |

La model card afirma ademas 15/15 victorias frente a la tarjeta publicada y 15/15 frente al Chronos-3 emparejado sobre las 295 tareas oficiales de Chronos-3 (fase 116), y que los cinco tamanos de AION superan el +5,0 % de mejora relativa en MASE skill en GIFT-Eval. Todos los valores figuran con `verified: false`.

## Requisitos de hardware

- El repositorio ocupa 0,0 GB: solo contiene configuracion y metadatos; no incluye pesos.
- Consumo de disco de los expertos: el pool `full` descarga aproximadamente 14 GB; el pool `clean` no tiene tamano publicado en la informacion disponible.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible. Al depender de modelos ancla y expertos de forecasting de la familia Chronos/TimeFM, la inferencia puede ejecutarse en CPU o GPU, pero no se publican requisitos concretos.
- Despliegue: paquete `aion-forecast` de PyPI con extras `clean`, `fev`, `full` y `autogluon`; CLI `aion-forecast`; integracion con AutoGluon-TimeSeries; Space interactivo en Hugging Face (`tablinum/aion-forecast`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito funcional: al menos 6 series relacionadas por llamada para activar la ponderacion causal.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / datos clave | Rendimiento declarado (GIFT-Eval MASE Skill) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tablinum/aion-small | Ensemble causal de expertos | Ancla Chronos-3 small; 7 expertos en `clean`, 10 en `full` | 36,664 % | Apache-2.0 | Hugging Face, PyPI, Space |
| amazon/chronos-3-small | Ancla de forecasting zero-shot | Modelo base del que depende AION | 34,9 % (tarjeta oficial) | Apache-2.0 | Hugging Face |
| amazon/chronos-2 | Forecasting zero-shot | Usado dentro de AION y heredado en AutoGluon | no disponible | Apache-2.0 (declarado en la model card) | Hugging Face |
| TimesFM-2.5 | Experto de forecasting | Incluido solo en el pool `full` | no disponible | Apache-2.0 (declarado en la model card) | Hugging Face |
| AutoGluon-TimeSeries (Chronos-2) | Framework de AutoML para series | Requiere `chronos-forecasting` 2.x; todos los tamanos AION colapsan al mismo pronostico | no disponible | Licencia del proyecto AutoGluon | PyPI |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como `verified: false`; deben tratarse como no auditados.
- Con menos de 6 series relacionadas en una llamada, el ensemble no pondera expertos y devuelve la prediccion del Chronos-3 del mismo tamano sin cambios (`{'C3_small': 1.0}`).
- Los cuantiles deben estar entre 0,1 y 0,9; fuera de ese rango no hay soporte declarado.
- `predict_df` solo maneja el objetivo (target-only); las covariables futuras conocidas y el modo multivariante con `cross_learning=True` solo funcionan en `predict_fev`.
- La integracion con AutoGluon-TimeSeries esta limitada a `chronos-forecasting` 2.x: dentro de AutoGluon el ancla es `amazon/chronos-2` y todos los tamanos (`tiny` a `large`) producen el mismo pronostico.
- Los tamaños de contexto, parametros y requisitos de VRAM no estan publicados, lo que dificulta la planificacion de despliegues en produccion.
- No se especifican idiomas ni dominio de aplicacion; al ser numerico, la limitacion relevante es el tipo de serie, no el idioma.
- Riesgo de alucinacion y sesgos: no disponible (modelo de series temporales, no textual).
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que cada experto conserva su propia licencia Apache-2.0 o MIT y debe respetarse por separado.
- El repositorio no contiene pesos; en entornos sin acceso a Hugging Face, el primer uso falla al descargar los modelos de los expertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/aion-small
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Paquete PyPI: https://pypi.org/project/aion-forecast/
- Ancla: https://huggingface.co/amazon/chronos-3-small
- Benchmark GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Conjunto de datos fev: https://huggingface.co/autogluon/fev_datasets
- Documentacion de Chronos-2 referenciada en la model card: https://huggingface.co/amazon/chronos-2
- Repositorio del experto TX2: https://huggingface.co/NX-AI/TiRex-2-fevbench
- Dataset de ejemplo del quickstart: https://autogluon.s3.amazonaws.com/datasets/timeseries/m4_hourly_subset/train.csv
