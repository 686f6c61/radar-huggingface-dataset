# paradoxailab/pwm-w-v1.0-wmo

## Resumen

PWM-W v1.0 WMO es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo 31 de 56 publicados, numerado como #33 en la serie). Su tarea concreta es la predicción de las próximas 24 horas de temperatura, humedad y viento a partir de datos de estaciones sinópticas de la Organización Meteorológica Mundial (WMO) en la India, obtenidos a través del Integrated Surface Database (ISD) de NOAA.

El modelo es extremadamente compacto: 1.260.997 parámetros (aproximadamente 1,26 millones), lo que lo sitúa en la categoría de modelos ligeros para forecasting meteorológico local. Se distribuye como un único checkpoint de PyTorch (5,17 MB) bajo licencia Apache-2.0, con el código de arquitectura alojado en un repositorio de GitHub separado y la configuración de entrenamiento embebida en el propio fichero (`ck['cfg']`).

Su relevancia radica en su enfoque de "world model" aplicado a predicción meteorológica de corto plazo con huella mínima, lo que permite despliegue en entornos con recursos muy limitados. No obstante, la información pública disponible es escasa: no se registran resultados de benchmarks en la model card, el repositorio figura con 0 descargas y 0 likes, y la versión se describe como "not recorded" en cuanto a estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (código en repositorio GitHub separado; configuración en `ck['cfg']`) |
| Parametros totales | 1.260.997 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en fp32 presumiblemente; no se especifica) |
| Idiomas soportados | No aplica (modelo de series temporales, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`33_pwm-w_v1.0_wmo.pt`, 5.173.083 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un modelo de forecasting espacio-temporal ("spatiotemporal", "weather-forecasting") y que el código de arquitectura reside en el repositorio de GitHub `paradoxailab/paradox-world-model`, rama `delhi-v1.0`. La configuración de entrenamiento se almacena dentro del checkpoint bajo la clave `ck['cfg']`, pero no se reproduce en la documentación pública.

En cuanto al entrenamiento, se indica que fue entrenado el 2026-11-09 en Kaggle (entorno `pwm-v10`) y publicado el 2026-11-17. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos se documentan en `DATA_SOURCES.md`. La fuente de datos son estaciones sinópticas WMO en la India procedentes de NOAA ISD. La versión incorpora "self-correction" y un ensamblado de dos arquitecturas que, según la model card, se adopta solo si mejora en más de 2 sigma. No se especifica el número de tokens ni la composición detallada del dataset, ni si hubo técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de forecasting).

## Capacidades

- Predicción de las próximas 24 horas de temperatura, humedad y viento.
- Forecasting espacio-temporal sobre estaciones sinópticas WMO en la India.
- Modelo de series temporales puro: no genera texto, código ni realiza razonamiento simbólico.
- Ensamblado de dos arquitecturas con criterio de selección estadístico (>2 sigma).
- Mecanismo de "self-correction" integrado en la versión v1.0.
- Carga directa vía `torch.load` con metadatos (`ck['meta']`), pesos (`ck['weights']`), resultados (`ck['results']`) y configuración (`ck['cfg']`).
- No dispone de tool calling, function calling, capacidades de agente ni soporte multilingüe (no aplica).

## Casos de uso

- Predicción meteorológica local en la India: el modelo genera las próximas 24 horas de temperatura, humedad y viento para estaciones sinópticas WMO, útil para sistemas de alerta temprana a escala regional con recursos mínimos.
- Despliegue en dispositivos edge: con 1,26 millones de parámetros y un checkpoint de 5,17 MB, puede ejecutarse en microcontroladores, Raspberry Pi o entornos sin GPU, integrándose en estaciones meteorológicas locales.
- Rellenado de huecos en series históricas: dado su tamaño reducido y su entrenamiento sobre ISD, puede emplearse para imputar observaciones faltantes en registros de estaciones sinópticas indias.
- Investigación en world models ligeros: sirve como referencia reproducible (Apache-2.0, código abierto) para estudiar arquitecturas espacio-temporales compactas y ensamblados con criterio estadístico.
- Benchmarking de forecasting meteorológico: puede usarse como línea base de bajo coste computacional al comparar modelos más grandes de predicción espacio-temporal.
- Integración en pipelines de datos NOAA ISD: al cargar el checkpoint con `hf_hub_download` y `torch.load`, encaja en flujos de procesamiento por lotes que consuman observaciones sinópticas y produzcan pronósticos a 24 horas.
- Educación y prototipado: su licencia permisiva y su tamaño permiten usarlo en cursos y prototipos de forecasting sin requisitos de hardware significativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "no result recorded in the delhi-v1.0 README". El checkpoint incluye una clave `ck['results']` con los resultados registrados y los logs de ejecución, pero estos no se reproducen en la documentación pública.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,26 M de parámetros, checkpoint de 5,17 MB); en la práctica cabe en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier modelo consumer (GTX 1050, RTX 3060, RTX 4090) es sobradamente suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `hf_hub_download`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales de este tamaño).
- Latencia y throughput estimados: no disponibles en la documentación pública; por el tamaño del modelo, la inferencia en CPU debería ser del orden de milisegundos por ventana, pero no se proporcionan cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La serie Paradox World Model incluye modelos adyacentes citados en la model card (por ejemplo, #32 PWM-W v1.0 METAR y #35 PWM-F encoder India v2.0), pero no se ofrecen datos de rendimiento que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W v1.0 WMO | 1.260.997 | No disponible | No registrado | Apache-2.0 | Hugging Face (0 descargas) |
| PWM-W v1.0 METAR (#32) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| PWM-F encoder India v2.0 (#35) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Resultados no registrados: la model card no incluye métricas de rendimiento, lo que impide evaluar su precisión real frente a alternativas.
- Cobertura geográfica restringida: entrenado exclusivamente con estaciones sinópticas WMO de la India; su generalización a otras regiones no está documentada.
- Horizonte limitado: la tarea se restringe a las próximas 24 horas de temperatura, humedad y viento; no cubre precipitación, presión ni horizontes más largos.
- Documentación incompleta: la arquitectura no se describe en la model card y debe consultarse en el repositorio de GitHub; el estado del modelo figura como "not recorded".
- Datos de entrenamiento no incluidos: aunque la licencia es Apache-2.0, los datos fuente (NOAA ISD) tienen sus propios términos, documentados en `DATA_SOURCES.md`.
- Riesgo de sobreajuste local: al estar entrenado sobre estaciones indias concretas, el rendimiento en estaciones no vistas o en regímenes climáticos distintos es incierto.
- Sin soporte de cuantización documentado: no se especifican formatos GGUF, ONNX ni cuantizaciones alternativas; el uso queda ligado a PyTorch.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de validación por parte de la comunidad.
- Riesgo de alucinación en sentido meteorológico: como todo modelo de forecasting, puede producir predicciones plausibles pero incorrectas en eventos extremos no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-v1.0-wmo
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README de la rama delhi-v1.0: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v1.0/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#32): https://huggingface.co/PARADOXAIlabs/pwm-w-v1.0-metar
- Modelo siguiente (#35): https://huggingface.co/PARADOXAIlabs/pwm-f-encoder-v2.0
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
