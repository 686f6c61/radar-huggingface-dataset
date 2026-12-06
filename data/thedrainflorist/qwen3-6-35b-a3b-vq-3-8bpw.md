# TheDrainFlorist/Qwen3.6-35B-A3B-VQ-3.8bpw

## Resumen

Qwen3.6-35B-A3B-VQ-3.8bpw es una cuantización vectorial (vector quantization, VQ) del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario independiente TheDrainFlorist. El objetivo es ofrecer una build de aproximadamente 15,7 GiB que se acerque más al maestro en bf16 que las cuantizaciones afines de 4 bits de la comunidad, y que quepa en Macs con Apple Silicon mediante MLX. El modelo base es un MoE de Qwen con 35B de parámetros nominales y 3B activos por token.

La build incorpora el runtime VQ dentro del propio checkpoint como `model.py`, de modo que funciona con `mlx-lm` estándar sin parches, y carga también bajo `mlx_vlm`. Incluye la torre de visión en bf16 y, desde la revisión de octubre de 2026, un cabezal de borrador MTP (`mtp-head-q6.safetensors`, 0,70 GiB) para decodificación especulativa.

Es relevante porque demuestra que la cuantización vectorial puede batir a la cuantización afín de 4 bits en divergencia KL frente al maestro ocupando menos espacio, un resultado poco habitual en el ecosistema de cuantización para Apple Silicon. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), multimodal con torre de visión en bf16 |
| Parametros totales | 35B nominales (6.673.732.976 tensores reportados en safetensors, cifra parcial del repo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization a 3,8 bits por peso; cabezal MTP a 6 bits, grupo 32 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `model.py` empaquetado y `mtp-head-q6.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos por capa (según se deduce del comentario sobre el acuerdo top-1), 35B de parámetros totales y 3B activos. La build no reentrena nada: aplica cuantización vectorial sobre los pesos del release bf16 de Qwen, manteniendo la torre de visión sin cuantizar. El runtime VQ va incluido en el checkpoint y se ejecuta con `mlx-lm` sin modificaciones; el bundle carga tanto en `mlx-lm` como en `mlx_vlm`.

La innovación técnica principal es el esquema VQ con codebooks por geometría y kernels específicos para expertos MoE (cargas de código uint32 para la geometría d2, dispatch especializado sin plantillas). El changelog de septiembre de 2026 documenta mejoras de prefill medidas por rung: hasta 1,46x con el brazo de kernel de codebook en dispositivo para geometrías de codebook grande, hasta 1,34x con la relajación de subvectores irregulares, y aproximadamente un 2% por la memoización de routing, con salidas verificadas como idénticas bit a bit o equivalentes a 1 ULP. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional y multimodal (el tag `multimodal` y la torre de visión en bf16 indican entrada de imagen).
- Razonamiento y generación de código, heredados del modelo base Qwen3.6.
- Decodificación especulativa mediante el cabezal MTP incluido (`mtp-head-q6.safetensors`), que acelera la generación al proponer varios tokens por paso.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el caso central de esta build. Con 15,7 GiB puede ejecutarse en equipos con 24-32 GB de memoria unificada usando `mlx-lm`, sin GPU dedicada ni parches.
- Sustituto de cuantizaciones de 4 bits en flujos de trabajo MLX: para quienes ya usan las builds de mlx-community y quieren 3,3 GiB menos de peso con un 33% menos de divergencia KL, basta con cambiar el identificador del modelo en el script de carga.
- Generación asistida por decodificación especulativa: cargando el cabezal MTP junto con los pesos se reduce el coste por token en tareas de generación larga, útil para resúmenes o redacción extensa en local.
- Prototipado de aplicaciones multimodales: la torre de visión en bf16 permite experimentar con entrada de imagen en un portátil antes de mover la carga a infraestructura con GPU.
- Evaluación de técnicas de cuantización: el repositorio publica instrumentos de medida (KL sobre logits cacheados del maestro, tres corpus, 12.288 tokens) que sirven como referencia reproducible para comparar esquemas de compresión.
- Servicio en clúster de Macs: el autor menciona despliegue multi-Mac con Knurlogic, lo que permite repartir el modelo entre varios equipos para experimentación distribuida.

## Benchmarks y rendimiento

Mediciones publicadas por el autor. La primera tabla compara rungs de la misma familia VQ sobre el instrumento KL con logits cacheados del maestro bf16, 12.288 tokens, tres corpus (valores en millinats por token; menor es mejor):

| Build | GiB | Prosa | Código | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-3.4bpw | 13,8 | 73,3 | 520,2 | 207,5 | 267,0 | 89,4% |
| VQ-3.8bpw (esta) | 15,7 | 44,5 | 423,6 | 101,4 | 189,8 | 91,4% |
| VQ-4.6bpw | 18,7 | 33,7 | 409,2 | 58,3 | 167,1 | 92,7% |
| VQ-5.4bpw | 22,2 | 21,6 | 345,1 | 33,5 | 133,4 | 94,0% |

Segunda tabla, instrumento anterior, solo prosa, ventanas de 2.048 tokens, contra el maestro bf16:

| Build | Tamano | KL a bf16 (mnats/tok) | Acuerdo top-1 | Perplejidad |
|---|---|---|---|---|
| bf16 | 65,4 GiB | 0 | 100% | 4,7215 |
| mlx-community 8-bit | 35,1 GiB | 7,4 | 96,18% | 4,7150 |
| Esta build | 15,7 GiB | 53,0 | 89,55% | 4,7090 |
| mlx-community 4-bit | 19,0 GiB | 78,6 | 85,61% | 4,9154 |

El autor advierte que la perplejidad no es monótona en calidad para esta familia y que debe priorizarse el KL. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 15,7 GiB de pesos más overhead de activaciones y caché KV; en la práctica se recomienda un Mac con 24 GB de memoria unificada como mínimo y 32 GB o más para contextos largos.
- GPU: exclusivamente Apple Silicon (MLX). No hay soporte documentado para CUDA, ROCm ni CPU genérica.
- GPU de consumo: no aplica; el ecosistema objetivo son chips M-series de Apple, no tarjetas RTX.
- Despliegue: `mlx-lm` y `mlx_vlm` con el `model.py` incluido; Knurlogic para ejecución y borrador automático con MTP; el fork `mtp-stage1` de exo queda obsoleto según el changelog.
- Latencia y throughput: el autor reporta mejoras de prefill de hasta 1,46x y 1,34x en geometrías afectadas, y un 2% por memoización de routing. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | KL / calidad | Licencia |
|---|---|---|---|---|---|
| Esta build (VQ-3.8bpw) | 35B MoE, 3B activos | no disponible | 15,7 GiB | 53,0 mnats/tok; 89,55% top-1 | Apache 2.0 |
| mlx-community 4-bit | 35B MoE, 3B activos | no disponible | 19,0 GiB | 78,6 mnats/tok; 85,61% top-1 | Apache 2.0 |
| mlx-community 8-bit | 35B MoE, 3B activos | no disponible | 35,1 GiB | 7,4 mnats/tok; 96,18% top-1 | Apache 2.0 |
| VQ-5.4bpw (misma familia) | 35B MoE, 3B activos | no disponible | 22,2 GiB | 133,4 mnats/tok de media; 94,0% top-1 | Apache 2.0 |

## Limitaciones y advertencias

- Solo inglés declarado; el rendimiento en castellano no está verificado y probablemente degrade.
- El modelo es una cuantización agresiva a 3,8 bits: el acuerdo top-1 con el maestro baja al 89,55%, y las divergencias se concentran en código (423,6 mnats/tok) y texto literario (101,4), no en prosa.
- La perplejidad publicada (4,7090) está por debajo del maestro bf16, lo que el propio autor señala como artefacto del agregado; no debe interpretarse como superioridad.
- El recuento de parámetros en safetensors (6.673.732.976) no cuadra con los 35B nominales, probablemente porque el repo reparte pesos entre ficheros o usa empaquetado VQ; conviene no tomar esa cifra como total real.
- Dependencia estricta del runtime empaquetado: usar una versión distinta de `mlx-lm` o sustituir `model.py` puede romper la carga o alterar las salidas.
- La decodificación especulativa con MTP en exo servía peticiones de forma secuencial, sin ruta de batching; inadecuada para cargas concurrentes o multi-agente.
- Proyecto de un autor individual, con 88 descargas y 0 likes: sin garantías de mantenimiento, soporte ni validación independiente de las mediciones.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.6-35B-A3B-VQ-3.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime de ejecución Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP (obsoleto según el changelog): https://github.com/noahzelezny/exo
