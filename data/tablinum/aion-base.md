# tablinum/aion-base

## Resumen

AION-Base (`tablinum/aion-base`) es un ensemble de forecasting probabilístico de series temporales en modo zero-shot desarrollado por Tablinum, un proyecto de investigación independiente dedicado a evaluar la memoria y el rendimiento de sistemas de IA. Forma parte de una familia de cinco tamaños (`tiny`, `mini`, `small`, `base`, `large`) que combina un modelo ancla (`amazon/chronos-3-base`) con un conjunto de expertos abiertos (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y líneas base estadísticas) ponderados de forma causal sobre el prefijo retenido de la propia serie.

El modelo aborda el problema de la previsión zero-shot sin entrenamiento específico por dominio, un caso habitual en demanda energética, ventas, tráfico o métricas de infraestructura donde no hay histórico suficiente para ajustar un modelo por serie. Su relevancia radica en que mejora de forma medible al ancla de referencia en tres benchmarks oficiales (GIFT-Eval, fev-bench y TIME) y se distribuye bajo licencia Apache-2.0 sin componentes propietarios.

No se dispone de datos sobre arquitectura interna, número de parámetros ni longitud de contexto: el repositorio almacena únicamente el `config.json` del ensemble, la model card y metadatos de evaluación, mientras que los pesos de cada experto se descargan automáticamente desde sus repositorios originales en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos de forecasting de series temporales (ancla `amazon/chronos-3-base` + expertos ponderados de forma causal); arquitectura interna de cada componente no disponible |
| Parametros totales | No disponible (el repositorio no almacena pesos; el pool completo de expertos ocupa aproximadamente 14 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el horizonte de predicción se especifica por llamada (`prediction_length`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numérico de series temporales); no disponible en la model card |
| Licencia | Apache-2.0 (el autor declara compatibilidad 100 % Apache-2.0 / MIT en todos los componentes) |
| Formato de pesos | No se almacenan pesos en el repositorio; descarga automática de los pesos de cada experto desde sus repositorios de Hugging Face en el primer uso |

## Arquitectura y entrenamiento

AION-Base no es un transformer entrenado desde cero, sino un meta-modelo de agregación. Cada tamaño de la familia se ancla en el modelo correspondiente de la familia `amazon/chronos-3` y evalúa un conjunto de expertos abiertos (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y líneas base estadísticas) de forma estrictamente causal sobre el prefijo retenido de la serie de entrada. A cada experto se le asigna peso únicamente cuando supera al ancla en ese prefijo, de modo que el ensemble no degrada el rendimiento del modelo base cuando los expertos no aportan.

El paquete `aion-forecast` permite seleccionar el pool de expertos: la instalación básica incluye el ancla Chronos-3, Chronos-2 y dos expertos estadísticos, mientras que la extra `[full]` incorpora el pool completo de diez expertos (aproximadamente 14 GB, Python 3.12/3.13). No se han publicado datos sobre el volumen o la composición de los datos de entrenamiento, ni sobre si se empleó RLHF o DPO, ya que el modelo no se entrena en el sentido convencional: los expertos subyacentes provienen de sus respectivos autores.

Las innovaciones destacables son el mecanismo de ponderación causal por prefijo retenido (que actúa como una compuerta de selección de expertos en tiempo de inferencia) y la exposición de los pesos efectivos mediante el atributo `pipeline.last_weights`, lo que permite auditar qué experto ha dominado cada predicción. Se requiere un mínimo de seis series relacionadas en una misma llamada para que la compuerta causal pueda juzgar a los expertos; con menos, el modelo devuelve sin cambios la predicción del Chronos-3 del tamaño correspondiente.

## Capacidades

- Forecasting probabilístico zero-shot de series temporales univariadas y multivariadas en lote.
- Predicción por cuantiles, con niveles restringidos al intervalo entre 0.1 y 0.9.
- Selección adaptativa de expertos mediante ponderación causal sobre el prefijo retenido de la serie.
- Auditoría de pesos por predicción a través de `pipeline.last_weights`.
- Integración con AutoGluon-TimeSeries mediante `AionAutoGluonModel`.
- Interfaz de línea de comandos (`aion-forecast input.csv --horizon 24 --output forecast.csv`) e interfaz Python (`AionPipeline`).
- Espacio interactivo en Hugging Face Spaces (`tablinum/aion-forecast`).
- No soporta variables exógenas futuras conocidas (`future_df`) en la API del paquete independiente.
- No dispone de capacidades de generación de texto, visión, audio, código, matemáticas, tool calling ni razonamiento multi-paso, al tratarse de un modelo numérico especializado.

## Casos de uso

- Previsión de demanda energética: el modelo puede generar cuantiles de carga horaria o diaria a 24-48 pasos sin entrenamiento previo, lo que permite alimentar sistemas de gestión de red con intervalos de confianza del 10 %, 50 % y 90 %.
- Planificación de inventario y compras: con series de ventas por SKU agrupadas en un mismo lote (más de seis series para activar la compuerta causal), el ensemble ajusta los pesos de los expertos según el patrón de cada producto y devuelve predicciones probabilísticas para decidir niveles de stock de seguridad.
- Monitorización de infraestructura y SRE: previsión de métricas de tráfico, latencia o uso de CPU para activar escalado preventivo; la naturaleza zero-shot evita reentrenar un modelo por servicio y el peso efectivo por predicción permite detectar qué experto domina cada serie.
- Predicción de afluencia y tráfico: series de conteos horarios en transporte o comercio minorista, con el horizonte ajustable por llamada (`prediction_length`) para cubrir turnos o franjas diarias.
- Integración en pipelines de AutoGluon-TimeSeries: el modelo se registra como hiperparámetro de `TimeSeriesPredictor` y compite con otros modelos del stack de AutoGluon en competiciones o pruebas de referencia internas con métrica MASE.
- Evaluación comparativa de modelos de forecasting: el pool completo de diez expertos y la exposición de `last_weights` convierten a AION-Base en una herramienta para analizar qué familia de modelos (Chronos, TimesFM, TiRex, Toto, FlowState o estadísticos) rinde mejor por tipo de serie.
- Exploración mediante el Space interactivo: carga de un CSV y generación de predicciones con cuantiles sin escribir código, útil para validación rápida de hipótesis por parte de analistas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero; `verified: false` en el model-index).

