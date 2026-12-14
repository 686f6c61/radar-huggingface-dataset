# zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4h-mtp es una cuantización de 4 bits del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario zviratko para su uso con oMLX sobre Apple Silicon. El modelo original, desarrollado por Qwen, es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, 256 expertos (8 activos por token), 40 capas, ventana de contexto de 1 millón de tokens, torre de visión y cabeza de predicción multi-token (MTP). La variante Uncensored, obra de OpenUncensored, elimina los rechazos mediante ablación direccional sobre 78 tensores residuales de las capas 8 a 33.

Esta ficha concreta no es el modelo base, sino una cuantización oQ4h (trellis-coded, calibrada con imatrix y con rotación de Hadamard) que conserva la torre de visión y sustituye la cabeza MTP por la versión actualizada de Qwen de diciembre de 2026 ("1207"). Está pensada para ejecutarse en oMLX 0.8.6 o superior sobre Apple Silicon, con un consumo residente de unos 21,9 GiB gracias al offload de la tabla PLE a SSD.

Su relevancia radica en que permite ejecutar un MoE multimodal de 35B con contexto de 1M en hardware de consumo Apple con una fidelidad respecto al BF16 claramente superior a la de la cuantización oQ4e previa (KL medio de 0,081 frente a valores más altos), manteniendo el mismo uso de memoria. No es cargable con mlx-lm ni mlx-vlm estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa, DeltaNet, torre de visión y cabeza MTP |
| Parametros totales | 35B (según denominación del modelo base; recuento sin verificar) |
| Parametros activos | 3B (8 de 256 expertos) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | oQ4h trellis-coded (t5/t4/t6), affine 4/6/8 bits según tensor; visión en BF16 |
| Idiomas soportados | Inglés (declarado); el calibrado incluye datos multilingües de código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX / oMLX), 35,2 GB en disco |
| Capas | 40 |
| Expertos | 256 totales, 8 activos |
| Memoria residente | 21,9 GiB con offload de PLE a SSD |
| Runtime requerido | oMLX 0.8.6+ con soporte oQh v2 (trellis) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados (8 activos por token) y 3.000 millones de parámetros activos. Incorpora mecanismos de atención dispersa con indexador, proyecciones DeltaNet, expertos compartidos, una tabla de embeddings n-gram por capa (PLE) y una cabeza de predicción multi-token (MTP) para decodificación especulativa. Incluye además una torre de visión que lo habilita como modelo image-text-to-text.

Sobre esa base, OpenUncensored aplicó ablación direccional sobre 78 tensores residuales de las capas 8 a 33 para eliminar los rechazos, dejando el resto de pesos, incluida la cabeza MTP, byte a byte idénticos a los de Qwen. Esta cuantización oQ4h se construyó con un build de desarrollo de oMLX (commit upstream a0d4cc78) sobre un M5 Max de 128 GB, apoyándose en dos GPUs CUDA alquiladas (RTX PRO 6000 y RTX 4090 en Runpod) para la búsqueda trellis, lo que redujo el tiempo de construcción de unas 11 horas estimadas a 2 h 34 min. La calibración imatrix usó el dataset `oqe_code_multilingual` (128 muestras de 512 tokens), cubriendo el 99,96 % de los expertos (31.476 de 31.488). Los expertos enrutados se codificaron en trellis t5 (23 capas) y t4 (17 capas); atención, DeltaNet, indexador, expertos compartidos y PLE en t6; la tabla PLE en affine 4 bits; el `lm_head` en 6 bits; y la cabeza MTP con expertos en 4 bits y resto en 8 bits. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multietapa con modo de pensamiento configurable (`reasoning_effort`).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Generación de código, con calibración específica sobre datos de código multilingüe.
- Razonamiento matemático (evaluado sobre GSM8K en la model card).
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Contexto largo de hasta 1.000.000 de tokens.
- Capacidades multilingües limitadas: el modelo declara inglés, aunque el calibrado incluye muestras en checo y código.
- Comportamiento sin rechazos (uncensored) por ablación direccional, orientado a evitar respuestas evasivas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistencia técnica y atención al cliente con contexto largo: la ventana de 1M tokens permite ingerir manuales, historiales completos y documentación de producto en una sola pasada, manteniendo coherencia multi-turno.
- Análisis de documentos extensos con imágenes: informes escaneados, contratos o papers con figuras pueden procesarse combinando la torre de visión y el contexto de 1M tokens.
- Generación de código en pipelines locales: la calibración sobre `oqe_code_multilingual` y el soporte de contexto largo lo hacen adecuado para autocompletado y refactorización sobre repositorios enteros en un Mac con Apple Silicon.
- Investigación sobre alineación y seguridad: al ser una variante ablacionada, sirve para estudiar el comportamiento de modelos sin rechazos y comparar con la versión original de Qwen.
- Prototipado de agentes multimodales en local: la cabeza MTP acelera la decodificación especulativa, útil en bucles de agente con muchas llamadas cortas.
- Evaluación de cuantizaciones: sirve como referencia para medir el impacto de oQ4h frente a BF16 en tareas de razonamiento y código, dado que la model card publica métricas de KL y precisión.
- Despliegue en estaciones de trabajo Apple de altas prestaciones (M5 Max con 128 GB) para tareas de inferencia que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad respecto al BF16, no benchmarks estándar (MMLU, HumanEval, etc.):

