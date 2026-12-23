# r3vy/Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg

## Resumen

Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg es una cuantización mixta en formato EXL3 del modelo Qwen4-35B-A3B, realizada por el usuario r3vy sobre los pesos BF16 originales de Qwen. Se trata de una versión abliterated (sin censura) que incorpora una LoRA de abliteración rank-2 (P3) fusionada en FP32 antes de cuantizar, afectando a 78 proyecciones del residual stream en las capas L8–L33. El resultado es un checkpoint de aproximadamente 4,17 bits por peso (bpw) utilizable con ExLlamaV3, seppia y vLLM-EXL3.

El modelo base Qwen4-35B-A3B es un modelo causal con encoder de visión, de arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention, y un MoE con 35B parámetros totales y 3B activos, más 20B de n-gram embeddings y 2B de MTP (Multi-Token Prediction). Su contexto nativo alcanza 1.000.000 de tokens, lo que lo hace relevante para aplicaciones agénticas de largo horizonte y despliegue local eficiente.

Esta ficha describe la variante cuantizada de r3vy, no el modelo oficial de Qwen. La cuantización reduce el peso del repositorio a 42,2 GB y permite ejecutar el modelo en hardware con menos VRAM que la versión BF16, a costa de una degradación mínima medida en perplejidad (+0,71% a +0,80% en WikiText-2) y un KLD medio de 0,014–0,015.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y n-gram embeddings |
| Parametros totales | 35B (3B activos) + 20B n-gram embedding + 2B MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | EXL3 mixta ~4,17 bpw (4 bpw expertos enrutados, 8 bpw densos/shared/lm_head, 16 bpw hyper_connection_mixer, PLE en BF16 sin pérdida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |
| Dimension oculta | 2048 |
| Capas | 40 (layout 10 × [3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)]) |
| Token embedding | 248.320 (padded) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en capa 2) |
| Codebook | mcg (con tensores SUH por experto para gate/up) |
| Tamano del repo | 42,2 GB |
| Parametros de pesos completos (metadatos Hub) | 10.668.296.688 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y bloques de Qwen Sparse Attention (16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, presupuesto de 512 bloques o 2048 tokens). Cada bloque va seguido de una capa MoE. El modelo incorpora además n-gram embeddings de 10 millones de entradas (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo, y un módulo MTP de 2B parámetros para decodificación especulativa, actualizado en diciembre de 2026 para acelerar la generación.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, pero la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La cuantización de r3vy se realizó desde los pesos BF16 oficiales, fusionando previamente la LoRA de abliteración P3 de SC117 en FP32 y aplicando después una receta EXL3 mixta con codebook mcg. La evaluación con `exllamav3/eval/model_diff.py` frente a BF16 reporta una degradación de perplejidad del +0,80% en el split r10 (20k tokens) y +0,71% en r20 (40k tokens), con un KLD medio de 0,0139–0,0153 y un Top-1 Match del 91,4–91,5%.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Capacidades de visión: el pipeline es image-text-to-text y el modelo base incluye un encoder de visión.
- Razonamiento multi-paso y modo thinking con niveles de esfuerzo (la model card menciona niveles claramente separados y thinking más conciso).
- Soporte de tool calling y function calling en el modelo base (la API oficial Qwen Cloud incluye herramientas integradas).
- Capacidades agénticas de largo horizonte, orientadas a tareas de conocimiento sostenidas.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Contexto nativo de 1.000.000 de tokens gracias a la combinación de atención lineal y sparse attention, con caché reducida.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Variante abliterated: el modelo ha sido modificado para eliminar mecanismos de rechazo, por lo que no aplica filtros de censura típicos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.000.000 de tokens, manteniendo el historial completo sin truncar y con una caché reducida gracias a la atención lineal.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y refactorización, con la ventaja de un modelo de 3B parámetros activos que reduce el coste por token.
- Desarrollo frontend y creativo: la model card destaca mejoras en código para entregables visuales (frontend, 3D, videojuegos), por lo que es adecuado para asistentes de desarrollo integrados en IDEs.
- Agentes de largo horizonte: tareas que requieren múltiples rondas de interacción y mantenimiento de estado durante periodos prolongados, como automatización de flujos de trabajo de conocimiento.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre información de capturas, diagramas o documentos escaneados en un mismo pipeline.
- Despliegue local en estaciones de trabajo: la cuantización EXL3 de 4,17 bpw y 42,2 GB permite ejecutar el modelo en GPUs de gama alta para consumo (con suficiente VRAM) mediante ExLlamaV3 o seppia, sin depender de la nube.
- Investigación sobre modelos sin censura: la variante abliterated es útil para estudiar comportamientos del modelo sin filtros de rechazo, aunque con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de degradación frente a BF16 en WikiText-2:

| Split | BF16 PPL | EXL3 PPL | ΔPPL | KLD (A, B) | Median KLD | p90 KLD | Top-1 Match |
|---|---|---|---|---|---|---|---|
| r10 (20k tokens) | 6,4147 | 6,4659 | +0,80% | 0,0481 | 0,0139 | 0,1051 | 91,52% |
| r20 (40k tokens) | 7,3287 | 7,3807 | +0,71% | 0,0468 | 0,0153 | 0,1006 | 91,43% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 42,2 GB en disco; en EXL3 ~4,17 bpw los pesos rondan los 42 GB, por lo que se necesita una GPU con al menos ~48 GB de VRAM para cargar los pesos completos, más espacio para la caché KV (reducida por la atención lineal y el presupuesto sparse de 2048 tokens).
- GPU recomendadas: A100 80GB, H100 80GB, o GPUs de consumo con 48 GB o más (por ejemplo, RTX 6000 Ada o configuraciones multi-GPU). No cabe en RTX 4090 (24 GB) con esta cuantización.
- Opciones de despliegue: ExLlamaV3 (librería nativa), seppia (con PLE en BF16 sin pérdida), vLLM-EXL3 con `-cb mcg`. El modelo base oficial es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo base incluye MTP para decodificación especulativa y la arquitectura híbrida reduce el coste de caché en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg (este) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | EXL3 safetensors | Abliterated, cuantización mixta 4,17 bpw |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | BF16 Transformers | Modelo oficial sin abliterar, mayor tamaño en disco |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (3B activos) | 1.000.000 | Apache 2.0 | GGUF | Variante abliterated en GGUF, pensada para llama.cpp |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante está abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo base rechazaría. No es adecuada para despliegues públicos sin filtros adicionales.
- La cuantización introduce una degradación medible: +0,71% a +0,80% de perplejidad y un Top-1 Match del ~91,5% frente a BF16; en tareas sensibles a la precisión puede haber diferencias adicionales no medidas.
- El campo de idiomas no está informado; no se puede confirmar el soporte multilingüe más allá de lo que indique el modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede afectar a la idoneidad para productos orientados al público.
- El codebook mcg utiliza tensores SUH por experto para gate/up; es necesario usar una versión de ExLlamaV3 o vLLM-EXL3 compatible con este codebook.
- El repositorio tiene solo 50 descargas y 0 likes en el momento de la consulta; es una cuantización de la comunidad sin validación extendida.
- El contexto nativo de 1.000.000 de tokens es una capacidad del modelo base; el rendimiento real en secuencias extremas con esta cuantización no está medido en la información disponible.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/r3vy/Qwen4-35B-A3B-SC117-EXL3-4.17bpw-mcg
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de abliteración de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
