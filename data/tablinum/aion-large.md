# tablinum/aion-large

## Resumen

AION-Large (`tablinum/aion-large`) es un ensemble de pronostico probabilistico zero-shot para series temporales desarrollado por tablinum. No es un modelo unico con pesos propios: es un sistema de agregacion que ancla sobre `amazon/chronos-3-large` y combina dinamicamente expertos abiertos (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y lineas base estadisticas) mediante una compuerta causal evaluada sobre el prefijo retenido de la propia serie del usuario.

El repositorio contiene la configuracion del ensemble (`config.json`), la model card y metadatos de evaluacion; los pesos de cada experto se descargan automaticamente desde sus repositorios Apache-2.0 al primer uso (el pool `full` ocupa unos 14 GB). Forma parte de una familia de cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`), todos bajo licencia Apache-2.0.

Su relevancia actual radica en que, segun los datos declarados por el autor, supera al modelo ancla Chronos-3 `large` en los tres benchmarks oficiales reportados (GIFT-Eval, fev-bench y TIME), lo que situa a un ensemble abierto y permisible como alternativa practica frente a modelos propietarios de pronostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de agregacion causal de modelos de pronostico de series temporales; ancla en `amazon/chronos-3-large` y pondera expertos abiertos (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y lineas base estadisticas) |
| Parametros totales | No disponible (el repo no almacena pesos; el pool `full` de expertos ocupa aproximadamente 14 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales, sin interfaz textual) |
| Licencia | Apache-2.0 (el autor declara el ecosistema como "100% Pure Apache-2.0 / MIT") |
| Formato de pesos | Configuracion JSON y metadatos; pesos de expertos en formato nativo de cada repositorio Hugging Face (no especificado en detalle) |

## Arquitectura y entrenamiento

AION no es una red neuronal propia, sino una capa de meta-aprendizaje sobre modelos fundacionales de series temporales. Cada tamano de la familia se ancla en el modelo homonimo de Chronos-3 (`tiny`, `mini`, `small`, `base`, `large`) y evalua de forma estrictamente causal un conjunto de expertos abiertos sobre el prefijo retenido de la serie de entrada. La compuerta causal asigna peso a un experto unicamente cuando este mejora al ancla en ese prefijo, de modo que en ausencia de mejora se devuelve el pronostico de Chronos-3 sin cambios.

No se documentan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset) ni procesos de RLHF o DPO; el sistema no se entrena en sentido clasico sino que combina modelos preentrenados. La innovacion tecnica destacable es la evaluacion causal sobre el prefijo de la propia serie para ponderar expertos heterogeneos sin fuga de informacion, junto con la exposicion de los pesos exactos usados (`pipeline.last_weights`) para trazabilidad.

## Capacidades

- Pronostico probabilistico zero-shot de series temporales con niveles cuantilicos entre 0.1 y 0.9.
- Agregacion adaptativa de multiples expertos mediante ponderacion causal sobre el prefijo retenido.
- Pronostico multivariante: requiere al menos 6 series relacionadas en una llamada para que la compuerta evalue expertos; con menos, devuelve el pronostico del ancla.
- API de pipeline en Python (`AionPipeline.predict_df`) que acepta DataFrames y devuelve pronosticos con cuantiles.
- Interfaz de linea de comandos (`aion-forecast`) para inferencia sobre ficheros CSV.
- Integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel` (con la salvedad de que, en ese contexto, ancla en `amazon/chronos-2` y todos los tamanos producen el mismo pronostico).
- Trazabilidad de pesos por llamada (`last_weights`) para auditar que expertos contribuyeron y con que peso.
- No soporta variables exogenas futuras conocidas (`future_df`) en la API del paquete independiente.

## Casos de uso

- Planificacion de demanda en retail: el pipeline predice ventas por producto y horizonte usando multiples series relacionadas (SKU, tienda), donde la compuerta causal necesita al menos 6 series para combinar expertos y reducir el error frente a un unico modelo.
- Gestion de inventario y reposicion: con pronosticos cuantilicos (0.1, 0.5, 0.9) se pueden obtener intervalos de demanda para fijar stocks de seguridad y politicas de reabastecimiento.
- Pronostico energetico: prediccion de carga electrica horaria o subdiaria en entornos con jerarquias de series (subestaciones, clientes), aprovechando el soporte subdiario del ensemble.
- Monitorizacion de infraestructura: prediccion de metricas de sistemas (latencia, CPU, trafico) para alertas proactiveas y escalado anticipado.
- Integracion en pipelines de AutoGluon-TimeSeries: uso como hiperparametro dentro de `TimeSeriesPredictor` para comparar su rendimiento con otros pronosticadores en un flujo de experimentacion existente.
- Evaluacion comparativa de expertos de pronostico: investigadores pueden usar `last_weights` para estudiar, por conjunto de datos y tipo de serie, que expertos dominan la ponderacion.
- Servicio de pronostico por CLI: generacion de pronosticos en lotes desde ficheros CSV dentro de procesos ETL o scripts de analisis programados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index de la model card; no verificados de forma independiente):

