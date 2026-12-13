# robrrrrt/flint-oQ2h-tf32

## Resumen

flint-oQ2h-tf32 es una cuantización mixta de precisión del modelo RecursiveSI/flint, publicada por el usuario robrrrrt mediante la herramienta oQ de oMLX (v0.8.6rc1). Se trata de un checkpoint de tipo Mixture of Experts con aproximadamente 39.785 miles de millones de parámetros lógicos, comprimido a una media efectiva de 2.785 bits por peso, lo que reduce el almacenamiento a 13.9 GB. El objetivo es hacer viable la inferencia de un modelo de gran tamaño en hardware de consumo, particularmente en equipos Apple Silicon mediante MLX.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización avanzada (trellis-coded oQh v2 combinada con capas afines de 8 bits) que va más allá de las cuantizaciones uniformes habituales de 4 u 8 bits. Por otro, el propio autor marca este checkpoint como beta y superseded: existe una versión posterior (robrrrrt/flint-oQ2h) construida con matmuls fp32 completos y probada en Apple silicon. Este repositorio se conserva únicamente como referencia y comparación.

El modelo base, RecursiveSI/flint, es de tipo texto y conversacional, con una longitud de contexto nativa de 256K tokens según la model card. La licencia es Apache 2.0. No se dispone de información sobre los idiomas soportados ni sobre resultados de benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, según estructura de pesos del checkpoint (expertos enrutados, expertos compartidos, atención) |
| Parametros totales | 39.785B (pesos lógicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (límite del modelo); en la práctica limitado por memoria del dispositivo |
| Tipos de cuantizacion | oQh v2 trellis 2-bit, 2.5-bit y 3-bit; affine 8-bit grupo 128 y grupo 64; BF16 en una fracción mínima |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere build de oMLX que lea oQh v2 |
| Bits efectivos por peso | 2.785 (media del checkpoint) |
| Tamano del repositorio | 13.9 GB (12.900 GiB de tensores) |
| Calibración | 128 muestras de 512 tokens |
| Hardware de cuantización | NVIDIA H200 (140 GiB), CUDA, MLX 0.32.5.dev |
| Modelo base | RecursiveSI/flint (revisión 2a247be0c0aec895ccb0ac7ca92229ec6df37288), bfloat16 |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento desde cero. La arquitectura subyacente es un transformer con mezcla de expertos: el desglose de almacenamiento muestra expertos enrutados (85% del peso), atención, expertos compartidos y otras capas (10.2%), y embeddings más cabeza de salida (4.7%). La distribución de bits es deliberadamente no uniforme: el 28.3% de los pesos lógicos se guarda a 2.03 bits efectivos, el 46.6% a 2.53 bits, el 20.2% a 3.03 bits, y un 4.8% restante se mantiene en affine 8-bit y BF16 para preservar capas sensibles. Los expertos enrutados usan el formato oQh v2 con códigos trellis, signos de rotación y escalas por fila.

El proceso de cuantización se ejecutó en Linux con CUDA (no en Mac), usando el convertidor standalone de oMLX sobre el commit d2e1db5c de la rama feat/standalone-cuda-oqh. Los matmuls de float32 se calcularon con TF32 activado, lo que motivó la publicación posterior con MLX_ENABLE_TF32=0. La construcción se interrumpió al 92% por un desbordamiento de segmented_mm en la capa 46, experto 36, y se reanudó con un parche que recalcula únicamente las matrices de Gram no finitas. No se incluye la cabeza MTP ni torres no textuales. No hay información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y continuaciones de formato largo, heredadas del modelo base RecursiveSI/flint.
- Razonamiento multi-turno con ventanas de hasta 256K tokens, sujeto a la memoria disponible.
- Procesamiento exclusivamente de texto: las torres no textuales fueron descartadas en esta build.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.
- Visión y audio: no soportados.

## Casos de uso

- Asistente conversacional de contexto largo en Mac: con 36 GB o más de memoria unificada, el modelo puede mantener conversaciones de hasta 256K tokens, útil para revisar documentación extensa o hilos de soporte completos sin truncar.
- Análisis de documentos técnicos en local: la ventana de 256K permite cargar manuales, especificaciones o bases de código medianas y hacer preguntas sobre ellos en un equipo Apple Silicon de gama alta.
- Prototipado de agentes de texto en estación de trabajo: al ejecutarse con MLX en macOS, sirve para experimentar con pipelines de razonamiento multi-paso antes de migrar a infraestructura mayor.
- Investigación sobre cuantización extrema: el checkpoint es un caso de estudio de cómo distribuir bits entre expertos enrutados y capas densas, útil para quienes diseñan esquemas de compresión MoE.
- Comparación de precisión TF32 frente a fp32: al existir la versión sucesora con MLX_ENABLE_TF32=0, permite medir el impacto de la precisión de matmul en la calidad de salida.
- Generación de texto por lotes en hardware modesto: con 24 GB de memoria unificada y contexto reducido a 23K tokens, puede usarse para tareas de resumen o clasificación de textos cortos en local.
- Reproducción de builds de cuantización CUDA: los 16 commits documentados y el registro de reanudación sirven como referencia para ingenieros que construyan sus propios checkpoints oQh.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "No quality benchmarks yet".

## Requisitos de hardware

- VRAM o memoria unificada: 13.9 GB de pesos, contabilizados a 1.05× por oMLX (unos 14.6 GB efectivos). Caché KV de aproximadamente 3.5 GiB por cada 128K tokens en fp16.
- Memoria para contexto completo: 36 GB o más de memoria unificada permiten los 256K tokens completos bajo la guarda de memoria equilibrada de oMLX. Con 24 GB, el límite es de 23K tokens (2/3 del límite de GPU) o 90K (75%).
- GPU recomendadas: Apple Silicon con MLX (M-series con 36 GB o más para contexto completo). La cuantización se generó en una NVIDIA H200, pero la inferencia objetivo es MLX en macOS.
- GPU de consumo: cabe en Mac de 24 GB con contexto reducido; no se documenta soporte para GPUs NVIDIA de consumo en inferencia.
- Opciones de despliegue: exclusivamente oMLX con soporte de lectura oQh v2. Stock mlx-lm y mlx-vlm no pueden cargarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits efectivos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-oQ2h-tf32 | 39.785B lógicos | 256K | 2.785 | Apache 2.0 | MLX con oMLX (beta, superseded) |
| robrrrrt/flint-oQ2h | 39.785B lógicos (presumiblemente) | 256K | no disponible | Apache 2.0 | MLX con oMLX, probado en Apple silicon |
| RecursiveSI/flint (base) | no disponible | 256K | 16 (bf16) | Apache 2.0 | MLX / safetensors estándar |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes ni con modelos de otros autores.

## Limitaciones y advertencias

- Checkpoint superseded: el autor recomienda usar robrrrrt/flint-oQ2h, construido con matmuls fp32 completos y probado en Apple silicon. Este repositorio se mantiene solo como referencia.
- Estado beta: generado con un convertidor CUDA standalone que no forma parte de una release oficial de oMLX; no probado en Apple silicon por el autor.
- Sin benchmarks de calidad: no hay evidencia publicada de la degradación introducida por la cuantización a 2.785 bits medios.
- Compatibilidad restringida: requiere una build de oMLX que lea oQh v2; mlx-lm y mlx-vlm estándar fallan al cargarlo.
- Precisión TF32 en la construcción: los matmuls float32 se calcularon con TF32, lo que puede introducir diferencias numéricas frente a la versión fp32.
- Cabeza MTP excluida y torres no textuales descartadas: no apto para tareas multimodales ni para decodificación especulativa basada en MTP.
- Idiomas no documentados: se desconoce el soporte multilingüe real.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado para este checkpoint.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de benchmarks y el estado beta desaconsejan producción sin evaluación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h-tf32
- Versión sucesora: https://huggingface.co/robrrrrt/flint-oQ2h
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Commit de la build: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1
- Contenedor CUDA helper: https://github.com/jundot/omlx-cuda-helper (referencia sha256:5a07a74f8a39806172d71b151a4739eac4e7e65468c738579dd9d63c6d4815f4)
