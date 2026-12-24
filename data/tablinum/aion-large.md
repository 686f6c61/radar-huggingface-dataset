# tablinum/aion-large

## Resumen

AION-Large (`tablinum/aion-large`) es el miembro de mayor tamano de la familia AION, un conjunto de cinco modelos fundacionales de prevision de series temporales (`tiny`, `mini`, `small`, `base` y `large`) publicado por el usuario tablinum. El modelo resuelve forecasting probabilistico y puntual en modo zero-shot, es decir, sin reentrenamiento por serie, mediante un enfoque causal estricto: cada ventana de prediccion solo ve historia de prefijo anterior al corte temporal.

La propuesta destaca por su caracter abierto y por su metodologia: no es una red neuronal monolitica, sino un pool de expertos multi-paradigma (anclas de Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, lineas base estadisticas y un componente propio denominado AION-Phase-106-Independent) combinado mediante una puerta Empirical-Bayes cluster-aware y validacion online en ventana expansiva. Se distribuye bajo licencia Apache-2.0, frente a componentes propietarios o restrictivos de otras familias.

La relevancia inmediata es acotada pero clara: acaba de publicarse (23 de diciembre de 2026), no registra descargas ni likes en Hugging Face, y todas sus cifras de benchmarks estan declaradas por el autor sin verificacion externa (`verified: false`). Su interes esta en que declara superar a Amazon Chronos-3 en las 295 tareas oficiales de evaluacion (GIFT-Eval, fev-bench y TIME).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pool de expertos multi-paradigma (ensamblado de modelos fundacionales de series temporales y lineas base estadisticas) con enrutado por regimen de frecuencia y puerta Empirical-Bayes |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

AION opera en seis etapas documentadas parcialmente en la model card. Primero aplica enrutado causal por regimen de frecuencia: la bandera `is_subdaily_freq` separa series subdiarias de series de frecuencia gruesa (`daily`, `weekly`, `monthly`, `quarterly`), donde las anclas nativas preservan covariables futuras conocidas. Despues combina un pool de expertos bajo licencias permisivas: ancla Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, lineas base estadisticas y `AION-Phase-106-Independent`, sin componentes propietarios.

Sobre ese pool aplica validacion online en ventana expansiva con guarda de ventanas planas (`min_target_std=1e-6`), reajuste estridado y geometrico, y una puerta Empirical-Bayes cluster-aware (`fit_s7_eb_v2`) que contrae suavemente los pesos de los retadores hacia el ancla usando tamano de muestra efectivo y varianza por cluster. La descripcion de la sexta etapa (aparentemente relacionada con el horizonte) aparece truncada en la informacion disponible, por lo que no se puede detallar.

No se indican volumenes de datos de entrenamiento, composicion del dataset, numero de tokens ni uso de RLHF o DPO. El modelo se evalua en modo zero-shot sobre las 295 tareas oficiales de Chronos-3: GIFT-Eval (97 tareas), fev-bench (100 tareas) y TIME (98 tareas).

## Capacidades

- Prevision de series temporales univariadas y multivariadas en modo zero-shot, sin ajuste previo por serie.
- Prevision probabilistica con niveles de cuantil arbitrarios declarados por el usuario (`quantile_levels`, por ejemplo 0.1, 0.5 y 0.9).
- Razonamiento causal estricto: cada ventana de prediccion usa solo historia anterior al corte, lo que evita fuga de informacion futura.
- Manejo de distintos regimenes de frecuencia (subdiaria frente a diaria, semanal, mensual y trimestral) mediante enrutado interno.
- Preservacion de covariables futuras conocidas en series de frecuencia gruesa mediante anclas nativas.
- Integracion con AutoGluon-TimeSeries como modelo plug-in (`AionAutoGluonModel`) y exposicion de CLI e interfaz de pipeline en Python.
- No se documentan capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes; el modelo es exclusivamente de forecasting numerico.

## Casos de uso

- Planificacion de demanda minorista: el pipeline predice ventas por referencia y tienda con horizonte configurable (`prediction_length`) y cuantiles para dimensionar stock de seguridad a partir del cuantil 0.9.
- Gestion de inventario y aprovisionamiento: la prevision probabilistica permite calcular niveles de servicio y puntos de reorden usando la distribucion predictiva en lugar de una prediccion puntual.
- Monitorizacion de infraestructura y capacidad: series de uso de CPU, memoria o red se pueden predecir en zero-shot con la CLI (`aion-forecast input.csv --horizon 24`) para disparar alertas tempranas.
- Prevision de demanda energetica: el enrutado por regimen de frecuencia permite tratar series subdiarias con anclas adecuadas, util para carga horaria y picos de consumo.
- Evaluacion comparativa de modelos de forecasting: al integrarse en AutoGluon-TimeSeries con metrica MASE, sirve como baseline reproducible en pipelines de benchmark internos.
- Analisis financiero y de series economicas: prevision de indicadores mensuales o trimestrales con covariables futuras conocidas, aprovechando la rama de frecuencia gruesa.
- Experimentacion en el navegador: el Space interactivo permite probar el modelo sobre series propias antes de integrarlo en produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, todos marcados como no verificados (`verified: false`):