| Benchmark (tareas) | Metrica | Valor |
|---|---|---|
| GIFT-Eval (97 tareas, Phase 116) | MASE Skill (%) | 38.205 |
| GIFT-Eval (97 tareas, Phase 116) | WQL Skill (%) | 57.97 |
| fev-bench (100 tareas, Phase 116) | MASE Skill (%) | 44.656 |
| fev-bench (100 tareas, Phase 116) | SQL Skill (%) | 54.656 |
| TIME (98 tareas, Phase 116) | MASE Skill (%) | 38.555 |
| TIME (98 tareas, Phase 116) | CRPS Skill (%) | 48.65 |

Comparacion declarada frente a Chronos-3 `large` (295 tareas oficiales de Chronos-3 benchmark, Phase 116):

| Benchmark | Chronos-3 large (card) | AION-Large MASE | vs. card | vs. C3 emparejado (MASE / Prob) |
|---|---|---|---|---|
| GIFT-Eval (97) | 36.3% | 38.205% | +5.25% | +3.02% / +2.48% |
| fev-bench (100) | 43.0% | 44.656% | +3.85% | +2.85% / +2.49% |
| TIME (98) | 38.4% | 38.555% | +0.40% | +0.24% / +0.29% |

El autor declara 15/15 superaciones frente a la model card publicada y 15/15 frente al C3 emparejado en skill punto (MASE), y 15/15 frente al emparejado en skill probabilistica (WQL/SQL/CRPS). Estos datos provienen de la propia model card y no cuentan con verificacion independiente (`verified: false` en el model-index).

## Requisitos de hardware

- El repositorio no almacena pesos; en inferencia se descargan los expertos: el pool `full` ocupa aproximadamente 14 GB. El pool `core` (Chronos-3 como ancla, Chronos-2 y dos expertos estadisticos) es sustancialmente mas ligero, aunque no se proporciona su tamano exacto.
- VRAM estimada: no disponible de forma explicita; dependera del experto seleccionado y del numero de series por lote. No se documentan requisitos de GPU concretos.
- GPU recomendadas: no especificadas por el autor; no hay datos sobre comportamiento en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: paquete Python `aion-forecast` (con extras `full` y `autogluon`) y CLI `aion-forecast`; requiere Python 3.12 o 3.13 para el pool completo. No se mencionan servidores de inferencia tipo vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Benchmarks declarados | Disponibilidad |
|---|---|---|---|---|
| tablinum/aion-large | Ensemble con ancla Chronos-3 large | Apache-2.0 | GIFT-Eval 38.205% MASE, fev-bench 44.656%, TIME 38.555% | Hugging Face, PyPI, Space |
| amazon/chronos-3-large | Modelo fundacional de series temporales (ancla) | Apache-2.0 (segun la model card de AION) | GIFT-Eval 36.3% MASE, fev-bench 43.0%, TIME 38.4% (card) | Hugging Face |
| Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 | Expertos abiertos usados dentro del ensemble | Apache-2.0 / MIT (declarado por el autor) | No disponible en la informacion | Hugging Face |
| Otras variantes AION (tiny, mini, small, base) | Ensemble con ancla Chronos-3 homonima | Apache-2.0 | GIFT-Eval: 34.668%, 35.486%, 36.664%, 37.834% respectivamente | Hugging Face |

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y figuran como no verificados en el model-index; no se ha encontrado evaluacion independiente.
- La evaluacion reportada se etiqueta como "Phase 116 Research Code"; conviene contrastar la reproducibilidad de los resultados antes de usarlos como referencia en produccion.
- Con menos de 6 series relacionadas en una llamada, la compuerta causal no evalua expertos y devuelve el pronostico de Chronos-3 sin modificaciones.
- Los niveles cuantilicos deben estar entre 0.1 y 0.9; no se cubre el pronostico extremo (por debajo de 0.1 o por encima de 0.9).
- No se soportan variables exogenas futuras conocidas (`future_df`) en la API del paquete independiente, lo que limita escenarios con calendarios, promociones o intervenciones planificadas.
- La integracion con AutoGluon-TimeSeries ancla en `amazon/chronos-2` por una restriccion de version de `chronos-forecasting`, lo que anula la diferenciacion entre tamanos en ese contexto.
- El pool `full` descarga aproximadamente 14 GB de pesos de terceros en el primer uso; hay que revisar las licencias de cada experto en su repositorio original y prever el almacenamiento y la conectividad.
- No hay datos publicados sobre sesgos, rendimiento en dominios concretos ni comportamiento con series muy cortas o ruidosas.
- La libreta `aion-forecast` es nueva (repositorio creado el 23 de diciembre de 2026, 47 descargas, 0 likes); el ecosistema es joven y puede cambiar de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/aion-large
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Paquete PyPI: https://pypi.org/project/aion-forecast/
- Modelo ancla: https://huggingface.co/amazon/chronos-3-large
- Variantes de la familia: https://huggingface.co/tablinum/aion-base , https://huggingface.co/tablinum/aion-small , https://huggingface.co/tablinum/aion-mini , https://huggingface.co/tablinum/aion-tiny
- Sitio del autor: https://tablinum.co/
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset fev-bench: https://huggingface.co/datasets/autogluon/fev_datasets
