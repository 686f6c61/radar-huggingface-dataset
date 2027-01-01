# yidirk/yarez-m

## Resumen

Yarez-m es un modelo de predicción probabilística de series temporales especializado en el mantenimiento predictivo de un motor de inducción. Lo desarrolla el usuario yidirk y se distribuye bajo licencia MIT en Hugging Face. El modelo predice nueve cuantiles (q05 a q95) de variables clave del motor (corriente eficaz, temperatura del devanado, vibración y nivel de bandas laterales) y estima el riesgo de fallo dentro de una ventana temporal configurable.

Con 4,79 millones de parámetros, es un modelo compacto pensado para ejecutarse en entornos con recursos limitados. Su arquitectura es de tipo transformer con tokenización por parches (patches de 16 pasos), ventana de contexto de 512 pasos y horizonte de predicción de 64 pasos, con una frecuencia de muestreo de 15 minutos por punto. La relevancia actual radica en que permite prototipar sistemas de monitorización de condición y mantenimiento predictivo sin necesidad de datos reales de planta, ya que se ha entrenado íntegramente sobre un simulador físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenización por parches (patch size 16) |
| Parametros totales | 4.791.697 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pasos (15 minutos por paso; mínimo recomendado 512 puntos) |
| Horizonte de predicción | 64 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | yarez 0.5.0 |
| Pipeline | time-series-forecasting |
| Calibración conformal | No aplicada en el checkpoint publicado |
| Pasos de entrenamiento | 8.000 |

Variables del modelo:

| Tipo | Canales |
|---|---|
| Objetivos | `i_rms`, `t_wind`, `vib_rms`, `sideband_db` |
| Covariables futuras conocidas | `load`, `t_amb` |
| Covariable pasada | `v_supply` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer adaptada a series temporales multivariante, con tokenización por parches de 16 pasos. Procesa una ventana de contexto de 512 pasos y genera predicciones sobre un horizonte de 64 pasos, con una resolución temporal de 15 minutos por paso. La salida es probabilística: nueve cuantiles (q05 a q95) por canal objetivo, más una estimación de riesgo de fallo condicionada a umbrales y ventana temporal.

El entrenamiento se realizó durante 8.000 pasos exclusivamente sobre datos generados por un simulador físico de un motor de inducción, sin datos reales de planta. No se documenta el uso de RLHF, DPO ni calibración conformal en el checkpoint publicado (la calibración conformal figura explícitamente como no aplicada). El modelo no incorpora innovaciones de decodificación especulativa ni atención lineal; la información disponible no detalla mecanismos adicionales más allá de la tokenización por parches.

## Capacidades

- Predicción probabilística de series temporales multivariante con nueve cuantiles (q05 a q95) por canal objetivo.
- Predicción de cuatro canales objetivo: corriente eficaz (`i_rms`), temperatura del devanado (`t_wind`), vibración (`vib_rms`) y nivel de bandas laterales (`sideband_db`).
- Manejo de covariables futuras conocidas (`load`, `t_amb`) y covariables pasadas (`v_supply`).
- Estimación de riesgo condicionado a umbral: método `risk(canal, umbral)`.
- Estimación de probabilidad de fallo dentro de una ventana temporal: método `failure_probability_within(n)`.
- Acceso a mediana y cuantiles individuales por canal: `out.median`, `out.quantile(0.95, "vib_rms")`.
- Soporte de backtesting y calibración mediante la librería `yarez` (`yarez backtest`, `YarezForecaster.calibrate`).
- No es un modelo de lenguaje: no soporta generación de texto, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización de condición de motores de inducción en entornos industriales: el modelo predice la evolución de vibración, corriente y temperatura a 64 pasos (16 horas) vista, permitiendo detectar tendencias anómalas antes de que alcancen umbrales críticos.
- Mantenimiento predictivo en prototipos y simulaciones: al estar entrenado sobre un simulador físico, es adecuado para validar pipelines de mantenimiento predictivo antes de disponer de datos reales de planta.
- Estimación de riesgo de fallo a corto plazo: mediante `failure_probability_within(n)` se puede priorizar la inspección de activos con mayor probabilidad de fallo en una ventana de tiempo configurable.
- Integración en sistemas SCADA o plataformas de telemetría: el modelo consume series de 15 minutos con covariables de carga y temperatura ambiente, encajando en pipelines de adquisición industrial existentes.
- Backtesting y calibración de umbrales: la librería `yarez` permite ejecutar `yarez backtest` y `YarezForecaster.calibrate` para ajustar el modelo a datos reales antes de tomar decisiones operativas.
- Investigación en forecasting probabilístico: con 4,79 millones de parámetros y licencia MIT, sirve como referencia reproducible para estudiar predicción cuantílica en series temporales industriales.
- Generación de alertas tempranas basadas en cuantiles: el uso de q95 sobre `vib_rms` con un umbral (por ejemplo, 7,0) permite construir alertas conservadoras que tienen en cuenta la incertidumbre de la predicción.

## Benchmarks y rendimiento

Métricas de validación sobre el simulador (datos proporcionados por el autor):

| Metrica | Valor |
|---|---|
| pinball | 0.1175 |
| cov90 | 0.8344 |
| cov50 | 0.3813 |
| pb_i_rms | 0.0694 |
| pb_t_wind | 0.0670 |
| pb_vib_rms | 0.1080 |
| pb_sideband_db | 0.2665 |
| brier | 0.0318 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,79 millones de parámetros en safetensors, el peso del modelo en precisión completa ocupa aproximadamente 19 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es más que suficiente; también es viable la ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: la librería `yarez` es la vía documentada (`YarezForecaster.from_pretrained`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yarez-m | 4,79 M | 512 pasos | Forecasting probabilístico de motor de inducción | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente sobre datos sintéticos: no hay garantía de rendimiento sobre una máquina real.
- Los umbrales críticos del simulador son valores plausibles pero no calibrados; el aprendizaje de "fallo" corresponde a severidad crítica simulada.
- Calibración conformal no aplicada en el checkpoint publicado.
- Cobertura empírica de los intervalos por debajo de lo nominal: cov90 = 0,8344 (frente a 0,90 esperado) y cov50 = 0,3813 (frente a 0,50 esperado), lo que indica intervalos demasiado estrechos.
- El error de predicción en `sideband_db` es notablemente superior al de los demás canales (pb_sideband_db = 0,2665 frente a pb_t_wind = 0,0670).
- Validar sobre datos reales (`yarez backtest`) y calibrar (`YarezForecaster.calibrate`) antes de cualquier uso para toma de decisiones.
- No sustituye la monitorización conforme a normativa ni el juicio de un experto.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías de idoneidad para producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El modelo no es lingüístico, por lo que no aplica riesgo de alucinación en el sentido habitual de texto generado.

## Enlaces

- Hugging Face: https://huggingface.co/yidirk/yarez-m
