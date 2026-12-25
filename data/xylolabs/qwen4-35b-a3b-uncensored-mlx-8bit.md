# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantización en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario Xylolabs a partir del checkpoint BF16 abliterated de hletrd. El objetivo del modelo es ofrecer una variante sin los mecanismos de rechazo (refusals) del modelo base, manteniendo la arquitectura Qwen4 y un nivel de degradación medido frente al original.

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, una mezcla de atención lineal y atención dispersa (sparse attention) con embeddings de n-gramas, pensada para eficiencia en secuencias largas y con ventana de contexto nativa de 1.000.000 de tokens. Es un modelo MoE (Mixture of Experts) con 35B parámetros totales y 3B activos, optimizado para despliegue local y autoalojado.

La relevancia de esta ficha radica en que combina tres características poco habituales: cuantización MLX de 8 bits para ejecución en Apple Silicon, eliminación de rechazos mediante abliteration de dos pasadas con preservación de norma, y disponibilidad de un drafter MTP (Multi-Token Prediction) opcional de 8 bits para decodificación especulativa en `mlx-lm` y `oMLX`. El repositorio acumula 4.481 descargas y fue actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 (híbrido de atención lineal y sparse attention, MoE, con n-gram embeddings) |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según el modelo base Qwen4); evaluaciones del autor a contexto 512 |
| Tipos de cuantizacion | MLX 8-bit (esta variante); el autor publica también 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye drafter MTP 8-bit (`model-mtp.safetensors`, 912,9 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, que combina atención lineal con atención dispersa (sparse attention). Esto reduce el footprint de caché KV y acelera la inferencia en secuencias largas, habilitando una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora n-gram embeddings para mejorar la calidad sin coste computacional ni de memoria adicional. El modelo es un MoE con 35B parámetros totales y 3B activos, lo que reduce el coste de inferencia por token respecto a un modelo denso de tamaño equivalente.

La variante Uncensored se obtiene mediante abliteration de dos pasadas con ortogonalización que preserva la norma, aplicada sobre las capas 10-39 (90 tensores). Quedan intactos los embeddings, las capas 0-9, la tabla PLE y la torre de visión. La cuantización MLX de 8 bits se genera con `mlx-lm`; el autor informa de una divergencia KL media frente al BF16 original de 0,063476 y una tasa de acuerdo top-1 del 89,35% en WikiText-2, 92,00% en chat y 90,21% en texto held-out, todo a contexto 512. No se detalla en la información disponible el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento y matemáticas: evaluado en GSM8K (5-shot) y ARC-Challenge, con rendimiento cercano al base.
- Código e instrucciones: evaluado con IFEval (0-shot), con soporte de modo thinking (desactivado en las evaluaciones del autor).
- Capacidades de visión: la model card menciona que la torre de visión no fue tocada durante la abliteration, lo que implica soporte multimodal en el modelo base.
- Capacidades de agente y razonamiento multi-paso: el modelo base Qwen4 está orientado a aplicaciones agénticas de largo horizonte; el autor recomienda su uso con agentes de programación.
- Decodificación especulativa MTP: se incluye un drafter MTP 8-bit opcional para acelerar la generación en `oMLX >= 0.8.6rc1`.
- Multilingüe: no disponible (el campo de idiomas no está declarado en el repositorio).

## Casos de uso

- Asistencia de código en local en Apple Silicon: el modelo se ejecuta con `mlx-lm` y puede invocarse desde agentes de programación mediante el prompt de "slowstart" incluido en la model card; la combinación de MoE (3B activos) y 8 bits reduce el coste de generación por token respecto a un denso de 35B.
- Investigación sobre eliminación de rechazos: el autor documenta métricas de abliteration (HarmBench-200, XSTest, Alpaca) y divergencia KL frente al base, lo que permite estudiar el compromiso entre seguridad y utilidad.
- Despliegue de bajo coste en memoria: con cuantización 8-bit el repositorio ocupa 60,3 GB; las variantes 6-bit (47,1 GB), 4-bit (35,3 GB) y 3-bit (28,7 GB) permiten ajustar el modelo a distintos presupuestos de memoria unificada en Mac.
- Generación de texto con ventana muy larga: la arquitectura Qwen4 de atención lineal más sparse attention reduce la caché KV, lo que la hace adecuada para tareas de resumen o recuperación sobre documentos extensos nativos hasta 1M tokens (aunque las evaluaciones publicadas se hicieron a contexto 512).
- Investigación y análisis de sesgo sin mecanismos de rechazo: la variante abliterated presenta una tasa de rechazo del 1,5% en HarmBench-200, útil para estudios que requieren evaluar respuestas del modelo sin filtros, con la advertencia de seguridad consiguiente.
- I+D en Apple Silicon con MLX: permite prototipar y benchmarks de inferencia local con decodificación especulativa MTP y offload a SSD (`qwen4_ple_ssd_offload`) cuando los pesos superan el 70% de la RAM.

## Benchmarks y rendimiento

Evaluaciones de precisión de la cuantización MLX frente al BF16 original de `Qwen/Qwen4-35B-A3B` a contexto 512 (el autor usa logits de referencia del modelo base):

| Cuant | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit (este modelo) | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Capacidad frente al modelo base (BF16, `lm-evaluation-harness` con `transformers`, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Resultados de la abliteration: HarmBench-200 (refusal) baja de 97,5% a 1,5% (3/200); refusal en modo thinking de 96,7% a 0,0%; XSTest safe 0,0%; Alpaca safe 1,0%; KL medio de 3 textos frente al base 0,0641; sanity 5/5.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 60,3 GB (pesos 8-bit de 60,259 GB más el drafter MTP de 912,9 MB). El autor indica activar `qwen4_ple_ssd_offload` cuando el peso supera el 70% de la RAM disponible.
- GPU recomendadas: Apple Silicon (MLX); no se declara hardware NVIDIA. Para variantes con menos memoria: 47,1 GB (6-bit), 35,3 GB (4-bit) y 28,7 GB (3-bit).
- Cabe en consumidor: sí, en Mac con memoria unificada suficiente; el autor no detalla modelos concretos de chip.
- Opciones de despliegue: `mlx-lm` (requiere instalación desde el PR #2140 del repositorio, ya que `mlx-lm` 0.32.2 no lo soporta), y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa MTP.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | 35B MoE (3B activos) | 1M nativos | Apache 2.0 | MLX safetensors 8-bit | Hugging Face (4.481 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | 1M nativos | Apache 2.0 | Transformers/safetensors | Hugging Face |
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B MoE (3B activos) | 1M nativos | Apache 2.0 | MLX safetensors 6-bit (47,1 GB) | Hugging Face |
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B MoE (3B activos) | 1M nativos | Apache 2.0 | MLX safetensors 4-bit (35,3 GB) | Hugging Face |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B MoE (3B activos) | 1M nativos | Apache 2.0 | BF16 safetensors | Hugging Face |

No se dispone en la información proporcionada de modelos comparables de otros desarrolladores para una comparativa de rendimiento directa.

## Limitaciones y advertencias

- La abliteration elimina prácticamente los rechazos (HarmBench-200 refusal 1,5%), lo que implica que el modelo generará contenido que el base rechazaría; debe extremarse el filtrado en aplicaciones expuestas a usuarios.
- Riesgo de alucinación no cuantificado en la model card; las métricas publicadas son de razonamiento (MMLU, GSM8K, ARC, HellaSwag) e instrucciones (IFEval), no de fiabilidad factual.
- La cuantización 8-bit introduce divergencia frente al BF16 (KL media 0,063476, top-1 89,35% en WikiText-2 a contexto 512); no se han publicado evaluaciones a contextos largos, por lo que el comportamiento a 1M tokens no está validado.
- El drafter MTP y el pipeline `mlx-lm` requieren versiones específicas (`mlx-lm` desde el PR #2140, `oMLX >= 0.8.6rc1`); la instalación de `mlx-lm` 0.32.2 directa no soporta el modelo.
- El recuento de parámetros no está verificado (el propio repositorio lo advierte); los 35B/3B proceden del nombre y del modelo base.
- Idiomas soportados no declarados en el repositorio.
- Licencia Apache 2.0 con `NOTICE` de modificación por hletrd; el uso comercial está permitido, pero la modificación debe atribuirse y reflejarse en el `NOTICE`.
- El despliegue depende de memoria unificada de Apple Silicon; los 60,3 GB de pesos 8-bit pueden requerir offload a SSD en máquinas con menos RAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 abliterated (hletrd): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- PR #2140 de `mlx-lm` que añade soporte: https://github.com/ml-explore/mlx-lm/pull/2140
- Documentación de benchmarks del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- Servicio gestionado Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
