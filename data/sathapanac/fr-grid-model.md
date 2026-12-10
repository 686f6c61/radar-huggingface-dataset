# SathapanaC/fr-grid-model

## Resumen

`SathapanaC/fr-grid-model` es un modelo de previsión de series temporales para la carga eléctrica nacional de Francia (day-ahead) publicado por el usuario SathapanaC bajo licencia MIT. No se trata de un modelo neuronal con pesos entrenados, sino de una "receta" de producción: el repositorio contiene la configuración y la calibración de bandas de un pipeline basado en MSTL (Multiple Seasonal-Trend decomposition using Loess) que se reajusta en cada emisión. La versión documentada es `mstl-20261209T232958Z`, con parámetros `train_weeks=8` y `season_lengths=[48, 336]`.

El modelo resuelve el problema de predecir la demanda eléctrica con un día de antelación en el sistema interconectado francés, usando como fuente los datos consolidados de RTE eCO2mix. Su relevancia radica en que ofrece una línea base estadística reproducible y ligera, con métricas de backtest explícitas, frente a alternativas de deep learning que requieren mucho más cómputo y datos.

La ficha se basa exclusivamente en la model card pública. Al tratarse de un artefacto de configuración y no de un modelo con pesos, varias especificaciones habituales (parámetros, contexto, cuantización) no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MSTL (descomposición estacional-tendencia con Loess), reajustado en cada emisión |
| Parametros totales | no disponible (no es un modelo con pesos neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica; ventana de entrenamiento de 8 semanas (`train_weeks=8`) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (serie temporal numérica) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio contiene `model.json` (receta y calibración de bandas), no un fichero de pesos |
| Periodicidades estacionales | 48 y 336 pasos (`season_lengths=[48, 336]`) |
| Horario de emisión | D-1 a las 12:00 Europe/Paris |
| Fuente de datos | RTE eCO2mix (datos consolidados) |

## Arquitectura y entrenamiento

El modelo emplea MSTL, un método de descomposición de series temporales que separa la señal en tendencia y múltiples componentes estacionales mediante regresión Loess. En esta configuración se modelan dos estacionalidades: 48 pasos (ciclo diario con resolución de media hora, es decir, 24 horas) y 336 pasos (ciclo semanal, 7 días × 48 franjas). El ajuste se realiza en cada emisión sobre las 8 semanas de datos más recientes (`train_weeks=8`) de RTE eCO2mix, de modo que no existe un entrenamiento único ni un conjunto de pesos fijo: el repositorio versiona la receta y la calibración.

La calibración de bandas se ajusta con cuantiles de error relativo de [-5,56 %, +9,16 %] sobre 1344 franjas correspondientes al periodo 2026-11-11 a 2026-12-08. No se documenta uso de RLHF, DPO ni otras técnicas de aprendizaje por refuerzo, lo cual es coherente con un método estadístico clásico. La innovación principal es operativa: reajuste automático en cada ciclo de emisión y bandas de incertidumbre calibradas empíricamente.

## Capacidades

- Previsión de carga eléctrica nacional a un día vista (day-ahead) con resolución de media hora.
- Modelado de doble estacionalidad (diaria y semanal) mediante MSTL.
- Emisión de intervalos de predicción calibrados (banda al 90 % con cuantiles q05/q50/q95).
- Reajuste automático en cada emisión con datos recientes, sin necesidad de reentrenamiento manual.
- Reproducibilidad de la receta mediante `model.json` versionado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un artefacto de forecasting numérico.

## Casos de uso

- Previsión day-ahead para operadores y agregadores: el modelo genera la curva de carga prevista a 24 horas con resolución de media hora, útil para planificar compras en el mercado mayorista.
- Gestión de carteras de balance: las bandas q05/q95 permiten dimensionar reservas y evaluar el riesgo de desvío en cada franja horaria.
- Planificación de mantenimiento de red: la previsión de carga con estacionalidad semanal ayuda a programar intervenciones en franjas de baja demanda.
- Integración de renovables: como línea base de demanda, sirve para calcular el hueco térmico residual tras descontar la generación eólica y solar prevista.
- Investigación y benchmarking: al ser una receta reproducible con métricas publicadas (MAE 1523 MW, MAPE 2,91 %), sirve como baseline frente a modelos de deep learning.
- Sistemas de alerta temprana: la cobertura de banda al 87,3 % permite detectar escenarios de demanda extrema con antelación de un día.
- Docencia y prototipado: el pipeline `french-power-grid-mlops` permite desplegar un forecaster funcional sin infraestructura de GPU.

## Benchmarks y rendimiento

| Backtest (historical track, sin meteorología) | Valor |
|---|---|
| Periodo | 2024-01-01 a 2026-12-08 (1073 días) |
| MAE | 1523 MW |
| MAE de referencia RTE day-ahead | 1305 MW |
| MAPE | 2,91 % |
| Pinball medio (q05/q50/q95) | 416 MW |
| Cobertura de banda al 90 % | 87,3 % |

El autor advierte que la pista histórica usa datos consolidados hasta el momento de la emisión, por lo que es optimista; la evaluación honesta corresponde a la pista live-shadow, cuyos resultados no se detallan en la información disponible.

## Requisitos de hardware

- No requiere GPU: MSTL es un método estadístico basado en Loess y se ejecuta en CPU.
- VRAM estimada: 0 GB; el consumo de memoria es el de los datos de 8 semanas de eCO2mix (unas 2688 franjas de media hora) más estructuras auxiliares.
- GPU recomendadas: no aplica.
- Cabe en cualquier máquina consumer, incluidos portátiles y contenedores de baja capacidad.
- Despliegue: ejecución programada (cron o orquestador tipo Airflow) del pipeline `french-power-grid-mlops`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del método, el coste dominante es la descarga y preparación de datos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | MAE day-ahead | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `SathapanaC/fr-grid-model` | MSTL estadístico | no aplica | ventana de 8 semanas | 1523 MW (backtest histórico) | MIT | Hugging Face |
| RTE day-ahead (referencia operativa) | no disponible | no disponible | no disponible | 1305 MW | no disponible | Servicio público |
| Modelos de deep learning para carga (p. ej. LSTM, Transformer) | redes neuronales | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría más allá de la referencia de RTE.

## Limitaciones y advertencias

- El backtest histórico es optimista: usa datos consolidados hasta la emisión y no refleja el rendimiento real en producción; la pista live-shadow no se detalla.
- No incorpora variables meteorológicas ("weather: none"), lo que limita la precisión en episodios de temperatura extrema.
- Cobertura de banda al 90 % del 87,3 %, por debajo de la nominal: las bandas pueden infraestimar la incertidumbre real.
- Dependencia total de la disponibilidad y calidad de los datos de RTE eCO2mix; retrasos o revisiones de datos afectan al reajuste.
- Específico para Francia: no es trasladable sin recalibración a otros sistemas eléctricos.
- No es un modelo de propósito general: no genera texto, no razona y no soporta tool calling.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio no contiene pesos: quien lo despliegue debe reproducir el pipeline y el reajuste en cada emisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SathapanaC/fr-grid-model
- Repositorio del pipeline: https://github.com/Sathapana/french-power-grid-mlops
- Datos RTE eCO2mix: no disponible en la información proporcionada
