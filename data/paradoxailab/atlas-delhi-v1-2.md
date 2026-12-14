# paradoxailab/atlas-delhi-v1.2

## Resumen

Atlas-Delhi v1.2 es un modelo de forecasting de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de la serie Paradox World Model, concretamente el modelo número 36 de 56 publicados (serie #39). Su tarea concreta es predecir las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de calidad del aire en Delhi. Está entrenado sobre datos horarios del CPCB (Central Pollution Control Board) de Delhi procedentes de 39 estaciones de monitorización continua, con todo el histórico disponible desde 2018.

Con 967.632 parámetros, es un modelo muy compacto orientado a inferencia ligera y despliegue en entornos con recursos limitados. La versión v1.2 se adoptó en validación pero, según la propia model card, no supera a v1.1 en el conjunto de test, algo que el autor documenta explícitamente. El modelo se distribuye como un checkpoint de PyTorch (`39_atlas_delhi_v1.2.pt`) que incluye metadatos, pesos, configuración de entrenamiento y registros de resultados. La relevancia actual reside en su carácter de modelo especializado, reproducible y de licencia permisiva (Apache-2.0) para un caso de uso medioambiental muy concreto: la predicción a corto plazo de contaminación atmosférica urbana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en PyTorch; la configuración se almacena en `ck['cfg']`) |
| Parametros totales | 967.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de forecasting: horizonte de 24 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, 3.901.541 bytes, SHA-256 `02bad59d9ade989b4b9157002648228ebe297fa1f903881e4fc47e588188837c`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un modelo PyTorch con 967.632 parámetros y que la configuración de entrenamiento se guarda en el propio checkpoint bajo la clave `ck['cfg']`. El código de arquitectura está en el repositorio de GitHub del proyecto (paradoxailab/paradox-world-model), en la carpeta `atlas/`. No se especifica si se trata de un transformer, una red recurrente, una red convolucional temporal o un modelo híbrido.

Los datos de entrenamiento provienen del CPCB de Delhi: 39 estaciones de monitorización continua de calidad del aire, con informes horarios de OpenCity y todo el histórico desde 2018. El entrenamiento se realizó el 13 de noviembre de 2026 en un entorno de Kaggle (`atlas-long2-a`) y el modelo se publicó el 17 de noviembre de 2026. Respecto a v1.1, los cambios declarados son "whole schedule, more seeds", es decir, un calendario de entrenamiento completo y un mayor número de semillas. No se indica el número de tokens ni el volumen exacto de muestras, ni si hubo técnicas de ajuste fino como RLHF o DPO (no aplicables en un modelo de forecasting numérico).

## Capacidades

- Predicción de las próximas 24 horas de PM2.5 en estaciones de calidad del aire de Delhi.
- Forecasting de series temporales espacio-temporales (etiqueta `spatiotemporal`).
- Inferencia sobre series horarias con datos históricos desde 2018.
- Carga directa como checkpoint de PyTorch con metadatos, pesos, configuración y registros de resultados incluidos en el propio archivo.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al no ser un modelo lingüístico.

## Casos de uso

- Predicción operativa de calidad del aire en Delhi: el modelo genera el horizonte de 24 horas de PM2.5 por estación, lo que permite a gestores urbanos y servicios de salud pública anticipar episodios de contaminación y activar alertas tempranas.
- Sistemas de alerta ciudadana: integrado en una plataforma que consulte las predicciones horarias, se pueden emitir avisos a la población con 24 horas de antelación sobre niveles elevados de partículas.
- Planificación de actividad al aire libre: aplicaciones móviles o paneles públicos que usen las predicciones para recomendar ventanas horarias de menor exposición, especialmente para población sensible.
- Investigación en modelos espacio-temporales: al ser un modelo pequeño (menos de un millón de parámetros) con código y configuración abiertos, sirve como línea base reproducible para comparar arquitecturas de forecasting sobre datos reales de 39 estaciones.
- Integración en pipelines de ciencia de datos: el checkpoint incluye metadatos y registros de resultados, lo que facilita la auditoría y la reproducción de experimentos en entornos de investigación.
- Evaluación de políticas medioambientales: las predicciones a 24 horas permiten simular escenarios y medir el impacto de intervenciones locales sobre la concentración de PM2.5 en zonas concretas de Delhi.
- Despliegue en entornos con recursos limitados: por su tamaño reducido (menos de 4 MB de checkpoint), puede ejecutarse en CPU o en dispositivos edge sin GPU dedicada, lo que facilita su uso en estaciones de monitorización o sedes municipales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo fue "adopted on validation; not better than v1.1 on test (recorded honestly)", sin cifras concretas de error (MAE, RMSE u otras métricas) ni comparaciones numéricas con versiones anteriores o modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del checkpoint (3,9 MB y 967.632 parámetros), la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente, e incluso CPU es viable.
- Cabe en consumer GPU: sí, con amplio margen; el modelo es de menos de un millón de parámetros.
- Opciones de despliegue: carga directa con `torch.load` y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente referencia las versiones adyacentes de la misma serie: Atlas-Delhi v1.1 (modelo #38) y Atlas-India v1.0 (modelo #40), sin ofrecer datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Delhi v1.2 | 967.632 | no disponible | no supera a v1.1 en test (sin cifras) | Apache-2.0 | Hugging Face |
| Atlas-Delhi v1.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Atlas-India v1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor reconoce que v1.2 no mejora a v1.1 en el conjunto de test; se adoptó por validación, por lo que no debe asumirse una ganancia de rendimiento frente a la versión anterior.
- El alcance geográfico está restringido a Delhi y a las 39 estaciones del CPCB; no hay evidencia de generalización a otras ciudades o regiones.
- El horizonte de predicción es de 24 horas; no se documenta comportamiento más allá de ese horizonte.
- No se incluyen los datos de entrenamiento en el repositorio; solo se enlazan sus fuentes y términos en `DATA_SOURCES.md`, lo que limita la reproducción completa.
- No se documentan métricas de error ni intervalos de confianza, lo que dificulta evaluar la fiabilidad de las predicciones en producción.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de origen del CPCB/OpenCity, que deben revisarse en `DATA_SOURCES.md`.
- Al ser un modelo numérico de forecasting, no tiene capacidades lingüísticas ni de razonamiento simbólico; cualquier uso fuera de la predicción de PM2.5 horaria en Delhi no está respaldado por la documentación.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado del repo es 0.0 GB, lo que puede indicar que la información de la plataforma no está completamente sincronizada.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-delhi-v1.2
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro de la versión (atlas/README.md): https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación (CITATION.cff): https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (Atlas-Delhi v1.1): https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.1
- Versión siguiente (Atlas-India v1.0): https://huggingface.co/PARADOXAIlabs/atlas-india-v1.0
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
