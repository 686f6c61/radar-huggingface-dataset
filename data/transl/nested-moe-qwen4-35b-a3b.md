# Transl/Nested-MoE-Qwen4-35B-A3B

## Resumen

Nested-MoE-Qwen4-35B-A3B es un modelo derivado del Qwen4-35B-A3B de Alibaba, desarrollado por el autor Transl, que introduce una técnica de destilación y poda de expertos orientada a crear una familia de modelos con distintos presupuestos de memoria a partir de un único checkpoint MoE preentrenado. El modelo mantiene la arquitectura transformer con mezcla de expertos del Qwen4-35B-A3B original y su capacidad multimodal (entrada de imagen y texto), pero permite exportar checkpoints con entre 16 y 256 expertos por capa sin reentrenar, activando siempre 8 expertos por token.

El modelo se ha destilado sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos). Con 128 de 256 expertos por capa, los pesos ocupan 74,22 GiB y el modelo obtiene una media de 74,66 en nueve benchmarks, lo que supone el 97,3 % de la media del profesor congelado (76,73). La relevancia actual reside en que permite desplegar variantes del modelo con diferentes huellas de memoria (desde 47,96 GiB hasta 104,24 GiB) sin necesidad de reentrenar, lo que facilita la adaptación a distintos presupuestos de GPU.

Los pesos en el Hub suman 55.964.637.075 parámetros totales según los metadatos y el repositorio ocupa 111,9 GB. La licencia es Apache 2.0 y el formato de pesos es safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) anidada, multimodal (entrada de imagen y texto) |
| Parámetros totales | 55.964.637.075 (según metadatos del Hub) |
| Parámetros activos | No disponible (la model card indica que cada token activa 8 expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio utiliza safetensors; la model card menciona exportación variable de expertos, sin detallar cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B, un transformer con mezcla de expertos de tipo Qwen4 (tag `qwen4_moe`). La innovación de Nested-MoE consiste en ordenar los expertos dentro de cada capa y destilar conjuntamente dos tamaños muestreados por paso durante 125 pasos, de modo que las exportaciones más pequeñas conservan los primeros expertos de cada capa según su ranking. Este procedimiento permite exportar cualquier número entero de expertos por capa entre 16 y 256 sin volver a entrenar, manteniendo 8 expertos activos por token en todas las variantes.

El entrenamiento consistió en destilar al Qwen4-35B-A3B original sobre 16.000 pares imagen-pregunta durante aproximadamente una época. La model card no detalla la composición del dataset, el número total de tokens ni si se aplicaron técnicas de RLHF o DPO. Además de los ocho tamaños muestreados durante el entrenamiento, se evaluaron siete tamaños intermedios (como 64, 80 y 96 expertos) que no se habían visto durante el entrenamiento; cada uno quedó entre las puntuaciones de los tamaños vecinos muestreados (por ejemplo, 64, 80 y 96 expertos puntuaron 63,04, 66,20 y 69,68).

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de imagen y texto (pipeline `image-text-to-text`), con preguntas sobre imágenes como gráficos.
- Mezcla de expertos con presupuesto variable: exportación de 16 a 256 expertos por capa sin reentrenamiento, con 8 expertos activos por token.
- Capacidades multilingües: no disponibles (los idiomas no están especificados en la información).
- Razonamiento y matemáticas: no hay datos específicos de estas capacidades publicados.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad especial: exportación dinámica de checkpoints con distintos presupuestos de memoria; la model card menciona una tabla de n-gramas de 38,15 GiB que se puede leer mediante memory mapping en CPU.

## Casos de uso

- Despliegue multimodal en un presupuesto limitado de VRAM: exportar el checkpoint con 64 expertos (59,21 GiB) o 48 expertos (55,46 GiB) permite servir un modelo multimodal en GPUs de 80 GB o en configuraciones con memoria justa, reduciendo el tamaño de pesos de los 104,24 GiB originales.
- Sistema de preguntas y respuestas sobre imágenes y gráficos: el modelo está destilado específicamente sobre pares imagen-pregunta y puede usarse, por ejemplo, para responder preguntas sobre gráficos de barras, como el ejemplo de la model card que pregunta por la barra más alta.
- Selección de presupuesto según el coste: en una red de servicios con distintas GPUs, se pueden exportar distintos tamaños (16, 32, 64, 96, 128 expertos) para enrutar cargas según el presupuesto y la precisión requerida.
- Evaluación offline en CPU: la model card propone ejecutar el modelo en CPU con memory mapping de la tabla de n-gramas de 38,15 GiB, útil para validación en entornos sin GPU.
- Investigación sobre familias de modelos MoE: el método permite estudiar el compromiso entre tamaño de pesos y rendimiento (por ejemplo, 128 expertos retienen el 97,3 % de la media del profesor con el 71 % del tamaño original).
- Doblaje y compresión de checkpoints existentes: reutilizar una exportación descargada para producir una más pequeña (por ejemplo, de 80 a 40 expertos) sin volver a descargar los pesos originales.

## Benchmarks y rendimiento

La model card proporciona la media no ponderada de nueve benchmarks (escala 0-100) para diferentes presupuestos de expertos, pero no detalla los nombres ni los resultados individuales de cada benchmark. Los datos disponibles son:

| Expertos por capa | Pesos (GiB) | Media de nueve benchmarks | Muestreado en entrenamiento |
|---:|---:|---:|:---:|
| 16 | 47,96 | 43,08 | Sí |
| 24 | 49,83 | 49,54 | No |
| 32 | 51,71 | 54,02 | Sí |
| 40 | 53,58 | 56,24 | No |
| 48 | 55,46 | 58,76 | Sí |
| 56 | 57,34 | 60,59 | No |
| 64 | 59,21 | 63,04 | Sí |
| 80 | 62,97 | 66,20 | No |
| 96 | 66,72 | 69,68 | Sí |
| 112 | 70,47 | 73,34 | No |
| 128 | 74,22 | 74,66 | Sí |
| 160 | 81,73 | 75,70 | No |
| 192 | 89,23 | 77,56 | Sí |
| 224 | 96,74 | 77,74 | No |
| 256 | 104,24 | 78,01 | Sí |

El profesor congelado (Qwen4-35B-A3B original) obtiene una media de 76,73 en esos nueve benchmarks; la exportación de 128 expertos retiene el 97,3 %. Los resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) no se detallan en la información proporcionada: "No se han publicado resultados de benchmarks individuales en la información disponible."

