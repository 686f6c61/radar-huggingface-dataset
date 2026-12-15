# paradoxailab/pwm-w-weather-v0.6-cpcb

## Resumen

PWM-W Weather v0.6 es un modelo de predicción meteorológica de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 26 de los 56 publicados hasta la fecha. Su tarea es predecir las próximas 24 horas de temperatura, humedad y viento a partir de datos de estaciones meteorológicas.

El modelo se entrenó con datos de meteorología de estaciones de CPCB/DPCC en Delhi (25 estaciones) y, como novedad en esta versión, incorpora también estaciones sinópticas WMO de la India procedentes del NOAA ISD. Con 932.348 parámetros, es un modelo muy compacto orientado a forecasting espacio-temporal, no a generación de texto ni a tareas de lenguaje.

Su relevancia radica en su tamaño reducido y su licencia Apache-2.0, que permiten desplegarlo en infraestructura muy modesta. No obstante, el propio autor reconoce que en el conjunto de test todavía queda un 4-7% por detrás de modelos de referencia como Chronos-2 y TimesFM 3.0, por lo que debe considerarse un modelo experimental en evolución más que una solución de producción consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; el código de arquitectura está en el repositorio de GitHub del autor) |
| Parametros totales | 932.348 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 24 horas) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `state dict`, formato `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, 4.127.029 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; únicamente indica que es un modelo de forecasting espacio-temporal de la familia PWM-W y que el código de arquitectura correspondiente a esta versión se encuentra en el repositorio de GitHub del proyecto, con la configuración de entrenamiento almacenada en el propio fichero de pesos (clave `cfg`). El modelo tiene 932.348 parámetros, lo que lo sitúa en la categoría de modelos muy pequeños.

El entrenamiento se realizó el 8 de noviembre de 2026 en Kaggle (ejecución `pwm-weather-v06-cpcb`) y se publicó el 17 de noviembre de 2026. Los datos de entrenamiento combinan meteorología de estaciones CPCB/DPCC de Delhi (25 estaciones) con estaciones sinópticas WMO de la India procedentes del NOAA ISD, que es precisamente el cambio principal respecto a la versión v0.5. Los datos de entrenamiento no se distribuyen con el modelo; sus fuentes y términos están documentados en `DATA_SOURCES.md` del repositorio. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de forecasting.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, humedad y viento a partir de observaciones de estaciones meteorológicas.
- Forecasting espacio-temporal sobre una red de estaciones (25 estaciones CPCB/DPCC de Delhi en los datos principales, más estaciones sinópticas WMO de la India).
- Modelo de series temporales puro: no es un modelo de lenguaje, por lo que no genera texto ni código.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes.
- No se documentan capacidades multilingües ni de visión, audio o modo de razonamiento.

## Casos de uso

- Predicción meteorológica local a corto plazo en Delhi: el modelo está entrenado específicamente con las 25 estaciones CPCB/DPCC de Delhi y produce el horizonte de 24 horas de temperatura, humedad y viento, lo que lo hace adecuado para prototipos de nowcasting urbano.
- Investigación en modelos del mundo (world models): forma parte de la serie Paradox World Model, pensada como banco de pruebas para estudiar cómo modelos compactos de forecasting espacio-temporal escalan con datos y versiones.
- Experimentación académica con modelos ligeros: con menos de un millón de parámetros y pesos de ~4 MB, es un candidato cómodo para reproducir experimentos de forecasting en entornos de cómputo limitado (por ejemplo, portátiles o CPU).
- Comparación de enfoques de forecasting: el autor publica resultados frente a Chronos-2 y TimesFM 3.0, por lo que el modelo sirve como línea base pequeña en estudios comparativos de series temporales.
- Integración en pipelines de datos meteorológicos: al cargarse como `state dict` de PyTorch, puede insertarse en un pipeline que ingiera observaciones de estaciones y emita predicciones a 24 horas para sistemas de alerta temprana o planificación de operaciones sensibles al clima.
- Evaluación de transferencia entre redes de estaciones: la incorporación de estaciones WMO de la India en esta versión permite estudiar si el modelo generaliza de la red CPCB/DPCC a una red sinóptica más amplia.

## Benchmarks y rendimiento

La model card recoge un único resultado de validación, sin tabla completa de benchmarks:

| Metrica | PWM-W Weather v0.6 | Referencia |
|---|---|---|
| Validación | 0,4735 | 0,4922 (versión anterior o línea base registrada; el autor indica "about 5 sigma better") |
| Test frente a Chronos-2 / TimesFM 3.0 | 4-7% por detrás | Chronos-2 / TimesFM 3.0 |

No se han publicado resultados detallados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable dado que no es un modelo de lenguaje. Los resultados completos, reglas y predicciones de esta versión están en la rama `delhi-v0.6` del repositorio de GitHub del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 932.348 parámetros y un fichero de pesos de 4,13 MB, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU (incluidas integradas) es suficiente. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo actual y en la mayoría de equipos sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` y `huggingface_hub.hf_hub_download`, tal como muestra la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W Weather v0.6 | 932.348 | 24 horas | Validación 0,4735; 4-7% por detrás en test | Apache-2.0 | Hugging Face (paradoxailab/pwm-w-weather-v0.6-cpcb) |
| Chronos-2 | no disponible | no disponible | Referencia superior en test (4-7% mejor) | no disponible | no disponible en la información proporcionada |
| TimesFM 3.0 | no disponible | no disponible | Referencia superior en test (4-7% mejor) | no disponible | no disponible en la información proporcionada |
| PWM-W Weather v0.5 (METAR) | no disponible | 24 horas | Versión anterior de la misma serie | Apache-2.0 | Hugging Face (PARADOXAIlabs/pwm-w-weather-v0.5-metar) |

Los datos de Chronos-2 y TimesFM 3.0 no se detallan en la información disponible; solo se conocen por la comparación cualitativa que hace el autor en la model card.

## Limitaciones y advertencias

- El propio autor indica que el modelo sigue un 4-7% por detrás de Chronos-2 y TimesFM 3.0 en el conjunto de test, por lo que no es la mejor opción para producción si se dispone de esos modelos.
- El entrenamiento está centrado en Delhi (25 estaciones CPCB/DPCC) y estaciones sinópticas WMO de la India; la generalización a otras regiones no está documentada.
- Los datos de entrenamiento no se incluyen con el modelo, lo que dificulta la reproducibilidad completa.
- La arquitectura no está descrita en la model card; hay que consultar el repositorio de GitHub para conocerla.
- El modelo se publica con estado "reported" y sin resultados de benchmarks completos ni evaluación independiente.
- No hay información sobre sesgos, calibración de incertidumbre ni comportamiento en condiciones meteorológicas extremas.
- La licencia Apache-2.0 permite uso comercial, pero al ser un modelo experimental de forecasting conviene validarlo en el dominio concreto antes de usarlo en producción.
- El repositorio ocupa 0,0 GB según Hugging Face, coherente con el tamaño del fichero de pesos (4,13 MB); no hay versiones cuantizadas publicadas.
- La model card menciona que el modelo #27 (v0.7) comparte los mismos pesos que este fichero, por lo que no debe interpretarse como una mejora adicional.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-weather-v0.6-cpcb
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama del registro de esta versión: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.6/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (#25, v0.5): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.5-metar
- Versión siguiente (#28, v0.8): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.8-cpcb
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
