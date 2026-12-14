# paradoxailab/atlas-india-v1.3-pretrain

## Resumen

Atlas India v1.3 pretrain es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 38 de los 56 publicados (serie numerada del 01 al 59). Su tarea es predecir las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de la India, un problema de forecasting espacio-temporal con aplicaciones directas en salud pública y gestión de la calidad del aire.

El modelo se ha entrenado sobre datos de estaciones CPCB de toda la India procedentes del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)", que cubre 14 redes y 263 estaciones; esta versión concreta excluye la red de Delhi, quedándose en 13 redes. Con 967.632 parámetros, es un modelo muy compacto orientado a despliegue ligero y a servir como etapa de pre-entrenamiento dentro de la familia Atlas, no como un modelo de lenguaje generalista.

Su relevancia radica en que aborda un caso de uso medioambiental crítico (predicción de contaminación atmosférica a corto plazo) con un modelo de menos de un millón de parámetros, licencia Apache-2.0 y pesos en PyTorch, lo que facilita su integración en sistemas de alerta temprana. Esta es la etapa de pre-entrenamiento de la versión v1.3; el resultado registrado en validación agrupada (pooled validation) sobre las 13 redes es de 8.507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo en repositorio GitHub del autor; configuracion en `ck['cfg']`) |
| Parametros totales | 967.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de prediccion de 24 horas hacia adelante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint `.pt` (state dict, 3.903.381 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica que el código de la arquitectura para esta versión está en el repositorio GitHub del proyecto (paradoxailab/paradox-world-model) y que la configuración de entrenamiento se almacena dentro del propio archivo de checkpoint en la clave `ck['cfg']`. El modelo pertenece a la familia Atlas, etiquetada como "paradox-world-model" y orientada a forecasting espacio-temporal.

El entrenamiento se realizó el 13 de noviembre de 2026 (run de Kaggle "atlas-v13-s320") sobre datos de estaciones CPCB de la India: 13 redes (se excluye Delhi) procedentes del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)", que originalmente cubre 14 redes y 263 estaciones. Esta versión es la etapa de pre-entrenamiento de v1.3. El resultado registrado es una validación agrupada de 8.507 sobre las 13 redes. No se especifican el número de tokens, la composición exacta del dataset, ni si hubo técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de forecasting numérico).

## Capacidades

- Predicción de las próximas 24 horas de PM2.5 en estaciones de monitorización de la India.
- Forecasting espacio-temporal sobre múltiples redes de estaciones (13 redes en esta versión).
- Modelo numérico de series temporales, no un modelo de lenguaje: no genera texto, código ni mantiene conversaciones.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multilingües ni de visión o audio.
- Etapa de pre-entrenamiento: sirve como base para versiones posteriores de la familia (por ejemplo, Atlas-Delhi v1.3 o Atlas-India v1.0 como versiones previas de la serie).

## Casos de uso

- Sistemas de alerta temprana de calidad del aire: el modelo predice las próximas 24 horas de PM2.5 en estaciones de 13 redes indias, permitiendo emitir avisos sanitarios con un día de antelación y activar protocolos de restricción de tráfico o actividad industrial.
- Integración en cuadros de mando medioambientales: al ser un checkpoint de menos de 4 MB en PyTorch, puede cargarse en CPU y ejecutarse en servicios ligeros que alimenten paneles públicos de contaminación.
- Investigación en forecasting espacio-temporal: sirve como línea base reproducible (con SHA-256 y resultados registrados) para comparar metodologías de predicción de PM2.5 en redes de estaciones.
- Pre-entrenamiento y ajuste fino para redes específicas: al ser la etapa de pre-entrenamiento de v1.3, puede usarse como inicialización para modelos especializados por región, como la versión Atlas-Delhi v1.3 de la misma serie.
- Planificación de salud pública: los datos de PM2.5 a 24 horas permiten a hospitales y autoridades anticipar picos de afecciones respiratorias y dimensionar recursos.
- Validación de pipelines de datos CPCB: el modelo puede emplearse para detectar anomalías o caídas en las series de las estaciones comparando las predicciones con las observaciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento registrado en la model card es el resultado de validación agrupada de 8.507 sobre las 13 redes, sin métrica explícita ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 967.632 parámetros en precisión completa (FP32) el checkpoint ocupa aproximadamente 3,9 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la carga en CPU es viable.
- Cabe en consumer GPU: sí, en cualquier GPU consumer actual y en equipos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub.hf_hub_download`, tal como indica la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo numérico de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas India v1.3 pretrain | 967.632 | Predicción a 24 h | Validación agrupada 8.507 (13 redes) | Apache-2.0 | Hugging Face (paradoxailab) |
| Atlas India v1.0 | no disponible | Predicción a 24 h (serie Atlas) | no disponible | Apache-2.0 (serie) | Hugging Face (PARADOXAIlabs) |
| Atlas Delhi v1.3 | no disponible | Predicción a 24 h (red Delhi) | no disponible | Apache-2.0 (serie) | Hugging Face (PARADOXAIlabs) |

No se dispone de datos de modelos comparables externos a la serie Atlas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena solo con datos de estaciones CPCB de la India (13 redes, excluida Delhi en esta versión), por lo que su generalización fuera de ese ámbito geográfico y de esas redes no está garantizada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento o ante datos de entrada anómalos.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni idiomas. Su horizonte de predicción es de 24 horas y no se documenta una ventana de contexto de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; se recomienda citar mediante el CITATION.cff del repositorio.
- Caveats para producción: es una etapa de pre-entrenamiento, no un modelo final ajustado; la arquitectura no está documentada en la model card y depende del código del repositorio GitHub del autor. Los datos de entrenamiento no se incluyen en el repositorio. El resultado de validación (8.507) no especifica la métrica, lo que dificulta interpretarlo sin consultar el registro del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-india-v1.3-pretrain
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro de la versión Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (Atlas-India v1.0): https://huggingface.co/PARADOXAIlabs/atlas-india-v1.0
- Modelo siguiente (Atlas-Delhi v1.3): https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.3
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
