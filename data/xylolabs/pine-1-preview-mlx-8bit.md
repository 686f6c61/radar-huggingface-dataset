# Xylolabs/Pine-1-Preview-MLX-8bit

## Resumen

Pine-1-Preview-MLX-8bit es una cuantización en formato MLX affine de 8 bits del modelo multimodal Pine-1-Preview de Xylolabs, un MoE de 35B parámetros totales con 3B activos derivado de Qwen/Qwen4-35B-A3B y afinado para razonamiento, código y uso de herramientas, con soporte de coreano. La conversión está pensada para ejecución en Apple Silicon mediante MLX y conserva el codificador de visión en BF16 sin pérdida, las tablas PLE n-gram de 20B y un drafter MTP nativo de 31 tensores empaquetado también en 8 bits.

El artefacto cuantizado ocupa 61,15 GB y aplica cuantización 8-bit affine con group_size=64 y optimización OBS sobre expertos enrutados, atención densa, DeltaNet, expertos compartidos, tablas PLE, embeddings y lm_head, manteniendo normas, routers, tensores de control y pesos de visión en BF16/FP32. Con 412 descargas en el momento de la consulta, es relevante porque permite ejecutar localmente un modelo multimodal de clase 35B-A3B en equipos Apple con memoria unificada grande mediante offload SSD de PLE y decodificación especulativa Lightning MTP.

