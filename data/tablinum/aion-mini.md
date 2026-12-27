# tablinum/aion-mini

## Resumen

AION-Mini (`tablinum/aion-mini`) es un ensemble de prediccion probabilistica de series temporales en modo zero-shot, publicado el 23 de diciembre de 2026 por el equipo de tablinum. Forma parte de la familia AION, disponible en cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`), cada uno ancorado en el modelo correspondiente de Amazon Chronos-3 (`amazon/chronos-3-mini` en este caso). El problema que resuelve es mejorar la precision de prediccion de Chronos-3 combinando varios expertos de pronostico de series temporales mediante una puerta causal que solo otorga peso a los expertos que superan al ancla en el prefijo retenido de las propias series.

La relevancia actual reside en que el modelo logra mejoras de skill estadisticamente consistentes sobre Chronos-3 en tres benchmarks oficiales (`GIFT-Eval`, `fev-bench` y `TIME`) manteniendo una licencia permisiva (Apache-2.0) y un diseno de pesos distribuidos: el repositorio solo almacena la configuracion del ensemble (`config.json`) y metadatos de evaluacion; los pesos individuales de cada experto se descargan automaticamente de sus repositorios Apache-2.0 en Hugging Face.

Aunque no se declaran parametros ni longitud de contexto del ensemble, el modelo se posiciona en la categoria de modelos fundacionales de series temporales de tamanos pequenos y medianos, orientados a forecasting zero-shot probabilistico con cuantiles de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de expertos de forecasting de series temporales con puerta causal; ancla en Amazon Chronos-3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se recomienda un minimo de 6 series relacionadas por llamada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Repositorio con `config.json` y metadatos; pesos de expertos descargados bajo demanda (~14 GB el pool completo) |

## Arquitectura y entrenamiento

AION-Mini no entrena un modelo nuevo desde cero: es un ensemble arquitectonicamente agnostico que combina como ancla a `amazon/chronos-3-mini` con varios expertos open source Apache-2.0 (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y lineas base estadisticas). La innovacion principal es el mecanismo de ponderacion causal: cada experto se evalua sobre el prefijo retenido (held-out prefix) de las propias series del usuario, de forma estrictamente causal, y solo recibe peso donde supera al modelo ancla. Esto permite que, cuando los expertos no mejoran el pronostico, la salida remita al ancla sin degradar la prediccion.

La model card reporta una evaluacion en la fase "Phase 116" sobre 295 tareas oficiales de benchmark de Chronos-3, alcanzando coincidencia 15/15 frente a la tarjeta publicada y 15/15 frente al modelo emparejado, tanto en skill de punto (MASE) como en skill probabilistica (WQL/SQL/CRPS). No se detallan los datos de entrenamiento ni el numero de tokens empleados, porque el componente ancla y cada experto provienen de sus respectivos modelos originales; los detalles del entrenamiento de Chronos-3-mini no se recogen en esta ficha.

## Capacidades

- Prediccion probabilistica y de punto de series temporales en modo zero-shot.
- Salida con multiples cuantiles (los niveles deben estar entre 0.1 y 0.9).
- Combinacion dinamica de expertos con pesos causales explicitos (accesibles via `pipeline.last_weights`).
- Integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel`.
- CLI incluida (`aion-forecast`) y libreria Python (`aion-forecast` en PyPI).
- No soporta todavia covariables futuras conocidas (`future_df`) mediante la API independiente.
- No dispone de capacidades de texto, codigo, vision ni audio.

## Casos de uso

- **Demanda de retail zero-shot**: AION-Mini permite pronosticar series de ventas de multiples productos sin entrenamiento, con cuantiles utiles para gestionar stock de seguridad. Al recibir conjuntos de segmentos relacionados, la puerta causal selecciona expertos que mejor ajusten la estacionalidad de cada categoria.
- **Planificacion de infraestructura**: prediccion de picos de trafico o consumo energetico por planta o region mediante la API de alto nivel; el ensemble aporta intervalos que informan politicas de escalado.
- **Integracion en AutoGluon-TimeSeries**: dentro de un pipeline de AutoGluon ya existente, se incorpora como hiperparametro del `TimeSeriesPredictor` con `model="mini"` y `experts="core"`, sirviendo como benchmark y componente listo para produccion.
- **Benchmarking reproducible**: para equipos de investigacion que necesiten comparar baselines estadisticos o modelos fundacionales de forecasting, el ensemble exponen pesos por experto y permite auditar que componente aporta cada mejora.
- **Prevision de series financieras de alta frecuencia**: los resultados de `fb={}` subdaily sugieren utilidad para horizontes cortos; su puerta causal permite descartar expertos que introducen sobreajuste en series con regimen dinamico.
- **Prototipado rapido con CLI**: mediante `aion-forecast input.csv --horizon 24 --output forecast.csv --model mini --experts core`, un analista puede obtener un pronostico probabilista en una sola linea de comandos sin escribir codigo.
- **Analisis de subconjuntos de series en fase de features**: el requisito de aportar al menos 6 series relacionadas permite usar el ensemble como evaluador de escenarios en factorias de features temporales.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, verificacion `false`, Phase 116):

