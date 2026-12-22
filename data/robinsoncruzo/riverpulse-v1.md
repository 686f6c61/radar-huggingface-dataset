# robinsoncruzo/riverpulse-v1

## Resumen

RiverPulse v1 es un modelo de regresión tabular basado en LightGBM para la predicción de caudal de ríos a corto plazo (horizontes t+1, t+2 y t+3 días). Lo desarrolla el autor de Hugging Face robinsoncruzo (bajo la marca Blinking Machines) y se distribuye como un único archivo `continuous_flow_lgbm.joblib` de 10,63 MB que contiene tres regresores `LGBMRegressor`, uno por cada horizonte de predicción.

El problema que aborda es el pronóstico de crecidas y caudal en cuencas no vistas: en lugar de entrenar un modelo por río, normaliza cada caudal frente a su propia línea base (ratio Q/avg_Q, Q/p95, Q/p98) y utiliza 31 características adimensionales (rezagos de 1, 2, 3 y 5 días, momentum, tasas de subida, estadísticos móviles de 30 días, estacionalidad mensual, precipitación acumulada, temperatura, presión y codificación seno/coseno del día del año). Esto permite transferencia zero-shot a cualquier estación hidrométrica sin reentrenamiento.

Su relevancia radica en la eficiencia: funciona solo en CPU, con menos de 200 MB de RAM pico en evaluación en streaming, y ha sido evaluado zero-shot sobre 5.493 estaciones físicas del conjunto Caravan (2.887.828 días de crecida de 1,5 años). Es una alternativa ligera y reproducible para investigación hidrológica, no un sistema oficial de alerta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3 x `lightgbm.LGBMRegressor` (t+1, t+2, t+3), modelo de árboles con boosting de gradiente |
| Parametros totales | no disponible (modelo basado en árboles; no aplica el concepto de parámetros de red neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular; usa ventanas de características de hasta 30 días) |
| Tipos de cuantizacion | no disponible (formato joblib; no se documentan cuantizaciones) |
| Idiomas soportados | en (etiquetado en la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`continuous_flow_lgbm.joblib`, 10,63 MB) |

## Arquitectura y entrenamiento

RiverPulse v1 es un ensamblado de tres modelos LightGBM de regresión (uno para t+1, otro para t+2 y otro para t+3 días) que predicen el objetivo `log1p(flow_ratio_{t+h})`, donde `flow_ratio = Q / avg_Q`. Cada modelo consume 31 características adimensionales: ratios de caudal frente a la media, p95 y p98 históricos; rezagos de 1, 2, 3 y 5 días; momentum a 3 días; tasa de subida y aceleración; media, desviación típica y z-score móviles de 30 días; z-score estacional mensual; sumas de precipitación de 3, 7 y 14 días; temperatura; presión; y codificación seno/coseno del día del año. Las características de terreno son opcionales.

El entrenamiento se realizó sobre aproximadamente 20-30 ríos que no pertenecen a Caravan, con estrictamente cero estaciones de Caravan utilizadas, lo que permite medir la transferencia zero-shot. No se documenta el número total de tokens ni de muestras de entrenamiento, ni si hubo ajuste por refuerzo o preferencias (no aplica en un modelo tabular de regresión). La innovación técnica clave es la normalización adimensional de todas las variables de caudal, que hace que un único modelo de 10,63 MB funcione tanto en arroyos de montaña pequeños como en grandes ríos continentales sin reentrenamiento específico por estación. La evaluación sobre unos 57 millones de días-estación se realizó con contadores en streaming de memoria constante (menos de 200 MB de RAM pico).

## Capacidades

- Predicción de caudal de ríos a 1, 2 y 3 días vista (`t+1`, `t+2`, `t+3`) en m³/s a partir de características tabulares.
- Transferencia zero-shot a estaciones hidrométricas no vistas, sin reentrenamiento por cuenca.
- Detección de eventos de crecida mediante umbrales de retorno (1,5 años/p95, 2 años Gumbel, 5 años Gumbel, 10 años Gumbel).
- Manejo de dinámica de onda de crecida: rezagos, momentum, tasa de subida y aceleración.
- Incorporación de contexto meteorológico: precipitación acumulada a 3, 7 y 14 días, temperatura y presión.
- Estacionalidad mediante z-score mensual y codificación seno/coseno del día del año.
- Inferencia solo en CPU, con huella de memoria inferior a 200 MB en evaluación en streaming.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un modelo de regresión tabular.
- Capacidades multilingües: no aplica (no procesa lenguaje natural).

