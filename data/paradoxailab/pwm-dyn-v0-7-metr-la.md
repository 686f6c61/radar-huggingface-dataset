# paradoxailab/pwm-dyn-v0.7-metr-la

## Resumen

PWM-Dyn v0.7 (variante METR-LA) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab, integrado en su serie Paradox World Model (modelo 17 de 56 publicados). Su tarea concreta es predecir los siguientes 12 pasos de tráfico en la red de detectores de bucle de las autopistas de Los Ángeles (METR-LA, 207 sensores), con especial énfasis en escenarios de caída o avería de sensores.

El modelo es extremadamente compacto: 321.828 parámetros, lo que lo sitúa en la categoría de modelos ligeros entrenables y desplegables en CPU. Se distribuye como un único checkpoint PyTorch de 1,3 MB bajo licencia Apache-2.0. Su relevancia radica en el enfoque de robustez ante outages: la versión v0.7 incorpora entrenamiento específico con caídas reales de sensores, reduciendo el error en escenarios reales de avería entre un 11 % y un 22 % respecto a v0.6, con un coste de solo 0,4–1,8 % en condiciones limpias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; código en repositorio GitHub del autor) |
| Parametros totales | 321.828 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción: 12 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (serie temporal numérica) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (.pt, state dict) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un modelo de forecasting espacio-temporal para tráfico y que el código de arquitectura reside en el repositorio GitHub del autor. El checkpoint incluye la configuración de entrenamiento en `ck['cfg']` y un diccionario `ck['meta']` con nombre, tarea, datos, parámetros, resultado y run de origen. Dado el tamaño (321.828 parámetros), se trata de un modelo muy ligero, probablemente basado en capas convolucionales o recurrentes sobre el grafo de sensores, aunque la arquitectura exacta no está disponible en la información proporcionada.

Los datos de entrenamiento son METR-LA (207 sensores de bucle en autopistas de Los Ángeles). El entrenamiento se realizó el 2026-11-04 en un notebook de Kaggle (versión 365414722, commit b0f6a08). La innovación de la versión v0.7 es la inclusión de un "fallback base" y entrenamiento con outages reales, lo que mejora la robustez ante sensores caídos. No se especifica el número de tokens ni si hubo RLHF/DPO (no aplica en este tipo de modelo). Los datos de entrenamiento no se incluyen; sus fuentes y términos están en DATA_SOURCES.md del repositorio.

## Capacidades

- Predicción de los siguientes 12 pasos de tráfico en la red METR-LA (207 sensores).
- Forecasting espacio-temporal sobre grafos de sensores.
- Robustez ante caídas o averías de sensores (outages reales), con entrenamiento específico para ello.
- Evaluación en ParadoxBench-1.2, con métrica MAE en condiciones limpias y en Track G (outages reales).
- No soporta generación de texto, código, visión, audio ni tool calling: es un modelo numérico de series temporales.
- No dispone de capacidades multilingües ni de agentes.

## Casos de uso

- Predicción de tráfico en autopistas con sensores averiados: el modelo está entrenado específicamente para mantener precisión cuando algunos de los 207 sensores de METR-LA dejan de reportar, reduciendo el MAE en outages reales un 11–22 % frente a la versión anterior.
- Sistemas de gestión de tráfico en tiempo real: integrado en un pipeline que recibe lecturas de los sensores cada 5 minutos y emite predicciones a 12 pasos (aproximadamente 1 hora) para alimentar paneles de control y sistemas de señalización.
- Detección temprana de congestión: al predecir los próximos 12 pasos, permite activar alertas antes de que se forme un atasco, con un modelo de 1,3 MB desplegable en el edge.
- Planificación de rutas dinámica: los servicios de navegación pueden consultar las predicciones para recalcular rutas evitando tramos con congestión prevista.
- Investigación en forecasting espacio-temporal: el checkpoint incluye `results` con todos los resultados registrados y logs del run, útil como baseline reproducible en ParadoxBench-1.2.
- Simulación de escenarios de fallo de infraestructura: permite evaluar cómo se degrada la predicción bajo distintos patrones de outage, gracias al entrenamiento específico con caídas reales.
- Despliegue en entornos con recursos limitados: con 321.828 parámetros y 1,3 MB de pesos, cabe en CPU y en dispositivos edge sin GPU.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ParadoxBench-1.2 test (clean) | MAE | 2.918 |
| ParadoxBench-1.2 Track G (outages reales) | MAE | 3.147 |

Los resultados corresponden a un ensemble de 3 semillas; el archivo publicado es la semilla 200. La model card indica que v0.7 mejora el error en outages reales entre un 11 % y un 22 % frente a v0.6 en cinco redes, con un coste de 0,4–1,8 % en condiciones limpias. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB (321.828 parámetros, checkpoint de 1,3 MB); cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU y dispositivos edge.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `hf_hub_download`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.7 METR-LA | 321.828 | 12 pasos | MAE 2.918 clean / 3.147 outages | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.7 PEMSD7 (modelo #16) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.7 PEMS-BAY (modelo #18) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

Las alternativas de la misma serie (PEMSD7, PEMS-BAY) están referenciadas en la model card como modelos previo y siguiente de la serie, pero no se dispone de sus especificaciones ni resultados en la información proporcionada. No se han identificado otros modelos comparables externos en la información disponible.

## Limitaciones y advertencias

- Modelo específico para METR-LA (207 sensores de autopistas de Los Ángeles); no es transferible sin reentrenamiento a otras redes o dominios.
- Horizonte de predicción limitado a 12 pasos; no se especifica la resolución temporal exacta en la información disponible.
- El error en outages reales (MAE 3.147) es un 7,8 % superior al de condiciones limpias (MAE 2.918), por lo que la degradación persiste aunque se haya reducido.
- Los resultados publicados corresponden a un ensemble de 3 semillas; el archivo individual (semilla 200) puede tener un rendimiento ligeramente distinto al reportado.
- No se incluyen los datos de entrenamiento; las fuentes y términos están en DATA_SOURCES.md del repositorio.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos de los datos de METR-LA en DATA_SOURCES.md.
- No dispone de benchmarks externos publicados fuera de ParadoxBench-1.2, lo que limita la comparación con modelos de terceros.
- Al ser un modelo numérico de series temporales, no aplican sesgos lingüísticos ni riesgo de alucinación en el sentido habitual; el riesgo principal es el error de predicción bajo distribuciones de tráfico no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.7-metr-la
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- README v0.7 realworld: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.7-realworld/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#16 PEMSD7): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems07
- Modelo siguiente (#18 PEMS-BAY): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems-bay
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
