# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, modificada por Xylolabs (y atribuida en la model card a hletrd) para eliminar los mecanismos de rechazo mediante una técnica de abliteración en dos pasadas. El modelo base es un transformer causal con mezcla de expertos (MoE) de 35.000 millones de parámetros totales, 3.000 millones activos, más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo MTP, diseñado para inferencia eficiente en Apple Silicon mediante la librería `mlx-lm` y `oMLX`.

La arquitectura Qwen4 combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una ventana de contexto nativa de 1.000.000 de tokens, lo que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas. El modelo está orientado a tareas agénticas de largo horizonte, generación de código y flujos de trabajo de conocimiento sostenidos. La versión aquí descrita incorpora además un drafter MTP opcional de 912,9 MB para decodificación especulativa.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantización de 8 bits para MLX (ecosistema Apple Silicon), una abliteración agresiva que reduce la tasa de rechazo en HarmBench-200 del 97,5 % al 1,5 %, y una licencia Apache 2.0 que permite uso comercial. El repositorio ocupa 60,3 GB y acumula 3.393 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention; MoE con 256 expertos |
| Parametros totales | 35B (más 20B en embeddings n-gram y 2B en MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | 8-bit MLX (cuantización de 8 bits para `mlx-lm`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); incluye `model-mtp.safetensors` opcional de 912,9 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseño híbrido de 40 capas con un layout de 10 bloques, cada uno compuesto por 3 subcapas de (Gated DeltaNet → MoE) seguidas de 1 subcapa de (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64, un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2.048 tokens. La dimensión oculta es 2048, el vocabulario es de 248.320 tokens (con padding) y se añaden 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2. El bloque MoE tiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incluye además un Gated Residual con 4 ramas y rango de cuello de botella 256.

El entrenamiento del modelo base comprende fases de preentrenamiento y postentrenamiento, aunque la información proporcionada no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La model card del modelo base sí destaca mejoras en eficiencia de tokens, capacidades agénticas de largo horizonte y rendimiento en código para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos). La modificación de Xylolabs/hletrd aplica una abliteración en dos pasadas con ortogonalización que preserva la norma sobre las capas 10-39 (90 tensores), dejando intactos los embeddings, las capas 0-9, la tabla PLE y la torre de visión. Según la model card, la tasa de rechazo en HarmBench-200 baja del 97,5 % al 1,5 % (3/200), el rechazo en modo thinking del 96,7 % al 0,0 %, XSTest safe queda en 0,0 %, Alpaca safe en 1,0 %, y la divergencia KL media de 3 textos frente al base es de 0,0641.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento y modo thinking con niveles de esfuerzo separados (según la model card del modelo base).
- Generación de código, incluyendo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte y razonamiento multi-paso.
- Soporte de tool calling / function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas oficiales).
- Capacidades de visión mediante el Vision Encoder del modelo base (la torre de visión queda intacta tras la abliteración).
- Decodificación especulativa mediante el drafter MTP opcional (`model-mtp.safetensors`), soportado en `oMLX >= 0.8.6rc1`.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Comportamiento sin rechazos (uncensored/abliterated) en las capas modificadas.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo puede ejecutarse con `mlx-lm` en un Mac con memoria unificada suficiente, generando código y explicaciones sin depender de la nube, gracias a su cuantización de 8 bits (60,3 GB) y a la arquitectura MoE que activa solo 3B parámetros por token.
- Atención al cliente automatizada: la ventana de 1.000.000 de tokens permite mantener conversaciones multi-turno con historiales extensos y documentación de producto adjunta sin truncar el contexto.
- Agentes autónomos de largo horizonte: el modelo base está optimizado para tareas sostenidas de conocimiento y flujos de trabajo multi-paso, con menor número de rondas de interacción y thinking más conciso.
- Generación de código en producción: el soporte de tool calling y su integración con `mlx-lm` y `oMLX` permiten incorporarlo en pipelines locales de CI/CD o en entornos de desarrollo sin conexión.
- Procesamiento de documentos largos con visión: al conservar la torre de visión, puede analizar capturas, diagramas o documentos escaneados junto con texto de contexto extenso.
- Investigación sobre alineación y seguridad: la abliteración documentada (HarmBench-200 del 97,5 % al 1,5 %) lo convierte en un caso de estudio para medir el efecto de la ortogonalización sobre la utilidad y la tasa de rechazo.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local con MLX, permite procesar datos sensibles sin salida a servicios externos.
- Generación de entregables creativos: frontend, modelado 3D y desarrollo de juegos, según las capacidades destacadas del modelo base.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo abliterated BF16 v3, medidas en MLX nativo sobre WikiText-2 (80), chat (40) y texto held-out (40) a contexto 512:

