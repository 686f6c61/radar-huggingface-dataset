# yidirk/yarez-l

## Resumen

Yarez-L es un modelo de predicción probabilística de series temporales desarrollado por el usuario yidirk y publicado en Hugging Face bajo el identificador `yidirk/yarez-l`. Está especializado en el pronóstico cuantílico (9 cuantiles, de q05 a q95) y la estimación de riesgo de fallo de un motor de inducción, a partir de variables eléctricas, térmicas y de vibración. El modelo tiene 13,23 millones de parámetros y se distribuye en formato safetensors con un tamaño de repositorio de aproximadamente 0,1 GB.

La relevancia del modelo radica en su enfoque hacia el mantenimiento predictivo y la monitorización de condición de maquinaria rotativa, un caso de uso industrial clásico donde la predicción probabilística del estado futuro y la probabilidad de fallo dentro de una ventana temporal resultan más útiles que una predicción puntual. El modelo consume 512 pasos de contexto con pasos de 15 minutos y produce un horizonte de 64 pasos, e integra canales objetivo, covariables conocidas en el futuro y covariables pasadas.

Es importante señalar que el modelo se entrenó exclusivamente sobre datos sintéticos generados por un simulador físico, sin datos de planta real, lo que condiciona su aplicabilidad directa en entornos de producción sin una validación y calibración previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de forecasting de series temporales con parches de 16 y 9 cuantiles de salida) |
| Parametros totales | 13.228.945 (13,23 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 pasos de 15 minutos (recomendado >= 512 puntos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de los parches de 16 pasos de longitud y de la salida cuantílica en 9 niveles (q05 a q95). El modelo opera sobre canales objetivo `['i_rms', 't_wind', 'vib_rms', 'sideband_db']`, covariables conocidas en el futuro (`['load', 't_amb']`) y una covariable pasada (`v_supply`). El entrenamiento se realizó durante 8000 pasos y el modelo corresponde a la versión 0.5.0 de la librería Yarez.

No se ha aplicado calibración conformal. El modelo se entrenó y evaluó únicamente sobre datos sintéticos generados por un simulador físico, sin datos de planta real. Los umbrales críticos del simulador son valores plausibles pero no calibrados, y el concepto de "fallo" aprendido corresponde a una severidad crítica simulada. Adicionalmente, el modelo expone una función de probabilidad de fallo dentro de una ventana temporal (`failure_probability_within`), que se apoya en esa definición simulada de fallo.

## Capacidades

- Predicción probabilística de series temporales con 9 cuantiles (q05 a q95) para cuatro variables objetivo: corriente RMS (`i_rms`), temperatura del devanado (`t_wind`), vibración RMS (`vib_rms`) y nivel de bandas laterales (`sideband_db`).
- Pronóstico multi-paso con horizonte de 64 pasos (pasos de 15 minutos) a partir de una ventana de contexto de 512 pasos.
- Condicionado a covariables futuras conocidas (carga y temperatura ambiente) y a covariables pasadas (tensión de alimentación).
- Estimación de riesgo por variable y cuantil (`risk`) mediante umbrales configurables.
- Estimación de probabilidad de fallo dentro de una ventana temporal (`failure_probability_within`).
- Exposición de interfaz programática mediante la librería `yarez` (`YarezForecaster.from_pretrained`, `forecast`).
- No es un modelo de lenguaje: no ofrece generación de texto, código, razonamiento, tool calling, capacidades de agentes ni capacidades multilingües.
- Incluye herramientas de validación y calibración en la librería (`yarez backtest`, `YarezForecaster.calibrate`), aunque la calibración conformal no está aplicada por defecto.

## Casos de uso

- Monitorización de condición en motores de inducción industriales: el modelo predice la evolución a 64 pasos (16 horas) de corriente, temperatura, vibración y bandas laterales a partir de 512 pasos de historia, lo que permite detectar tendencias anómalas antes de que alcancen niveles críticos.
- Mantenimiento predictivo basado en probabilidad de fallo: `failure_probability_within(8)` proporciona una probabilidad de fallo dentro de una ventana, útil para priorizar inspecciones y órdenes de mantenimiento aunque requiere validación previa con datos reales.
- Sistemas de alerta temprana por umbral probabilístico: `risk("vib_rms", 7.0)` estima la probabilidad de que la vibración supere un umbral dado, permitiendo definir alarmas con control explícito de falsas alarmas mediante el cuantil elegido.
- Gestión de carga y temperaturas en entornos simulados: al condicionar sobre `load` y `t_amb` como covariables conocidas, el modelo puede usarse para explorar escenarios "qué pasaría si" con perfiles de carga y temperatura ambiente previstos.
- Investigación y desarrollo en forecasting probabilístico: la combinación de salida cuantílica, métricas de cobertura y pinball, y herramientas de backtest lo convierte en un banco de pruebas para comparar métodos de calibración conformal sobre series industriales.
- Prototipado de pipelines de mantenimiento predictivo antes del despliegue real: permite validar la plomería de ingesta, preprocesado y evaluación (`yarez backtest`) con datos sintéticos y calibrar después con datos reales mediante `YarezForecaster.calibrate`.
- Análisis del espectro de bandas laterales: la variable `sideband_db` es característica del diagnóstico de motores de inducción (frecuencias laterales asociadas a bobinado), por lo que el modelo puede integrarse en flujos de diagnóstico de fallos eléctricos y mecánicos.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor sobre el simulador:

| Metrica | Valor |
|---|---|
| pinball | 0.1138 |
| cov90 | 0.9176 |
| cov50 | 0.5384 |
| pb_i_rms | 0.0636 |
| pb_t_wind | 0.0592 |
| pb_vib_rms | 0.1080 |
| pb_sideband_db | 0.2657 |
| brier | 0.0338 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,23 M de parámetros y pesos en safetensors (repositorio de 0,1 GB), la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos una fracción de GB de memoria libre es suficiente, incluidas tarjetas consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: la librería específica `yarez` (con `YarezForecaster.from_pretrained`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yidirk/yarez-l | 13,23 M | 512 pasos (horizonte 64) | MIT | Hugging Face | Forecasting probabilístico para motor de inducción, entrenado solo en simulador |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se proporcionan modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con datos sintéticos: no hay garantía de que el comportamiento se mantenga en una máquina real.
- Los umbrales críticos del simulador son plausibles pero no calibrados; el "fallo" aprendido corresponde a una severidad crítica simulada, no a fallos reales de planta.
- La calibración conformal no está aplicada por defecto; la cobertura empírica cov90 (0,9176) y cov50 (0,5384) sugieren desajustes entre la cobertura nominal y la observada en el simulador.
- Antes de cualquier uso para toma de decisiones es obligatorio validar con datos reales (`yarez backtest`) y calibrar (`YarezForecaster.calibrate`).
- No sustituye una monitorización conforme a normativa ni el juicio de un experto.
- No es un modelo de lenguaje: no dispone de capacidades de texto, código, razonamiento ni multilingües.
- Licencia MIT: permisiva para uso comercial con atribución y sin garantía; aun así, las limitaciones de datos sintéticos se aplican al uso en producción.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yidirk/yarez-l
- Librería Yarez: no se proporciona enlace en la información disponible
- Simulador físico utilizado para el entrenamiento: no disponible
- Paper o blog del autor: no disponible