## Casos de uso

- Investigación hidrológica comparativa: evaluar el rendimiento de un modelo ligero zero-shot frente a LSTM multi-cuenca o GloFAS en conjuntos como Caravan, usando las métricas NSE, KGE, RMSE y F1 por periodo de retorno.
- Prototipado rápido de sistemas de alerta temprana en cuencas con datos escasos: al no requerir reentrenamiento por río, se puede desplegar sobre estaciones nuevas con solo calcular su caudal medio y percentiles históricos (avg_Q, p95, p98).
- Monitorización de crecidas en entornos con recursos limitados: al ejecutarse solo en CPU y con menos de 200 MB de RAM, cabe en servidores modestos o incluso en portátiles para procesar series históricas completas.
- Evaluación en streaming de grandes volúmenes de datos: los contadores de memoria constante permiten recorrer decenas de millones de días-estación sin agotar memoria, útil para validaciones masivas en infraestructura gratuita o de bajo coste.
- Educación y docencia en hidrología computacional: sirve como ejemplo reproducible de normalización adimensional y transferencia zero-shot en regresión tabular con LightGBM.
- Integración en pipelines de análisis de series temporales: al cargarse con `joblib` y exponer `feature_cols` y `models`, se puede insertar en flujos de Python existentes para generar pronósticos t+1 a t+3 a partir de dataframes de características.
- Comparación de baselines en proyectos de predicción de caudal: proporciona una referencia ligera frente a modelos más pesados como LSTM o GloFAS-style, con métricas publicadas por horizonte y periodo de retorno.

## Benchmarks y rendimiento

Evaluación zero-shot en Caravan, 5.493 estaciones no vistas (`all_days=True`, 5.680 escaneadas). Días positivos: 2.887.828 (1,5 años), 347.686 (2 años), 78.879 (5 años), 32.354 (10 años).

| Horizonte | F1 1,5 años (P / R) | F1 2 años Gumbel (P / R) | F1 5 años Gumbel (P / R) | F1 10 años Gumbel (P / R) |
|---|---|---|---|---|
| t+1 | 0,7064 (0,6714 / 0,7453) | 0,5371 (0,6993 / 0,4360) | 0,3053 (0,5100 / 0,2179) | 0,2046 (0,3803 / 0,1400) |
| t+2 | 0,5571 (0,5350 / 0,5811) | 0,4472 (0,6691 / 0,3358) | 0,2231 (0,5004 / 0,1435) | 0,1410 (0,3916 / 0,0860) |
| t+3 | 0,4780 (0,4791 / 0,4770) | 0,3800 (0,6720 / 0,2649) | 0,1636 (0,5042 / 0,0977) | 0,0989 (0,4243 / 0,0560) |

Evaluación zero-shot en Caravan, 3.374 estaciones no vistas (línea base estricta pre-2015, test post-2014):

| Horizonte | F1 1,5 años (P / R) | F1 2 años Gumbel (P / R) | F1 5 años Gumbel (P / R) | F1 10 años Gumbel (P / R) |
|---|---|---|---|---|
| t+1 | 0,7126 (0,6800 / 0,7485) | 0,5317 (0,7148 / 0,4233) | 0,3307 (0,5620 / 0,2343) | 0,2511 (0,4910 / 0,1687) |
| t+2 | 0,5593 (0,5410 / 0,5790) | 0,4361 (0,6747 / 0,3222) | 0,2197 (0,5175 / 0,1395) | 0,1726 (0,4832 / 0,1051) |
| t+3 | 0,4790 (0,4839 / 0,4741) | 0,3601 (0,6686 / 0,2464) | 0,1432 (0,4681 / 0,0846) | 0,1148 (0,5251 / 0,0644) |

Banco de pruebas local con 10 ríos no vistos:

