# paradoxailab/atlas-w1

## Resumen

Atlas W1 es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 48 de 56 publicados y el número 51 de la serie. Su tarea específica es predecir las próximas 24 horas de concentración de PM2,5 en estaciones de monitorización de calidad del aire en la India, incorporando forzamiento meteorológico procedente de ERA5.

Con 985.216 parámetros, es un modelo de escala muy reducida (menos de un millón), entrenado sobre datos de 263 estaciones pertenecientes a 14 redes del CPCB (Central Pollution Control Board) de toda la India, extraídos del conjunto de datos de Kaggle "Time Series Air Quality Data of India (2010-2023)", combinados con datos meteorológicos ERA5 de Open-Meteo y Copernicus C3S en cada estación. La versión W1 se distingue de la anterior (Atlas S3, 10M parámetros) por la incorporación de forzamiento meteorológico.

Es relevante porque demuestra que un modelo de menos de un millón de parámetros puede superar a un modelo de referencia como TimesFM 2.5 en la tarea concreta de predicción de calidad del aire a 24 horas, con un error de test de 19,86/19,92 frente a 22,35/21,93 de TimesFM 2.5. El modelo se publica bajo licencia Apache-2.0 y los pesos están disponibles en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; código en repositorio GitHub) |
| Parametros totales | 985.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 24 horas) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch float; sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict con metadatos, configuración y resultados) |

## Arquitectura y entrenamiento

La arquitectura concreta no está detallada en la model card; el código de arquitectura de esta versión se encuentra en el repositorio de GitHub del proyecto (paradoxailab/paradox-world-model) y la configuración de entrenamiento está almacenada dentro del propio archivo de pesos en la clave `ck['cfg']`. Por las etiquetas y la descripción, se trata de un modelo de forecasting espacio-temporal que procesa series de PM2,5 por estación junto con variables meteorológicas ERA5 como forzamiento exógeno.

Los datos de entrenamiento provienen de las estaciones del CPCB de toda la India (14 redes, 263 estaciones) del conjunto de Kaggle "Time Series Air Quality Data of India (2010-2023)", combinados con datos meteorológicos ERA5 de Open-Meteo (Copernicus C3S) en cada estación. El entrenamiento se realizó el 16 de noviembre de 2026 en Kaggle (run `atlas-w1-s400`) y el modelo se publicó el 17 de noviembre de 2026. La model card no indica el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). La innovación principal de esta versión respecto a la anterior es la incorporación de forzamiento meteorológico.

## Capacidades

- Predicción de las próximas 24 horas de concentración de PM2,5 en estaciones de monitorización de calidad del aire.
- Modelado espacio-temporal con forzamiento meteorológico (variables ERA5 por estación).
- Predicción multi-estación sobre 263 estaciones de 14 redes del CPCB en toda la India.
- Integración de datos meteorológicos como variables exógenas para mejorar la precisión de la predicción.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo exclusivamente numérico de series temporales.
- No dispone de capacidades multilingües ni de modo de razonamiento (thinking).

## Casos de uso

- Predicción operativa de calidad del aire en la India: el modelo genera el horizonte de 24 horas de PM2,5 por estación, lo que permite a gestores ambientales y autoridades locales emitir avisos tempranos de episodios de contaminación con un día de antelación.
- Sistemas de alerta sanitaria: integrado en plataformas de salud pública, permite anticipar picos de PM2,5 y activar protocolos para poblaciones sensibles (asma, enfermedades respiratorias) en las zonas cubiertas por las 263 estaciones.
- Planificación urbana y política ambiental: los pronósticos a 24 horas alimentan cuadros de mando de calidad del aire para evaluar el impacto de medidas locales (restricciones de tráfico, control de emisiones) con resolución por estación.
- Investigación en modelado espacio-temporal: al ser un modelo de menos de un millón de parámetros con código y configuración abiertos, sirve como línea base reproducible para comparar técnicas de forecasting con forzamiento meteorológico frente a modelos de mayor escala como TimesFM 2.5.
- Integración en pipelines de datos meteorológicos y ambientales: el modelo consume variables ERA5 por estación, por lo que se puede encadenar a flujos de ingesta de Open-Meteo/Copernicus para generar pronósticos automáticos diarios.
- Evaluación comparativa de modelos de series temporales: su resultado documentado (19,86/19,92 en test frente a 22,35/21,93 de TimesFM 2.5) lo convierte en un candidato de referencia para benchmarks de predicción de calidad del aire en la India.
- Despliegue en entornos con recursos muy limitados: con 985.216 parámetros y un archivo de pesos de unos 4 MB, puede ejecutarse en CPU o en dispositivos de borde sin GPU dedicada, lo que facilita su uso en estaciones de monitorización con hardware modesto.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Metrica | Atlas W1 | TimesFM 2.5 |
|---|---|---|
| Validación | 8,684 (-4,61%, adoptado) | no disponible |
| Test all-India (con ERA5, cota superior) | 19,86 / 19,92 | 22,35 / 21,93 |

