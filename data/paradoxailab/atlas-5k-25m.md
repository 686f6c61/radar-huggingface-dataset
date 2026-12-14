# paradoxailab/atlas-5k-25m

## Resumen

Atlas-5K 25M es un modelo de predicción espacio-temporal especializado en pronóstico meteorológico a 24 horas en estaciones terrestres, desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo número 56 de 56 publicados, con numeración de serie 01–59). Predice cinco variables simultáneamente: temperatura, punto de rocío, dirección del viento, velocidad del viento y presión a nivel del mar, para un horizonte de 24 horas y un conjunto de 32 estaciones por muestra.

El modelo tiene 24.103.796 parámetros y se entrenó sobre WEATHER-5K (ICML 2026), un conjunto de 5.672 estaciones meteorológicas de todo el mundo con datos horarios entre 2014 y 2023. Su relevancia radica en que, según los resultados registrados por el autor, supera a modelos de forecasting de series temporales de propósito general como TimesFM 2.5/3.0, Chronos-2, Chronos-Bolt, TiRex, Sundial, Time-MoE y TTM en comparación directa sobre 709 estaciones, con victorias significativas en las cinco variables frente a 20 de 20 periodos comparados.

La versión publicada es la "adopted" (adoptada por la regla 25M-A de la serie), resultado de hacer crecer el modelo anterior de 10M parámetros (#58) hasta 24,1M y continuar el entrenamiento 80.000 pasos adicionales con una tasa de aprendizaje máxima de 2e-4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de pronóstico espacio-temporal (clase `Atlas` del repositorio paradox-world-model); detalles internos de bloques no disponibles |
| Parámetros totales | 24.103.796 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada y horizonte de salida de 24 horas; dimensión de entrada exacta no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict en fichero `.pt` (96.529.467 bytes) |

## Arquitectura y entrenamiento

La arquitectura se implementa en la clase `Atlas` del repositorio GitHub `paradox-world-model/atlas`. La salida del modelo tiene forma `[batch, 32 stations, 24 hours, 5 variables, 3 quantiles]`, es decir, produce una predicción cuantílica (tres cuantiles por variable y paso temporal) para 32 estaciones y 24 horas de horizonte. La mediana (`q[..., 1]`) se usa como pronóstico puntual. El modelo recibe entradas `yc`, `mc`, `uc`, `uf`, `geo` y `static`, cuyo significado exacto no se detalla en la model card.

El entrenamiento se realizó el 18 de noviembre de 2026 en Google Colab: pasos 0–8.000 en una GPU A100 y pasos 8.000–80.000 en una L4, con evaluación final en una A100-40GB. Esta versión concreta parte del modelo #58 (10M parámetros) al que se amplió la capa oculta de cada bloque de 784 a 1.960 unidades (con unidades nuevas inicializadas a salida cero) y se añadió un bloque codificador, manteniendo los pronósticos iniciales idénticos; después se entrenaron 80.000 pasos adicionales con tasa de aprendizaje máxima 2e-4. El artículo asociado se titula "Grow, Don't Restart" y describe la estrategia de crecimiento incremental del modelo en lugar de reiniciar el entrenamiento desde cero. No se especifica si se emplearon técnicas de RLHF, DPO u otras.

## Capacidades

- Pronóstico meteorológico a 24 horas de cinco variables: temperatura, punto de rocío, dirección del viento, velocidad del viento y presión a nivel del mar.
- Predicción cuantílica: genera tres cuantiles por variable y paso temporal, lo que permite estimar incertidumbre además del pronóstico puntual.
- Procesamiento conjunto de 32 estaciones por muestra, con entradas geográficas (`geo`) y estáticas (`static`).
- Modelado espacio-temporal: captura dependencias entre estaciones y entre pasos temporales.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Pronóstico operativo en redes de estaciones meteorológicas: el modelo genera predicciones a 24 horas para 32 estaciones simultáneamente, lo que permite alimentar paneles de monitorización regional con menor coste computacional que modelos numéricos de predicción del tiempo.
- Predicción con intervalos de confianza: los tres cuantiles de salida permiten construir bandas de incertidumbre para variables como temperatura o velocidad del viento, útiles en sistemas de alerta temprana.
- Planificación energética a corto plazo: la predicción de velocidad del viento y temperatura a 24 horas sirve como entrada para estimar generación eólica y demanda eléctrica en horizontes diarios.
- Aviación y logística: la predicción de dirección y velocidad del viento en estaciones concretas puede integrarse en sistemas de planificación de rutas y operaciones de despegue/aterrizaje.
- Agricultura de precisión: el pronóstico de punto de rocío y temperatura a 24 horas informa decisiones de riego, riesgo de heladas y gestión de cultivos.
- Investigación en forecasting de series temporales: el modelo y sus resultados registrados sirven como referencia (baseline) para comparar métodos de predicción espacio-temporal, dado que el autor publica comparaciones directas contra TimesFM, Chronos, TiRex, Sundial y otros.
- Evaluación comparativa reproducible: el fichero `.pt` incluye los resultados registrados y los logs de ejecución (`ck["results"]`), lo que facilita reproducir y auditar las comparaciones publicadas.

## Benchmarks y rendimiento

Resultados registrados por el autor (test 2023, MAE):

| Variable | MAE (Atlas-5K 25M) |
|---|---|
| Temperatura (T) | 1.400 |
| Punto de rocío (Td) | 1.468 |
| Dirección del viento (WD) | 53.33 |
| Velocidad del viento (WS) | 1.173 |
| Presión a nivel del mar (SLP) | 1.473 |

Otros datos registrados:

- Validación E: 0,27307 (−1,03 % frente al modelo de 10M, #58); adoptado por la regla 25M-A.
- Frente a PhysicsFormer (19,3M): mejor en 4 de 5 variables.
- No supera a ECMWF-HRES en presión.
- Comparación directa (709 estaciones, test 2023 y datos en vivo 2024-25): victorias significativas en las cinco variables frente a 20 de 20 periodos oponentes contra TimesFM 2.5/3.0, Chronos-2, Chronos-Bolt, TiRex, Sundial, Time-MoE, TTM y persistencia.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 96,5 MB en precisión completa; con 24,1M parámetros, la inferencia cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en FP32, aproximadamente 50 MB en FP16).
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizó en A100 y L4, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + clase `Atlas` del repositorio GitHub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-5K 25M (este modelo) | 24,1M | Pronóstico meteorológico espacio-temporal | 24 h | Apache-2.0 | Hugging Face + GitHub |
| Atlas-5K 10M (#58) | 10M | Pronóstico meteorológico espacio-temporal | 24 h | Apache-2.0 | Hugging Face |
| PhysicsFormer | 19,3M | Pronóstico meteorológico | no disponible | no disponible | no disponible |
| TimesFM 2.5/3.0 | no disponible | Forecasting de series temporales general | no disponible | no disponible | no disponible |
| Chronos-2 / Chronos-Bolt | no disponible | Forecasting de series temporales general | no disponible | no disponible | no disponible |
| ECMWF-HRES | no disponible | Predicción numérica del tiempo | no disponible | no disponible | Servicio operativo |

Según los resultados registrados, Atlas-5K 25M supera a TimesFM, Chronos-2, Chronos-Bolt, TiRex, Sundial, Time-MoE, TTM y persistencia en las cinco variables (709 estaciones, 20 de 20 periodos), y a PhysicsFormer en 4 de 5 variables, pero no a ECMWF-HRES en presión.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en pronóstico meteorológico a 24 horas; no es un modelo de lenguaje y no debe usarse para tareas de texto, código o razonamiento.
- El horizonte está fijado en 24 horas y la salida en 32 estaciones por muestra; no se documenta soporte para otros horizontes o configuraciones arbitrarias.
- Los resultados son autoinformados por el autor; no se han verificado de forma independiente en la información disponible.
- El modelo no supera a ECMWF-HRES en presión a nivel del mar, por lo que no sustituye a los modelos numéricos operativos en esa variable.
- Los datos de entrenamiento (WEATHER-5K) no se incluyen en el repositorio; sus fuentes y términos están en `DATA_SOURCES.md`, y su disponibilidad puede condicionar la reproducibilidad.
- La model card no detalla sesgos, cobertura geográfica real de las predicciones ni comportamiento en estaciones fuera de la distribución de entrenamiento.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí existe riesgo de predicciones poco fiables en condiciones meteorológicas extremas o estaciones con datos atípicos, no cuantificado en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento documentado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-5k-25m
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Artículo "Grow, Don't Restart": https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/paper4/Atlas5K_growth_preprint.pdf
- README de la serie Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie de modelos: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#58 Atlas-5K 10M): https://huggingface.co/PARADOXAIlabs/atlas-5k-10m
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
