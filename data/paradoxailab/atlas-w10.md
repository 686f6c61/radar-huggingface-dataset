# paradoxailab/atlas-w10

## Resumen

Atlas W10 es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 49 de 56 publicados (identificador de serie #52). Su tarea es predecir las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de calidad del aire en la India, combinando datos históricos de contaminación con variables meteorológicas.

El modelo tiene 9.909.792 parámetros (aproximadamente 10M, de ahí el sufijo "W10") y se entrenó sobre datos de 263 estaciones pertenecientes a 14 redes del Central Pollution Control Board (CPCB) de toda la India, extraídos del conjunto de Kaggle "Time Series Air Quality Data of India (2010-2023)", junto con datos meteorológicos ERA5 de cada estación obtenidos del archivo de Open-Meteo (Copernicus C3S).

Es relevante como ejemplo de modelo pequeño especializado en forecasting espacio-temporal con variables exógenas meteorológicas, aunque el propio autor lo marca como "not adopted": su resultado de validación (8.773, un +1.02% respecto a la versión W1) no superó el criterio de adopción de la serie. Se distribuye bajo licencia Apache-2.0 en formato de checkpoint PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (código en repositorio GitHub del autor; configuración en `ck['cfg']`) |
| Parametros totales | 9.909.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de forecasting de series temporales, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch (`.pt`, 39.678.933 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: la model card indica que el código de arquitectura se encuentra en el repositorio de GitHub del proyecto y que la configuración de entrenamiento está almacenada dentro del propio checkpoint (`ck['cfg']`). El modelo pertenece a la familia Atlas de Paradox World Model y está etiquetado como modelo espacio-temporal ("spatiotemporal") orientado a forecasting.

El entrenamiento se realizó el 16 de noviembre de 2026 en un run de Kaggle denominado `atlas-w10-s400`, y el modelo se publicó el 17 de noviembre de 2026. Los datos de entrenamiento combinan las observaciones de PM2.5 de 263 estaciones CPCB con variables meteorológicas ERA5 por estación. La model card no especifica el número de tokens, épocas, función de pérdida ni si se aplicaron técnicas de regularización (de hecho, existe una versión posterior, W10r, descrita como "regularised"). El resultado registrado en validación es 8.773, un +1.02% respecto a la versión W1, y el estado del modelo es "not adopted".

## Capacidades

- Predicción de las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización.
- Forecasting espacio-temporal con múltiples estaciones (263 estaciones, 14 redes).
- Integración de variables exógenas meteorológicas (ERA5) por estación.
- Especialización geográfica en la India (datos CPCB all-India).
- No soporta generación de texto, código, visión, tool calling ni agentes: es un modelo numérico de series temporales.
- No dispone de capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Predicción operativa de calidad del aire urbana: el modelo genera el horizonte de 24 horas de PM2.5 por estación, útil para sistemas de alerta temprana en ciudades indias monitorizadas por la red CPCB.
- Planificación de salud pública: los pronósticos a 24 horas permiten a autoridades sanitarias activar protocolos preventivos (avisos a población sensible, restricción de actividades al aire libre) con un día de antelación.
- Integración en paneles de monitorización ambiental: el checkpoint puede cargarse con `torch.load` y alimentar dashboards que muestren la evolución prevista de PM2.5 por estación.
- Investigación en forecasting espacio-temporal: sirve como baseline reproducible (código y configuración públicos) para comparar arquitecturas pequeñas (~10M parámetros) con y sin variables meteorológicas.
- Estudio del impacto de la meteorología en la contaminación: al comparar W10 (con weather) frente a versiones sin variables meteorológicas de la misma serie, se puede analizar la contribución de ERA5 al error de predicción.
- Prototipado en entornos con recursos limitados: con ~10M parámetros y un checkpoint de ~40 MB, es viable ejecutar inferencia en CPU o en GPU de consumo para experimentos académicos o pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion (resultado registrado) | 8.773 |
| Mejora vs W1 | +1.02% |
| Estado | not adopted |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de series temporales y no de lenguaje. La métrica de validación (8.773) no viene acompañada de la unidad ni de la definición exacta en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~9,9M parámetros en fp32 el modelo ocupa aproximadamente 40 MB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requieren GPU de datacenter; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU de consumo: sí, en cualquier modelo actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre el archivo `.pt`) y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Atlas W10 (este modelo) | 9.909.792 | PM2.5 24h, India, con weather | No disponible | Apache-2.0 | not adopted |
| Atlas W1 | ~1M (según nombre) | PM2.5 24h, India, con weather | No disponible | Apache-2.0 | Versión previa de la serie |
| Atlas W10r | ~10M (según nombre) | PM2.5 24h, India, con weather, regularizado | No disponible | Apache-2.0 | Versión siguiente de la serie |

No se dispone de información sobre modelos externos comparables en la documentación proporcionada; la comparativa se limita a las versiones adyacentes de la propia serie Paradox World Model.

## Limitaciones y advertencias

- El autor marca el modelo como "not adopted": su rendimiento en validación (8.773, +1.02% vs W1) no cumplió el criterio de adopción de la serie, por lo que no se recomienda como modelo de referencia sin evaluar antes la versión regularizada W10r.
- Cobertura geográfica restringida a la India (estaciones CPCB); no hay evidencia de generalización a otras regiones.
- Depende de datos meteorológicos ERA5 por estación como entrada; sin esas variables exógenas el rendimiento puede degradarse.
- Los datos de entrenamiento no se incluyen en el repositorio; solo se documentan sus fuentes y términos en `DATA_SOURCES.md`.
- La arquitectura y la configuración no están descritas en la model card; hay que consultar el código del repositorio y el campo `ck['cfg']` del checkpoint.
- No se documentan sesgos, riesgos de alucinación ni límites de contexto en el sentido habitual de modelos de lenguaje, al no ser un modelo lingüístico.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos; no obstante, el estado "not adopted" desaconseja su uso en producción sin validación adicional.
- El repositorio figura con tamaño 0.0 GB y 0 descargas / 0 likes en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-w10
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (Atlas W1): https://huggingface.co/PARADOXAIlabs/atlas-w1
- Versión siguiente (Atlas W10r): https://huggingface.co/PARADOXAIlabs/atlas-w10r
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
