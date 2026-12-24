# tablinum/aion-tiny

## Resumen

AION-Tiny (`tablinum/aion-tiny`) es el miembro más pequeno de la familia AION, una suite de cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`) desarrollada por tablinum para prediccion de series temporales en modo zero-shot y estrictamente causal. El modelo resuelve el problema de generar pronosticos puntuales y probabilisticos sobre series temporales nunca vistas, sin reentrenamiento ni ajuste por tarea, a partir de un historial prefijo hasta el instante de corte.

La propuesta destaca por su licencia permisiva (Apache-2.0) y por una arquitectura que no es un transformer monolitico entrenado desde cero, sino un pool de expertos de codigo abierto (Chronos como ancla, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y lineas base estadisticas) combinados mediante un esquema de validacion online en ventana expansiva y un gate empirical-Bayes consciente de clusters. Segun el autor, las cinco variantes superan en precision puntual (MASE) y probabilistica (WQL/SQL/CRPS) a Amazon Chronos-3 emparejado en las 295 tareas oficiales de los benchmarks GIFT-Eval, fev-bench y TIME.

Es relevante ahora porque la prediccion probabilistica zero-shot con licencias plenamente permisivas es un nicho dominado por modelos con restricciones de uso; AION ofrece una alternativa Apache-2.0 con resultados declarados y una integracion directa en AutoGluon-TimeSeries. El tamano de parametros y la longitud de contexto no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pool de expertos multi-paradigma (Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, lineas base estadisticas y AION-Phase-106-Independent) con enrutado por regimen de frecuencia y gate empirical-Bayes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE en el sentido habitual; es un pool de modelos combinados) |
| Longitud de contexto | no disponible (ventana de historial causal hasta el corte `t_w`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales; no aplica idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (libreria `aion-forecast`; el README menciona safetensors como extra opcional) |

## Arquitectura y entrenamiento

AION no entrena un backbone unico desde cero. El README describe un pipeline causal de seis etapas: (1) entrada causal y enrutado por regimen de frecuencia, donde cada ventana de prediccion ve solo el prefijo estricto `<= t_w` y se separa `is_subdaily_freq` para distinguir series subdiarias de series con covariables conocidas; (2) un pool de expertos con licencias permisivas (Apache-2.0 y MIT) que incluye ancla Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, lineas base estadisticas y un componente propio `AION-Phase-106-Independent`; (3) validacion online en ventana expansiva con reajuste estridado/geometrico y guarda contra ventanas planas o nocturnas (`min_target_std=1e-6`); (4) un gate empirical-Bayes consciente de clusters (`fit_s7_eb_v2`) que contrae los pesos de los challengers hacia el ancla usando tamano de muestra efectivo y varianza clusterizada; (5) optimizacion en simplex con PGD sobre log-MASE por bins de horizonte y pooling de mezcla de CDF.

El autor declara que la evaluacion cubre las 295 tareas oficiales de los benchmarks de Chronos-3 (97 de GIFT-Eval, 100 de fev-bench, 98 de TIME) en la fase 116, con cero fallbacks en GIFT-Eval. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; por la naturaleza del enfoque, el mecanismo de ajuste es la combinacion online de expertos, no un ajuste supervisado clasico.

## Capacidades

- Prediccion puntual y probabilistica de series temporales en modo zero-shot, sin ajuste por tarea.
- Salida por cuantiles configurable (`quantile_levels`, por ejemplo `[0.1, 0.5, 0.9]`).
- Inferencia estrictamente causal: cada prediccion usa solo historial hasta el instante de corte.
- Soporte multivariante por columnas de identificador (`id_column`, `timestamp_column`, `target`).
- Enrutado automatico por frecuencia (subdiaria frente a diaria, semanal, mensual y trimestral).
- Integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel` y CLI `aion-forecast`.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: es un modelo especializado exclusivamente en forecasting numerico.
- Capacidades multilingues: no aplica.

## Casos de uso

- Planificacion de demanda minorista: el pipeline predice ventas por SKU con cuantiles para inventario de seguridad sobre series historicas largas sin ajuste previo, gracias al modo zero-shot y a la salida probabilistica.
- Gestion de energia y carga electrica: el enrutado por regimen de frecuencia trata series subdiarias (hora/15 min) y permite pronosticar picos de demanda con intervalos de prediccion.
- Monitorizacion de infraestructura: prediccion de metricas de CPU, memoria o latencia por servicio para activar alertas proactivas basadas en cuantiles altos.
- Series financieras y de negocio: pronostico de ingresos, trafico web o KPIs mensuales con reajuste online en ventanas expansivas que incorpora nueva evidencia causal.
- Integracion en pipelines de AutoGluon-TimeSeries: el modelo se usa como hiperparametro dentro de `TimeSeriesPredictor` para comparar contra baselines con metrica MASE y seleccionar el mejor enfoque.
- Servicios de forecasting como API o lote: la CLI `aion-forecast` procesa CSV de entrada y produce CSV de predicciones con horizonte y cuantiles configurables, apta para tareas programadas.
- Investigacion y benchmarking: como referencia Apache-2.0 para reproducir evaluaciones sobre GIFT-Eval, fev-bench y TIME frente a Chronos-3.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (fase 116; no verificados de forma independiente). Las cifras son *skill* porcentual, donde mayor es mejor.

