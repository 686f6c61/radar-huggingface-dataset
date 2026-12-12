# Xylolabs/Pine-1-Preview-MLX-8bit

## Resumen

Pine-1-Preview-MLX-8bit es una cuantización de 8 bits en formato MLX affine del modelo multimodal Pine-1-Preview, desarrollado por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) híbrido de 35B de parámetros totales con 3B activos por token, afinado a partir de Qwen4-35B-A3B para razonamiento, código y uso de herramientas en coreano e inglés. Esta versión concreta está pensada para ejecutarse en Apple Silicon mediante la librería MLX, con soporte para inferencia multimodal (texto e imagen) y decodificación especulativa nativa.

La relevancia de esta ficha radica en que empaqueta en un único repositorio de 61,15 GB el modelo de lenguaje cuantizado, un codificador visual en BF16 sin pérdida (893,2 MB), las tablas n-gram PLE de capa 2 (shards 0..127) y un drafter MTP nativo de 31 tensores en formato `oMLX` de 8 bits (912,9 MB). Esto permite desplegar un modelo multimodal MoE de gran tamaño en equipos con memoria unificada de 96 GB o superior, algo imposible con el checkpoint BF16 completo.

La cuantización se ha realizado con Full-Hessian OBS de dos pasadas y refit Gauss-Seidel de dos barridos, manteniendo en BF16/FP32 exacto los tensores más sensibles (router MoE, gates de expertos compartidos, proyecciones de atención, normas y todo el torre de visión). La licencia es Apache 2.0, lo que facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Gated DeltaNet + Sparse Attention) + codificador visual + MTP nativo |
| Parametros totales | 56.823.261.843 (≈56,8B en safetensors; el modelo base declara 35B + 20B de embeddings n-gram) |
| Parametros activos | 3B por token (según model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine MLX (group_size=64); visión en BF16 sin pérdida; MTP en 8-bit `oMLX` |
| Idiomas soportados | Coreano e inglés (según model card del modelo base); no se detallan más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine); incluye `model-vision.safetensors`, `model-mtp.safetensors` y shards PLE |

## Arquitectura y entrenamiento

El modelo base Pine-1-Preview es un transformer MoE híbrido con 40 capas organizadas en 10 bloques de `3 × Gated DeltaNet + 1 × Sparse Attention`, dimensión oculta de 2.048 y atención con cabezas Gated DeltaNet. Incorpora un codificador visual, tablas de embeddings n-gram PLE de capa 2 (20B de parámetros adicionales según la model card) y un cabezal MTP (Multi-Token Prediction) nativo que actúa como drafter para decodificación especulativa. Está afinado desde Qwen4-35B-A3B para razonamiento, código y tool use en coreano e inglés.