| Horizonte | NSE | KGE | RMSE (m³/s) | F1 1,5 años | F1 2 años | F1 5 años | F1 10 años |
|---|---|---|---|---|---|---|---|
| t+1 | 0,9893 | 0,9817 | 680,5 | 0,9293 | 0,8635 | 0,8355 | 0,6605 |
| t+2 | 0,9811 | 0,9859 | 905,1 | 0,8469 | 0,7879 | 0,7485 | 0,5333 |
| t+3 | 0,9659 | 0,9736 | 1215,0 | 0,7659 | 0,7120 | 0,6522 | 0,3985 |

Contexto de línea base: el baseline local estilo GloFAS (`external_benchmarks.json`) obtuvo precisión 0,4634 para q_2yr (F1 0,5460) y precisión 0,2155 para q_5yr (F1 0,3491). Zero-shot en 5.493 estaciones de Caravan, RiverPulse alcanzó precisión 0,6993 en t+1 para 2 años (F1 0,5371) y 0,5100 en t+1 para 5 años. Google Flood Hub (Nature 2024) entrena una LSTM multi-cuenca directamente sobre 5.680 estaciones de Caravan con pronósticos meteorológicos ECMWF multi-día y atributos estáticos de cuenca; sigue siendo superior en recall de eventos raros (5 y 10 años) en t+2 a t+5.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo solo CPU).
- RAM pico: menos de 200 MB en evaluación en streaming sobre unos 57 millones de días-estación.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: portátiles, Raspberry Pi o instancias gratuitas de Colab.
- Opciones de despliegue: carga directa con `joblib.load` en Python; no se documentan servidores de inferencia dedicados (vLLM, TGI, Ollama, llama.cpp no aplican a un modelo LightGBM en joblib).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto / ventana | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RiverPulse v1 | LightGBM tabular (3 regresores) | 10,63 MB | Ventana de hasta 30 días de características | F1 t+1 1,5 años 0,7064 (5.493 estaciones Caravan); NSE t+1 0,9893 en 10 ríos locales | MIT | Hugging Face (joblib) |
| Google Flood Hub (LSTM multi-cuenca, Nature 2024) | LSTM multi-cuenca | no disponible | Pronósticos ECMWF multi-día | Superior en recall de eventos raros 5 y 10 años en t+2 a t+5 según la model card | no disponible | no disponible como pesos abiertos |
| Baseline local estilo GloFAS | Modelo hidrológico de referencia | no disponible | no disponible | Precisión q_2yr 0,4634 (F1 0,5460); q_5yr 0,2155 (F1 0,3491) | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor indica que RiverPulse v1 es solo para investigación y soporte educativo a la decisión; no es un sistema oficial de alerta de crecidas ni de seguridad de vidas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones erróneas en cuencas con regímenes hidrológicos muy distintos a los 20-30 ríos de entrenamiento.
- Rendimiento decreciente con el horizonte: el F1 de 10 años cae de 0,2046 en t+1 a 0,0989 en t+3 en la evaluación de 5.493 estaciones.
- Menor recall en eventos raros (5 y 10 años) que Google Flood Hub, que usa pronósticos meteorológicos multi-día y atributos estáticos de cuenca.
- Requiere calcular por estación la línea base histórica (avg_Q, p95, p98) antes de inferir; sin esos estadísticos las características adimensionales no son válidas.
- El modelo está etiquetado solo en inglés (`en`), aunque no procesa texto; la documentación y las características están en inglés.
- Licencia MIT: permite uso comercial con atribución, pero el disclaimer del autor restringe el uso a investigación y soporte educativo, lo que conviene revisar antes de un despliegue en producción.
- No se documentan sesgos geográficos específicos, pero el entrenamiento con 20-30 ríos no pertenecientes a Caravan implica cobertura limitada de climas y cuencas.
- No se documentan cuantizaciones ni formatos alternativos; el despliegue depende de `joblib` y de la versión compatible de LightGBM.

## Enlaces

- Hugging Face: https://huggingface.co/robinsoncruzo/riverpulse-v1
- Archivo de pesos: `continuous_flow_lgbm.joblib` (referenciado en la model card)
- Benchmarks citados en la model card: `caravan_5493_all_days_benchmark.json`, `caravan_5680_benchmark.json`, `continuous_gfh_metrics.json`, `external_benchmarks.json`
- Script de benchmark en la nube: `scripts/cloud_benchmark_5680.py`
- Referencia a Google Flood Hub (Nature 2024): no se proporciona URL en la información disponible.
