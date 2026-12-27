# tablinum/aion-tiny

## Resumen

AION-Tiny (`tablinum/aion-tiny`) es un ensemble de pronostico probabilistico de series temporales en modo zero-shot desarrollado por tablinum, publicado bajo licencia Apache-2.0. No es un modelo neuronal unico, sino un agregador causal de expertos: ancla sobre `amazon/chronos-3-tiny` y pondera dinamicamente a expertos abiertos (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y lineas base estadisticas) segun su rendimiento en el prefijo retenido de la propia serie, de forma estrictamente causal.

Forma parte de una familia de cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`) y se distribuye a traves de la libreria `aion-forecast` (PyPI), el repositorio de Hugging Face y una Space interactiva. Su relevancia radica en que mejora entre un 3,75 % y un 7,33 % la skill MASE de su modelo ancla publicado en los tres benchmarks oficiales evaluados (GIFT-Eval, fev-bench y TIME), sin reentrenar pesos y manteniendo una cadena de licencias permisivas (Apache-2.0 y MIT).

El repositorio no almacena pesos propios: contiene el `config.json` del ensemble, la model card y los metadatos de evaluacion. Los pesos de cada experto se descargan automaticamente desde sus respectivos repositorios de Hugging Face en el primer uso (el pool completo ocupa aproximadamente 14 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de agregacion causal sobre expertos de pronostico (ancla: Chronos-3 tiny) |
| Parametros totales | No disponible (depende del pool de expertos cargado; pesos no almacenados en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales; no procesa texto) |
| Licencia | Apache-2.0 (expertos subyacentes: Apache-2.0 / MIT) |
| Formato de pesos | Configuracion de ensemble en JSON; pesos de expertos descargados en sus formatos nativos desde Hugging Face |

## Arquitectura y entrenamiento

AION es un metapronosticador de tipo ensemble con puerta causal. Cada tamano se ancla en el modelo homonimo de la familia `amazon/chronos-3` y evalua un conjunto de expertos de pronostico abiertos (`Chronos-2`, `TimesFM-2.5`, `TiRex-2`, `Toto-2`, `FlowState`, `T0` y lineas base estadisticas) sobre el prefijo retenido de la serie de entrada. Solo se asignan pesos a los expertos que superan al ancla en ese prefijo, de modo que la contribucion de cada uno es causal y observable a traves de `pipeline.last_weights`.

No se documenta en la informacion disponible ningun proceso de entrenamiento con gradientes, numero de tokens de entrenamiento, composicion de dataset ni etapas de RLHF o DPO: al tratarse de un ensemble sobre modelos preentrenados, no hay entrenamiento propio del modelo base. El pool de expertos puede configurarse entre `core` (ancla Chronos-3, Chronos-2 y dos expertos estadisticos) y `full` (diez expertos, aproximadamente 14 GB). La version de la model card corresponde a la fase de investigacion «Phase 116» y se evalua sobre 295 tareas oficiales de los benchmarks Chronos-3.

## Capacidades

- Pronostico probabilistico de series temporales en modo zero-shot, con niveles de cuantil entre 0,1 y 0,9.
- Agregacion causal de expertos heterogeneos: pondera dinamicamente a cada experto segun su rendimiento en el prefijo retenido.
- Pronostico multivariante en lote: requiere al menos 6 series relacionadas en una misma llamada para que la puerta causal pueda juzgar a los expertos; con menos, devuelve el pronostico del ancla Chronos-3 sin cambios.
- Integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel` (nota: AutoGluon fuerza el uso de `chronos-2` como ancla, por lo que todos los tamanos devuelven el mismo pronostico en ese contexto).
- Interfaz Python (`AionPipeline.predict_df`) y CLI (`aion-forecast input.csv --horizon 24 --output forecast.csv`).
- Inspeccion de los pesos y expertos efectivamente empleados (`pipeline.last_weights`).
- No soporta variables covariantes futuras conocidas (`future_df`) en la API del paquete independiente.

## Casos de uso

- Prevision de demanda minorista: aplicar AION-Tiny sobre series historicas de ventas por SKU y tienda, pidiendo cuantiles [0,1, 0,5, 0,9] para planificar stock con bandas de incertidumbre; el ensemble mejora el ancla en un 4,5 % de skill MASE en fev-bench, un-banco con 100 tareas de pronostico.
- Monitorizacion de infraestructura y capacidad: pronosticar metricas de CPU, memoria o trafico de red con horizonte corto y cuantiles para activar alertas cuando el percentil 0,9 supere un umbral, aprovechando la naturaleza zero-shot (sin reentrenamiento por servicio).
- Planificacion energetica y de carga: generar previsiones probabilisticas de consumo horario o subdiario (la variante S7_subdaily es la configuracion ganadora en fev-bench) para programar despacho o compra de energia.
- Analisis financiero de series cortas: obtener bandas de prediccion sobre series economicas o de precio sin ajustar parametros, usando el pool `core` para mantener baja la huella de memoria.
- Integracion en pipelines de AutoGluon-TimeSeries: usar `AionAutoGluonModel` como hiperparametro en `TimeSeriesPredictor` para incorporar el ensemble a un flujo de modelado tabular existente, evaluando con MASE.
- Evaluacion comparativa de expertos: emplear `pipeline.last_weights` como herramienta de diagnostico para identificar que experto domina en un dominio concreto antes de fijar una arquitectura de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `model-index` de la model card):

