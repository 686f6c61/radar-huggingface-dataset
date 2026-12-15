# paradoxailab/pwm-w-weather-v0.4-wmo

## Resumen

PWM-W Weather v0.4 (variante WMO) es un modelo de predicción meteorológica espacio-temporal desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model. Se trata de la entrega número 24 de una serie de 56 modelos publicados, y su tarea concreta es predecir las próximas 24 horas de temperatura, humedad y viento a partir de estaciones sinópticas de la Organización Meteorológica Mundial (WMO) situadas en la India, con datos procedentes del conjunto NOAA ISD.

El modelo es extremadamente compacto: 932.348 parámetros en un único fichero PyTorch de 3,8 MB. No es un transformer de propósito general ni un modelo de lenguaje, sino un modelo numérico de series temporales diseñado para forecasting meteorológico de corto plazo en un dominio geográfico acotado. Su relevancia radica en que, según la model card, una configuración híbrida que combina sus salidas con modelos externos (METAR hybrid) supera a ECMWF AIFS en un 4,4 % en temperatura, lo que lo convierte en una alternativa ligera para experimentación en predicción meteorológica de corto plazo.

La versión v0.4 introduce una corrección aprendida en modo híbrido y una regla de "issued-before-start" (emisión antes del inicio de la ventana de predicción). Es importante señalar que el fichero publicado contiene únicamente los pesos propios de ParadoxAI Lab; los modelos externos usados en el modo híbrido no se distribuyen con él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales espacio-temporales; código en repositorio GitHub) |
| Parametros totales | 932.348 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de predicción de 24 horas) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch float, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`.pt`, 3.848.989 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; indica que el código de arquitectura de esta versión se encuentra en el repositorio de GitHub de ParadoxAI Lab y que la configuración de entrenamiento está almacenada dentro del propio fichero de pesos (`ck['cfg']`). Por los tags y la descripción, se trata de un modelo de forecasting espacio-temporal orientado a series temporales meteorológicas, no de un transformer generativo.

El entrenamiento se realizó el 7 de noviembre de 2026 en una GPU de Kaggle (`pwm-weather-v04-gpu`) y el modelo se publicó el 17 de noviembre de 2026. Los datos de entrenamiento no se distribuyen; sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio. La información disponible indica que los datos provienen de estaciones sinópticas WMO en India (NOAA ISD). No se especifican el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicables a este tipo de modelo). La innovación destacada de esta versión es la corrección aprendida en configuración híbrida y la regla de emisión antes del inicio de la ventana de predicción.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, humedad y viento.
- Forecasting espacio-temporal sobre estaciones sinópticas WMO en la India.
- Modo híbrido: sus salidas pueden combinarse con pronósticos de modelos externos (no incluidos en el repositorio).
- Regla "issued-before-start": las predicciones se emiten antes del inicio de la ventana pronosticada.
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas ni razonamiento general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no aplica).
- No dispone de modo de visión, audio ni etiquetas think.

## Casos de uso

- Predicción meteorológica de corto plazo en la India: el modelo genera pronósticos de 24 horas de temperatura, humedad y viento para estaciones WMO, lo que permite alimentar paneles de monitorización local con un coste computacional mínimo (menos de 1 millón de parámetros).
- Investigación en modelos híbridos de forecasting: al combinarse con modelos externos (como METAR hybrid), sirve como componente de corrección en pipelines de predicción que buscan superar a modelos numéricos de referencia como ECMWF AIFS.
- Prototipado rápido en entornos con recursos limitados: con 3,8 MB de pesos y carga directa con `torch.load`, puede ejecutarse en CPU para experimentos académicos o pruebas de concepto sin GPU.
- Validación de metodologías de series temporales: la regla "issued-before-start" y la corrección aprendida lo convierten en un caso de estudio para evaluar protocolos de evaluación sin fuga de información temporal.
- Benchmarking de modelos meteorológicos ligeros: su tamaño permite incluirlo como línea base en comparativas de modelos de forecasting espacio-temporal sin requerir infraestructura significativa.
- Integración en sistemas de alerta temprana locales: para estaciones concretas de la India, sus predicciones de 24 horas de temperatura y viento pueden alimentar avisos básicos en aplicaciones de agricultura o gestión de infraestructuras.

## Benchmarks y rendimiento

La model card indica que los resultados de la "WMO league" se encuentran en el README de `delhi-v0.4`, enlazado en el repositorio de GitHub, pero no se incluyen cifras concretas en la información proporcionada. El único dato numérico de rendimiento disponible es que la configuración híbrida METAR supera a ECMWF AIFS en un 4,4 % en temperatura.

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de forecasting meteorológico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero de pesos ocupa 3,8 MB y el modelo tiene 932.348 parámetros, por lo que cabe holgadamente en CPU.
- GPU recomendadas: no se requieren GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y en CPU sin restricciones prácticas.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `map_location="cpu"` y `weights_only=False`) y el código de arquitectura del repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W Weather v0.4 (WMO) | 932.348 | 24 h de predicción | Forecasting meteorológico India | Apache-2.0 | Hugging Face |
| PWM-W Weather v0.4 (CPCB) | no disponible | 24 h de predicción | Forecasting meteorológico India | Apache-2.0 | Hugging Face (versión previa, #23) |
| PWM-W Weather v0.5 (METAR) | no disponible | 24 h de predicción | Forecasting meteorológico India | Apache-2.0 | Hugging Face (versión siguiente, #25) |
| ECMWF AIFS | no disponible | no disponible | Forecasting meteorológico global | no disponible | Modelo de referencia externo |

La comparativa se limita a variantes de la misma serie y al modelo de referencia ECMWF AIFS mencionado en la model card; no se dispone de datos suficientes para comparar con otros modelos de forecasting espacio-temporal de terceros.

## Limitaciones y advertencias

- Dominio geográfico restringido: el modelo está entrenado con estaciones WMO de la India; su validez fuera de esa región no está documentada.
- Ventana de predicción limitada a 24 horas y a tres variables (temperatura, humedad y viento); no cubre precipitación, presión ni horizontes más largos.
- El modo híbrido que logra superar a ECMWF AIFS requiere modelos externos que no se incluyen en el repositorio; los resultados híbridos no son reproducibles solo con este fichero.
- Los datos de entrenamiento no se distribuyen y la arquitectura no está descrita en la model card; es necesario consultar el repositorio de GitHub para reproducir el modelo.
- Riesgo de alucinación no aplicable en el sentido habitual (no es un modelo generativo de texto), pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de documentación sobre sesgos y validación independiente desaconseja su uso en producción sin evaluación previa.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se han publicado métricas de benchmarks detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-weather-v0.4-wmo
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README de la rama delhi-v0.4: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.4/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión previa (#23, CPCB): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.4-cpcb
- Versión siguiente (#25, METAR): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.5-metar
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
