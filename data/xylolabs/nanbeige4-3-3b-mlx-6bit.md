# Xylolabs/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es una cuantización de 6 bits del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la librería MLX en hardware Apple Silicon. El modelo base, desarrollado por Nanbeige, es un modelo compacto orientado a tareas agénticas construido sobre Nanbeige4.2-3B, con una arquitectura de transformer con bucles (Looped Transformer) y aproximadamente 3.000 millones de parámetros no de embedding. Está diseñado para cubrir programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento, compitiendo con modelos de mayor tamaño.

La relevancia de esta variante concreta reside en su empaquetado: Xylolabs aplica una cuantización de 6 bits mediante el método OBS (Optimal Brain Surgeon) y convierte los pesos al formato MLX, lo que permite ejecutar el modelo en Macs con memoria unificada mediante `mlx-lm`. El resultado es un único archivo safetensors de 3,39 GB con 6,5 bits por peso, que degrada la fidelidad respecto a BF16 de forma moderada: una divergencia KL media de 0,023 y una coincidencia top-1 media en torno al 94,7% según las mediciones del autor de la cuantización.

El modelo base se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Esta ficha describe tanto las características del modelo base como las particularidades de esta cuantización MLX, incluyendo sus métricas de precisión publicadas y sus requisitos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (Looped Transformer), basado en Nanbeige4.2-3B |
| Parametros totales | 3B parámetros no de embedding (según model card del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX, método OBS); existen variantes del mismo autor en 8 bits, 4 bits, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); un único archivo `model.safetensors` de 3.387.841.448 bytes |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de Looped Transformer, una variante que reutiliza bloques de cómputo en varias pasadas para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Según la model card, parte de Nanbeige4.2-3B y se entrena con una combinación de SFT y RL, introduciendo entre ambas fases una etapa de On-Policy Distillation (OPD) a partir del modelo mayor Nanbeige4.3-33B. Esta destilación combina alineación densa a nivel de token con ponderación de recompensa a nivel de respuesta, y concentra la curación de datos en turnos críticos y propensos a error donde el profesor rinde bien y el estudiante aún falla.

La model card menciona además un modo "Non-Thinking" para flujos de trabajo locales con baja latencia, aunque no se detalla su funcionamiento interno. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del proceso de RLHF/DPO más allá de la mención genérica a RL.

La cuantización de Xylolabs aplica el método OBS sobre los pesos del modelo base (revisión 3c941ac5, byte-idéntica a e46ac262) y los convierte al formato MLX. Las mediciones de fidelidad se realizaron en una NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) comparando contra BF16 en WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto y razonamiento general, con un modo rápido "Non-Thinking" para respuestas de baja latencia.
- Programación y generación de código, uno de los ejes declarados del modelo base.
- Uso de herramientas (tool use / function calling), orientado a entornos agénticos.
- Tareas de trabajo de oficina profesional (documentos, hojas de cálculo, presentaciones según la categorización de la model card).
- Investigación profunda (deep research) y razonamiento multi-paso.
- Generalización entre distintos "agent harnesses" según la model card.
- Capacidades multilingües: no especificadas en la información disponible.
- Visión y audio: no disponibles según la información proporcionada.

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en editores o terminales en un Mac para autocompletado y generación de funciones, aprovechando su orientación a programación y su reducido tamaño de 3,39 GB que cabe en memoria unificada de equipos de consumo.
- Automatización de tareas de oficina: generación y edición de documentos, resúmenes de correos y borradores de informes, apoyándose en su entrenamiento específico en trabajo de oficina profesional.
- Agentes con uso de herramientas: construcción de pipelines que invocan APIs, consultan bases de datos o ejecutan comandos mediante function calling, con el modelo como planificador de pasos intermedios.
- Investigación asistida: resumen y síntesis de fuentes múltiples en flujos de deep research, donde el modelo puede encadenar búsquedas y consolidar resultados.
- Prototipado rápido en Apple Silicon: gracias a `mlx-lm`, un desarrollador puede desplegar el modelo con un único comando y validar ideas sin infraestructura GPU dedicada.
- Educación y tutoría técnica: explicación de conceptos de programación y matemáticas en conversaciones multi-turno, con la ventaja de ejecución local y privacidad de datos.
- Procesamiento por lotes de bajo coste: clasificación, extracción y reescritura de textos en volúmenes moderados sobre hardware de consumo, donde la latencia del modo Non-Thinking es aceptable.

## Benchmarks y rendimiento

La model card de la cuantización proporciona métricas de fidelidad frente a BF16, no benchmarks de capacidad del modelo base. Se reproducen a continuación:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8 bits | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6 bits | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4 bits | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

La model card del modelo base menciona que supera a todas las baselines de hasta 4B en 41 benchmarks y lidera globalmente frente a modelos de 9B y 15B, pero no se incluyen en la información disponible los resultados numéricos desglosados de dichos benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de pesos ocupa 3,39 GB; en la práctica se necesita algo más de memoria unificada para el contexto y el runtime de MLX (orientativamente 5-6 GB para secuencias moderadas, estimación no confirmada por el autor).
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el autor midió la fidelidad en una NVIDIA H200 con MLX CUDA, lo que indica compatibilidad con CUDA vía MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; en GPUs NVIDIA de consumo requeriría el soporte MLX CUDA.
- Opciones de despliegue: `mlx-lm` es la vía principal (`pip install mlx-lm` y `mlx_lm.generate`). Para otros entornos existen las variantes GGUF (compatible con llama.cpp y Ollama) y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (MLX 6 bits, esta ficha) | 3B no de embedding | no disponible | Apache 2.0 | Hugging Face, MLX | Cuantización OBS de 6 bits, 3,39 GB, KL medio 0,023 |
| Nanbeige4.3-3B (MLX 8 bits) | 3B no de embedding | no disponible | Apache 2.0 | Hugging Face, MLX | Mayor fidelidad (KL medio 0,0059) a cambio de 4,40 GB |
| Nanbeige4.3-3B (MLX 4 bits) | 3B no de embedding | no disponible | Apache 2.0 | Hugging Face, MLX | Menor tamaño (2,49 GB) con degradación notable (KL medio 0,163) |
| Nanbeige4.3-33B | 33B (aproximado) | no disponible | no disponible | Hugging Face | Modelo profesor usado en la destilación OPD; mucho mayor |

No se dispone de datos numéricos de benchmarks del modelo base frente a alternativas de otros fabricantes en la información proporcionada, por lo que la comparación de rendimiento con modelos de la competencia queda como no disponible.

## Limitaciones y advertencias

- La cuantización de 6 bits introduce degradación medible: KL medio de 0,023 y coincidencia top-1 media de aproximadamente 94,7% frente a BF16, con pérdida algo mayor en texto reservado (93,68% top-1) que en chat (96,18%).
- Riesgo de alucinación inherente a modelos de 3B; no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados no especificados; el rendimiento fuera de los idiomas de entrenamiento (no detallados) es incierto.
- Longitud de contexto no disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio por si añaden condiciones sobre la redistribución de la cuantización.
- El modelo está empaquetado para MLX; fuera de Apple Silicon o MLX CUDA requiere recurrir a las variantes GGUF o NVFP4 del mismo autor.
- El recuento de parámetros indicado en Hugging Face figura como no verificado; el dato de 3B procede de la model card del modelo base.
- No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) desglosados en la información disponible.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización Nanbeige en GitHub: https://github.com/Nanbeige/
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
