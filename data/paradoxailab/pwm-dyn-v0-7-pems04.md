# paradoxailab/pwm-dyn-v0.7-pems04

## Resumen

PWM-Dyn v0.7 (variante PEMS04) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab como parte de su serie "Paradox World Model" (modelo 14 de 56 publicados, numeración de serie 01-59). Su tarea concreta es predecir los siguientes 12 pasos de tráfico viario en el conjunto de datos PEMS04 (Caltrans PeMS Distrito 4, área de la bahía de San Francisco; 307 sensores, enero-febrero de 2018), incluyendo escenarios con sensores fuera de servicio.

El modelo tiene 334.628 parámetros, lo que lo sitúa en la categoría de modelos ligeros diseñados para inferencia en entornos con recursos limitados. Su relevancia radica en que aborda un problema práctico poco cubierto por los modelos genéricos de forecasting: la predicción robusta bajo fallos reales de sensores, con una mejora declarada de entre el 11% y el 22% en error bajo outages reales respecto a la versión anterior (v0.6), a costa de un incremento del 0,4% al 1,8% en el error con datos limpios.

La versión se entrenó el 4 de noviembre de 2026 y se publicó el 17 de noviembre de 2026 bajo licencia Apache-2.0. El archivo de pesos ocupa aproximadamente 1,37 MB y se distribuye como checkpoint de PyTorch (`.pt`) con metadatos, pesos y resultados embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (código en repositorio GitHub del autor; configuración en `ck['cfg']`) |
| Parametros totales | 334.628 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tarea de horizonte fijo: 12 pasos hacia delante) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, `torch.load` con `weights_only=False`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Indica únicamente que el código de arquitectura de esta versión está en el repositorio de GitHub del autor y que la configuración de entrenamiento está almacenada dentro del propio checkpoint en la clave `ck['cfg']`. Por el nombre de la familia (PWM-Dyn, "Paradox World Model") y la tarea (forecasting espacio-temporal), se trata presumiblemente de un modelo específico para series temporales con estructura espacio-temporal, pero no se especifica si es un transformer, un modelo gráfico espacio-temporal, una SSM o una combinación.

El entrenamiento se realizó el 4 de noviembre de 2026 en un notebook de Kaggle (identificador `8ffe55b5c8`, versión 365414722, commit `b0f6a08`). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio GitHub. La model card menciona que esta versión incorpora "fallback base + outage training", lo que sugiere un mecanismo de respaldo para sensores caídos y entrenamiento aumentado con escenarios de outage. No se indica el número de tokens, la composición del dataset ni si se empleó RLHF o DPO (no aplica en un modelo de forecasting numérico).

## Capacidades

- Predicción de los siguientes 12 pasos de tráfico viario a partir de observaciones de 307 sensores.
- Predicción robusta bajo outages reales de sensores (Track G de ParadoxBench-1.2).
- Forecasting espacio-temporal sobre redes de sensores.
- Capacidad de ensemble: el resultado declarado corresponde a un ensemble de 3 semillas (este archivo es la semilla 200).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no aplica).

## Casos de uso

