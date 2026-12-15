# paradoxailab/pwm-w-delhi-v0.1

## Resumen

PWM-W Delhi v0.1 es un modelo de predicción de series temporales espaciotemporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 19 de los 56 publicados. Su tarea es predecir las próximas 24 horas de concentración de PM2.5, PM10, NO2 y ozono en las estaciones de calidad del aire de Delhi, a partir de datos del Central Pollution Control Board (CPCB) de India recogidos en el conjunto OpenCity "Delhi Hourly Air Quality Reports".

El modelo tiene 884.204 parámetros y se distribuye como un único checkpoint de PyTorch de 3,6 MB con licencia Apache-2.0. Es relevante como ejemplo de "world model" aplicado a datos reales de contaminación atmosférica, con un resultado registrado de MAE de 32,63 en PM2.5 (media de 3 semillas), que supera a las líneas base simples entre un 19 % y un 29 %, aunque queda por detrás de TimesFM 3.0 (MAE 29,95) y a la par de Chronos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de PyTorch; configuración en `ck['cfg']`) |
| Parametros totales | 884.204 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de predicción de 24 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, `torch.load`) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card; el autor indica que el código está en el repositorio de GitHub `paradoxailab/paradox-world-model` (rama `delhi-v0.1`) y que la configuración de entrenamiento se guarda dentro del propio checkpoint en la clave `ck['cfg']`. El modelo pertenece a la familia PWM-W (Paradox World Model, variante de series temporales espaciotemporales) y está orientado a forecasting de contaminantes atmosféricos.

Los datos de entrenamiento provienen de 39 estaciones continuas de calidad del aire de Delhi (CPCB, vía OpenCity). El entrenamiento se realizó el 6 de noviembre de 2026 en un notebook de Kaggle (`ce65e86211`, 5-6 de noviembre de 2026) y el modelo se publicó el 17 de noviembre de 2026. No se indica el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino o RLHF; los datos de entrenamiento no se incluyen en el repositorio, aunque sus fuentes y términos están en `DATA_SOURCES.md`.

## Capacidades

- Predicción de las próximas 24 horas de PM2.5, PM10, NO2 y ozono en estaciones de Delhi.
- Modelado espaciotemporal (aprovecha la estructura de 39 estaciones).
- Forecasting de series temporales de alta frecuencia (datos horarios).
- Evaluación reproducible mediante checkpoint con metadatos, resultados y logs de ejecución (`ck['meta']`, `ck['results']`).
- No se documentan capacidades de generación de texto, código, visión, tool calling ni agentes.

## Casos de uso

- **Alertas de calidad del aire en Delhi:** el modelo predice las próximas 24 horas de PM2.5 y PM10 por estación, lo que permite emitir avisos sanitarios con antelación suficiente para activar protocolos de protección en colegios y hospitales.
- **Planificación de restricciones de tráfico:** con predicciones horarias de NO2 y ozono por estación, las autoridades pueden decidir medidas como restricciones de circulación o limitaciones industriales en zonas concretas.
- **Investigación en contaminación atmosférica:** el checkpoint incluye resultados y logs, lo que facilita reproducir experimentos y comparar con líneas base (TimesFM, Chronos) en estudios académicos.
- **Integración en sistemas de monitorización urbana:** al ser un modelo de 884.204 parámetros y 3,6 MB, puede desplegarse en infraestructura modesta (incluso CPU) dentro de pipelines de datos que ingieren lecturas horarias de las estaciones CPCB.
- **Evaluación de políticas públicas:** comparar las predicciones del modelo con las observaciones reales permite estimar el impacto de intervenciones (p. ej., cierres de obras) sobre la calidad del aire a 24 horas.
- **Línea base para modelos más grandes:** el modelo sirve como referencia ligera y reproducible para validar arquitecturas más complejas en el mismo conjunto de datos de Delhi.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| PWM-W Delhi v0.1 | PM2.5 test MAE (3 semillas) | 32,63 |
| TimesFM 3.0 | PM2.5 test MAE | 29,95 |
| Chronos | PM2.5 test MAE | a la par (valor no disponible) |
| Líneas base simples | PM2.5 test MAE | superadas en un 19-29 % |

El autor indica que el modelo supera a todas las líneas base simples entre un 19 % y un 29 %, pero pierde frente a TimesFM 3.0 y queda a la par de Chronos. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- **VRAM estimada:** inferior a 1 GB; el checkpoint ocupa 3,6 MB y tiene 884.204 parámetros, por lo que cabe holgadamente en CPU.
- **GPU recomendadas:** no se requieren; cualquier GPU consumer (incluso integradas) es suficiente. No se especifican modelos concretos.
- **Consumer GPU:** sí, cabe en cualquier GPU consumer y también en CPU.
- **Opciones de despliegue:** carga directa con `torch.load` y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PM2.5 test MAE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W Delhi v0.1 | 884.204 | no disponible (horizonte 24 h) | 32,63 | Apache-2.0 | Hugging Face + GitHub |
| TimesFM 3.0 | no disponible | no disponible | 29,95 | no disponible | no disponible |
| Chronos | no disponible | no disponible | a la par (valor no disponible) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos de Delhi (39 estaciones CPCB); no se garantiza su generalización a otras ciudades o regiones.
- El MAE de PM2.5 (32,63) es superior al de TimesFM 3.0 (29,95), por lo que no es el mejor modelo disponible para esta tarea.
- No se documenta la arquitectura ni la ventana de contexto exacta; parte de la información técnica solo está accesible en el repositorio de GitHub y en el propio checkpoint.
- Los datos de entrenamiento no se distribuyen; solo se enlazan sus fuentes y términos en `DATA_SOURCES.md`, lo que limita la reproducibilidad completa.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.
- No se especifican sesgos, riesgos de alucinación ni limitaciones idiomáticas (el modelo es numérico).
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos de las fuentes de datos (CPCB/OpenCity) si se usa en producción.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-delhi-v0.1
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama del modelo: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.1/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#18): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems-bay
- Modelo siguiente (#20): https://huggingface.co/PARADOXAIlabs/pwm-w-delhi-v0.2
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
