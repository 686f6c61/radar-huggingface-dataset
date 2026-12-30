# tablinum/aion-mini

## Resumen

AION-Mini (`tablinum/aion-mini`) es un ensemble de predicción probabilística de series temporales en modo zero-shot desarrollado por tablinum. No es un modelo neuronal único, sino un agregador que combina expertos de forecasting open source ya entrenados (Chronos-2, T0-Gamma, Toto-2.0, TiRex-2, Ridge-Fourier y Damped-Theta en el pool por defecto) y los pondera de forma estrictamente causal sobre el prefijo histórico de la propia serie del usuario. Pertenece a la familia AION, disponible en cinco tamaños (`tiny`, `mini`, `small`, `base`, `large`), y cada tamaño se ancla al modelo correspondiente de `amazon/chronos-3`.

La relevancia de AION-Mini reside en su enfoque de ensamblado con selección de pesos causal: solo asigna peso a un experto cuando este supera al modelo ancla en datos pasados de la serie evaluada, lo que permite mejora medible sin reentrenamiento. Según la model card, en la fase 116 del proyecto y con 295 tareas oficiales de Chronos-3 logra superar el modelo ancla en el 15 de 15 comparativas publicadas y en el 15 de 15 comparativas emparejadas en métrica puntual (MASE), y en GIFT-Eval (97 tareas) alcanza un 35,486 % de MASE skill frente al 33,5 % declarado para el ancla.

El repositorio tiene licencia Apache-2.0 y no almacena los pesos de los expertos: guarda la configuración del ensemble (`config.json`), la model card y los metadatos de evaluación. Los pesos se descargan automáticamente desde los repositorios de Hugging Face de cada experto en el primer uso (el pool `full` ronda los 14 GB). La fecha de creación del repo es el 23 de diciembre de 2026 y la última actualización el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos de series temporales (ancla Chronos-3 `mini` + expertos Apache-2.0 con ponderación causal) |
| Parametros totales | No disponible (el tamaño completo depende de los pesos de los expertos descargados) |
| Parametros activos | No disponible (no es MoE en sentido estricto; ensemble de modelos independientes) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea numérica de forecasting) |
| Licencia | Apache-2.0 |
| Formato de pesos | No se almacenan pesos en el repo; descarga automática desde cada repo de experto (config `config.json` del ensemble) |

## Arquitectura y entrenamiento

AION-Mini es un ensemble de predicción probabilística cero-shot. El modelo ancla es el `mini` de `amazon/chronos-3` y añade un conjunto de expertos open source que se evalúan de forma causal sobre el prefijo retenido de cada serie de entrada: solo se aplica peso a los expertos que mejoran el error del ancla en ese histórico. El pool `clean` por defecto (config.json v1.1) incluye `Chronos-2`, `T0-Gamma`, `Toto-2.0`, `NX-AI/TiRex-2-fevbench` (`TX2_fev`), `Ridge-Fourier` y `Damped-Theta`; se declara `trained_on_datasets = []` y solapamiento cero con `fev-bench`. El pool `full` opcional añade `TimesFM-2.5`, `FlowState` y `PatchTST-FM`, hasta 10 expertos en la fase de investigación 116.

El entrenamiento de AION en sí no implica ajuste neuronal: la contribución técnica es el protocolo de evaluación causal y la ponderación adaptativa de expertos. La salida es probabilística, mediante niveles de cuantiles (la model card restringe los cuantiles al rango 0,1–0,9). El método nativo `pipeline.predict_fev(task)` admite `known_dynamic_columns` (variables futuras conocidas) y `cross_learning=True` multivariante sobre el ancla Chronos-3, separando el ajuste de la ventana de validación (`training_time_s`) del forecasting sobre la ventana de test (`inference_time_s`). `predict_df` sigue siendo solo de objetivo.

## Capacidades

- Predicción probabilística de series temporales en modo zero-shot, con cuantiles entre 0,1 y 0,9.
- Ensemble ponderado de forma causal a partir del prefijo histórico: devuelve los pesos exactos usados en `pipeline.last_weights`.
- Soporte de horizonte configurable (`prediction_length`) y de cuantiles personalizados.
- Integración con `autogluon/fev`: `predict_fev(task)` con manejo de variables futuras conocidas (`known_dynamic_columns`) y aprendizaje cruzado multivariante (`cross_learning=True`) sobre el ancla Chronos-3.
- Integración con AutoGluon-TimeSeries mediante `AionAutoGluonModel` (con la caveat de que AutoGluon ancla en `amazon/chronos-2`).
- Interfaz de línea de comandos: `aion-forecast input.csv --horizon 24 --output forecast.csv --model mini --experts core`.
- Pools de expertos seleccionables: `core`, `clean` (por defecto), `fev` y `full`.
- No dispone de capacidades de generación de texto, código, visión o audio; es una herramienta especializada en forecasting numérico.

## Casos de uso

