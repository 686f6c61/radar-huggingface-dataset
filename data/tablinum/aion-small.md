# tablinum/aion-small

## Resumen

AION-Small (`tablinum/aion-small`) es un modelo fundacional de serie temporal para previsión probabilística *zero-shot*, desarrollado por el usuario `tablinum`. Forma parte de una familia de cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`) distribuida bajo licencia Apache-2.0 y pensada para predecir series temporales sin entrenamiento previo sobre los datos del usuario. El problema que resuelve es directamente el planificado: sustituir a Chronos-3 como ancla de referencia en pipelines de forecasting, con mejor precision en puntos y en distribucion predictiva.

El modelo se evalua, segun la propia model card, en las 295 tareas oficiales del conjunto de benchmarks de Chronos-3 (`GIFT-Eval`, 97 tareas; `fev-bench`, 100; `TIME`, 98). Segun el autor, las celdas de la familia (5 tamanos x 3 benchmarks) superan en precision puntual (MASE) y probabilistica (WQL/SQL/CRPS) a su equivalente emparejado de Chronos-3. Para `small` concretamente: MASE Skill 36,664 % en `GIFT-Eval`, 43,814 % en `fev-bench` y 37,823 % en `TIME`.

El detalle tecnico de la arquitectura de red (tipo de backbone, numero de parametros, longitud de contexto en pasos) no aparece en la informacion disponible: la model card describe el metodo (routing por regimen de frecuencia, pool de expertos de codigo abierto, validacion expanding-window y gating Empirical-Bayes) pero no las dimensiones internas. El repositorio figura con tamano 0,0 GB, lo que sugiere que los pesos pueden no estar materializados o se cargan por otro mecanismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. El metodo es combination de expertos con routing causal por frecuencia y gating Empirical-Bayes sobre pool multi-paradigma |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (prevision de series temporales); no disponibles en metadatos |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repo indica 0,0 GB; libreria `aion-forecast`, con soporte opcional de safetensors y Polars mediante extra `[full]`) |

## Arquitectura y entrenamiento

Segun la model card, AION no es una red neuronal unica: es un sistema de *forecasting* construido como combinacion de expertos. El pipeline descrito tiene seis etapas: (1) routing causal por regimen de frecuencia (`is_subdaily_freq` separa series subdiarias de series con covariables nativas daily/weekly/monthly/quarterly); (2) pool de expertos de codigo abierto permisivo que incluye Chronos anchor, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, baseline estadistico y `AION-Phase-106-Independent`; (3) validacion expanding-window online con guarda de ventanas planas (`min_target_std=1e-6`); (4) gating cluster-aware Empirical-Bayes (`fit_s7_eb_v2`) que contrae pesos del challenger hacia el ancla; (5) PGD sobre simplex log-MASE por horizonte; (6) agregacion causal estricta.

La causalidad es estricta: cada ventana de prediccion ve solo prefijo `<= cutoff t_w`. No se menciona entrenamiento con RLHF/DPO en el sentido de modelos de lenguaje; el ajuste descrito es estadistico/optimizacion de pesos sobre expertos, con refitting estridado/geometrico a medida que completan ventanas anteriores. No constan datos sobre volumen de tokens, composicion del dataset ni procedimiento de pre-entrenamiento de la red subyacente.

## Capacidades

- Prevision de series temporales punto-y-probabilistica.
- Modo zero-shot sin reentrenamiento sobre la serie del usuario.
- Conjuntos de cuantiles arbitrarios en prediccion (`quantile_levels`, p. ej. 0,1/0,5/0,9).
- Soporte de series subdiarias y de series con covariables nativas (daily/weekly/monthly/quarterly).
- Integracion con AutoGluon-TimeSeries (`AionAutoGluonModel`).
- Pipeline programatico (`AionPipeline`) y CLI (`aion-forecast input.csv --horizon ...`).
- Operacion practicamente agnostica al dominio de la serie (benchmarks cubren retail, energia, tráfico, etc., aunque la model card no enumera dominios concretos).
- No es un modelo de lenguaje: no tiene generacion de texto, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Prevision de demanda retail: prediccion cuantilica de ventas por SKU y tienda usando `prediction_length` variable y cuantiles; adecuado porque el modelo opera zero-shot y evita reentrenar por cada nueva serie.
- Gestion de inventario y reposicion: estimacion de intervalos (p. ej. 0,1/0,9) para fijar stocks de seguridad; la componente probabilistica (WQL/CRPS) permite politicas de servicio con riesgo cuantificado.
- Forecasting energetico y de carga: prediccion de consumo electrico a horizontes diarios/semanales aprovechando el routing por regimen de frecuencia (`is_subdaily_freq`).
- Monitorizacion de infraestructura: prevision de metricas de servidores (latencia p95, QPS) para autoescalado; el modo online expanding-window permite reajustarse conforme llegan nuevas observaciones.
- Planificacion financiera y de flujos de caja: prediccion de series contables mensuales con cuantiles para escenarios de riesgo.
- Benchmarking interno y science de modelos: uso como ancla de referencia Apache-2.0 frente a Chronos-3 para evaluar nuevos modelos de forecasting en las 295 tareas GIFT-Eval/fev-bench/TIME.
- Integracion en AutoGluon-TimeSeries: sustitucion drop-in de modelos de prediccion dentro de `TimeSeriesPredictor` para ensembles diarios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; `verified: false`), fase 116, sobre splits `test`. Los valores son habilidades relativas (% skill) respecto a un baseline.

| Benchmark (tareas) | Metrica | Valor AION-Small | Referencia indicada |
|---|---|---|---|
| GIFT-Eval (97) | MASE Skill (%) | 36,664 | Chronos-3 small card 34,9 % (autor: +5,05 % relativo) |
| GIFT-Eval (97) | WQL Skill (%) | 56,982 | Autor: +2,45 % vs Chronos-3 emparejado |
| fev-bench (100) | MASE Skill (%) | 43,814 | Chronos-3 small card 41,9 % (autor: +4,57 % relativo) |
| fev-bench (100) | SQL Skill (%) | 53,915 | Autor: +2,77 % vs Chronos-3 emparejado |
| TIME (98) | MASE Skill (%) | 37,823 | Chronos-3 small card 37,9 % (autor: +0,21 % vs emparejado) |
| TIME (98) | CRPS Skill (%) | 48,248 | Autor: +0,29 % vs Chronos-3 emparejado |

Puntuacion de la familia en GIFT-Eval (MASE Skill, segun la model card): tiny 34,668 %; mini 35,486 %; small 36,664 %; base 37,834 %; large 38,205 %.

## Requisitos de hardware

- VRAM estimada: no disponible (no consta numero de parametros ni tamano de pesos; el repositorio figura con 0,0 GB, lo que impide estimar).
- GPU recomendadas: no disponibles.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: paquete `aion-forecast` (CPU por defecto; backbones neuronales GPU opcionales con `aion-forecast[full]`), CLI `aion-forecast`, `AionPipeline.from_pretrained`, integracion AutoGluon-TimeSeries mediante `AionAutoGluonModel`. No se cita vLLM, llama.cpp, Ollama ni TGI (no aplican al ser un modelo de forecasting, no de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AION-Small (`tablinum/aion-small`) | No disponible | No disponible | GIFT-Eval MASE Skill 36,664 %; fev-bench 43,814 %; TIME 37,823 % (autor, no verificado) | Apache-2.0 | Hugging Face; repo con 0,0 GB |
| Amazon Chronos-3 (small) | No disponible en la informacion | No disponible | GIFT-Eval MASE Skill 34,9 % (cifra de card referenciada por el autor) | No indicada en la informacion | Amazon; usado como referencia |
| TimesFM-2.5 | No disponible | No disponible | No disponible (citado como experto del pool) | No indicada | Referenciado por AION |
| Toto-2 | No disponible | No disponible | No disponible (citado como experto del pool) | No indicada | Referenciado por AION |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de series temporales el riesgo de sesgo se traduce en dominios, frecuencias o patrones poco representados en el pool de expertos.
- Riesgo de alucinacion en forecasting: extrapolacion de quiebres estructurales o regimenes no vistos; el AVISO de ventanas planas (`min_target_std=1e-6`) sugiere que el propio autor detecto casos degenerados y los excluyo en validacion, pero no hay cuantificacion publica de fallos.
- Los resultados de benchmarks son auto-declarados (`verified: false`) y las comparativas con Chronos-3 se basan en cifras de la card de Chronos-3, no en reprocesos publicos.
- La metrica de "skill" relativa depende del baseline de MASE/WQL/SQL/CRPS; los valores no son comparables con accuracy absoluta.
- No hay informacion sobre longitud de contexto ni tamano de pesos: el despliegue en produccion exige medir en propio sobre los datos objetivo.
- Repositorio con 0,0 GB: verificar la descarga de pesos y su integridad antes de usarlo.
- Licencia Apache-2.0 (permisiva, uso comercial permitido) segun los metadatos; el pool de expertos es de codigo abierto permisivo, pero no se lista licencia individual de cada experto.
- No tiene capacidades de lenguaje, vision, tool calling ni razonamiento multi-paso: no es apto para tareas de IA generativa general.
- El nombre del autor no aparece asociado a una organizacion indexada en la busqueda web (los resultados de "tablinum" son sobre la palabra latina), por lo que la trazabilidad institucional no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/aion-small
- Space interactivo del autor: https://huggingface.co/spaces/tablinum/aion-forecast
- `tablinum/aion-tiny`: https://huggingface.co/tablinum/aion-tiny
- `tablinum/aion-mini`: https://huggingface.co/tablinum/aion-mini
- `tablinum/aion-base`: https://huggingface.co/tablinum/aion-base
- `tablinum/aion-large`: https://huggingface.co/tablinum/aion-large
- GIFT-Eval (benchmark de referencia): https://huggingface.co/datasets/Salesforce/GiftEval
- fev-bench (conjunto de datasets de referencia): https://huggingface.co/datasets/autogluon/fev_datasets