| Benchmark (tareas) | Métrica | Valor | Comparación con Chronos-3 `base` (tarjeta publicada) |
|---|---|---|---|
| GIFT-Eval (97 tareas, Phase 116) | MASE Skill (%) | 37,834 | Tarjeta: 35,6 % (+6,28 %); +3,00 % frente a C3 emparejado (+2,59 % en probabilístico) |
| GIFT-Eval (97 tareas, Phase 116) | WQL Skill (%) | 57,529 | +2,59 % frente a C3 emparejado |
| fev-bench (100 tareas, Phase 116) | MASE Skill (%) | 44,286 | Tarjeta: 42,6 % (+3,96 %); +2,87 % frente a C3 emparejado |
| fev-bench (100 tareas, Phase 116) | SQL Skill (%) | 54,272 | +2,50 % frente a C3 emparejado |
| TIME (98 tareas, Phase 116) | MASE Skill (%) | 38,248 | Tarjeta: 38,1 % (+0,39 %); +0,23 % frente a C3 emparejado |
| TIME (98 tareas, Phase 116) | CRPS Skill (%) | 48,512 | +0,22 % frente a C3 emparejado |

El autor declara además un resultado global de 15/15 frente a la tarjeta publicada y 15/15 frente al modelo emparejado en skill de MASE, y 15/15 frente al emparejado en skill probabilístico (WQL/SQL/CRPS), sobre 295 tareas oficiales de Chronos-3 (Phase 116).

Resultados de MASE Skill (%) por tamaño de la familia en GIFT-Eval (97), fev-bench (100) y TIME (98):