| Benchmark | Tareas | Metrica | Valor AION-Large | Referencia Chronos-3 large (tarjeta) | Diferencia relativa |
|---|---|---|---|---|---|
| GIFT-Eval (Phase 116) | 97 | MASE Skill (%) | 38.205 | 36.3 | +5.25 % |
| GIFT-Eval (Phase 116) | 97 | WQL Skill (%) | 57.97 | no disponible | +2.48 % frente a Chronos-3 emparejado |
| fev-bench (Phase 116) | 100 | MASE Skill (%) | 44.656 | 43.0 | +3.85 % |
| fev-bench (Phase 116) | 100 | SQL Skill (%) | 54.656 | no disponible | +2.49 % frente a Chronos-3 emparejado |
| TIME (Phase 116) | 98 | MASE Skill (%) | 38.555 | 38.5 | +0.14 % |
| TIME (Phase 116) | 98 | CRPS Skill (%) | 48.65 | no disponible | +0.29 % frente a Chronos-3 emparejado |

El autor declara ademas que las 15 celdas de la matriz benchmark x tamano superan a Chronos-3 emparejado en precision puntual (MASE) y probabilistica (WQL, SQL, CRPS), y que los cinco tamanos de la familia superan un +5 % de skill MASE relativo en GIFT-Eval.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no publica numero de parametros ni tamano del repositorio (0.0 GB reportados por Hugging Face).
- GPU recomendadas: no disponibles. El paquete `aion-forecast[full]` menciona backbones neuronales opcionales con aceleracion GPU, pero sin modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible; al depender de un pool de expertos de terceros, el consumo real vendra determinado por que backbones se activen.
- Opciones de despliegue: paquete Python `aion-forecast` (`pip install aion-forecast` o `aion-forecast[full]`), CLI `aion-forecast`, integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel` y Space interactivo en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Licencia | GIFT-Eval MASE Skill (%) | fev-bench MASE Skill (%) | TIME MASE Skill (%) | Disponibilidad |
|---|---|---|---|---|---|---|
| AION-Large (`tablinum/aion-large`) | Ensamblado de expertos causales zero-shot | Apache-2.0 | 38.205 | 44.656 | 38.555 | Hugging Face, paquete `aion-forecast` |
| Chronos-3 large (Amazon) | Modelo fundacional de forecasting | no disponible en la informacion | 36.3 (tarjeta) | 43.0 (tarjeta) | 38.5 (tarjeta) | no disponible en la informacion |
| AION-Tiny (`tablinum/aion-tiny`) | Mismo ensamblado, menor tamano | Apache-2.0 | 34.668 | 41.588 | 36.936 | Hugging Face |
| AION-Base (`tablinum/aion-base`) | Mismo ensamblado, tamano base | Apache-2.0 | 37.834 | 44.286 | 38.248 | Hugging Face |

## Limitaciones y advertencias

- Todos los resultados de benchmarks estan declarados por el autor y figuran como `verified: false`; no hay verificacion independiente.
- El modelo se publico el 23 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no existe evidencia de uso en produccion.
- El repositorio reporta un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el modelo delega en backbones externos; conviene verificar antes de adoptarlo.
- No se dispone de informacion sobre parametros, contexto, cuantizaciones ni idiomas, lo que dificulta dimensionar el despliegue.
- Al ensamblar modelos de terceros (Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0), las condiciones reales de uso pueden depender de las licencias de cada componente, aunque la tarjeta declara que todos son permisivos.
- No hay datos sobre sesgos, riesgo de alucinacion aplicado a forecasting (por ejemplo, predicciones degeneradas o planas) ni comportamiento fuera de las distribuciones de los benchmarks.
- La documentacion de arquitectura aparece truncada en la informacion disponible, por lo que varias etapas del metodo no se pueden auditar.
- No se documentan restricciones de uso comercial distintas de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/aion-large
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- AION-Tiny: https://huggingface.co/tablinum/aion-tiny
- AION-Base: https://huggingface.co/tablinum/aion-base
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Datasets fev-bench: https://huggingface.co/datasets/autogluon/fev_datasets
- Benchmark TIME: https://huggingface.co/datasets/TIME-Benchmark
- Resultados de busqueda web sobre "tablinum": https://en.wikipedia.org/wiki/Tablinum (sin relacion con el modelo; el termino designa una estancia de la domus romana)
