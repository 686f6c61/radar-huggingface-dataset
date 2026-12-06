# TheDrainFlorist/GLM-5.3-Flash-VQ-3.6bpw

## Resumen

GLM-5.3-Flash-VQ-3.6bpw es una compilación cuantizada mediante vector quantization (VQ) del modelo multimodal GLM-5.3-Flash, desarrollado por zai-org (Zhipu AI / Z.ai). La conversión la firma TheDrainFlorist y está específicamente orientada a Apple Silicon mediante la librería MLX. El modelo resuelve el problema de ejecutar un modelo MoE multimodal de gran tamaño (45.400 millones de parámetros totales) en hardware de memoria unificada de gama alta, reduciendo el checkpoint bf16 original de 598,5 GiB a 134,0 GiB sin corpus de calibración.

La innovación central es el uso de vector quantization en lugar de cuantización afín: los expertos MoE se almacenan uniformemente a d=4 / K=8192 con códigos empaquetados de 13 bits, mientras que atención, embeddings y cabeza de salida permanecen en afín de 8 bits, y normas, routers y la torre de visión completa (347 tensores) se mantienen en bf16. Según las mediciones del autor, esta compilación iguala o supera la calidad de una cuantización afín q4 propia ocupando 32 GiB menos.

Es relevante ahora porque demuestra que la VQ sin datos de calibración supera a la cuantización afín a bytes iguales por debajo de 6 bits, y porque permite servir un modelo multimodal con arquitectura glm5_next en clústeres de dos Macs mediante pipelines exo, un escenario antes inviable con checkpoints de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next (transformer MoE multimodal, con capa MTP) |
| Parametros totales | 45.444.923.198 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ) d=4 / K=8192 con codigos de 13 bits en expertos MoE; afin 8 bits en atencion, embeddings y cabeza de salida; bf16 en normas, routers y torre de vision |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 151,6 GB (pesos efectivos 134,0 GiB) |
| Modelo base | zai-org/GLM-5.3-Flash (bf16, 598,5 GiB) |
| Entrada | texto e imagen (image-text-to-text) |
| Descargas | 76 |
| Fecha de creacion | 2026-09-03 |

## Arquitectura y entrenamiento

La arquitectura subyacente es glm5_next, un transformer con mezcla de expertos (MoE) y capacidades multimodales, que incluye una torre de visión de 347 tensores y una capa MTP (multi-token prediction) en `layers.45` que el autor nunca cuantiza, preservándola para decodificación especulativa. El checkpoint base fue entrenado por zai-org; esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La conversión a VQ es data-free: se ajusta directamente desde el checkpoint bf16 sin corpus de calibración. En lugar de redondear cada peso a una rejilla uniforme como hace la cuantización afín, la VQ almacena pequeños grupos de pesos como índices en codebooks ajustados a los propios pesos, lo que explica su ventaja a bytes iguales por debajo de 6 bits. El runtime VQ viaja dentro del propio checkpoint como `model.py`, declarado mediante `model_file` en `config.json`, y resuelve tanto bajo `mlx-lm` como bajo `mlx_vlm` sin parches. La revisión del 2026-10-01 actualizó el runtime con un kernel de codebook en dispositivo para geometrías de codebook grande (hasta 1,46x en prefill en los niveles afectados), una relajación de subvectores irregulares (hasta 1,34x) y una memoización de routing (aproximadamente 2%), con cambios bit-idénticos o equivalentes a 1 ULP en calidad.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con torre de visión en bf16 y `vision_config` e `image_token_id` presentes en `config.json`.
- Razonamiento multi-turno y conversacional.
- Decodificación especulativa mediante la capa MTP, disponible como sidecar `mtp-head-q6.safetensors` en repos que lo incluyan, operativa con la rama `mtp-stage1` del fork de exo.
- Servicio distribuido entre varios Macs mediante pipelines exo sobre Thunderbolt.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon de gama alta: un Mac Studio con M3 Ultra de 96 GB puede ejecutar el modelo junto a un segundo nodo para repartir los 134 GiB de pesos, permitiendo análisis de imágenes y texto sin depender de la nube.
- Procesamiento de documentos con imágenes en flujos internos: la torre de visión en bf16 y el pipeline image-text-to-text permiten extraer y razonar sobre contenido visual y textual en una sola pasada, útil para digitalización de archivos con tablas o diagramas.
- Despliegue en clúster doméstico o de laboratorio: con dos Macs (por ejemplo, M3 Ultra 96 GB + M4 Max 128 GB) y Knurlogic sobre Thunderbolt se puede servir el modelo en pipeline, adecuado para equipos que no disponen de GPUs de datacenter.
- Evaluación de técnicas de cuantización: investigadores que comparen VQ frente a afín pueden usar esta compilación como referencia reproducible, ya que el autor publica KL, acuerdo top-1 y perplejidad frente al profesor bf16.
- Prototipado de asistentes bilingües inglés-chino: el modelo cubre ambos idiomas de forma nativa, apropiado para herramientas internas de traducción o atención en esas lenguas.
- Generación de código asistida en local: aunque no hay benchmarks de HumanEval disponibles, la perplejidad de código medida (1,5475) frente a afín q4 (1,5718) sugiere calidad competitiva para autocompletado y explicación de código en entornos sin conexión.
- Investigación sobre decodificación especulativa: la capa MTP preservada en bf16 permite experimentar con drafting y medir aceleraciones en pipelines exo, con la advertencia de que MTP desactiva el procesamiento por lotes.

## Benchmarks y rendimiento

Mediciones del autor con referee de 2048 tokens; prosa = WikiText, código = corpus público de mlx, literario = Gutenberg. KL se mide frente a los logits top-64 cacheados del profesor bf16 (masa capturada 0,9906 en todas las filas).

