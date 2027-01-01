# StatsGary/chronos-bolt-small-gb-electricity

## Resumen

chronos-bolt-small-gb-electricity es un modelo de predicción de series temporales desarrollado por StatsGary, consistente en un ajuste fino (fine-tuning) de amazon/chronos-bolt-small sobre datos de generación eléctrica de la red de transporte de Gran Bretaña (NESO). El modelo recibe las últimas 2.048 medias horas (aproximadamente seis semanas) de generación total en MW y devuelve nueve cuantiles para cada una de las 48 medias horas siguientes (un día completo), lo que corresponde a un horizonte de predicción day-ahead con resolución de media hora.

Con 47,7 millones de parámetros y arquitectura T5 propia de la familia Chronos-Bolt, el modelo está pensado como material didáctico de la serie hug-and-tune (cuaderno 29). Su relevancia radica en que, con un ajuste fino muy ligero (3000 pasos, 11 minutos en una NVIDIA L4), mejora el MASE de su modelo base (0,688) hasta 0,585 y supera a alternativas más grandes como Chronos-2 con contexto de 8.192 pasos (0,604) en el conjunto de evaluación de 442 días.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (Chronos-Bolt, encoder-decoder con cuantiles directos) |
| Parametros totales | 47.718.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 pasos (medias horas); horizonte de predicción de 48 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | no aplica (serie temporal numérica; metadatos de idioma no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Chronos-Bolt de amazon/chronos-bolt-small, basada en un transformer T5 que tokeniza valores numéricos de la serie temporal y predice directamente múltiples cuantiles en una sola pasada (sin muestreo autorregresivo). Se ajustó con todos los pesos entrenables, función de pérdida de cuantiles, optimizador AdamW con tasa de aprendizaje 5e-05 y planificador coseno.

El entrenamiento utilizó lotes de 64 ventanas aleatorias con contexto de 2.048 pasos y objetivo de 48 pasos, extraídas de datos hasta el 30 de junio de 2024 a las 23:30. Se ejecutaron 3000 pasos y se seleccionó el mejor checkpoint (paso 500) según MASE sobre 184 días de validación (julio a diciembre de 2024). El ajuste completo requirió 11 minutos en una NVIDIA L4. Los datos proceden del dataset Rif-SQL/uk-electricity-generation-mix-2019-2026 (NESO Historic GB Generation Mix, licencia ODC-By).

## Capacidades

- Predicción de series temporales univariadas con horizonte fijo de 48 pasos (un día en medias horas).
- Salida probabilística: nueve cuantiles por paso, incluida la mediana, más la media.
- Contexto de entrada de hasta 2.048 pasos (seis semanas de medias horas).
- Especialización en generación eléctrica total de la red de Gran Bretaña en MW.
- Inferencia en CPU o GPU mediante la librería chronos-forecasting (`BaseChronosPipeline`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agentes; es un modelo puramente numérico de forecasting.

## Casos de uso

- Predicción day-ahead de generación total: introducir las últimas 2.048 medias horas de generación en MW y obtener los cuantiles 0,1/0,5/0,9 para las 48 medias horas siguientes, útil como línea base en sistemas de planificación operativa.
- Evaluación de modelos de forecasting: servir como referencia ajustada al dominio para comparar frente a Chronos-2, TimesFM 2.5 o métodos naive en estudios de series energéticas.
- Docencia y tutoriales: el propio autor lo plantea como modelo de enseñanza de la serie hug-and-tune para demostrar que un fine-tuning breve sobre 47 M de parámetros supera a modelos de mayor tamaño en una tarea específica.
- Prototipado de sistemas de alarmas: los intervalos del 10 % al 90 % permiten marcar días con alta incertidumbre en la generación prevista y priorizar revisión humana.
- Investigación sobre cuantiles y calibración: permite analizar la cobertura empírica de los intervalos (71,7 % frente al 80 % nominal) y estudiar técnicas de recalibración.
- Integración en pipelines de datos energéticos: como componente de un flujo que ingiere datos NESO, genera predicciones y las compara con la observación real para monitorizar deriva del modelo.
- Benchmarking reproducible: el conjunto de evaluación de 442 días (2025-01-01 a 2026-03-18) y las métricas MASE y WQL documentadas facilitan reproducir comparativas entre librerías de forecasting.

## Benchmarks y rendimiento

Evaluación sobre 442 días de pronóstico (2025-01-01 a 2026-03-18), con predicción realizada cada día a medianoche UTC. MASE = error absoluto medio del pronóstico mediano dividido por el error en contexto de "igual que ayer" (menor es mejor). WQL = pérdida cuantil ponderada sobre los nueve cuantiles. Cobertura 80 % = proporción de medias horas dentro del percentil 10–90.

| Modelo | MASE | IC 95 % | WQL | Cobertura 80 % |
|---|---|---|---|---|
| Chronos-Bolt Small ajustado (este modelo) | 0,585 | 0,556 a 0,617 | 0,0283 | 71,7 % |
| Chronos-2, contexto 8.192 | 0,604 | 0,573 a 0,637 | 0,0290 | 79,7 % |
| Chronos-2 | 0,604 | 0,572 a 0,637 | 0,0291 | 77,3 % |
| TimesFM 2.5, contexto 8.192 | 0,640 | 0,607 a 0,674 | 0,0307 | 73,2 % |
| TimesFM 2.5 | 0,646 | 0,612 a 0,680 | 0,0311 | 71,7 % |
| Chronos-Bolt Base | 0,671 | 0,637 a 0,706 | 0,0328 | 66,8 % |
| Chronos-Bolt Small (punto de partida) | 0,688 | 0,653 a 0,725 | 0,0341 | 61,4 % |
| Chronos-Bolt Mini | 0,689 | 0,656 a 0,724 | 0,0337 | 66,6 % |
| Chronos-Bolt Tiny | 0,723 | 0,688 a 0,759 | 0,0355 | 64,1 % |
| Naive estacional semanal | 1,005 | 0,949 a 1,067 | 0,0616 | 0,0 % |
| Naive estacional diario | 1,020 | 0,965 a 1,076 | 0,0627 | 0,0 % |

Diferencias reportadas por el autor:

- Frente al mejor modelo del Hub evaluado (Chronos-2 con contexto 8.192): MASE inferior en -0,0186 (IC 95 % -0,0356 a -0,0016).
- Frente a su punto de partida (Chronos-Bolt Small): MASE inferior en -0,1031 (IC 95 % -0,1289 a -0,0771).
- Frente a Chronos-2 con contexto 8.192 en WQL: diferencia no clara (-0,0007, IC 95 % -0,0015 a +0,0001).
- Moirai no se evaluó porque su librería (uni2ts) no se instala junto al resto en el cuaderno.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 47,7 M de parámetros en safetensors, con pesos en punto flotante ocupa alrededor de 190 MB; puede ejecutarse sin GPU.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM es suficiente; el autor validó el entrenamiento en una NVIDIA L4.
- GPU de consumo: cabe holgadamente en prácticamente cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) y también en CPU, como muestra el ejemplo de uso con `device_map="cpu"`.
- Opciones de despliegue: la librería chronos-forecasting (`BaseChronosPipeline.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el dato indicativo es que el entrenamiento de 3000 pasos tardó 11 minutos en una NVIDIA L4, lo que sugiere inferencia en milisegundos por ventana en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MASE (misma eval.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronos-Bolt Small ajustado GB | 47,7 M | 2.048 pasos | 0,585 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Chronos-2 | no disponible | 8.192 pasos (config.) | 0,604 | no disponible en la info | Hugging Face |
| TimesFM 2.5 | no disponible | 8.192 pasos (config.) | 0,640 | no disponible en la info | Hugging Face |
| Chronos-Bolt Small (base) | 47,7 M | 2.048 pasos | 0,688 | Apache 2.0 | Hugging Face (amazon/chronos-bolt-small) |
| Chronos-Bolt Base | no disponible | 2.048 pasos | 0,671 | no disponible en la info | Hugging Face |
| Naive estacional semanal | no aplica | no aplica | 1,005 | no aplica | línea base sin modelo |

La comparativa se limita a los modelos ejecutados en la evaluación del autor. Moirai no se incluyó por incompatibilidad de dependencias.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo didáctico: solo usa totales nacionales y la historia de la propia serie. Los pronósticos reales de red incorporan también predicciones meteorológicas y paradas planificadas, que este modelo no contempla.
- Cobertura empírica de los intervalos del 10–90 %: 71,7 % frente al 80 % nominal, por lo que los intervalos son más estrechos de lo que indica su etiqueta y están mal calibrados.
- Horizonte fijo de 48 pasos (un día); no se documenta soporte para horizontes más largos ni para resolución distinta de la media hora.
- Entrenado únicamente con datos de Gran Bretaña hasta el 30 de junio de 2024; no hay evidencia de generalización a otras redes eléctricas ni de robustez frente a cambios de régimen tras esa fecha.
- No es un modelo de propósito general: no genera texto, código ni realiza razonamiento o tool calling.
- Sesgos conocidos: no se documentan en la información disponible; la evaluación se restringe a una única serie (generación total) y a un período concreto.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo equivalente es una calibración deficiente de cuantiles y predicciones fuera de rango ante anomalías no vistas en entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero los datos de NESO tienen licencia ODC-By; no se especifican restricciones adicionales.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema mínimo y poca validación externa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/StatsGary/chronos-bolt-small-gb-electricity
- Dataset de entrenamiento: https://huggingface.co/datasets/Rif-SQL/uk-electricity-generation-mix-2019-2026
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small
- Serie hug-and-tune (cuaderno 29): https://github.com/StatsGary/hug-and-tune
- Paper Chronos (Ansari et al., 2024): no disponible enlace en la información proporcionada
