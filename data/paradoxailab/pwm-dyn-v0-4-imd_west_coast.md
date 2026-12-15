# paradoxailab/pwm-dyn-v0.4-imd_west_coast

## Resumen

PWM-Dyn v0.4 (modelo `paradoxailab/pwm-dyn-v0.4-imd_west_coast`) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de la serie Paradox World Model. Su tarea concreta es el pronóstico de precipitación diaria en rejilla (next days of gridded rainfall) para la región de Konkan y los Western Ghats de India, entrenado sobre datos IMD de precipitación diaria en rejilla de 0,25° del periodo 2000-2024.

Se trata de un modelo muy compacto, con 352.117 parámetros, distribuido como un único checkpoint PyTorch (`04_pwm-dyn_v0.4_IMD_west_coast.pt`, 1.434.481 bytes). Es el modelo número 4 de 56 publicados en la serie PWM-Dyn (numeración 01-59). La versión v0.4 introduce pistas de evaluación ParadoxBench-1 y calibración conformal por partición (split-conformal), lo que eleva la cobertura del intervalo de precipitación del 80% del 54,7% en v0.3 al 84,7% en v0.4.

Su relevancia radica en que es un ejemplo de modelo de pronóstico meteorológico regional de muy bajo coste computacional, con calibración probabilística explícita y licencia Apache-2.0, lo que facilita su integración en pipelines de investigación sobre precipitación en el subcontinente indio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (código de arquitectura en el repositorio GitHub del proyecto) |
| Parametros totales | 352.117 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión nativa) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`04_pwm-dyn_v0.4_IMD_west_coast.pt`, state dict) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo; la model card indica que el código de arquitectura de esta versión está en el repositorio GitHub de ParadoxAI Lab (`paradoxailab/paradox-world-model`) y que la configuración de entrenamiento se almacena en el propio checkpoint bajo la clave `ck['cfg']`. El modelo pertenece a la familia PWM-Dyn, orientada a predicción espacio-temporal de series de precipitación en rejilla.

Los datos de entrenamiento son la precipitación diaria en rejilla IMD a 0,25° para Konkan y los Western Ghats, periodo 2000-2024. El entrenamiento se realizó el 2026-11-01 en un notebook de Kaggle (identificador 0387a11c3a, versión 364310290) y el modelo se publicó el 2026-11-17. La versión v0.4 incorpora pistas de evaluación ParadoxBench-1 y calibración conformal por partición, que mejora la cobertura del intervalo del 80% para precipitación de 54,7% a 84,7% respecto a v0.3. El resultado registrado en ParadoxBench-1 Track A es un MAE de test de 3,41 mm/día con un ensamble de 3 semillas; el archivo publicado corresponde a la semilla 0. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos están en `DATA_SOURCES.md`.

## Capacidades

- Pronóstico de precipitación diaria en rejilla (next days of gridded rainfall) para la región Konkan / Western Ghats de India.
- Predicción espacio-temporal sobre series de precipitación IMD a 0,25°.
- Calibración probabilística mediante intervalos conformales por partición (cobertura del 80% de 84,7% en v0.4).
- Evaluación estandarizada mediante ParadoxBench-1 Track A.
- Empaquetado con metadatos, pesos, resultados y logs de entrenamiento en el propio checkpoint (`ck["meta"]`, `ck["weights"]`, `ck["results"]`, `ck["cfg"]`).
- No dispone de capacidades lingüísticas, de generación de texto, de código, de visión, de tool calling ni de razonamiento multi-paso; es un modelo numérico de forecasting.

## Casos de uso

- Pronóstico operativo de precipitación regional: el modelo genera predicciones de lluvia diaria en rejilla para Konkan y los Western Ghats, útil para alertas tempranas de lluvias intensas en una región de monzón con alta variabilidad.
- Investigación hidrológica y agrícola: las predicciones a varios días de precipitación en rejilla de 0,25° alimentan modelos de escorrentía, gestión de embalses y planificación de cultivos en la costa occidental de India.
- Evaluación comparativa de metodologías de forecasting: al estar integrado en ParadoxBench-1 Track A con un MAE de referencia de 3,41 mm/día, sirve como línea base reproducible para comparar modelos de predicción espacio-temporal.
- Sistemas de alerta con incertidumbre calibrada: los intervalos conformales al 80% con cobertura del 84,7% permiten a sistemas de decisión cuantificar la incertidumbre del pronóstico y priorizar alertas.
- Integración en pipelines de investigación reproducibles: el checkpoint incluye configuración, resultados y logs, y el código de arquitectura está en GitHub, lo que facilita reproducir el entrenamiento y adaptarlo a otras regiones o variables.
- Prototipado en entornos con recursos muy limitados: con 352.117 parámetros y un archivo de 1,4 MB, el modelo puede ejecutarse en CPU y desplegarse en notebooks o servicios ligeros sin GPU.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1 Track A | MAE test | 3,41 mm/día | Ensamble de 3 semillas; el archivo publicado es la semilla 0 |
| Cobertura intervalo 80% (precipitación) | Cobertura empírica | 84,7% | Frente a 54,7% en v0.3 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1.434.481 bytes (aproximadamente 1,4 MB) y el modelo tiene 352.117 parámetros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la inferencia en CPU es viable.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=False`) y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo numérico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La model card referencia únicamente versiones anteriores y posteriores de la propia serie PWM-Dyn:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.4 (este modelo) | 352.117 | no disponible | MAE 3,41 mm/día (ParadoxBench-1 Track A) | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.4 (IMD Central India, #03) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.4.1 (PEMS08, #05) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Alcance geográfico restringido: el modelo está entrenado específicamente para Konkan y los Western Ghats (India); su uso fuera de esa región no está validado.
- Dependencia de los datos IMD 0,25°: la calidad y disponibilidad de las predicciones depende de la fuente de datos y de sus términos de uso, documentados en `DATA_SOURCES.md`.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones mal calibradas fuera de la distribución de entrenamiento (periodo 2000-2024).
- Cobertura del intervalo del 80% es de 84,7%, ligeramente por encima del nominal; debe interpretarse con cautela en aplicaciones de decisión.
- El resultado de MAE 3,41 mm/día corresponde a un ensamble de 3 semillas; el archivo publicado es solo la semilla 0, por lo que el rendimiento individual puede diferir del reportado.
- No se incluyen los datos de entrenamiento en el repositorio; la reproducibilidad completa depende de acceder a las fuentes externas.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni utilizarse para tareas de texto, código o visión.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.4-imd_west_coast
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- ParadoxBench v0.4: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.4-paradoxbench/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#03): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-imd_central_india
- Modelo siguiente (#05): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4.1-pems08
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del laboratorio: https://paradoxailab.com