- Previsión de demanda horaria: la serie de ventas o consumo se introduce con `predict_df` y el ensemble elige en cada llamada los expertos que mejor predicen el prefijo histórico, devolviendo cuantiles para planificar inventario con bandas de incertidumbre.
- Planificación de capacidad en infraestructura: series de CPU, memoria o tráfico de red con horizonte de 24–48 pasos; la salida probabilística permite definir umbrales de escalado conservadores en los cuantiles altos (por ejemplo, 0,9).
- Evaluación reproducible de modelos de forecasting: el método `predict_fev` separa el tiempo de ajuste en validación del de inferencia en test, útil para comparar expertos de la familia AION frente al ancla Chronos-3 de forma causal.
- Integración en pipelines de AutoGluon-TimeSeries: mediante `AionAutoGluonModel` se añade el ensemble como hiperparámetro de un `TimeSeriesPredictor` con métrica MASE, para entornos que ya utilizan AutoGluon.
- Forecasting con variables futuras conocidas: con `known_dynamic_columns` (por ejemplo, calendario o promociones planificadas) el método `predict_fev` incorpora esa información en el ancla y reajusta las contribuciones del resto de expertos.
- Prototipado rápido en CLI: para series en CSV, el comando `aion-forecast` genera un archivo de predicciones con horizonte y modelo especificados, útil en exploración de datos o informes puntuales sin escribir código Python.
- Análisis multivariante de series relacionadas: con `cross_learning=True` sobre el ancla Chronos-3 y al menos 6 series relacionadas en la llamada, la compuerta causal puede juzgar a los expertos; con menos series, AION devuelve el pronóstico del ancla sin cambios (`last_weights` con `C3_mini` = 1.0).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark (tareas) | Metrica | Valor AION-Mini | Referencia Chronos-3 `mini` declarada | Diferencia frente a referencia |
|---|---|---|---|---|
| GIFT-Eval (97, `fb={}`) | MASE Skill (%) | 35,486 | 33,5 % | +5,93 % relativo |
| GIFT-Eval (97, `fb={}`) | WQL Skill (%) | 56,016 | no disponible | +2,48 % vs. C3 emparejado (declarado) |
| fev-bench (100) | MASE Skill (%) | 42,595 | 40,3 % | +5,69 % relativo |
| fev-bench (100) | SQL Skill (%) | 52,850 | no disponible | +3,38 % vs. C3 emparejado (declarado) |
| TIME (98, `fb={}`) | MASE Skill (%) | 37,267 | 36,7 % | +1,54 % relativo |
| TIME (98, `fb={}`) | CRPS Skill (%) | 47,737 | no disponible | +1,02 % vs. C3 emparejado (declarado) |

Adicionalmente, la model card declara 15/15 frente a card publicado y 15/15 frente a comparativa emparejada en habilidad MASE sobre las 295 tareas oficiales de Chronos-3, y 5/5 tamaños de la familia con mejora relativa de MASE >= +5,0 % en GIFT-Eval.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo en su conjunto; depende de los expertos descargados. El pool `full` ronda los 14 GB en disco (no necesariamente en VRAM simultánea).
- GPU recomendadas: no disponible en la model card; al apoyarse en Chronos-3 y expertos transformer, se espera ejecución viable en GPU de consumo media y superior, aunque el fabricante no da cifras.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: librería Python `aion-forecast` (PyPI), interfaz de línea de comandos, integración con AutoGluon-TimeSeries y un Space interactivo (`tablinum/aion-forecast`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el método `predict_fev` devuelve `train_time_s` e `infer_time_s` para medir ambos tiempos en cada tarea.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano | Contexto | MASE skill GIFT-Eval (97) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `amazon/chronos-3-mini` | Modelo base de series temporales (ancla) | no disponible | no disponible | 33,5 % (dato publicado citado por el autor) | Apache-2.0 (segun referencia de la model card de AION) | Hugging Face |
| `tablinum/aion-mini` | Ensemble causal de expertos open source | pesos externos (~14 GB pool full) | no disponible | 35,486 % (declarado por el autor) | Apache-2.0 | Hugging Face (config + descarga de expertos) |
| `amazon/chronos-2` | Modelo base de series temporales | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (usado como ancla dentro de AutoGluon) |

La comparativa con otros ensembles o modelos de forecasting open source de tamaño comparable no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere al menos 6 series relacionadas en una llamada para que la compuerta causal juzgue a los expertos; con menos series, devuelve el pronóstico del ancla sin modificar (`last_weights` con `C3_mini` = 1.0).
- Los niveles de cuantil están restringidos al intervalo [0,1, 0,9].
- `predict_df` solo opera sobre la variable objetivo; las variables futuras conocidas y el aprendizaje cruzado multivariante solo están disponibles vía `predict_fev`.
- Los pesos de los expertos no se incluyen en el repo y se descargan en el primer uso; el pool `full` suma unos 14 GB de descarga.
- Dentro de AutoGluon-TimeSeries el ancla es `amazon/chronos-2`, por lo que todos los tamaños de AION (`tiny`–`large`) producen el mismo pronóstico en ese entorno.
- Los resultados de benchmarks del model-index están marcados como `verified: false`; conviene reproducirlos antes de tomar decisiones de producción.
- No se documentan sesgos, limitaciones de idioma (la tarea es numérica) ni restricciones adicionales de licencia comercial más allá de Apache-2.0.
- No se han publicado datos de contexto, cuantizaciones ni latencia que permitan planificar despliegues de alto rendimiento sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/aion-mini
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Paquete PyPI: https://pypi.org/project/aion-forecast/
- Modelo ancla citado: https://huggingface.co/amazon/chronos-3-mini
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset fev (referencia de tipo): https://huggingface.co/datasets/autogluon/fev_datasets
- Benchmark TIME: https://huggingface.co/datasets/TIME-Benchmark
- Paper o blog adicional: no disponible
- Repositorio de codigo fuente: no disponible
