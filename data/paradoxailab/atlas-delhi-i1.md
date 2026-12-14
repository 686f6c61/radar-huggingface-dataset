# paradoxailab/atlas-delhi-i1

## Resumen

Atlas-Delhi I1 es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 43 de 56 publicados. Su tarea es el pronóstico a 24 horas de concentraciones de PM2.5 en estaciones de monitorización de la calidad del aire en Delhi, India.

El modelo se entrenó con datos de 39 estaciones de monitorización continua de CPCB Delhi (OpenCity 'Delhi Hourly Air Quality Reports') correspondientes al invierno 2024-25. Cada checkpoint contiene 967.632 parámetros, y el archivo publicado incluye dos checkpoints (etapas B y C) junto con los resultados registrados y los logs de entrenamiento.

Su relevancia radica en que se presenta como una comparación operativa frente a los sistemas de pronóstico oficiales de India (IITM WRF-Chem e IMD SILAM), reportando un MAE de 31,27 en la etapa C con 3 semillas, frente a 58,75 y 71,68 publicados respectivamente. La licencia Apache-2.0 facilita su uso y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (código en repositorio GitHub del autor; configuración en `ck['cfg']`) |
| Parametros totales | 967.632 por checkpoint (el archivo contiene 2 checkpoints: B y C) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tarea de pronóstico a 24 h sobre series horarias) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict dentro de `.pt` (`46_atlas_delhi_i1.pt`, 7.781.419 bytes) |

## Arquitectura y entrenamiento

La arquitectura concreta no está descrita en la model card; el código de la arquitectura se encuentra en el repositorio GitHub de ParadoxAI Lab (`paradox-world-model`) y la configuración de entrenamiento está almacenada en el propio archivo bajo la clave `ck['cfg']`. El modelo está etiquetado como "spatiotemporal" y "paradox-world-model", lo que indica un enfoque espacio-temporal sobre las 39 estaciones de monitorización.

El entrenamiento se realizó el 15 de noviembre de 2026 en Kaggle (run `atlas-i1-s320`) y se publicó el 17 de noviembre de 2026. Los datos de entrenamiento no se distribuyen; sus fuentes y términos están documentados en `DATA_SOURCES.md` del repositorio. El archivo contiene dos checkpoints correspondientes a distintas etapas de entrenamiento (B y C), y los resultados registrados indican qué etapa usa cada métrica. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Pronóstico a 24 horas de PM2.5 en estaciones de calidad del aire de Delhi.
- Modelado espacio-temporal sobre 39 estaciones de monitorización continua (CPCB Delhi).
- Inferencia sobre series horarias de calidad del aire (invierno 2024-25).
- Evaluación comparativa frente a sistemas operativos de pronóstico (IITM WRF-Chem, IMD SILAM).
- Carga mediante `huggingface_hub` y `torch.load` con acceso a metadatos (`meta`), pesos (`weights`), resultados (`results`) y configuración (`cfg`).
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes; es un modelo puramente numérico de forecasting.

## Casos de uso

- Pronóstico operativo de calidad del aire en Delhi: el modelo predice las próximas 24 horas de PM2.5 por estación, adecuado para alimentar paneles de alerta sanitaria con un MAE reportado de 31,27 en la etapa C.
- Evaluación comparativa de sistemas meteorológicos: sirve como referencia para contrastar el rendimiento de modelos químicos de transporte como IITM WRF-Chem o IMD SILAM en el contexto del invierno de Delhi.
- Investigación en modelos espacio-temporales: al incluir dos checkpoints (etapas B y C) y logs de entrenamiento en el archivo, permite analizar la evolución del entrenamiento y reproducir resultados.
- Integración en pipelines de datos de OpenCity: al consumir series horarias de las 39 estaciones de CPCB, encaja en flujos ETL que monitorizan la calidad del aire urbana.
- Sistemas de alerta temprana: con pronósticos a 24 h y un error medio absoluto conocido, puede activarse como componente de umbrales de aviso por contaminación.
- Benchmark de referencia para nuevos modelos: su comparación directa con sistemas operativos publicados lo convierte en línea base para validar modelos de forecasting de contaminantes en India.

## Benchmarks y rendimiento

| Metrica | Atlas-Delhi I1 (etapa C, 3 semillas) | IITM WRF-Chem (publicado) | IMD SILAM (publicado) |
|---|---|---|---|
| MAE PM2.5 invierno Delhi 2024-25 | 31,27 | 58,75 | 71,68 |

Los datos provienen de los resultados registrados en el archivo del modelo y de las cifras publicadas por los sistemas operativos citados. No se han publicado otros benchmarks (RMSE, MAPE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 967.632 parámetros por checkpoint, el modelo cabe holgadamente en CPU y en cualquier GPU consumer. El archivo pesa aproximadamente 7,8 MB.
- GPU recomendadas: no se requieren GPU dedicadas; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Rendimiento (MAE PM2.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlas-Delhi I1 | Forecasting espacio-temporal (PyTorch) | 967.632 por checkpoint | 24 h | 31,27 (etapa C, 3 semillas) | Apache-2.0 | Hugging Face |
| IITM WRF-Chem | Modelo químico de transporte operativo | no disponible | no disponible | 58,75 (publicado) | no disponible | Sistema operativo indio |
| IMD SILAM | Modelo de dispersión operativo | no disponible | no disponible | 71,68 (publicado) | no disponible | Sistema operativo indio |
| Atlas-W v1 (Delhi) | Forecasting (modelo #45 de la serie) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con los sistemas operativos se basa en las cifras publicadas citadas por el autor; no se dispone de detalles de parámetros ni de contexto de esos sistemas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en PM2.5 en estaciones de Delhi durante el invierno 2024-25; su generalización a otras regiones, contaminantes o estaciones del año no está documentada.
- No se describen sesgos conocidos ni riesgos de alucinación en el sentido lingüístico, pero al ser un modelo numérico su fiabilidad depende de la calidad y disponibilidad de las series de entrada.
- La arquitectura no está detallada en la model card; para reproducir o modificar el modelo es necesario consultar el repositorio GitHub del autor.
- Los datos de entrenamiento no se distribuyen, lo que limita la reproducibilidad completa del entrenamiento.
- El archivo contiene dos checkpoints (B y C) de distintas etapas; es necesario consultar el registro para saber qué etapa corresponde a cada resultado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos de las fuentes de datos originales (OpenCity, CPCB) documentados en `DATA_SOURCES.md`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-delhi-i1
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#45 Atlas-W v1 Delhi): https://huggingface.co/PARADOXAIlabs/atlas-w-v1-delhi
- Modelo siguiente (#47 Atlas v1.4n): https://huggingface.co/PARADOXAIlabs/atlas-v1.4n
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
