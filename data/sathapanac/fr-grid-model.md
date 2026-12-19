# SathapanaC/fr-grid-model

## Resumen

`fr-grid-model` es un modelo de predicción de series temporales para el sector eléctrico francés, desarrollado por el usuario SathapanaC como tarjeta de producción del proyecto `french-power-grid-mlops`. No es una red neuronal ni un modelo de lenguaje: se trata de un conjunto de tres boosters de LightGBM (uno por cuantil: q05, q50 y q95) entrenados para predecir la carga eléctrica day-ahead de Francia y de sus 12 regiones.

El modelo aborda un problema clásico de previsión en redes eléctricas: estimar la demanda de carga con un día de antelación, con bandas de incertidumbre calibradas. La versión publicada es `lgbm_wls_cqr-20261210-20261212T220758Z`, entrenada sobre el periodo 2021-01-01 a 2026-12-10 con un objetivo "scale-free" (carga normalizada por la media de los días D-9 a D-2).

Su relevancia radica en que combina reconciliación jerárquica (WLS) para garantizar coherencia entre Francia y sus regiones, y conformalización (CQR) por región para calibrar la banda del 90%. En el backtest sobre 1018 días (2024-02-01 a 2026-11-30) obtiene un MAE de 879 MW, frente a los 1284 MW del day-ahead de RTE, con un MAPE del 1,73%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (LightGBM), un booster por cuantil (q05/q50/q95) para 13 series |
| Parametros totales | No disponible (modelos LightGBM en texto; número de árboles no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de series temporales; ventana de features no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Texto de LightGBM (`lgbm/q05.txt`, `lgbm/q50.txt`, `lgbm/q95.txt`) más `model.json` |

## Arquitectura y entrenamiento

El modelo es un ensamblado de gradient boosting basado en LightGBM. Para cada una de las 13 series (Francia y 12 regiones) se entrena un booster por cuantil, lo que da un total de 39 modelos. El objetivo de entrenamiento es "scale-free": la carga se divide por la media de los días D-9 a D-2, lo que reduce la no estacionariedad y facilita la generalización entre regiones de distinta escala.

El entrenamiento cubre el periodo 2021-01-01 a 2026-12-10. Sobre las predicciones crudas se aplican dos post-procesos: reconciliación jerárquica mediante mínimos cuadrados ponderados (WLS) para que las predicciones regionales agreguen de forma coherente a la de Francia, y conformalización por región (CQR) con ventana 2026-10-06 a 2026-11-30 para calibrar la banda del 90%. Los datos meteorológicos provienen de observaciones de Météo-France (Etalab 2.0) y previsiones de Open-Meteo (CC BY 4.0).

## Capacidades

- Predicción day-ahead de carga eléctrica para Francia y 12 regiones.
- Predicción cuantílica (q05, q50, q95) con banda de incertidumbre del 90%.
- Reconciliación jerárquica WLS para coherencia entre niveles territoriales.
- Calibración conformal (CQR) por región.
- Integración de features meteorológicas (observaciones y previsiones).
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Planificación de despacho day-ahead: el operador usa la predicción q50 para programar la generación del día siguiente y las bandas q05/q95 para dimensionar reservas de margen.
- Gestión de reservas de capacidad: la banda del 90% conformalizada permite fijar márgenes operativos por región con cobertura empírica del 88,5%.
- Detección de picos de demanda regional: al disponer de predicciones por región, se pueden anticipar tensiones locales en la red de distribución.
- Integración con mercados mayoristas: las previsiones de carga alimentan modelos de precio y estrategias de compra/venta en el mercado spot.
- Validación de modelos de referencia: sirve como baseline reproducible (licencia MIT, código en GitHub) frente a los que comparar modelos de forecasting propios.
- Monitorización de desviaciones: comparar la carga real con la predicción day-ahead para detectar anomalías operativas o eventos meteorológicos extremos.
- Investigación en previsión energética: la combinación WLS + CQR es un caso de estudio reutilizable para problemas jerárquicos de series temporales.

## Benchmarks y rendimiento

| Backtest, Francia (historical load track, weather: forecast_honest) | Valor |
|---|---|
| Periodo | 2024-02-01 .. 2026-11-30 (1018 días) |
| MAE | 879 MW (RTE day-ahead: 1284 MW) |
| MAPE | 1,73% |
| Mean pinball (q05/q50/q95) | 240 MW |
| Cobertura de la banda del 90% | 88,5% |

No se han publicado resultados de benchmarks adicionales (por región, por estación o frente a otros modelos de forecasting) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por la naturaleza de LightGBM (árboles en texto), la inferencia es principalmente CPU-bound y el consumo de memoria depende del número de árboles y features, no especificado.
- GPU recomendadas: no aplica; LightGBM puede ejecutarse en CPU y opcionalmente en GPU, pero no se documentan requisitos.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y los ficheros son modelos de texto de LightGBM.
- Opciones de despliegue: carga directa de los ficheros `.txt` con la librería LightGBM; el `model.json` contiene la matriz de reconciliación y las correcciones conformales. No se documentan servidores de inferencia (vLLM, TGI, Ollama) porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | MAE Francia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fr-grid-model | LightGBM por cuantiles + WLS + CQR | Francia + 12 regiones | 879 MW | MIT | Hugging Face + GitHub |
| RTE day-ahead (referencia operativa) | Modelo de producción de RTE | Francia | 1284 MW | No aplica (servicio) | Datos públicos de RTE |
| Otros modelos de forecasting de carga | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de código abierto con la misma cobertura regional y calibración conformal.

## Limitaciones y advertencias

- Modelo específico del sistema eléctrico francés; no es transferible sin reentrenamiento a otros países o redes.
- Depende de features meteorológicas (Météo-France y Open-Meteo); errores en las previsiones meteorológicas degradan la precisión.
- La calibración conformal se realizó con una ventana concreta (2026-10-06 a 2026-11-30); la cobertura del 88,5% es empírica y puede variar fuera de ese régimen.
- No es un modelo de lenguaje: no soporta texto, código, visión ni tool calling.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual; el riesgo principal es el error de predicción bajo condiciones meteorológicas o de demanda atípicas.

## Enlaces

- Hugging Face: https://huggingface.co/SathapanaC/fr-grid-model
- Repositorio GitHub del proyecto: https://github.com/Sathapana/french-power-grid-mlops
- Datos meteorológicos Météo-France (Etalab 2.0) y Open-Meteo (CC BY 4.0): referenciados en la model card, sin URL directa proporcionada.