Esta versión MLX-8bit aplica cuantización affine de 8 bits con group_size=64 sobre los expertos enrutados (`switch_mlp`), las tablas PLE, la atención densa, Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), expertos compartidos, `key_proj`/`value_proj` de PLE, `embed_tokens` y `lm_head`. Los tensores de control ultra-sensibles (`hyper_connection`, `in_proj_a`/`in_proj_b`, `indexer` QSA, router `mlp.gate`, `shared_expert_gate`, `conv1d` y normas) y los 333 tensores del torre de visión permanecen en BF16/FP32 exacto. El proceso usa Full-Hessian OBS de dos pasadas con refit Gauss-Seidel de dos barridos y clipping L2-MSE óptimo, más ALS en embeddings y tablas PLE. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Generación de código y uso de herramientas (tool calling / function calling), según la model card del modelo base.
- Capacidades multimodales: procesamiento de imagen mediante codificador visual en BF16 sin pérdida.
- Decodificación especulativa nativa mediante drafter MTP de 31 tensores (`model-mtp.safetensors`), activable con `mtp_enabled = true` en `oMLX`.
- Soporte de offload SSD de tablas PLE (`qwen4_ple_ssd_offload`) en Macs donde el checkpoint supera el 70% de la memoria unificada.
- Razonamiento multi-paso y agentes: no se detalla explícitamente en la información disponible, aunque el tool use del modelo base lo hace plausible.
- Modo thinking: la model card del modelo base no menciona etiquetas think en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac de 96 GB o más: el modelo puede generar y revisar código en inglés y coreano, integrándose en flujos de trabajo sin enviar datos a la nube gracias a su licencia Apache 2.0 y despliegue local con MLX.
- Análisis de imágenes con descripción textual: el codificador visual BF16 sin pérdida permite tareas de captioning, extracción de información de capturas o documentos escaneados, combinando visión y generación de texto en el mismo checkpoint.
- Despliegue en estaciones de trabajo Apple Silicon para prototipado de agentes: la decodificación especulativa MTP reduce la latencia en generación multi-turno, útil para iterar sobre flujos de tool calling sin infraestructura GPU dedicada.
- Traducción y atención al cliente bilingüe coreano-inglés: el afinado específico del modelo base en estos idiomas lo hace adecuado para conversaciones multi-turno en esos mercados, con la ventaja de ejecución local.
- Experimentación académica con MoE híbridos: investigadores pueden estudiar el comportamiento de Gated DeltaNet + Sparse Attention y del drafter MTP en un checkpoint cuantizado con métricas de fidelidad publicadas (KL y top-1 frente a BF16).
- Evaluación de cuantización en producción: el repositorio incluye comparativas RTN del mismo tamaño y CSV de precisión por tamaño, lo que permite reproducir y auditar la pérdida de calidad antes de adoptar el modelo en un pipeline real.
- Inferencia con offload en Macs de memoria ajustada: la opción `qwen4_ple_ssd_offload` permite ejecutar el modelo cuando el checkpoint excede el 70% de la memoria unificada, habilitando pruebas en equipos de 96 GB justos.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16 completa (`Xylolabs/Pine-1-Preview@bd1102e0ff9f`) en `mlx-lm`, sobre chunks idénticos de 512 tokens:

| Conjunto | KL | Top-1 | Tamaño | Notas |
|---|---:|---:|---:|---|
| WikiText-2 (80 chunks) | 0,021141 | 93,76% | 61,15 GB | multimodal + PLE + MTP |
| Chat-Template (40 chunks) | 0,027666 | no disponible | 61,15 GB | — |
| Held-out prosa/código (40 chunks) | 0,020919 | 94,16% | 61,15 GB | — |
| Check de 7 preguntas | — | 7/7 | 61,15 GB | — |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,15 GB de checkpoint; la model card recomienda Macs Apple Silicon con 96 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior. No se documentan GPU NVIDIA en la información disponible.
- Cabe en consumer GPU: no hay datos para GPU de consumo NVIDIA; en Apple Silicon requiere equipos de gama alta (96 GB+).
- Opciones de despliegue: `mlx-lm` (>= 0.32.3 con soporte Qwen4, PR #2140) para texto; `oMLX` (>= 0.8.6rc1) para visión multimodal, offload SSD de PLE y decodificación especulativa MTP. Requiere `mlx >= 0.32.5`.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa MTP está pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/Plataforma |
|---|---|---|---|---|---|
| Pine-1-Preview-MLX-8bit | ≈56,8B (35B + 20B n-gram) | 3B | no disponible | Apache 2.0 | MLX 8-bit, Apple Silicon |
| Qwen4-35B-A3B (modelo base del que se afina) | 35B | 3B | no disponible | no disponible en la información | safetensors |
| Pine-1-Preview (BF16) | 35B + 20B n-gram | 3B | no disponible | Apache 2.0 | safetensors BF16 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Idiomas: el afinado se centra en coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero requiere conservar `LICENSE` y `NOTICE` con atribución a Xylolabs.
- Plataforma: esta cuantización es específica de MLX y Apple Silicon; no es portable a CUDA ni a otros runtimes sin reconversión.
- Memoria: el checkpoint de 61,15 GB exige 96 GB+ de memoria unificada; en equipos ajustados es necesario activar el offload SSD de PLE, con impacto en latencia no cuantificado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es reciente (2026-12-12), por lo que la validación comunitaria es escasa.
- El modelo base es un "Preview", lo que sugiere posibles cambios en versiones posteriores.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo del que se afina el base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Xylolabs: https://xylolabs.com/en/
- Organización en Hugging Face: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Repositorio tensix-bfp-gptq (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit/blob/main/accuracy-by-size.csv
