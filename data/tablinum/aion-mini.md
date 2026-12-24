# tablinum/aion-mini

## Resumen

AION-Mini (`tablinum/aion-mini`) es un modelo fundacional de prediccion de series temporales en modo zero-shot, estrictamente causal, publicado por el autor Tablinum bajo licencia Apache 2.0. Forma parte de una familia de cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`) disenada para pronosticar series temporales sin reentrenamiento especifico de dominio, produciendo tanto predicciones puntuales como distribuciones probabilisticas mediante cuantiles.

El modelo se evalua sobre los 295 conjuntos de tareas oficiales del benchmark de Chronos-3 (`GIFT-Eval` con 97 tareas, `fev-bench` con 100 y `TIME` con 98). Segun el autor, AION-Mini alcanza un 35,486 % de MASE skill en GIFT-Eval, un 42,595 % en fev-bench y un 37,267 % en TIME, superando a Chronos-3 `mini` en las tres suites. La relevancia actual reside en que todo el pipeline y los pesos son permisivos (Apache 2.0 / MIT) y no dependen de modelos propietarios.

La arquitectura no es un transformer unico: es un conjunto de expertos (expert pool) combinados mediante un gate empirico-bayesiano sensible a clusters y una validacion online de ventana expansiva. El repo pesa 0,0 GB, por lo que la model card y los metadatos no detallan numero de parametros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de expertos multi-paradigma (anchor Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, baselines estadisticos y AION-Phase-106-Independent) con gate empirico-bayesiano sensible a clusters y validacion online de ventana expansiva |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE en el sentido clasico; es un pool de expertos combinados por pesos) |
| Longitud de contexto | no disponible (ventana de prediccion configurable; `prediction_length` por defecto no fijado en la informacion) |
| Tipos de cuantizacion | no disponible (la model card no menciona GGUF, int8 ni formatos cuantizados) |
| Idiomas soportados | no disponible (el modelo opera sobre series numericas, no texto) |
| Licencia | Apache 2.0 (la familia se declara 100 % Pure Apache-2.0 / MIT) |
| Formato de pesos | safetensors (mencionado en la instalacion opcional `aion-forecast[full]`); el repo es de 0,0 GB |

## Arquitectura y entrenamiento

AION-Mini es un modelo fundacional de forecasting de series temporales estrictamente causal: cada ventana de prediccion solo ve historia de prefijo `<= cutoff t_w`. La arquitectura se organiza en seis etapas: (1) enrutado por regimen de frecuencia que separa series subdiarias de series con covariables de baja frecuencia (`daily`/`weekly`/`monthly`/`quarterly`), donde los anchors nativos preservan covariables futuras conocidas; (2) un pool de expertos open-weights (Chronos anchor, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, baselines estadisticos y AION-Phase-106-Independent), sin componentes propietarios; (3) validacion online de ventana expansiva con guardia de ventanas planas (`min_target_std=1e-6`) que excluye ventanas degeneradas o con ceros nocturnos; (4) un gate empirico-bayesiano (`fit_s7_eb_v2`) que contrae los pesos de los challengers hacia el anchor segun el tamano muestral efectivo y una varianza estimada sensible a clusters; (5) optimizacion PGD sobre el simplex de log-MASE en bines de horizonte con pooling de mezcla de CDF; y (6) generacion de predicciones probabilisticas por cuantiles.

La model card no publica informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El entrenamiento y la evaluacion se reportan bajo la fase de evaluacion `Phase 116`, que certifica 295/295 tareas oficiales de Chronos-3. Se distingue de Chronos-3 por operar en modo zero-shot y usar validacion causal online en lugar de solo ajuste offline.

## Capacidades

- Pronostico de series temporales zero-shot sin entrenamiento especifico de dominio.
- Pronostico probabilistico mediante cuantiles (por ejemplo `quantile_levels=[0.1, 0.5, 0.9]`).
- Manejo de covariables futuras conocidas en series de baja frecuencia mediante anchors nativos.
- Enrutado automatico por regimen de frecuencia (subdiario vs. diario/semanal/mensual/trimestral).
- Soporte de horizonte configurable (`prediction_length`).
- Integracion con AutoGluon-TimeSeries (`AionAutoGluonModel`).
- CLI de una linea (`aion-forecast input.csv --horizon 24 --output forecast.csv --model mini`).
- No soporta texto, codigo, tool calling ni razonamiento multi-paso: el pipeline es de forecasting.

## Casos de uso

- Pronostico de demanda retail: usar `AionPipeline.from_pretrained("tablinum/aion-mini")` con series de ventas por SKU y cuantiles 0,1/0,5/0,9 para planificacion de inventario y cobertura de seguridad.
- Prediccion de carga electrica: el enrutado subdiario maneja series de alta frecuencia con anchors nativos, adecuado para horizontes de horas a dias en operacion de red.
- Forecasting financiero de alta frecuencia: con `prediction_length` configurable y modo probabilistico, util en prevision de flujos de caja o tick-level agregado.
- Integracion en pipelines AutoGluon: como hiperparametro `AionAutoGluonModel` dentro de `TimeSeriesPredictor`, reemplazando modelos especificos de dominio en pipelines existentes.
- Evaluacion rapida via CLI en notebooks o scripts de investigacion: una linea sobre un CSV de series produce predicciones con cuantiles para comparar contra baselines.
- Pronostico zero-shot en dominios sin datos historicamente etiquetados: al no requerir entrenamiento previo, sirve para nuevas lineas de producto o mercados.
- Deteccion de anomalias y planificacion de capacidad: la salida cuantilica permite marcar observaciones fuera de los cuantiles extremos como candidatas a incidir en la capacidad de produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark (tareas) | Metrica | AION-Mini | Chronos-3 mini (card) | Diferencia |
|---|---|---|---|---|
| GIFT-Eval (97) | MASE Skill (%) | 35,486 | 33,6 | +5,61 % relativo |
| GIFT-Eval (97) | WQL Skill (%) | 56,016 | no disponible en la informacion | +2,48 % vs. Chronos-3 emparejado |
| fev-bench (100) | MASE Skill (%) | 42,595 | 40,3 | +5,69 % relativo |
| fev-bench (100) | SQL Skill (%) | 52,85 | no disponible en la informacion | +3,38 % vs. Chronos-3 emparejado |
| TIME (98) | MASE Skill (%) | 37,267 | 37,0 | +0,72 % relativo |
| TIME (98) | CRPS Skill (%) | 47,737 | no disponible en la informacion | +1,02 % vs. Chronos-3 emparejado |

Comparativa dentro de la familia AION (MASE en GIFT-Eval / fev-bench / TIME):

| Tamano | GIFT-Eval (97) | fev-bench (100) | TIME (98) |
|---|---|---|---|
| tiny | 34,668 % | 41,588 % | 36,936 % |
| mini | 35,486 % | 42,595 % | 37,267 % |
| small | 36,664 % | 43,814 % | 37,823 % |
| base | 37,834 % | 44,286 % | 38,248 % |
| large | 38,205 % | 44,656 % | 38,555 % |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (el repo declara 0,0 GB; no se detallan parametros ni pesos por cuantizacion).
- GPU recomendadas: no disponibles; la instalacion `aion-forecast[full]` menciona backbones neuronales opcionales con GPU.
- Encaje en GPU consumer: no disponible (no se especifican tamanos de pesos ni requisitos de memoria).
- Opciones de despliegue: `pip install aion-forecast`, CLI `aion-forecast`, y AutoGluon-TimeSeries (`AionAutoGluonModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este pipeline).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Rendimiento (MASE GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AION-Mini | Pool de expertos zero-shot, causal | no disponible | 35,486 % | Apache 2.0 | Hugging Face (tablinum/aion-mini) |
| Chronos-3 mini | Modelo fundacional de forecasting | no disponible en la informacion | 33,6 % (card) | no disponible en la informacion | Amazon / Hugging Face |
| AION-tiny | Pool de expertos, hermana menor | no disponible | 34,668 % | Apache 2.0 | Hugging Face (tablinum/aion-tiny) |
| AION-large | Pool de expertos, hermana mayor | no disponible | 38,205 % | Apache 2.0 | Hugging Face (tablinum/aion-large) |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables (por ejemplo, TimesFM-2.5 o TiRex-2 como modelos individuales) en la informacion proporcionada; solo aparecen como miembros del pool de expertos de AION.

## Limitaciones y advertencias

- Los resultados de benchmark son datos declarados por el autor (`verified: false`); no hay verificacion independiente en la informacion.
- No se publican numero de parametros, longitud de contexto ni requisitos de memoria, lo que impide estimar coste de despliegue en produccion.
- La model card declara "zero fallbacks" en GIFT-Eval, pero no detalla el comportamiento en dominios fuera de las tres suites evaluadas.
- El enrutado por regimen de frecuencia puede degradar el rendimiento en series con estacionalidades atipicas o con cambio de regimen no representado en los expertos del pool.
- La ventana de validacion online requiere al menos `orig_len[k] + H` observaciones previas para refit; series muy cortas pueden quedarse sin evidencia causal y depender solo del anchor.
- El guardia de ventanas planas (`min_target_std=1e-6`) excluye series constantes o con ceros nocturnos, lo que puede afectar a datos de bajo volumen.
- Licencia Apache 2.0: permite uso comercial, pero el pool incorpora expertos de terceros cuyas licencias individuales (MIT/Apache) deben verificarse por separado si se redistribuyen los pesos.
- El modelo no procesa texto ni lenguaje natural: no es un modelo conversacional y no soporta tool calling ni agentes.
- Riesgo de alucinacion en el sentido de pronosticar patrones no presentes en los datos historicos; la salida cuantilica mitiga el riesgo si se interpretan los intervalos, pero no lo elimina.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/aion-mini
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Familia AION: https://huggingface.co/tablinum/aion-tiny , https://huggingface.co/tablinum/aion-small , https://huggingface.co/tablinum/aion-base , https://huggingface.co/tablinum/aion-large
- Libreria: `aion-forecast` (pip)
- Datasets de evaluacion: `Salesforce/GiftEval`, `autogluon/fev_datasets`, `TIME-Benchmark`
