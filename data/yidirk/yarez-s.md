# yidirk/yarez-s

## Resumen

Yarez-s es un modelo de prediccion probabilistica de series temporales desarrollado por el usuario yidirk, orientado especificamente al mantenimiento predictivo de motores de induccion. El modelo genera pronosticos con 9 cuantiles (q05 a q95) y una probabilidad de fallo a partir de canales de telemetria como corriente eficaz, temperatura de devanado, vibracion y bandas laterales de espectro, junto con covarianzas conocidas como carga y temperatura ambiente.

Se trata de un modelo pequeno, con 1.087.633 parametros, disenado para ser ligero y desplegable en entornos de condicion de monitorizacion industrial. Su contexto es de 512 pasos con un horizonte de prediccion de 64 pasos, a intervalos de 15 minutos, lo que cubre 16 horas de prediccion a partir de 5,3 dias de historial.

La relevancia de este modelo radica en su enfoque de cuantificacion de incertidumbre aplicada a mantenimiento industrial, un campo donde la mayoria de los modelos publicados se centran en prediccion puntual. Sin embargo, el propio autor advierte de que el entrenamiento y la evaluacion se han realizado exclusivamente sobre datos sinteticos generados por un simulador fisico, por lo que su aplicabilidad en plantas reales requiere validacion y calibracion previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | 1.087.633 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (transformer, SSM, red convolucional o hibrida). Si se conocen los parametros de configuracion operativa: la entrada se procesa en parches de 16 pasos, el contexto es de 512 pasos y el horizonte de prediccion de 64 pasos, con una rejilla temporal de 15 minutos. El modelo trabaja con cuatro canales objetivo: corriente eficaz (`i_rms`), temperatura de devanado (`t_wind`), vibracion eficaz (`vib_rms`) y nivel de banda lateral (`sideband_db`). Como covarianzas de futuro conocido utiliza carga (`load`) y temperatura ambiente (`t_amb`), y como covarianza pasada la tension de alimentacion (`v_supply`).

El entrenamiento se llevo a cabo durante 6000 pasos sobre datos generados exclusivamente por un simulador fisico, sin datos reales de planta. No se informa de fases de RLHF, DPO ni aprendizaje por refuerzo, algo coherente con un modelo de prediccion de series temporales. La version de la libreria `yarez` utilizada es la 0.5.0. No se aplico calibracion conformal en la version publicada, aunque el codigo incluye un metodo `calibrate` para hacerlo posteriormente.

## Capacidades

- Prediccion probabilistica de series temporales con 9 cuantiles (q05 a q95) y opcion de obtener la mediana.
- Estimacion de riesgo condicionado por canal y umbral: el metodo `risk(canal, umbral)` calcula la probabilidad de superar un umbral dado en un canal concreto.
- Calculo de probabilidad de fallo dentro de una ventana de pasos: `failure_probability_within(n)`.
- Soporte de covarianzas conocidas a futuro (`load`, `t_amb`) y covarianza pasada (`v_supply`), lo que permite modelar efectos de condiciones operativas externas.
- Compatibilidad con marcos de backtesting y calibracion mediante los metodos `yarez backtest` y `YarezForecaster.calibrate`.
- Procesamiento en parches de 16 pasos con ventana de contexto de 512 pasos y horizonte de 64 pasos.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni vision.

## Casos de uso

