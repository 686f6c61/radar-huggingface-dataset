# TheDrainFlorist/GLM-5.3-Flash-VQ-2.7bpw

## Resumen

GLM-5.3-Flash-VQ-2.7bpw es una compilación cuantizada del modelo multimodal GLM-5.3-Flash de zai-org, publicada por el usuario independiente TheDrainFlorist. Emplea una técnica de cuantización vectorial (VQ) sin datos de calibración que, según el autor, supera a la cuantización afín tradicional con el mismo presupuesto de bytes por debajo de 6 bits. El resultado ocupa 101,9 GiB y está diseñado para ejecutarse en un único Mac con 128 GB de memoria unificada, frente a los 598,5 GiB del modelo base en bf16.

El modelo conserva la arquitectura `glm5_next` (MoE multimodal con torre de visión) y se distribuye en formato MLX con safetensors, pensado exclusivamente para Apple Silicon. La torre de visión completa (347 tensores) permanece en bf16, mientras que atención, embeddings y cabeza de salida se mantienen en 8 bits afines y los expertos MoE se codifican con libros de códigos de 9 y 11 bits.

Es relevante porque demuestra una vía práctica para ejecutar un modelo de 36.550 millones de parámetros con capacidades de imagen-texto en hardware de consumo de gama alta (Mac Studio/Pro con memoria unificada grande), sin necesidad de GPUs de centro de datos. La licencia es MIT, lo que facilita su uso comercial, aunque la compilación depende de una librería concreta (`mlx-vlm`) y de un runtime empaquetado dentro del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next (MoE multimodal con torre de visión) |
| Parametros totales | 36.550.881.086 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización vectorial (VQ) con libros de códigos: expertos MoE a d=4/K=512 (9 bits empaquetados) y ocho capas de expertos a d=4/K=2048 (11 bits); atención, embeddings y cabeza de salida en 8 bits afines; normas, routers y torre de visión en bf16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), runtime `model.py` incluido en el checkpoint |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos (MoE) y capacidad multimodal de imagen a texto, con una torre de visión de 347 tensores que en esta compilación se mantiene íntegramente en bf16. La cuantización se aplica de forma selectiva: los expertos MoE se codifican con cuantización vectorial agrupando pesos en subvectores de dimensión 4 e indexándolos en libros de códigos de 512 entradas (9 bits) o 2048 entradas (11 bits) para ocho capas concretas (20, 27, 29, 31, 33, 34, 35 y 39), elegidas por su efecto medido por capa. Atención, embeddings y cabeza de salida usan cuantización afín de 8 bits; normas y routers permanecen en bf16.

