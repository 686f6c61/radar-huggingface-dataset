# paradoxailab/pwm-f-encoder-v2.1

## Resumen

PWM-F encoder v2.1 es un codificador (encoder) de 10,5 millones de parámetros desarrollado por ParadoxAI Lab dentro de su familia PWM-W de modelos del mundo (*Paradox World Model*), concretamente la entrada número 36 de una serie de 56 modelos publicados. Su tarea es la previsión espacio-temporal de precipitaciones sobre la totalidad de la India, entrenado con datos de estaciones meteorológicas indias procedentes del conjunto NOAA ISD (Integrated Surface Database).

Se trata de la segunda ejecución de pre-entrenamiento de esta variante (v2.1), publicada el 17 de noviembre de 2026 tras un entrenamiento realizado el 10 de noviembre de 2026 en un entorno Kaggle denominado `pwm-v21`. El modelo se distribuye como un único checkpoint de PyTorch de 42,2 MB que contiene los pesos, la configuración de entrenamiento (`cfg`), los metadatos (`meta`) y los registros de resultados (`results`), lo que lo convierte en un artefacto autocontenido y reproducible.

Su relevancia radica en que propone un enfoque de modelado del mundo aplicado a series temporales climáticas con un presupuesto de parámetros muy reducido (10M), lo que permite experimentación rápida y despliegue en hardware modesto. No obstante, la documentación pública es mínima y los resultados de evaluación se remiten a ramas externas del repositorio de GitHub, por lo que la ficha refleja únicamente lo verificable en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder para series temporales espacio-temporales (familia PWM-W); detalles de capas no disponibles |
| Parametros totales | 10.538.577 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, 42.204.635 bytes, SHA-256 `06ddbb029b15936ca296bdf23b6f60d96f9e2b1ab7a245bec82de0b04f14f1b6`) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un encoder de la familia PWM-W orientado a previsión espacio-temporal de lluvia, con 10.538.577 parámetros. El código de arquitectura no se incluye en el repositorio de Hugging Face, sino que se referencia al repositorio de GitHub `paradoxailab/paradox-world-model`; la configuración exacta con la que se entrenó el modelo está almacenada dentro del propio checkpoint bajo la clave `cfg`. No se detalla el tipo de bloque (transformer, SSM, convolucional o híbrido), el número de capas, la dimensión de los embeddings ni el mecanismo de atención empleado.

El entrenamiento se realizó el 10 de noviembre de 2026 en un entorno Kaggle (`pwm-v21`) y constituye la segunda ejecución de pre-entrenamiento de esta variante. Los datos proceden de estaciones meteorológicas indias del conjunto NOAA ISD; los datos de entrenamiento no se distribuyen con el modelo, y sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio. No se especifica el número de tokens, el volumen de observaciones, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos de series temporales). Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Previsión espacio-temporal de precipitaciones (rainfall forecasting) sobre estaciones de la India.
- Codificación de series temporales meteorológicas en representaciones latentes (es un encoder, no un modelo generativo de texto).
- Procesamiento de datos de estaciones del conjunto NOAA ISD.
- No dispone de generación de texto, razonamiento lingüístico, código ni matemáticas simbólicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No se documentan capacidades de visión, audio ni modo de razonamiento (*thinking*).

## Casos de uso

- Predicción de lluvia a corto plazo en estaciones indias: el encoder puede alimentarse con series históricas de variables meteorológicas de estaciones NOAA ISD para producir representaciones o predicciones de precipitación, aprovechando su entrenamiento específico sobre el territorio indio.
- Investigación en modelos del mundo para clima: al ser un artefacto pequeño (10M parámetros) y autocontenido, sirve como banco de pruebas para experimentar con arquitecturas espacio-temporales y comparar con las demás variantes de la serie PWM.
- Reproducción de experimentos: el checkpoint incluye `meta`, `cfg` y `results`, lo que permite reproducir exactamente la configuración de entrenamiento y auditar los resultados registrados sin necesidad de reconstruir el pipeline desde cero.
- Integración en pipelines de análisis meteorológico regional: puede actuar como módulo de extracción de características dentro de un sistema mayor que combine varios encoders de la familia PWM-W para distintas regiones o variables.
- Evaluación comparativa de modelos de previsión: al estar indexado en una serie numerada (modelo 33 de 56), permite comparar sistemáticamente el efecto de cambios de versión (v2.0 frente a v2.1) sobre el mismo conjunto de datos.
- Docencia y prototipado en series temporales: su reducido tamaño y su licencia Apache-2.0 facilitan su uso en entornos académicos y en experimentos con hardware limitado.
- Despliegue en entornos con restricciones de recursos: con 42 MB de checkpoint, puede cargarse en CPU para inferencia offline o en notebooks, lo que lo hace adecuado para pruebas rápidas en Kaggle o Google Colab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados deben consultarse en la rama `india-v2.0` del repositorio de GitHub, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 10,5M de parámetros en precisión de entrenamiento (probablemente FP32), el checkpoint ocupa 42,2 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de memoria libre; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo consumer moderno (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de series temporales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-F encoder v2.1 (este modelo) | 10.538.577 | no disponible | Previsión espacio-temporal de lluvia (India) | Apache-2.0 | Hugging Face + GitHub |
| PWM-F encoder v2.0 (#35 de la serie) | no disponible | no disponible | Previsión espacio-temporal de lluvia (India) | Apache-2.0 (según serie) | Hugging Face |
| Atlas-Delhi v1.0 (#37 de la serie) | no disponible | no disponible | Modelo del mundo (Delhi) | no disponible | Hugging Face |

No se dispone de información suficiente para comparar con alternativas externas a la serie PWM (por ejemplo, modelos meteorológicos como GraphCast, Pangu-Weather o FourCastNet), ya que no se aportan datos de rendimiento ni especificaciones de esos modelos en el material proporcionado.

## Limitaciones y advertencias

- Documentación muy escasa: la model card no incluye resultados numéricos, detalles de arquitectura ni métricas de evaluación; los resultados se remiten a ramas externas de GitHub.
- Sesgo geográfico: el modelo está entrenado exclusivamente con estaciones indias del conjunto NOAA ISD, por lo que su validez fuera de la India no está garantizada.
- Sesgo de muestreo: la cobertura y calidad de las estaciones NOAA ISD en la India puede ser desigual, lo que puede introducir sesgos regionales.
- Riesgo de alucinación en el sentido de predicciones no calibradas: al no publicarse métricas de error (RMSE, MAE, etc.), no es posible evaluar la fiabilidad de sus predicciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; los datos de entrenamiento no se distribuyen y sus términos pueden imponer condiciones adicionales.
- Caveat para producción: el modelo es un encoder de 10M de parámetros sin documentación de latencia, throughput ni estabilidad numérica; no se recomienda su uso en producción sin una validación propia sobre datos locales.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria nula.
- No se documenta el mecanismo de tokenización ni el formato exacto de entrada/salida esperado por el encoder, lo que dificulta su integración sin consultar el código de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-f-encoder-v2.1
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama india-v2.0 (resultados y reglas): https://github.com/paradoxailab/paradox-world-model/blob/india-v2.0/README.md
- Rama delhi-v1.1: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v1.1/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#35): https://huggingface.co/PARADOXAIlabs/pwm-f-encoder-v2.0
- Modelo siguiente (#37): https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.0
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