- Monitorizacion de vibracion en motores de induccion: el modelo genera cuantiles q05-q95 de `vib_rms` a 16 horas vista, lo que permite anticipar picos de vibracion antes de que se superen umbrales de alarma y programar inspecciones sin parar la produccion.
- Prediccion de temperatura de devanado: con la temperatura ambiente (`t_amb`) y la carga como covariantes futuras, el modelo puede pronosticar la evolucion de `t_wind` para planificar ciclos estacionales o regimenes de carga que eviten sobrecalentamientos.
- Estimacion de bandas laterales espectrales: la prediccion de `sideband_db` es util en diagnostico de motores de jaula de ardilla, donde las bandas laterales indican problemas rotoricos; los cuantiles permiten priorizar equipos segun la probabilidad de que la banda supere un nivel.
- Planificacion de mantenimiento basada en riesgo: `failure_probability_within(n)` permite ordenar una flota de motores por riesgo de fallo a un horizonte definido, priorizando intervenciones segun la carga de produccion y la criticidad del activo.
- Backtesting de estrategias de mantenimiento: la libreria `yarez` incluye backtest, lo que permite simular sobre historico como habrian evolucionado los cuantiles y el riesgo con distintos umbrales y regimenes de carga.
- Calibracion de alertas operativas: antes de integrar en un sistema SCADA, es posible usar `YarezForecaster.calibrate` con datos reales de planta (por ejemplo, de mantenimientos previos) para ajustar las probabilidades emitidas a la tasa de fallos observada.
- Analisis what-if de regimen de carga: al variar `load` como covarianza futura, el modelo permite estimar como cambian los cuantiles de corriente, temperatura y vibracion bajo distintos perfiles de carga, lo que sirve para evaluar escenarios antes de trasladarlos a produccion.

## Benchmarks y rendimiento

Los unicos resultados disponibles son las metricas de validacion sobre datos del simulador (no sobre datos reales de planta):

| Metrica | Valor |
|---|---|
| pinball (global) | 0,1195 |
| cov90 | 0,9160 |
| cov50 | 0,5351 |
| pb_i_rms | 0,0701 |
| pb_t_wind | 0,0669 |
| pb_vib_rms | 0,1143 |
| pb_sideband_db | 0,2668 |
| brier | 0,0352 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); no son aplicables a este tipo de modelo. No hay datos disponibles para comparar con modelos de forecasting de series temporales o de mantenimiento predictivo de referencia.

## Requisitos de hardware

- Con 1,09 millones de parametros, el modelo es muy ligero: las estimaciones de VRAM en fp32 rondan los 4-6 MB de pesos, dependiendo de la implementacion de la libreria y de los buffers.
- Cabe en cualquier GPU de consumo (GTX 1060, RTX 3050, RTX 3060, RTX 4090) y puede ejecutarse en CPU sin problema apreciable de latencia.
- La libreria `yarez` se instala como paquete Python (`from yarez import YarezForecaster`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son herramientas para forecasting de series temporales.
- Latencia y throughput no disponibles en la informacion proporcionada; dado el tamano del modelo y el numero de pasos (512 de contexto, 64 de horizonte), en CPU el coste por inferencia es despreciable en la mayoria de escenarios de monitorizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prediccion probabilistica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yarez-s (este modelo) | 1.087.633 | 512 pasos / horizonte 64 | Si (9 cuantiles + riesgo) | MIT | Hugging Face |
| Otros modelos de forecasting de series temporales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada modelos comparables de forecasting probabilistico especializados en mantenimiento predictivo de motores de induccion con licencia abierta. En general, los modelos genericos de prediccion de series temporales (por ejemplo, familias de modelos preentrenados de series mayores) no publican resultados en el mismo entorno de simulador, por lo que una comparacion directa no estaria respaldada por datos.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre datos sinteticos generados por un simulador fisico; no hay garantia de rendimiento en una maquina real.
- Los umbrales criticos del simulador son valores plausibles sin calibrar; el concepto de "fallo" aprendido corresponde a una severidad critica simulada, no a un modo de fallo fisico real.
- La cobertura de los intervalos (cov90 = 0,9160) es razonable pero no perfecta; conviene aplicar calibracion conformal (`calibrate`) antes de usar los cuantiles como criterio de decision.
- Se recomienda realizar backtesting sobre datos reales de planta con `yarez backtest` antes de cualquier uso en produccion.
- No sustituye a sistemas de monitorizacion conformes a normativa ni al juicio de un experto.
- El modelo no maneja texto ni idiomas; el campo "idiomas" no aplica.
- La metrica de bandas laterales (`pb_sideband_db = 0,2668`) es la mas alta del conjunto, lo que indica mayor dificultad de prediccion en ese canal y sugiere cautela al priorizar alertas basadas en ese canales en el corto plazo.
- No se han publicado resultados de calibracion en datos reales ni validaciones externas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yidirk/yarez-s
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