| Benchmark (tareas) | Metrica | AION-Tiny | Chronos-3 tiny (card) | Delta vs. card |
|---|---|---|---|---|
| GIFT-Eval (97, `fb={}`) | MASE Skill (%) | 34,668 | 32,3 | +7,33 % |
| GIFT-Eval (97, `fb={}`) | WQL Skill (%) | 55,128 | 52,57 (paired C3, +2,87 %) | — |
| fev-bench (100) | MASE Skill (%) | 41,588 | 38,8 | +7,19 % |
| fev-bench (100) | SQL Skill (%) | 51,937 | 47,87 (paired C3, +4,07 %) | — |
| TIME (98, `fb={}`) | MASE Skill (%) | 36,936 | 35,6 | +3,75 % |
| TIME (98, `fb={}`) | CRPS Skill (%) | 47,379 | 45,38 (paired C3, +2,01 %) | — |

Nota: los valores “paired C3” se han derivado de los porcentajes de mejora publicados en la model card frente al Chronos-3 emparejado; no se ofrecen como cifras absolutas del autor.

## Requisitos de hardware

- Memoria: el pool completo (`experts="full"`) ocupa aproximadamente 14 GB de pesos, por lo que se recomienda al menos 16 GB de VRAM o de RAM si se ejecuta en CPU. El pool `core` (ancla Chronos-3, Chronos-2 y dos expertos estadisticos) reduce significativamente la huella, aunque no se documenta su cifra exacta.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del pool completo, encajan tarjetas de 16 GB o superiores (RTX 4090, A100 40 GB, H100).
- Consumer GPU: con el pool `full` es ajustado en tarjetas de 16 GB; el pool `core` deberia caber en GPUs consumer de 8-12 GB, aunque no hay cifras oficiales.
- Despliegue: paquete Python `aion-forecast` (Python 3.12/3.13 para el pool completo), CLI `aion-forecast`, integracion con AutoGluon-TimeSeries y Space interactiva. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La descarga inicial de pesos (hasta ~14 GB) ocurre en el primer uso y anade latencia de arranque.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Notas |
|---|---|---|---|---|
| **AION-Tiny** | Ensemble causal sobre Chronos-3 tiny | Pool hasta ~14 GB (configurable) | Apache-2.0 (MIT en expertos) | MASE Skill 34,668 % en GIFT-Eval; requiere >= 6 series para activar la puerta causal |
| **Chronos-3 tiny** (amazon) | Modelo base de pronostico | No disponible | Apache-2.0 | Ancla de AION-Tiny; 32,3 % MASE en GIFT-Eval (card) |
| **Chronos-2** | Modelo base de pronostico | No disponible | Apache-2.0 | Incluido como experto en el pool de AION |
| **TimesFM-2.5** | Modelo base de pronostico | No disponible | Apache-2.0 (segun la model card) | Incluido como experto en el pool de AION |

No se dispone de datos detallados de otros modelos comparables fuera de los expertos que componen el pool.

## Limitaciones y advertencias

- Los resultados de benchmarks no estan verificados (`verified: false` en el `model-index`) y proceden del codigo de investigacion «Phase 116» del autor.
- El modelo necesita al menos 6 series relacionadas en la llamada para que la puerta causal juzgue a los expertos; con menos, se limita a devolver el pronostico del ancla Chronos-3.
- Los cuantiles deben estar entre 0,1 y 0,9; no se soportan extremos mas alla de ese rango.
- No hay soporte de covariantes futuras conocidas (`future_df`) en la API independiente.
- Dentro de AutoGluon-TimeSeries, la dependencia de `chronos-forecasting` 2.x fuerza el ancla `amazon/chronos-2`, anulando las diferencias entre tamanos de la familia.
- El repositorio no contiene pesos: la primera ejecucion descarga automaticamente hasta ~14 GB desde repositorios de terceros, lo que introduce dependencias de red y de disponibilidad externa.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto (es un modelo numerico), pero los pronosticos se degradan en dominios fuera de la distribucion de los expertos y sin observacion de serie historica suficiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: Apache-2.0 en el ensemble; conviene revisar las licencias de cada experto (Apache-2.0/MIT segun la model card) antes de uso comercial en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/aion-tiny
- Space interactiva: https://huggingface.co/spaces/tablinum/aion-forecast
- PyPI: https://pypi.org/project/aion-forecast/
- Ancla del modelo: https://huggingface.co/amazon/chronos-3-tiny
- Web del autor: https://tablinum.co/
- Familia AION: https://huggingface.co/tablinum/aion-mini · https://huggingface.co/tablinum/aion-small · https://huggingface.co/tablinum/aion-base
- Dataset de evaluacion GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Datasets de evaluacion fev-bench: https://huggingface.co/datasets/autogluon/fev_datasets