## Requisitos de hardware

- VRAM estimada para inferencia: varía según el presupuesto de expertos exportado: 47,96 GiB (16 expertos) hasta 104,24 GiB (256 expertos). Para 128 expertos, 74,22 GiB; para 80 expertos, 62,97 GiB.
- GPU recomendadas: no se especifican en la información; por tamaño de pesos, caben en GPUs de 80 GB con presupuestos de hasta 96-128 expertos, y en configuraciones multi-GPU para presupuestos mayores.
- Cabe en GPU de consumo: no disponible (los tamaños de pesos inferiores, 47,96 GiB, superan la memoria típica de GPUs de consumo individuales; no se indica soporte de cuantización para reducir más).
- Opciones de despliegue: la model card propone la herramienta propia `nmoe` (comandos `plan`, `download`, `verify`, `run`, `export`) con instalación vía `pip install '.[hub,infer,vision]'`, soporte de inferencia en CPU con `--mmap-ngram` y memory mapping de la tabla de n-gramas de 38,15 GiB. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Espacio en disco: el repositorio ocupa 111,9 GB; una exportación concreta requiere espacio para los pesos exportados más hasta 4,56 GiB de un shard temporal, además de metadatos y cachés.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Media benchmarks (nueve) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Nested-MoE-Qwen4-35B-A3B (128 expertos) | 55.964.637.075 (metadatos Hub) | No disponible | 74,66 | Apache 2.0 | Hugging Face (66 descargas, 1 like) |
| Qwen4-35B-A3B (profesor) | No disponible | No disponible | 76,73 | No disponible | Hugging Face (referenciado como base) |
| Nested-MoE-Qwen4-35B-A3B (80 expertos) | No disponible | No disponible | 66,20 | Apache 2.0 | Exportación local con `nmoe` |

No se dispone de datos de otros modelos de la misma categoría (MoE multimodal) en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- La precisión puede caer en tamaños de exportación pequeños: la model card recomienda probar la exportación en las tareas propias antes de desplegarla.
- Los benchmarks individuales no están detallados; solo se publica la media de nueve benchmarks, por lo que no se puede evaluar el rendimiento por tarea concreta.
- El modelo se destila sobre 16.000 pares imagen-pregunta en 125 pasos; la cobertura y composición del dataset de destilación no se detallan, lo que limita la evaluación de sesgos y dominios.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Riesgo de alucinación: no hay datos específicos publicados; como todo modelo generativo, existe riesgo, pero no se cuantifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; la model card menciona un archivo NOTICE sobre la importación opcional de XGrammar en el tokenizador.
- El despliegue requiere herramientas propias (`nmoe`), con una tabla de n-gramas de 38,15 GiB adicional que conviene tener en cuenta al planificar memoria y almacenamiento.
- No se especifican los requisitos de GPU ni la latencia, por lo que hay que validar el rendimiento en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper: https://arxiv.org/abs/2612.37744
- Repositorio de código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Documentación de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Documentación de métodos: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Documentación de entrenamiento: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Documentación de memoria: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados CSV de presupuestos: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