| Tamaño | GIFT-Eval | fev-bench | TIME |
|---|---|---|---|
| tiny | 34,668 (+7,33 %) | 41,588 (+7,19 %) | 36,936 (+3,75 %) |
| mini | 35,486 (+5,93 %) | 42,595 (+5,69 %) | 37,267 (+1,54 %) |
| small | 36,664 (+5,05 %) | 43,814 (+4,57 %) | 37,823 (+0,33 % tarjeta / +0,21 % emparejado) |
| base | 37,834 (+6,28 %) | 44,286 (+3,96 %) | 38,248 (+0,39 %) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El pool completo de diez expertos ocupa aproximadamente 14 GB en disco; la instalación básica (`aion-forecast` sin extra `[full]`) incluye solo Chronos-3, Chronos-2 y dos expertos estadísticos, con una huella muy inferior no especificada.
- GPU recomendadas: no disponibles en la model card. La ejecución en CPU es posible en principio por la naturaleza de los modelos de forecasting, pero no se documenta.
- GPU de consumo: no se confirma compatibilidad con tarjetas consumer; el pool completo de 14 GB no cabe en GPUs de menos de 16 GB si se cargan todos los expertos simultáneamente.
- Opciones de despliegue: paquete Python `aion-forecast` (API `AionPipeline`), CLI `aion-forecast`, integración con AutoGluon-TimeSeries mediante el extra `[autogluon]`, y Hugging Face Spaces (`tablinum/aion-forecast`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.12 o 3.13 para el extra `[full]`.
- Nota sobre AutoGluon: AutoGluon-TimeSeries exige actualmente `chronos-forecasting` 2.x, de modo que dentro de AutoGluon AION se ancla en `amazon/chronos-2` y todos los tamaños (`tiny`–`large`) producen la misma predicción.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaños | Licencia | Resultado en GIFT-Eval (MASE Skill) |
|---|---|---|---|---|
| tablinum/aion-base | Ensemble con ancla Chronos-3-base y expertos ponderados causalmente | 5 (tiny–large) | Apache-2.0 (compatible con MIT) | 37,834 % |
| amazon/chronos-3-base | Foundation model de forecasting (ancla) | Varios tamaños | Apache-2.0 | 35,6 % (tarjeta publicada) |
| amazon/chronos-2 | Foundation model de forecasting (usado por AION en AutoGluon) | Varios tamaños | Apache-2.0 | No disponible en la información proporcionada |
| TimesFM-2.5 | Foundation model de forecasting (experto del pool AION) | No disponible | Apache-2.0 (según el autor) | No disponible en la información proporcionada |
| TiRex-2 / Toto-2 / FlowState / T0 | Expertos del pool AION | No disponible | Apache-2.0 o MIT (según el autor) | No disponible en la información proporcionada |

La comparativa se limita a la información de la model card: el propio autor sitúa a AION-Base por encima de Chronos-3-base en los tres benchmarks evaluados, y el diseño del ensemble incorpora explícitamente a TimesFM-2.5, TiRex-2, Toto-2, FlowState y T0 como expertos candidatos, pero no se publican sus cifras individuales en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y figuran como `verified: false` en el model-index; no han sido verificados por un tercero.
- La mejora frente a Chronos-3 emparejado en TIME es marginal (+0,23 % en MASE y +0,22 % en CRPS), por lo que la ventaja del ensemble en ese benchmark es pequeña.
- Se necesitan al menos seis series relacionadas en una misma llamada para que la compuerta causal seleccione expertos; con menos, el modelo devuelve la predicción del Chronos-3 del tamaño correspondiente sin modificación.
- Los niveles de cuantil deben estar entre 0.1 y 0.9; fuera de ese rango no se garantiza el comportamiento.
- No se soportan variables exógenas futuras conocidas (`future_df`) en la API del paquete independiente, lo que impide incorporar calendarios, festivos o promociones en el horizonte de predicción.
- Dentro de AutoGluon-TimeSeries, todos los tamaños (`tiny`–`large`) producen la misma predicción porque el ancla efectiva pasa a ser `amazon/chronos-2`.
- No se han publicado datos sobre sesgos, idioma (no aplica a un modelo numérico), arquitectura interna, parámetros ni consumo de memoria, lo que dificulta la planificación de capacidad y la auditoría técnica.
- El repositorio no contiene pesos: la reproducibilidad depende de los repositorios de cada experto en Hugging Face y de las versiones de las dependencias `aion-forecast` y `chronos-forecasting`.
- Licencia Apache-2.0: uso comercial permitido, pero debe conservarse el aviso de copyright y la atribución correspondiente; el autor afirma compatibilidad Apache-2.0/MIT para todos los expertos, extremo no verificado de forma independiente en esta ficha.
- La model card no documenta protocolos de evaluación reproducibles ni semillas para los resultados de Phase 116, por lo que no es posible replicar los números sin acceso al código de investigación del autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tablinum/aion-base
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Paquete PyPI: https://pypi.org/project/aion-forecast/
- Modelo ancla: https://huggingface.co/amazon/chronos-3-base
- Modelo usado en AutoGluon: https://huggingface.co/amazon/chronos-2
- Repositorios de la familia AION: https://huggingface.co/tablinum/aion-tiny, https://huggingface.co/tablinum/aion-mini, https://huggingface.co/tablinum/aion-small
- Sitio del autor: https://tablinum.co/
- Referencia del término "tablinum" (contexto del nombre): https://en.wikipedia.org/wiki/Tablinum