| Metrica | Resultado |
|---|---|
| KL medio (40 prompts, greedy, 200 tokens) | 0,081 |
| KL medio de la variante n-gram en BF16 | 0,020 |
| Memoria residente (oMLX, PLE offload) | 21,9 GiB |
| Tamano en disco | 35,2 GB (PLE 12,8 GB, visión 0,9 GB) |
| Tensores trellis-coded | 302 |
| Cobertura de calibración de expertos | 99,96 % (31.476/31.488) |
| Tiempo de construcción | 2 h 34 min (M5 Max + 2 GPUs CUDA) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 21,9 GiB residentes con offload de PLE a SSD; sin offload, la tabla PLE añade 12,8 GB.
- Hardware objetivo: Apple Silicon, probado en M5 Max con 128 GB. No se garantiza funcionamiento en chips con menos memoria unificada.
- GPU CUDA: no soportadas para inferencia con este formato; solo se usaron para la búsqueda trellis durante la construcción.
- GPU de consumo: no aplicable; el formato oQh requiere oMLX, que no corre en GPUs NVIDIA o AMD convencionales.
- Despliegue: exclusivamente oMLX 0.8.6 o superior con soporte oQh v2 (jundot/omlx#6211). mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Este modelo (oQ4h-mtp) | 35B totales / 3B activos | 1M | oQ4h trellis 4 bits | Apache 2.0 | oMLX 0.8.6+ |
| zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-ngram-mtp | 35B / 3B | 1M | oQ4h con tabla n-gram en BF16 | Apache 2.0 | oMLX 0.8.6+ |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B / 3B | 1M | BF16 | Apache 2.0 | oMLX, mlx |
| orcarouter/Qwen4-35B-A3B-abliterated (oQ6h) | 35B / 3B | 1M | oQ6h | Apache 2.0 | oMLX 0.8.6+ |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | 1M | BF16 | Apache 2.0 | mlx, vLLM, etc. |

La variante n-gram en BF16 ofrece mayor fidelidad (KL 0,020 frente a 0,081) con el mismo consumo de memoria gracias al offload de PLE, a costa de un mayor tamaño en disco. La versión oQ6h del modelo abliterado de orcarouter se midió en las mismas tablas de la model card, pero no se detallan sus cifras en la información disponible.

## Limitaciones y advertencias

- El modelo ha sido ablacionado para eliminar rechazos: puede generar contenido dañino, sesgado o inexacto sin las salvaguardas del modelo original. No es apto para producción sin filtros externos.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización de 4 bits puede incrementarlo ligeramente respecto a BF16 (KL medio de 0,081).
- Idioma declarado únicamente inglés; el rendimiento en castellano no está validado.
- Requiere un runtime específico (oMLX 0.8.6+ con oQh v2); no es portable a vLLM, llama.cpp, TGI ni mlx-lm estándar.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por una variante sin rechazos.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La torre de visión se mantiene en BF16, por lo que no se beneficia de la cuantización y añade 0,9 GB.
- No se dispone de datos de latencia, throughput ni benchmarks estándar que permitan comparar su calidad con modelos de la misma categoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Variante n-gram en BF16: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-ngram-mtp
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo abliterado de orcarouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualización de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request oQh v2: https://github.com/jundot/omlx/pull/6211
- Pull request de helpers CUDA: https://github.com/jundot/omlx/pull/6304
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