| Benchmark (tareas) | Metrica | Valor AION-Mini | Referencia Chronos-3 mini (tarjeta) | Mejora vs tarjeta | Mejora vs paired |
|---|---|---:|---:|---:|---:|
| GIFT-Eval (97, `fb={}`) | MASE Skill (%) | 35.486 | 33.5 | +5.93% | +2.92% |
| GIFT-Eval (97, `fb={}`) | WQL Skill (%) | 56.016 | no disponible en la info | no disponible | +2.48% |
| fev-bench (100) | MASE Skill (%) | 42.595 | 40.3 | +5.69% | +3.89% |
| fev-bench (100) | SQL Skill (%) | 52.85 | no disponible en la info | no disponible | +3.38% |
| TIME (98, `fb={}`) | MASE Skill (%) | 37.267 | 36.7 | +1.54% | +0.95% |
| TIME (98, `fb={}`) | CRPS Skill (%) | 47.737 | no disponible en la info | no disponible | +1.02% |

Ademas, el autor declara "15/15 vs. published card, 15/15 vs. paired" sobre 295 tareas del benchmark oficial de Chronos-3 (MASE y WQL/SQL/CRPS). No se han publicado resultados de benchmarks adicionales fuera de los datos proporcionados.

## Requisitos de hardware

- No se han publicado requisitos minimos ni recomendaciones de GPU en la informacion disponible.
- El repositorio solo ocupa ~0.0 GB: contiene configuracion y metadatos; los pesos se descargan automaticamente bajo demanda.
- El pool de expertos completo (`experts="full"`) requiere aproximadamente 14 GB en disco; el pool `core` incluye el ancla Chronos-3, Chronos-2 y dos expertos estadisticos.
- Opciones de despliegue verificadas en la documentacion: libreria Python `aion-forecast`, CLI homonima, integracion con AutoGluon-TimeSeries y Space interactivo en `tablinum/aion-forecast`.
- Requiere Python 3.12 o 3.13 para instalar el paquete `full`.
- Nota de compatibilidad: dentro de AutoGluon, dado que este exige `chronos-forecasting` 2.x, AION ancla en `amazon/chronos-2` y todos los tamanos producen el mismo pronostico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | GIFT-Eval MASE Skill | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **tablinum/aion-mini** | Ensemble sobre Chronos-3-mini | no disponible | no disponible | 35.486% | Apache-2.0 | Hugging Face + PyPI |
| amazon/chronos-3-mini (ancla) | Fundacional de series temporales | no disponible | no disponible | 33.5% (tarjeta) | Apache-2.0 | Hugging Face |
| amazon/chronos-2 | Fundacional de series temporales | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| tablinum/aion-tiny | Ensemble sobre Chronos-3-tiny | no disponible | no disponible | 34.668% | Apache-2.0 | Hugging Face |
| tablinum/aion-small | Ensemble sobre Chronos-3-small | no disponible | no disponible | 36.664% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos del ensemble en si: solo `config.json`, model card y metadatos. Los expertos se descargan bajo demanda desde sus repositorios originales.
- Para que la puerta causal pueda operar se deben pasar al menos 6 series relacionadas; con menos, la salida devuelve la prediccion del ancla sin modificacion.
- Los cuantiles solicitados deben situarse estrictamente entre 0.1 y 0.9.
- No se admiten covariables futuras conocidas (`future_df`) en la API independiente.
- En AutoGluon-TimeSeries el ancla cambia a `amazon/chronos-2`, lo que hace que todos los tamanos de AION produzcan el mismo resultado dentro de ese entorno.
- Los resultados reportados en el model-index tienen `verified: false`; conviene reproducirlos antes de usarlos como criterio de seleccion.
- No se ofrece informacion sobre sesgos del ensemble, cobertura multilingue ni riesgos de alucinacion en el sentido habitual de modelos de lenguaje: el modelo solo opera sobre series numericas.
- Al depender de expertos de terceros, el rendimiento final puede cambiar si los repositorios subyacentes reciben actualizaciones o se retiran.
- La licencia del ensemble es Apache-2.0, pero el uso en produccion debe respetar tambien las licencias y condiciones de los modelos expertos descargados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/aion-mini
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Paquete PyPI: https://pypi.org/project/aion-forecast/
- Modelo ancla Chronos-3 mini: https://huggingface.co/amazon/chronos-3-mini
- Variantes de la familia: https://huggingface.co/tablinum/aion-tiny, https://huggingface.co/tablinum/aion-small, https://huggingface.co/tablinum/aion-base
- Sitio del autor: https://tablinum.co/
- Benchmarks citados por el autor: Salesforce/GiftEval, autogluon/fev_datasets, TIME-Benchmark (referenciados en la model card)