| Benchmark (tareas) | Metrica | AION-Tiny | Chronos-3 tiny (card) | Relativo vs. card |
|---|---|---|---|---|
| GIFT-Eval (97) | MASE Skill (%) | 34,668 | 32,3 | +7,33 % |
| GIFT-Eval (97) | WQL Skill (%) | 55,128 | no disponible en el model-index | +2,87 % segun README |
| fev-bench (100) | MASE Skill (%) | 41,588 | 38,8 | +7,19 % |
| fev-bench (100) | SQL Skill (%) | 51,937 | no disponible en el model-index | +4,07 % segun README |
| TIME (98) | MASE Skill (%) | 36,936 | 36,1 | +2,32 % |
| TIME (98) | CRPS Skill (%) | 47,379 | no disponible en el model-index | +2,01 % segun README |

| Tamano | GIFT-Eval (97) MASE Skill | fev-bench (100) MASE Skill | TIME (98) MASE Skill |
|---|---|---|---|
| tiny | 34,668 % | 41,588 % | 36,936 % |
| mini | 35,486 % | 42,595 % | 37,267 % |
| small | 36,664 % | 43,814 % | 37,823 % |
| base | 37,834 % | 44,286 % | 38,248 % |
| large | 38,205 % | 44,656 % | 38,555 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB, y el enfoque combina modelos pequenos y lineas base estadisticas, por lo que es plausible ejecucion en CPU, pero el autor no publica cifras de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: libreria `aion-forecast` (Python), CLI `aion-forecast`, integracion en AutoGluon-TimeSeries (`AionAutoGluonModel`) y demostracion en Hugging Face Spaces (`tablinum/aion-forecast`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (GIFT-Eval MASE Skill) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AION-Tiny | no disponible (familia de 5 tamanos) | no disponible | 34,668 % (declarado) | Apache-2.0 | Hugging Face + `aion-forecast` |
| Amazon Chronos-3 tiny | no disponible | no disponible | 32,3 % (card citada por el autor) | no disponible en la informacion | Hugging Face |
| TimesFM-2.5 (Google) | no disponible | no disponible | no disponible | no disponible en la informacion | usado como experto en el pool |
| TiRex-2 | no disponible | no disponible | no disponible | no disponible en la informacion | usado como experto en el pool |

El README afirma que 15 de 15 celdas benchmark x tamano superan a Chronos-3 emparejado en precision puntual y probabilistica, pero esas cifras proceden del propio autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y aparecen como no verificados (`verified: false`) en el model-index.
- No hay datos publicados sobre tamano de parametros, contexto, cuantizaciones ni requisitos de memoria; la planificacion de recursos en produccion requiere medir directamente.
- El modelo no genera texto ni codigo y no soporta tool calling; su uso esta limitado a forecasting numerico.
- El enfoque de combinacion de expertos con gate empirical-Bayes depende de ventanas historicas suficientes; en series muy cortas o con regimenes no observados el comportamiento no esta documentado.
- El reajuste online introduce estado y coste computacional creciente con el historial; el autor aplica reajuste estridado/geometrico, pero no publica el coste.
- La guarda contra ventanas planas (`min_target_std=1e-6`) excluye series degeneradas, lo que puede sesgar el comportamiento en series con periodos de actividad nula.
- Licencia Apache-2.0: permite uso comercial, pero los expertos del pool tienen sus propias licencias (Apache-2.0 y MIT segun el autor) que conviene revisar individualmente.
- El nombre `tablinum` no debe confundirse con el termino arquitectonico romano homonimo; los resultados de busqueda web disponibles solo contienen definiciones de esa palabra y no aportan informacion tecnica adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/aion-tiny
- Space de demostracion: https://huggingface.co/spaces/tablinum/aion-forecast
- Variante mini: https://huggingface.co/tablinum/aion-mini
- Variante small: https://huggingface.co/tablinum/aion-small
- Variante base: https://huggingface.co/tablinum/aion-base
- Variante large: https://huggingface.co/tablinum/aion-large
- Dataset de ejemplo (AirPassengers, AutoGluon S3): https://autogluon.s3.us-west-2.amazonaws.com/datasets/timeseries/misc/AirPassengers.csv
- No se han encontrado en la busqueda web enlaces adicionales relevantes (papers, blogs o repositorios del modelo).