- Predicción de congestión viaria en tiempo real: el modelo puede generar las próximas 12 ventanas de tráfico para los 307 sensores de PEMS04, lo que permite a los gestores de tráfico anticipar atascos en el área de la bahía de San Francisco con un horizonte corto y un coste computacional mínimo (334.628 parámetros).
- Monitorización tolerante a fallos de sensores: al estar entrenado explícitamente con outages reales, es adecuado para despliegues donde sensores individuales dejan de reportar; el mecanismo de "fallback base" evita que la predicción se degrade drásticamente cuando falta una parte de las observaciones.
- Sistemas de alerta temprana en infraestructura de transporte: su tamaño reducido permite ejecutarlo en dispositivos de borde o en servidores modestos junto a la lógica de adquisición de datos, generando alertas cuando la predicción supera umbrales de congestión.
- Investigación en forecasting espacio-temporal: sirve como baseline reproducible (checkpoint con metadatos, configuración y resultados embebidos) para comparar métodos de predicción bajo condiciones de fallo de sensores en el benchmark ParadoxBench-1.2.
- Integración en pipelines de datos de ciudades inteligentes: el formato PyTorch estándar permite cargarlo con `torch.load` y encadenarlo a un pipeline de ingestión de lecturas de sensores para producir predicciones cada intervalo.
- Evaluación de robustez en producción: al incluir en el propio archivo los resultados registrados (`ck['results']`) y los logs de la ejecución, es útil para auditorías de modelos y para reproducir las métricas declaradas (MAE 18,53 en limpio y 21,05 con outages reales).
- Prototipado rápido en entornos con recursos limitados: con 1,37 MB de pesos, se puede cargar en CPU sin GPU y ejecutar inferencia en notebooks o contenedores pequeños, lo que facilita pruebas de concepto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| ParadoxBench-1.2 test MAE (clean) | 18,53 | Ensemble de 3 semillas; este archivo es la semilla 200 |
| ParadoxBench-1.2 test MAE (real outages, Track G) | 21,05 | Ensemble de 3 semillas; este archivo es la semilla 200 |
| Mejora vs v0.6 en outages reales | -11% a -22% | En cinco redes |
| Degradación vs v0.6 en clean | +0,4% a +1,8% | En cinco redes |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de forecasting numérico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en precisión completa (334.628 parámetros en float32 ≈ 1,34 MB), más el estado de inferencia; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU; el modelo puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: PyTorch nativo (`torch.load`), exportación a TorchScript u ONNX si el código de arquitectura lo permite (no confirmado). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.7 PEMS04 | 334.628 | Horizonte de 12 pasos | MAE 18,53 clean / 21,05 outages (ParadoxBench-1.2) | Apache-2.0 | Hugging Face (checkpoint `.pt`) |
| PWM-Dyn v0.6 (versión previa) | No disponible | Horizonte de 12 pasos | Peor en outages (-11% a -22% frente a v0.7), mejor en clean (+0,4% a +1,8%) | Apache-2.0 | Hugging Face (serie del mismo autor) |
| PWM-Dyn v0.7 PEMS08 / PEMS03 | No disponible | Horizonte de 12 pasos | No disponible | Apache-2.0 | Hugging Face (modelos #13 y #15 de la serie) |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada. Las alternativas más directas son las otras variantes de la misma serie PWM-Dyn v0.7 para distintas redes (PEMS03, PEMS08), pero no se han publicado sus métricas en esta ficha.

## Limitaciones y advertencias

- El modelo está especializado en un único dataset (PEMS04, 307 sensores del área de la bahía de San Francisco, enero-febrero de 2018); su generalización a otras redes o periodos no está garantizada sin reentrenamiento.
- El horizonte de predicción es fijo de 12 pasos; no se documenta soporte para horizontes variables.
- La arquitectura no está descrita en la model card; para reproducir o modificar el modelo es necesario consultar el repositorio GitHub del autor.
- Los datos de entrenamiento no se distribuyen con el modelo; las condiciones de uso de los datos originales (Caltrans PeMS) deben consultarse en `DATA_SOURCES.md`.
- El resultado declarado corresponde a un ensemble de 3 semillas, pero el archivo publicado es solo la semilla 200; las métricas individuales de esta semilla no se detallan.
- No se han publicado estudios de sesgo ni de robustez fuera de ParadoxBench-1.2.
- Riesgo de alucinación: no aplica en el sentido habitual (modelo numérico de forecasting), pero sí existe riesgo de predicciones erróneas cuando los patrones de tráfico se salen de la distribución de entrenamiento (enero-febrero de 2018).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos de los datos subyacentes de Caltrans PeMS antes de desplegar en producción.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- La model card indica que el estado es "reported" (no verificado de forma independiente por la plataforma).

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.7-pems04
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados completos: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Documentación v0.7 realworld: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.7-realworld/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#13, PEMS08): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems08
- Modelo siguiente (#15, PEMS03): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems03
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
