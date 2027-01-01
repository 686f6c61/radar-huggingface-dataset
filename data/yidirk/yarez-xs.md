# yidirk/yarez-xs

## Resumen

Yarez-xs es un modelo de forecasting probabilístico de series temporales desarrollado por el usuario yidirk bajo el framework Yarez (versión 0.5.0). Está especializado en la predicción de múltiples canales de un motor de inducción (corriente eficaz, temperatura del devanado, vibraciónRMS y banda lateral en dB) junto con la estimación de riesgo de fallo, todo ello entrenado exclusivamente sobre datos generados por un simulador físico. Con 148.241 parámetros totales y un contexto de 512 pasos a intervalos de 15 minutos (128 horas), el modelo produce 9 cuantiles (q05–q95) sobre un horizonte de 64 pasos (16 horas).

El modelo resuelve un problema concreto: proporcionar predicciones probabilísticas y señales de mantenimiento predictivo en entornos de monitorización de motores de inducción, con capacidad de integrarse en pipelines de condición de activos. Su relevancia actual radica en que es un modelo muy ligero (0,15 M parámetros) con licencia MIT, lo que permite desplegarlo en hardware modesto, aunque su entrenamiento únicamente en simulador limita su aplicabilidad directa a plantas reales sin recalibración previa.

La arquitectura concreta no se detalla en la model card; se indica que usa parches de 16 pasos, contexto de 512 y horizonte de 64, pero no se especifica si es un transformer, SSM u otra familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica parches de 16, contexto de 512 y horizonte de 64; no especifica la familia) |
| Parámetros totales | 148.241 (≈ 0,15 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pasos (15 min por paso) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Canales definidos en la model card: objetivos `i_rms`, `t_wind`, `vib_rms`, `sideband_db`; covariables conocidas en el futuro `load`, `t_amb`; covariable pasada `v_supply`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de los hiperparámetros de segmentación: contexto de 512 pasos, horizonte de 64 pasos con pasos de 15 minutos y parches de 16 pasos. El modelo se entrenó durante 4.000 pasos y pertenece a la librería `yarez` en su versión 0.5.0. No se indica si se aplicó RLHF, DPO u otra técnica de alineación; al tratarse de un modelo numérico de forecasting, dichas técnicas no son aplicables en el sentido habitual.

El dato más relevante del entrenamiento es que se realizó íntegramente sobre datos generados por un simulador físico de un motor de inducción, no sobre datos reales de planta. La calibración conforme (conformal calibration) no se aplicó durante el entrenamiento (`Conformal calibration applied: no`), aunque la API expone un método `YarezForecaster.calibrate` para ajustar la calibración posteriormente. El modelo combina forecasting probabilístico por cuantiles con una salida de probabilidad de fallo (`failure_probability_within`) y riesgo por umbral (`risk`), esta última definida operativamente como severidad crítica simulada.

## Capacidades

- Forecasting probabilístico multivariante de 4 canales (`i_rms`, `t_wind`, `vib_rms`, `sideband_db`) con 9 cuantiles (q05 a q95).
- Predicción sobre horizonte de 64 pasos (16 horas con pasos de 15 minutos) a partir de contexto de 512 pasos.
- Manejo de covariables conocidas en el futuro (`load`, `t_amb`) y covariable pasada (`v_supply`).
- Estimación de riesgo por canal y umbral: `out.risk("vib_rms", 7.0)`.
- Estimación de probabilidad de fallo dentro de una ventana temporal: `out.failure_probability_within(8)`.
- Integración con el framework Yarez (`YarezForecaster.from_pretrained`, `forecast`).
- Soporte de backtesting y calibración mediante la API `yarez backtest` y `YarezForecaster.calibrate`.
- No es un modelo de lenguaje: no soporta tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Mantenimiento predictivo en un motor de inducción monitorizado: dado un histórico de al menos 512 puntos (≈ 5 días de muestreo a 15 min), el modelo produce la distribución predictiva de vibración, corriente y temperatura a 64 pasos (16 horas), permitiendo anticipar desviaciones antes de que superen umbrales operativos. Es adecuado por su salida probabilística (cuantiles q05–q95), que permite cuantificar incertidumbre en lugar de dar una única predicción puntual.
- Planificación de ventanas de parada: usando `failure_probability_within(8)` (probabilidad de fallo en 8 pasos si las unidades coinciden con las del horizonte) se puede priorizar qué motor inspeccionar en la siguiente ronda de mantenimiento; el modelo es útil porque combina en una sola llamada la predicción de los canales objetivos y la probabilidad de fallo.
- Detección temprana de fallo en rodamientos mediante el canal `vib_rms`: combinando `out.quantile(0.95, "vib_rms")` con `out.risk("vib_rms", 7.0)`, se obtiene una señal de alerta con cuantil superior y un score de riesgo frente a un umbral configurable, útil para dashboards de condición de activos.
- Control de calidad de datos antes de desplegar en planta: el método `yarez backtest` permite evaluar el modelo sobre trazas históricas reales del motor antes de incorporarlo a una decisión operativa, lo que encaja como paso previo a cualquier uso productivo.
- Prototipado de pipelines de forecasting probabilístico: al ser un modelo de 148.241 parámetros con licencia MIT y pesos safetensors, se puede cargar en entornos de desarrollo con recursos de CPU y usarse como referencia en pruebas de integración de pipelines de series temporales.
- Investigación sobre calibración de modelos probabilísticos: la model card expone explícitamente que la calibración conforme no se aplicó (`conformal calibration applied: no`) y que existe `YarezForecaster.calibrate`, lo que convierte al modelo en un caso práctico para estudiar el impacto de la recalibración sobre cobertura empírica (cov90, cov50) en series simuladas de motores.
- Evaluación de ingeniería de características de covariables: con canales definidos (`load`, `t_amb` como conocidas futuras y `v_supply` como pasada), el modelo sirve para comparar cómo la disponibilidad de covariables futuras afecta al error de predicción de cada canal objetivo (pinball por canal).
- Integración en sistemas de condition monitoring con umbrales configurables: `risk(canal, umbral)` permite parametrizar alertas por activo y canal sin reentrenar, lo que encaja en despliegues multi-motor donde cada máquina tiene umbrales propios.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre el simulador (no sobre datos reales):

| Métrica | Valor |
|---|---|
| Pinball (global) | 0,1413 |
| Cobertura 90 % (`cov90`) | 0,9080 |
| Cobertura 50 % (`cov50`) | 0,5146 |
| `pb_i_rms` | 0,0983 |
| `pb_t_wind` | 0,0951 |
| `pb_vib_rms` | 0,1386 |
| `pb_sideband_db` | 0,2675 |
| Brier (probabilidad de fallo) | 0,0396 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de validación sobre el simulador; no hay comparaciones con modelos alternativos en la model card. Cabe señalar que `cov50 = 0,5146` está próximo a 0,50 y `cov90 = 0,9080` próximo a 0,90, lo que sugiere una calibración razonable sobre el simulador pese a que no se aplicó calibración conforme.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 148.241 parámetros en safetensors y pesos probablemente fp32 (≈ 0,6 MB), la memoria de pesos es trivial y la mayor parte del consumo dependerá de la longitud de contexto (512 pasos) y del lote de inferencia.
- GPU recomendadas: cualquiera; dado el tamaño, no requiere GPU dedicada. No hay datos en la información disponible sobre GPUs probadas (A100, H100, RTX 4090 u otras).
- Cabe en consumer GPU: sí, por tamaño; también es previsible que funcione en CPU, aunque no se indica en la model card.
- Opciones de despliegue: framework propio `yarez` (`from yarez import YarezForecaster`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican al tratarse de un modelo de series temporales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. La model card no cita alternativas en la categoría de forecasting probabilístico de motores de inducción entrenados en simulador.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yidirk/yarez-xs | 148.241 | 512 pasos (15 min) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no reporta análisis de sesgo, aunque el modelo se ajusta a las distribuciones generadas por el simulador, por lo que su comportamiento está sesgado hacia ese dominio sintético.
- Riesgo de alucinación: no es aplicable el concepto de alucinación lingüística, pero sí el de predicciones no fiables fuera de la distribución del simulador; el modelo no da garantías sobre datos reales.
- Limitación crítica: entrenado y evaluado **únicamente sobre datos sintéticos**; no hay garantía de generalización a una máquina real.
- Los umbrales críticos del simulador son plausibles pero no están calibrados; la etiqueta de "fallo" aprendida corresponde a severidad crítica simulada, no a un evento real verificado.
- La calibración conforme no se aplicó durante el entrenamiento (`Conformal calibration applied: no`); la model card recomienda validar con `yarez backtest` y calibrar con `YarezForecaster.calibrate` antes de usar el modelo para tomar decisiones.
- El modelo no sustituye a los estándares de monitorización de condición ni al juicio experto.
- Requiere al menos 512 puntos de histórico (recomendación del autor) para funcionar correctamente; con menos contexto la calidad de la predicción no está garantizada.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones de campo de uso; no obstante, la responsabilidad sobre decisiones operativas recae en quien despliega el modelo.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que sirva como validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yidirk/yarez-xs
- Librería `yarez` (framework citado en la model card): no se provide URL en la información disponible.
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
