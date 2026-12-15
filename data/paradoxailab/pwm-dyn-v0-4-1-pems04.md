# paradoxailab/pwm-dyn-v0.4.1-pems04

## Resumen

PWM-Dyn v0.4.1 (variante PEMS04) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab como parte de su serie Paradox World Model (modelo 6 de 56 publicados). Su tarea concreta es predecir los siguientes 12 pasos de flujo de tráfico a partir de datos de sensores, entrenado específicamente sobre el conjunto PEMS04 (Caltrans PeMS Distrito 4, área de la bahía de San Francisco; 307 sensores, enero-febrero de 2018).

Se trata de un modelo muy compacto (335.684 parámetros) pensado para forecasting de tráfico a corto plazo en un grafo de sensores fijo. Su relevancia radica en que ofrece un punto de referencia reproducible y de bajo coste computacional para tareas de predicción espacio-temporal, con pesos publicados en formato PyTorch y licencia permisiva Apache-2.0. La versión v0.4.1 introduce una receta de entrenamiento seleccionada sobre la validación de PEMS08 (100 épocas), que según la model card mejora el resultado de Track B PEMS08 de 14,38 a 14,15.

No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto conversacional. Su ámbito es exclusivamente la predicción numérica sobre series de tráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; el código está en el repositorio de GitHub del autor) |
| Parametros totales | 335.684 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de predicción de 12 pasos sobre ventana de entrada no especificada en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, 1.369.279 bytes, SHA-256 `5213ec38...b16a67586`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de forecasting espacio-temporal para tráfico. El código de arquitectura de esta versión se encuentra en el repositorio de GitHub del autor y la configuración de entrenamiento está embebida en el propio checkpoint (`ck['cfg']`). El modelo tiene 335.684 parámetros, lo que indica una red de pequeña escala orientada a un grafo de 307 sensores.

El entrenamiento se realizó el 1 de noviembre de 2026 en un notebook de Kaggle (versión 364348754) sobre el conjunto PEMS04. La receta de entrenamiento de esta versión se seleccionó usando la validación de PEMS08 con 100 épocas. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de forecasting numérico). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio de GitHub.

## Capacidades

- Predicción de los siguientes 12 pasos de flujo de tráfico a partir de datos de sensores espacio-temporales.
- Modelado de dependencias espacio-temporales sobre un grafo de 307 sensores (PEMS04).
- Inferencia numérica de bajo coste: 335.684 parámetros permiten ejecución en CPU.
- Carga mediante `torch.load` con metadatos (`meta`), pesos (`weights`), resultados (`results`) y configuración (`cfg`) incluidos en el checkpoint.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Predicción de congestión a corto plazo: el modelo estima los 12 pasos siguientes de flujo en los 307 sensores de PEMS04, útil para sistemas de gestión de tráfico que necesitan horizontes de 5 a 60 minutos según la granularidad temporal del dataset.
- Alimentación de paneles de movilidad urbana: integrado en un pipeline que ingiere lecturas de sensores y muestra predicciones de flujo para operadores de tráfico.
- Evaluación comparativa de métodos de forecasting: al ser un checkpoint pequeño y reproducible con resultados registrados (MAE 19,02 en ParadoxBench-1 Track A test), sirve como línea base para comparar arquitecturas espacio-temporales.
- Investigación en grafos de sensores: el modelo puede reentrenarse o adaptarse a otros conjuntos con estructura similar (por ejemplo PEMS08, con el que se seleccionó la receta), siempre que se disponga de los datos de origen.
- Prototipado en entornos sin GPU: su tamaño reducido permite experimentar en CPU o en portátiles, lo que facilita la validación de ideas antes de escalar a modelos mayores.
- Docencia y reproducción de experimentos: el checkpoint incluye metadatos, resultados y logs de ejecución, lo que facilita reproducir y auditar el flujo completo de entrenamiento y evaluación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1 Track A (test) | MAE | 19,02 | Ensemble de 3 semillas; este archivo es la semilla 0 |
| Track B PEMS08 | no especificada | 14,15 | Mejora desde 14,38 en v0.4.1 según la model card |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un modelo de forecasting numérico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1.369.279 bytes (aproximadamente 1,3 MB) y el modelo tiene 335.684 parámetros.
- GPU recomendadas: no se requieren GPU; cualquier CPU moderna es suficiente. Cualquier GPU consumer (por ejemplo RTX 4090) ejecutaría la inferencia con holgura.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `hf_hub_download`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.4.1 PEMS04 | 335.684 | Forecasting de tráfico (12 pasos, PEMS04) | no disponible | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.4.1 PEMS08 | no disponible | Forecasting de tráfico (PEMS08) | no disponible | Apache-2.0 | Hugging Face (modelo #05 de la serie) |
| PWM-Dyn v0.6 PEMS08 | no disponible | Forecasting de tráfico (PEMS08) | no disponible | no disponible | Hugging Face (modelo #07 de la serie) |

No se dispone en la información proporcionada de comparativas con modelos externos de la misma categoría (por ejemplo, arquitecturas clásicas de forecasting espacio-temporal como STGCN, Graph WaveNet o DCRNN).

## Limitaciones y advertencias

- Entrenado específicamente sobre PEMS04 (307 sensores, enero-febrero de 2018); su uso fuera de ese conjunto o de esa topología de sensores no está validado.
- El resultado reportado de MAE 19,02 corresponde a un ensemble de 3 semillas; este archivo es únicamente la semilla 0, por lo que el rendimiento individual puede diferir del reportado.
- No es un modelo de lenguaje: no admite prompts en texto ni tiene capacidades conversacionales, de razonamiento o multilingües.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual de modelos generativos, pero sí existe el riesgo de predicciones inexactas en condiciones de tráfico atípicas no representadas en los datos de entrenamiento.
- Los datos de entrenamiento no se distribuyen con el modelo; es necesario consultar `DATA_SOURCES.md` para conocer sus fuentes y términos de uso.
- La arquitectura no está descrita en la model card; para reproducirla hay que acudir al repositorio de GitHub del autor.
- Licencia Apache-2.0: permite uso comercial con atribución, pero conviene revisar los términos de los datos de origen (Caltrans PeMS) antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.4.1-pems04
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- ParadoxBench v0.4: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.4-paradoxbench/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#05): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4.1-pems08
- Modelo siguiente (#07): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems08
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
