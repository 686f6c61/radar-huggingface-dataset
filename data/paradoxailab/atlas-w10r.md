# paradoxailab/atlas-w10r

## Resumen

Atlas W10r es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 53 de la serie y el 50 de los 56 publicados. Su tarea es la predicción de las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de calidad del aire en India.

El modelo combina datos de estaciones CPCB de toda India (14 redes, 263 estaciones, procedentes del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)") con variables meteorológicas de ERA5 en cada estación (obtenidas del archivo de Open-Meteo, Copernicus C3S). Con 9.909.792 parámetros, es una versión regularizada de 10 millones de parámetros que incorpora datos meteorológicos.

Es relevante como ejemplo de modelado espacio-temporal aplicado a calidad del aire, aunque el propio autor registra que esta versión no fue adoptada: su resultado de validación (8.825) empeora un 1,62% respecto a la versión W1, lo que indica que la regularización introducida en esta variante no mejoró el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (código en repositorio GitHub del autor) |
| Parametros totales | 9.909.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (.pt, 39.679.365 bytes) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card; el código de arquitectura de esta versión se encuentra en el repositorio de GitHub del proyecto (paradoxailab/paradox-world-model) y la configuración de entrenamiento utilizada se almacena dentro del propio archivo de checkpoint en la clave `ck['cfg']`. El modelo se enmarca en la familia Atlas, orientada a forecasting espacio-temporal, y en esta variante (W10r) se combinan variables de calidad del aire con datos meteorológicos de ERA5 por estación.

El entrenamiento se realizó el 16 de noviembre de 2026 en un entorno de Kaggle (run `atlas-w10r-s400`) y el modelo se publicó el 17 de noviembre de 2026. La variante es una versión regularizada de 10 millones de parámetros, descrita en la model card como "regularised 10M (negative)", lo que refleja que el resultado obtenido fue negativo en términos comparativos. No se especifican el número de tokens ni la composición detallada del dataset de entrenamiento, y los datos de entrenamiento no se incluyen en el repositorio (sus fuentes y términos están en DATA_SOURCES.md del repositorio GitHub).

## Capacidades

- Predicción de las próximas 24 horas de PM2.5 en estaciones de monitorización de calidad del aire.
- Modelado espacio-temporal con incorporación de variables meteorológicas (ERA5) por estación.
- Forecasting de series temporales en el pipeline `time-series-forecasting`.
- Cobertura geográfica de India: 14 redes y 263 estaciones CPCB.
- Carga mediante `torch.load` con un diccionario que contiene `meta`, `weights`, `results` y `cfg`.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo numérico de forecasting.

## Casos de uso

- Predicción operativa de calidad del aire: el modelo genera pronósticos de PM2.5 a 24 horas para estaciones concretas de India, útil para sistemas de alerta temprana de contaminación atmosférica en zonas urbanas.
- Planificación de salud pública: los pronósticos a 24 horas permiten a autoridades sanitarias emitir avisos preventivos para poblaciones sensibles (asmáticos, niños, mayores) con un día de antelación.
- Integración en paneles de monitorización ambiental: el checkpoint puede cargarse en Python con PyTorch y alimentar dashboards que muestren la evolución prevista de PM2.5 por estación.
- Investigación en modelado espacio-temporal: el modelo sirve como referencia reproducible (con código, configuración y resultados registrados) para comparar enfoques de forecasting con y sin variables meteorológicas.
- Evaluación de técnicas de regularización: al tratarse de una variante regularizada con resultado registrado, es útil como caso de estudio de cómo la regularización afecta al rendimiento en modelos de 10 millones de parámetros.
- Análisis de series históricas de contaminación: combinado con el dataset de Kaggle de 2010-2023, permite experimentos de backtesting sobre estaciones y redes específicas de India.

## Benchmarks y rendimiento

La model card registra un único resultado de validación para esta versión:

| Metrica | Valor | Comparativa |
|---|---|---|
| Validación | 8.825 | +1,62% vs W1 (no adoptado) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de forecasting de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 39.679.365 bytes (aproximadamente 37,8 MiB), por lo que la inferencia en CPU es viable; en GPU el consumo es mínimo (por debajo de 1 GB en FP32 para los 9,9 millones de parámetros).
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| Atlas W10r | 9.909.792 | no disponible | Forecasting PM2.5 24 h (India) | Apache-2.0 | No adoptado (8.825, +1,62% vs W1) |
| Atlas W10 (#52) | 10M (aproximado) | no disponible | Forecasting PM2.5 24 h con meteorología | Apache-2.0 | Versión previa de la serie |
| Atlas W1 | no disponible | no disponible | Forecasting PM2.5 24 h | Apache-2.0 | Referencia base de la comparativa |

No se dispone de información sobre modelos comparables externos a la serie Atlas en la documentación proporcionada.

## Limitaciones y advertencias

- El propio autor registra que esta versión no fue adoptada por empeorar un 1,62% respecto a W1; no debería usarse como modelo de referencia en producción.
- Los datos de entrenamiento no se incluyen en el repositorio; solo se documentan sus fuentes y términos en DATA_SOURCES.md.
- La arquitectura no está descrita en la model card; depende del código del repositorio GitHub del autor.
- Cobertura geográfica limitada a India (estaciones CPCB) y a la variable PM2.5; no se documenta generalización a otras regiones ni contaminantes.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones poco fiables fuera del dominio de entrenamiento (estaciones o periodos no vistos).
- Licencia Apache-2.0 permite uso comercial, pero al tratarse de un modelo no adoptado y sin benchmarks públicos adicionales, conviene extremar la cautela antes de integrarlo en sistemas reales.
- No se documentan sesgos conocidos ni limitaciones de idioma (no es un modelo lingüístico).

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-w10r
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#52): https://huggingface.co/PARADOXAIlabs/atlas-w10
- Modelo siguiente (#54): https://huggingface.co/PARADOXAIlabs/atlas-w-delhi-tb
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
