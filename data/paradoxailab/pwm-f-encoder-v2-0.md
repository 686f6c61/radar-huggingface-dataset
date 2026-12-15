# paradoxailab/pwm-f-encoder-v2.0

## Resumen

PWM-F encoder (India v2.0) es un codificador meteorológico de 10,5 millones de parámetros desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo 32 de 56 publicados, número de serie 35). Está diseñado para la tarea de predicción de series temporales espacio-temporales, concretamente para el pronóstico de variables meteorológicas sobre la geografía de la India.

El modelo se ha entrenado con datos del NOAA Integrated Surface Database (ISD) procedentes de 187 estaciones indias, cubriendo el periodo comprendido entre enero de 2015 y noviembre de 2024. Su propósito es servir como codificador base (encoder) para un pipeline de pronóstico meteorológico de mayor envergadura, y se publica con licencia Apache 2.0 en formato de checkpoint PyTorch.

A pesar de su reducido tamaño, el modelo reporta errores medios absolutos (MAE) en validación de 0,862 °C en temperatura, 4,80 %HR en humedad relativa y 0,578 m/s en velocidad del viento. El autor indica explícitamente que el modelo no fue adoptado para el sistema CPCB (validación 0,4620 frente a 0,4597), por lo que debe considerarse una versión de investigación y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (codificador para series temporales; el código de arquitectura está en el repositorio de GitHub del autor) |
| Parametros totales | 10.538.577 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`.pt`, 42.332.123 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del codificador: se limita a indicar que es un "weather encoder" de 10 millones de parámetros y que el código de arquitectura correspondiente a esta versión se encuentra en el repositorio de GitHub del proyecto (rama `india-v2.0`). La configuración de entrenamiento se almacena dentro del propio checkpoint bajo la clave `ck['cfg']`. No se especifica si se trata de un transformer, un SSM, una red convolucional o una arquitectura híbrida.

El entrenamiento se realizó el 9 de noviembre de 2026 en un entorno de Kaggle denominado `pwm-v20`, y el modelo se publicó el 17 de noviembre de 2026. Los datos de entrenamiento provienen del NOAA ISD, con 187 estaciones indias y un rango temporal de 2015-01 a 2024-11; los datos brutos no se distribuyen con el modelo, aunque sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio. El cambio principal respecto a la versión anterior es el preentrenamiento a escala de 10 millones de parámetros. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Codificación de series temporales meteorológicas espacio-temporales sobre estaciones de la India.
- Pronóstico de variables atmosféricas: temperatura (MAE 0,862 °C), humedad relativa (MAE 4,80 %HR) y velocidad del viento (MAE 0,578 m/s) en validación.
- Preentrenamiento como codificador base (encoder) reutilizable para tareas posteriores de pronóstico.
- Extracción de representaciones latentes mediante el state dict (`ck["weights"]`) para integrarse en pipelines propios.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documentan capacidades multilingües (el modelo no procesa lenguaje natural).

## Casos de uso

- Pronóstico meteorológico regional en la India: el codificador puede alimentar un cabezal de predicción para estimar temperatura, humedad y viento en las 187 estaciones cubiertas, aprovechando el preentrenamiento sobre diez años de observaciones del NOAA ISD.
- Investigación en modelos del mundo (world models): sirve como componente de codificación en arquitecturas más amplias de Paradox World Model, donde se necesita un encoder compacto de 10M parámetros que represente el estado atmosférico.
- Fine-tuning para estaciones o variables específicas: al tratarse de un checkpoint PyTorch ligero (42 MB) con configuración embebida, es viable reentrenar el encoder sobre subconjuntos regionales o añadir cabezales para nuevas variables.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite experimentar en CPU o en una única GPU de consumo, lo que facilita la validación de pipelines de forecasting antes de escalar a modelos mayores.
- Integración en sistemas de monitorización medioambiental: los pronósticos de humedad y viento pueden alimentar alertas tempranas o análisis de dispersión de contaminantes en el contexto indio.
- Reproducción de experimentos académicos: el checkpoint incluye metadatos (`ck["meta"]`), resultados (`ck["results"]`) y logs de ejecución, lo que facilita la trazabilidad y la reproducción de los experimentos registrados por el autor.
- Comparación de baselines en series temporales: puede emplearse como referencia de 10M parámetros frente a modelos meteorológicos de mayor escala en estudios comparativos.

## Benchmarks y rendimiento

| Metrica | Valor en validacion |
|---|---|
| MAE temperatura | 0,862 °C |
| MAE humedad relativa | 4,80 %HR |
| MAE velocidad del viento | 0,578 m/s |
| Validacion CPCB (modelo) | 0,4620 |
| Validacion CPCB (referencia) | 0,4597 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que el modelo no fue adoptado para CPCB porque su valor de validación (0,4620) es ligeramente inferior al de referencia (0,4597).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10,5M parámetros en precisión completa (FP32) el checkpoint ocupa aproximadamente 42 MB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requieren GPU de gama alta; cualquier GPU con al menos 1-2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100, etc.).
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `hf_hub_download`), según el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (codificadores meteorológicos espacio-temporales de ~10M parámetros). El autor referencia dos modelos adyacentes de su propia serie: el anterior (#33 PWM-W v1.0) y el siguiente (#36 PWM-F encoder v2.1), pero no se aportan sus especificaciones para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El propio autor marca el estado del modelo como "not adopted": no fue seleccionado para el sistema CPCB al obtener una validación ligeramente peor que la referencia (0,4620 frente a 0,4597).
- Cobertura geográfica restringida a la India (187 estaciones del NOAA ISD); no hay garantía de generalización fuera de ese ámbito.
- Cobertura temporal limitada al periodo 2015-01 a 2024-11; el rendimiento fuera de ese rango no está documentado.
- La arquitectura no se describe en la model card; para reproducir o modificar el modelo es necesario consultar el repositorio de GitHub del autor.
- Los datos de entrenamiento no se distribuyen con el modelo; solo se documentan sus fuentes y términos.
- No se documentan sesgos, riesgos de alucinación ni comportamiento en dominios distintos al meteorológico, pero al ser un modelo numérico de series temporales no aplican las categorías habituales de sesgo lingüístico.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento documentado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se especifican requisitos de preprocesado de entrada ni formato exacto de las series temporales; debe consultarse el código del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-f-encoder-v2.0
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README de la rama india-v2.0: https://github.com/paradoxailab/paradox-world-model/blob/india-v2.0/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#33 PWM-W v1.0): https://huggingface.co/PARADOXAIlabs/pwm-w-v1.0-wmo
- Modelo siguiente (#36 PWM-F encoder v2.1): https://huggingface.co/PARADOXAIlabs/pwm-f-encoder-v2.1
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