El método VQ, descrito en el paper del autor *Data-Free Vector Quantization Beats Affine Quantization at Matched Bytes Below 6 Bits*, sustituye el redondeo a una rejilla uniforme por índices a libros de códigos ajustados a los propios pesos, lo que según las mediciones mejora la fidelidad al profesor bf16 a igual tamaño. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO. La compilación incluye soporte de decodificación especulativa mediante un cabezal MTP opcional (`mtp-head-q6.safetensors`) que funciona con un fork de exo, aunque con MTP activo el servido es secuencial.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text), con torre de visión en bf16.
- Razonamiento y generación de código, evaluados por el autor con perplejidad sobre corpus de código público.
- Ejecución local en Apple Silicon mediante `mlx-vlm` 0.6.17 sin parches.
- Servido distribuido entre varios Macs mediante Knurlogic (pipeline sobre Thunderbolt).
- Decodificación especulativa opcional con cabezal MTP en el fork de exo (`mtp-stage1`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en un Mac Studio de 128 GB: el modelo puede procesar imágenes y mantener conversaciones en inglés o chino sin salir del equipo, aprovechando que la torre de visión se conserva en bf16 para preservar calidad en la descripción de imágenes.
- Prototipado de aplicaciones de imagen-a-texto en investigación: al caber en memoria unificada de consumo, permite iterar sobre pipelines de visión-lenguaje sin alquilar GPUs de centro de datos.
- Evaluación de técnicas de cuantización: sirve como referencia práctica del método VQ frente a cuantización afín a igual presupuesto de bytes, con métricas KL y perplejidad publicadas por el autor.
- Despliegue distribuido en clústeres de Macs: mediante Knurlogic se puede repartir el modelo entre varias máquinas (por ejemplo, M3 Ultra de 96 GB y M4 Max de 128 GB) conectadas por Thunderbolt para servir inferencia.
- Generación de código asistida en local: el modelo mantiene perplejidad baja en corpus de código (1,6671 en esta compilación), adecuada para autocompletado y revisión en entornos con requisitos de privacidad.
- Experimentación con decodificación especulativa: el cabezal MTP permite probar aceleración de generación en el fork de exo, útil para estudiar latencia en cargas de un solo usuario.
- Docencia y demostraciones de modelos MoE multimodales: el tamaño manejable en un solo equipo facilita talleres prácticos sobre cuantización y despliegue en Apple Silicon.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (referee de 2048 tokens; KL contra los top-64 logits cacheados del profesor bf16, masa capturada 0,9906; perplejidad sobre WikiText para prosa, corpus público de MLX para código y Gutenberg para literatura):

| Compilación | Tamaño | KL a bf16 (mnats/tok) | Acuerdo top-1 | PPL prosa | PPL código | PPL literatura |
|---|---|---|---|---|---|---|
| VQ d4/K512 (base de esta compilación) | 98,5 GiB | 348,82 | 84,0% | 2,5743 | 1,7107 | 1,6166 |
| **Esta compilación** | **101,9 GiB** | **293,84** | **85,7%** | **2,4014** | **1,6671** | **1,4811** |
| VQ d4/K2048 (uniforme) | 116,3 GiB | 199,53 | 88,6% | 2,1954 | 1,6187 | 1,3402 |
| Afín q3 (del autor) | 129 GiB | 377,08 | 83,1% | 2,6824 | 1,7842 | 1,4731 |
| VQ d4/K8192 (uniforme) | 134,0 GiB | 94,54 | 92,1% | 2,0379 | 1,5475 | 1,2154 |
| Afín q4 (del autor) | 166 GiB | 98,34 | 91,9% | 2,0263 | 1,5718 | 1,2025 |
| Afín q6 (del autor) | 239 GiB | 13,47 | 97,1% | 1,9285 | 1,4929 | 1,1660 |
| Profesor bf16 | 598,5 GiB | 0 | 100% | 1,9024 | 1,4888 | 1,1580 |

El autor advierte de que la perplejidad no es comparable entre familias de modelos por contaminación del profesor y que la clasificación debe hacerse por KL. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 101,9 GiB de pesos; se necesita un Mac con al menos 128 GB de memoria unificada para margen de trabajo.
- GPU recomendadas: Apple Silicon de gama alta; el autor cita un M3 Ultra de 96 GB y un M4 Max de 128 GB en configuración distribuida con Knurlogic.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs de 32 o 64 GB.
- Opciones de despliegue: `mlx-vlm>=0.6.17` con el runtime `model.py` incluido en el checkpoint; servido multi-Mac con Knurlogic; decodificación especulativa con el fork de exo (`mtp-stage1`).
- Latencia y throughput: no disponibles de forma agregada; el autor reporta mejoras de prefill de hasta 1,46x en geometrías con libros de códigos grandes y 1,34x en subvectores irregulares, solo en las rutas afectadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-VQ-2.7bpw (esta) | 36,55 B | no disponible | 101,9 GiB | MIT | Hugging Face, MLX |
| GLM-5.3-Flash bf16 (base) | 36,55 B | no disponible | 598,5 GiB | MIT | Hugging Face |
| VQ d4/K8192 (uniforme del autor) | 36,55 B | no disponible | 134,0 GiB | MIT | Hugging Face |
| Afín q4 (del autor) | 36,55 B | no disponible | 166 GiB | MIT | Hugging Face |

No se dispone de información sobre otros modelos multimodales comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es utilizable en CUDA, ROCm ni CPU convencional.
- El runtime VQ viaja dentro del checkpoint como `model.py`, lo que implica ejecutar código del autor; conviene auditar antes de desplegar en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La perplejidad publicada está contaminada por memorización del profesor bf16 sobre los corpus de evaluación; las cifras absolutas no son comparables con otras familias.
- Esta compilación no alcanza calidad de q4: el autor indica que igualar q4 requiere 134 GiB (VQ d4/K8192) o 166 GiB (afín q4).
- Con decodificación especulativa MTP activa, el servido es secuencial, lo que la hace inadecuada para cargas concurrentes o multiagente.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; aplican los del modelo base.
- La licencia MIT del artefacto no exime de verificar las condiciones del modelo base zai-org/GLM-5.3-Flash.
- El número de descargas (112) y la ausencia de likes sugieren una adopción muy temprana; no hay validación independiente de las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/GLM-5.3-Flash-VQ-2.7bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper del método VQ: https://doi.org/10.5281/zenodo.22119017
- Herramienta de construcción VQLab: https://github.com/noahzelezny/VQLab
- Servido distribuido Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con MTP: https://github.com/noahzelezny/exo
- Referencia arXiv citada en los tags: arxiv:2602.15763