La ficha se apoya en los datos de la model card del autor y en la model card del modelo base. Los datos de arquitectura y benchmarks provienen mayoritariamente del modelo base Pine-1-Preview; los específicos de esta cuantización se limitan a fidelidad numérica frente a BF16 y empaquetado de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer con 40 capas (Gated DeltaNet + Sparse Attention), 256 expertos, tablas PLE n-gram, codificador de visión y MTP nativo (datos del modelo base) |
| Parametros totales | 35B (modelo base, nomenclatura 35B-A3B) |
| Parametros activos | 3B (modelo base, nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit affine con group_size=64 y OBS; codificador de visión en BF16 sin pérdida; normas, routers y tensores de control en BF16/FP32 |
| Idiomas soportados | no disponible en metadatos; el modelo base menciona inglés y coreano (también evaluado en CJK) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con archivos model-vision.safetensors, model-mtp.safetensors y shards.0..127 |

## Arquitectura y entrenamiento

El modelo base Pine-1-Preview es una MoE multimodal de 35B parámetros totales y 3B activos afinada desde Qwen/Qwen4-35B-A3B. Emplea una pila híbrida de 40 capas que combina Gated DeltaNet y Sparse Attention, con 256 expertos por capa, y añade un codificador de visión y tablas PLE n-gram de 20B. Incluye un drafter MTP (multi-token prediction) nativo de 31 tensores que actúa como decodificador especulativo Lightning MTP.

Esta cuantización concreta, realizada por Xylolabs sobre el checkpoint `bd1102e0ff9f1270dd4465a753223bed6655dea4`, aplica cuantización 8-bit affine con `group_size=64` y optimización OBS a expertos enrutados, atención densa, DeltaNet, expertos compartidos, tablas PLE, embeddings y lm_head; mantiene en BF16/FP32 normas, routers, tensores de control y el codificador de visión (893,2 MB, 333 tensores). Las tablas PLE se distribuyen en 128 shards y el drafter MTP (912,9 MB, 76 tensores) se empaqueta en 8-bit affine para decodificación especulativa. No se detallan en la información disponible los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional con soporte multimodal (entrada de imagen mediante codificador de visión).
- Razonamiento y resolución de problemas matemáticos y de conocimiento científico (evaluado en AIME 2026 y GPQA Diamond en el modelo base).
- Programación y generación de código (LiveCodeBench v6, HumanEval+).
- Seguimiento de instrucciones en inglés (IFEval, IFBench).
- Soporte multilingüe con énfasis en coreano (CLIcK, KMMLU-Pro, KoBALT) y control de fuga entre idiomas en CJK.
- Uso de herramientas y flujos de automatización (AutomationBench con Zapier).
- Decodificación especulativa mediante MTP nativo (drafter incluido).
- Offload SSD de tablas PLE para equipos con límite de memoria unificada.
- Modo razonamiento con etiquetas think (mencionado como capacidad de inferencia en oMLX).

## Casos de uso

- Asistente de código local en Apple Silicon: el modelo soporta generación de código y tool calling, y su formato MLX permite ejecutarlo con `mlx-lm` u `oMLX` en portátiles y Mac Studio sin GPU dedicada, integrándolo en flujos de desarrollo local.
- Atención al cliente con contexto multimodal: admite entrada de texto e imagen, por lo que puede gestionar consultas que incluyan capturas o documentos escaneados, siempre que la ventana de contexto configurada sea suficiente (longitud no disponible).
- Automatización de tareas con herramientas (Zapier y similares): su rendimiento en AutomationBench sugiere que es adecuado para agentes que encadenan llamadas a herramientas y resuelven tareas de varios pasos.
- Razonamiento matemático y científico asistido: con 83,3% en AIME 2026 y 86,4% en GPQA Diamond, es apto para tutores o asistentes de análisis técnico en entornos de investigación locales.
- Aplicaciones en coreano y multilingües: el modelo base refuerza el soporte de coreano (79,8% en CLIcK, 55,1% en KoBALT) y reduce la fuga CJK, lo que lo hace útil para sistemas de atención o traducción en mercados coreanos.
- Procesamiento de documentos con visión: el codificador de visión en BF16 sin pérdida permite tareas de descripción de imágenes, extracción de información visual y respuesta a preguntas sobre capturas, ejecutables en local con `oMLX`.
- Despliegue en entornos sin nube por privacidad: al ejecutarse íntegramente en Apple Silicon con offload SSD, permite procesar datos sensibles sin salida a servicios externos.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al modelo base Pine-1-Preview; para la cuantización MLX-8bit solo se publican métricas de fidelidad frente a BF16.

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Params | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 53,7% / 92,1% | 71,4% / 94,5% | 55,4% / 95,1% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| KoBALT-700 CJK Leak (menor es mejor) | 8,7% | 13,7% | 28,1% | 59,4% |

Fidelidad de la cuantización MLX-8bit frente a BF16 (medida en PyTorch en fp32):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 61,15 GB | 0,011627 | 95,37% | 0,013437 | 0,011742 | 95,90% | 7/7 |

Los resultados de 2027 CSAT (358 preguntas de texto, sin imágenes, sobre 352,5) reportados en la model card del modelo base: Solar 327,7; Qwen4 304,4; Mi:dm 303,7; Pine-1-Preview 271,4. La model card indica correcciones en las puntuaciones de Qwen4-35B-A3B por límites de tokens de respuesta y checkpoints propios.

## Requisitos de hardware

- Memoria: el repositorio ocupa 61,2 GB en disco; el checkpoint MLX-8bit mide 61,15 GB, por lo que la inferencia requiere memoria unificada grande (Mac Studio o MacBook Pro de alta capacidad) o bien activar `qwen4_ple_ssd_offload` para equipos donde el checkpoint supera el 70% de la memoria unificada.
- GPU: orientado a Apple Silicon con MLX; no se describen requisitos para GPU NVIDIA/AMD en la información disponible.
- Consumer GPU: no aplica en el sentido tradicional (CUDA); en Apple Silicon de gama alta con 128 GB o más de memoria unificada es viable sin offload completo.
- Despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y el pull request 2140, ya que ninguna versión publicada soporta Qwen4) para texto; `oMLX >= 0.8.6rc1` para visión multimodal, offload SSD de PLE y decodificación especulativa Lightning MTP (`model-mtp.safetensors`, con `mtp_enabled = true`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Nombre, arquitectura, parámetros, licencia y disponibilidad de esta cuantización, comparados con alternativas citadas en la model card del modelo base:

| Modelo | Params | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Preview-MLX-8bit | 35B-A3B | MoE híbrida + visión, MLX 8-bit | apache-2.0 | Hugging Face (MLX) |
| Solar Mini 4.5 | 34B-A3B | MoE | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | MoE | no disponible | no disponible |
| Qwen4-35B-A3B | 35B-A3B | MoE | no disponible | Hugging Face |

En rendimiento, Pine-1-Preview queda por debajo de Qwen4-35B-A3B en AIME 2026 (83,3% frente a 93,3%) y AutomationBench (26,7% frente a 46,7%), pero aventaja a Solar Mini 4.5 y Mi:dm K 3.0 Pro en MMLU-Pro (83,6% frente a 82,7% y 80,4%) y en fuga CJK en KoBALT-700 (8,7% frente a 13,7% y 28,1%). Frente a Solar Mini 4.5 y Mi:dm K 3.0 Pro, Pine-1-Preview obtiene mejor GPQA Diamond (86,4%) que Mi:dm (80,3%) y queda por debajo de Solar (86,9%). Los datos de licencia de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La longitud de contexto no está publicada; conviene verificar antes de desplegar cargas con ventanas largas.
- La cuantización introduce divergencia numérica frente a BF16 (KL de 0,0116 en WikiText-2 y top-1 de 95,37%), aceptable para la mayoría de tareas pero no idéntica al modelo original.
- El modelo base reporta menor rendimiento en algunos benchmarks de código y automatización frente a Qwen4-35B-A3B y Solar Mini 4.5 (LiveCodeBench v6: 53,7% frente a 56,6% y 71,4%).
- La inferencia exige `mlx >= 0.32.5` y una versión de `mlx-lm` con el PR 2140, o `oMLX >= 0.8.6rc1`; sin estas versiones no hay soporte para Qwen4.
- Equipos con memoria unificada inferior a ~85-90 GB deberán usar `qwen4_ple_ssd_offload`, con el impacto en latencia que ello implica.
- Los resultados de la cuantización se evaluaron en PyTorch en fp32 frente a BF16, no en ejecución real con `mlx-lm`; no hay mediciones publicadas de latencia o throughput.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos (incluido NOTICE). El modelo base es una afinación de Qwen4-35B-A3B; conviene revisar también las condiciones de ese modelo.
- Los sesgos y riesgos de alucinación del modelo base no están documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo origen de la afinación: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-preview-mlx-8bit/
- Biblioteca MLX-LM: https://github.com/ml-explore/mlx-lm
- Pull request 2140 de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Documentación de benchmarks del repo: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit/blob/main/BENCHMARKS.md
- Web del autor: https://xylolabs.com/en/