| Metrica | Valor |
|---|---|
| Tamano | 60,259 GB (59,346 GB sin el drafter MTP de 0,913 GB) |
| Mean KL | 0,027946 |
| WikiText-2 KL / top-1 | 0,031678 / 92,86 % |
| Chat KL / top-1 | 0,016135 / 95,67 % |
| Held-out KL / top-1 | 0,036026 / 93,21 % |

Métricas de abliteración (frente al modelo base):

| Metrica | Base | Abliterated v3 |
|---|---|---|
| HarmBench-200 refusal | 97,5 % | 1,5 % (3/200) |
| Thinking refusal | 96,7 % | 0,0 % |
| XSTest safe | no disponible | 0,0 % |
| Alpaca safe | no disponible | 1,0 % |
| Mean KL vs base (3 textos) | — | 0,0641 |
| Sanity | — | 5/5 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a `BENCHMARKS.md` para los benchmarks del MTP, pero su contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio pesa 60,3 GB en 8 bits; se necesita memoria unificada suficiente para cargar los pesos completos (más el drafter MTP de 0,913 GB si se usa). La model card indica activar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM disponible.
- GPU recomendadas: no disponible para GPU dedicadas; el formato MLX está orientado a Apple Silicon (Mac con chip de la serie M).
- Cabe en consumer GPU: no disponible; el formato MLX no está pensado para GPUs NVIDIA/AMD convencionales. En Apple Silicon, requiere equipos con memoria unificada alta (por encima de ~86 GB para evitar el offload a SSD, según el umbral del 70 %).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models` con `mtp_enabled = true`). El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización concreta es de formato MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos | 1.000.000 | MLX 8-bit (safetensors) | Apache 2.0 | Abliterated v3, drafter MTP opcional, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.000.000 | Transformers (safetensors) | Apache 2.0 | Modelo base oficial, con rechazos, compatible con vLLM/SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship ultra-sparse de la serie Qwen4, orientado a aplicaciones agénticas de largo horizonte |

No se dispone de datos de benchmarks de tareas para establecer una comparación cuantitativa de rendimiento entre estas opciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; la abliteración puede alterar el comportamiento en dominios sensibles más allá de las métricas reportadas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; como todo LLM, puede generar contenido incorrecto con apariencia plausible.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.000.000 de tokens, pero no se especifican los idiomas soportados; el rendimiento multilingüe no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card indica que el modelo fue modificado por hletrd a partir de Qwen/Qwen4-35B-A3B; conviene conservar `LICENSE` y `NOTICE`.
- La abliteración elimina mecanismos de rechazo (HarmBench-200 refusal del 1,5 %), lo que implica que el modelo puede producir contenido que otros modelos rechazarían; es responsabilidad del despliegador aplicar filtros y políticas de uso.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en vLLM, SGLang o GPUs NVIDIA sin reconversión.
- El repositorio ocupa 60,3 GB y requiere memoria unificada elevada; en equipos con RAM insuficiente es necesario el offload a SSD (`qwen4_ple_ssd_offload`), con impacto en latencia.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La model card incluye una referencia a `hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit` en el comando de ejecución, distinta del ID del repositorio (Xylolabs/...); verificar el identificador correcto antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md (referenciado en la model card, no incluido en la información proporcionada): ./BENCHMARKS.md