| Compilacion | Tamano | KL a bf16 (mnats/tok) | Acuerdo top-1 | PPL prosa | PPL codigo | PPL literario |
|---|---|---|---|---|---|---|
| VQ 2.7bpw (mixed best-8) | 101,9 GiB | 293,84 | 85,7% | 2,4014 | 1,6671 | 1,4811 |
| VQ 3.1bpw (d4/K2048) | 116,3 GiB | 199,53 | 88,6% | 2,1954 | 1,6187 | 1,3402 |
| Afin q3 (propio) | 129 GiB | 377,08 | 83,1% | 2,6824 | 1,7842 | 1,4731 |
| **Este modelo (d4/K8192)** | **134,0 GiB** | **94,54** | **92,1%** | **2,0379** | **1,5475** | **1,2154** |
| Afin q4 (propio) | 166 GiB | 98,34 | 91,9% | 2,0263 | 1,5718 | 1,2025 |
| Afin q6 (propio) | 239 GiB | 13,47 | 97,1% | 1,9285 | 1,4929 | 1,1660 |
| Profesor bf16 | 598,5 GiB | 0 | 100% | 1,9024 | 1,4888 | 1,1580 |

El autor advierte que estas perplejidades no son comparables entre familias de modelos porque el profesor bf16 ha memorizado casi literalmente los corpus públicos usados (probabilidad top-1 media de 0,857 en prosa), por lo que la perplejidad absoluta está dominada por contaminación; la KL frente al profesor sigue siendo válida.

Rendimiento de runtime medido el 2026-10-01 en dos Macs con Knurlogic (M3 Ultra 96 GB + M4 Max 128 GB, pipeline sobre Thunderbolt), frente a GLM-5.3-Flash-4bit en las mismas dos máquinas, con 3 pares, prompt de unos 1.900 tokens y 128 tokens generados sin drafting:

| Metrica | Este modelo vs GLM-5.3-Flash-4bit |
|---|---|
| Decode | 0,70x |
| Prefill | 0,96x |

No existen cifras de throughput en una sola máquina para este nivel de cuantización y el autor no las publica.

## Requisitos de hardware

- VRAM o memoria unificada: 134,0 GiB de pesos, más overhead de contexto y activaciones; excede cualquier equipo individual de 128 GB del conjunto de pruebas del autor.
- GPU recomendadas: no aplica directamente, ya que la compilación es para Apple Silicon; el autor la verificó en un pipeline exo de dos nodos con M3 Ultra de 96 GB y M4 de 128 GB por Thunderbolt.
- Cabe en GPU de consumo: no disponible; no está pensada para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-vlm>=0.6.17` (instalación normal por pip), `mlx-lm`, y pipelines multi-Mac con Knurlogic o con el fork de exo (rama `mtp-stage1` para decodificación especulativa con `exo --mtp` o `EXO_MTP=1`).
- Latencia y throughput: solo se publica la ratio frente a GLM-5.3-Flash-4bit (decode 0,70x, prefill 0,96x) en configuración de dos Macs; las cifras absolutas dependen del enlace Thunderbolt.
- Nota sobre MTP: con MTP activado, exo sirve las peticiones de forma secuencial, por lo que conviene desactivarlo para cargas concurrentes o multiagente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash-VQ-3.6bpw (este) | 45,4 B totales | no disponible | 134,0 GiB | KL 94,54; top-1 92,1% | MIT | Hugging Face, 76 descargas |
| GLM-5.3-Flash-4bit (afin q4 del autor) | 45,4 B totales | no disponible | 166 GiB | KL 98,34; top-1 91,9% | MIT (base) | Conversión propia del autor |
| GLM-5.3-Flash bf16 (base) | 45,4 B totales | no disponible | 598,5 GiB | Referencia (KL 0; top-1 100%) | MIT | zai-org/GLM-5.3-Flash |
| VQ 3.1bpw (d4/K2048) | 45,4 B totales | no disponible | 116,3 GiB | KL 199,53; top-1 88,6% | MIT | Conversión del mismo autor |

## Limitaciones y advertencias

- Solo cubre inglés y chino; no hay soporte declarado de castellano.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es utilizable en CUDA, vLLM, TGI ni llama.cpp.
- Requiere más de 128 GB de memoria agregada: no cabe en un solo Mac de 128 GB, obligando a configuraciones multi-nodo.
- El decode es un 30% más lento que la cuantización afín de 4 bits del mismo autor (0,70x), por lo que la ventaja es de memoria, no de velocidad.
- La decodificación especulativa con MTP fuerza servicio secuencial en exo y degrada el rendimiento en cargas concurrentes.
- Riesgo de alucinación: no cuantificado en la información disponible; las perplejidades del autor están contaminadas por memorización del profesor y no deben interpretarse como medida de fiabilidad factual.
- El método VQ y sus resultados proceden de un preprint del propio autor (DOI 10.5281/zenodo.22119017), por lo que la comparación frente a afín no cuenta con validación independiente en la información proporcionada.
- El modelo base se distribuye bajo licencia MIT según los metadatos, pero conviene verificar las condiciones del repositorio original de zai-org antes de un uso comercial.
- El repositorio tiene 76 descargas y 0 likes: validación comunitaria muy limitada.
- La torre de visión se mantiene en bf16, lo que contribuye al tamaño total y no se beneficia de la compresión VQ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/GLM-5.3-Flash-VQ-3.6bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Herramienta de cuantización VQLab: https://github.com/noahzelezny/VQLab
- Paper del método VQ: https://doi.org/10.5281/zenodo.22119017
- Runtime multi-Mac Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
- Referencia arXiv citada en los tags: arxiv:2602.15763