La model card indica que el resultado de validación de 8,684 supone una mejora del 4,61% y que el modelo fue adoptado. En test sobre toda la India, con forzamiento ERA5 (cota superior), obtiene 19,86/19,92 frente a 22,35/21,93 de TimesFM 2.5. No se especifica la métrica exacta (por ejemplo, MAE o RMSE) ni se publican resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo de pesos ocupa 4.020.709 bytes (aproximadamente 4 MB) y el modelo tiene 985.216 parámetros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es más que suficiente, aunque el cuello de botella será la ingesta de datos, no el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` y `huggingface_hub.hf_hub_download`; no se publican versiones para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento (test all-India) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas W1 | 985.216 | Horizonte de 24 h | 19,86 / 19,92 (con ERA5) | Apache-2.0 | Hugging Face (PyTorch) |
| TimesFM 2.5 | no disponible | no disponible | 22,35 / 21,93 | no disponible | no disponible |
| Atlas S3 (#50, versión anterior) | 10M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Atlas W10 (#52, versión siguiente) | 10M + weather | no disponible | no disponible | Apache-2.0 | Hugging Face |

Atlas W1 compite directamente con TimesFM 2.5 en la tarea de predicción de PM2,5 a 24 horas en la India, superándolo en el resultado de test documentado. Dentro de la propia serie, la versión anterior Atlas S3 tiene 10M de parámetros sin forzamiento meteorológico y la versión siguiente Atlas W10 tiene 10M de parámetros con forzamiento meteorológico; no se publican resultados comparativos de esas versiones en la model card de Atlas W1.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con datos de estaciones del CPCB de la India (14 redes, 263 estaciones), por lo que su generalización fuera de ese ámbito geográfico y de esa red de monitorización no está documentada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones poco fiables en estaciones con datos históricos escasos o con distribuciones distintas a las del entrenamiento.
- Limitaciones de contexto o idioma: el horizonte de predicción es de 24 horas; no se documenta soporte para horizontes mayores ni para otras variables contaminantes distintas de PM2,5. No es un modelo de lenguaje, por lo que no tiene capacidades multilingües.
- Restricciones de licencia para uso comercial: la licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento no se incluyen y sus fuentes y términos se detallan en DATA_SOURCES.md del repositorio; es responsabilidad del usuario verificar los términos de los datos de CPCB, Kaggle, Open-Meteo y Copernicus C3S.
- Caveats para producción: el modelo se publicó en noviembre de 2026 con 0 descargas y 0 likes en Hugging Face, por lo que no hay evidencia de uso en producción ni de validación independiente. El resultado de test con ERA5 se etiqueta como "cota superior", lo que sugiere que el rendimiento real sin forzamiento meteorológico perfecto puede ser inferior. La métrica exacta del resultado de test (19,86/19,92) no está especificada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-w1
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro de la versión (atlas/README.md): https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos (DATA_SOURCES.md): https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación (CITATION.cff): https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (#50 Atlas S3): https://huggingface.co/PARADOXAIlabs/atlas-scale-10m
- Versión siguiente (#52 Atlas W10): https://huggingface.co/PARADOXAIlabs/atlas-w10
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio web: https://paradoxailab.com
