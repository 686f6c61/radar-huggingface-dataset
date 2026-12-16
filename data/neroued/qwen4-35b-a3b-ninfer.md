# neroued/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es un artefacto cuantizado y empaquetado en un único fichero nativo de NInfer v3, derivado del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario neroued dentro del ecosistema NInfer, una runtime de inferencia orientada a GPUs Blackwell (RTX 5090, sm_120a) y a un único DGX Spark (sm_121a). El objetivo es ejecutar un modelo MoE multimodal de 35.000 millones de parámetros totales con solo 3.000 millones activos en hardware de consumo de 32 GiB de VRAM, sin descargar expertos a CPU.

La arquitectura nativa es Qwen4MoeForCausalLM: un backbone híbrido de 40 capas que combina 30 capas Gated DeltaNet con 10 capas Qwen Sparse Attention (2 cabezas KV de 256 dimensiones con claves de indexador comprimidas 4x), residuales con compuerta de 4 flujos (HC), 256 expertos enrutados con top-8 y una tabla PLE de n-gramas de 10 millones de filas y 20.000 millones de parámetros. El artefacto integra además un codificador de visión de 27 capas, una cabeza MTP de 1 capa y un modelo borrador especulativo DFlash2 de 5 capas con ventana deslizante causal, todo en un fichero de 31,86 GiB.

Su relevancia radica en que demuestra una vía práctica de servir un MoE de gran escala con cuantización NVFP4 calibrada offline para expertos, FP8 por filas para proyecciones y una tabla n-grama paginada en NF4 que reside en RAM del host en RTX 5090 o en memoria de dispositivo en DGX Spark, manteniendo decodificación especulativa y capacidades multimodales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM: híbrido Gated DeltaNet (30 capas) + Qwen Sparse Attention (10 capas), residuales con compuerta de 4 flujos (HC) |
| Parámetros totales | 35B (aproximado, según el nombre del modelo base) |
| Parámetros activos | 3B (top-8 de 256 expertos enrutados) |
| Longitud de contexto | No disponible (la ventana del borrador DFlash2 es W=2048, no necesariamente el contexto del modelo) |
| Tipos de cuantización | NVFP4 calibrado offline (expertos MoE), FP8 con escala por fila (proyecciones, embedding, cabeza principal), NF4 paginado (tabla PLE), Q8/BF16 opcionales para la tabla PLE, Q4/Q5/Q6/BF16 mixto (codificador de visión), Q8/BF16 (DFlash2), Q4 (cabeza borrador opcional) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Fichero único `.ninfer` (v3), consumido directamente por NInfer; overrides opcionales `.ngram-q8.ninfer` y `.ngram-bf16.ninfer` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de transformer con dos mecanismos de atención alternados: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention con 2 cabezas KV de 256 dimensiones y claves de indexador comprimidas 4x. Los residuales usan un esquema de compuerta de 4 flujos (HC). El componente MoE consta de 256 expertos enrutados con activación top-8, lo que da lugar a 3B parámetros activos sobre 35B totales. La tabla PLE (n-gram) tiene 10 millones de filas y 20.000 millones de parámetros, paginada en 128 fragmentos.

Este artefacto NInfer no reentrena el modelo, sino que lo cuantiza y empaqueta: los expertos MoE enrutados se almacenan en NVFP4 calibrado offline con divisores de activación por tensor, las proyecciones lineales y la cabeza de salida en FP8 con escala por fila, y la tabla PLE en NF4 paginado con overrides opcionales Q8 y BF16 sin pérdida. Incluye además un codificador de visión de 27 capas, una cabeza MTP de 1 capa y un borrador especulativo DFlash2 de 5 capas con ventana deslizante causal de 2048 y bloque de 8, que comparte el embedding principal y la cabeza FP8. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text).
- Razonamiento matemático y de dominio científico, con resultados declarados en AIME 2025, AIME 2026 y GPQA-Diamond.
- Comprensión de imágenes y vídeo mediante el codificador de visión de 27 capas y los procesadores de imagen/vídeo integrados.
- Seguimiento de instrucciones complejas (evaluado en IFBench).
- Decodificación especulativa nativa mediante DFlash2 y cabeza MTP, con cabeza borrador Q4 opcional de vocabulario completo.
- Servido compatible con OpenAI y Anthropic mediante la runtime NInfer (CLI y HTTP).
- Tool calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo con RTX 5090: el artefacto cabe en 32 GiB de VRAM con la tabla PLE en RAM del host, lo que permite conversaciones con imagen y texto sin descargar expertos a CPU, usando el servidor HTTP compatible con OpenAI.
- Razonamiento matemático de nivel competición en local: los resultados declarados en AIME 2025 (96,67%) y AIME 2026 (94,44%) lo hacen adecuado para resolver problemas de matemáticas en entornos sin conexión a la nube.
- Preguntas de dominio científico con razonamiento: GPQA-Diamond con 87,12% de precisión media en 4 repeticiones y 0-shot lo sitúa como opción para asistencia en física, química y biología a nivel de posgrado.
- Servido en un único DGX Spark: con la tabla PLE residente en memoria de dispositivo y `--ple-placement auto`, se puede desplegar un endpoint multimodal de 35B en un nodo compacto.
- Generación de código asistida con decodificación especulativa: el borrador DFlash2 de 5 capas y la cabeza MTP reducen la latencia por token, lo que resulta útil en bucles de autocompletado interactivo.
- Evaluación de seguimiento de instrucciones: IFBench con 45,67% de precisión estricta y 54,33% laxa permite caracterizar el comportamiento del modelo en tareas de instrucciones compuestas antes de integrarlo en pipelines.
- Prototipado de agentes multimodales: la combinación de visión, contexto conversacional y servido compatible con OpenAI permite conectar el modelo a frameworks de agentes existentes sin adaptadores propios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (NInfer / EvalScope 1.10.0, no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| GPQA-Diamond | Mean sample accuracy (4 repeticiones, 0-shot, rule) | 87,12 |
| AIME 2026 | Mean sample accuracy (3 repeticiones, 0-shot, rule) | 94,44 |
| AIME 2025 | Mean sample accuracy (3 repeticiones, 0-shot, rule) | 96,67 |
| IFBench | Prompt-level strict accuracy (0-shot, rule) | 45,67 |
| IFBench | Prompt-level loose accuracy (0-shot, rule) | 54,33 |
| MMMU-Pro (standard, 10 opciones) | Accuracy (0-shot, rule) | 76,3 |

## Requisitos de hardware

- VRAM estimada: el fichero base ocupa 31,86 GiB (`34.205.684.228` bytes) e incluye la tabla PLE NF4 paginada de ~10,73 GiB. En RTX 5090 (32 GiB) la tabla PLE reside en RAM del host y el resto en VRAM, con cero descarga de expertos MoE a CPU. En DGX Spark la tabla PLE puede residir en memoria de dispositivo.
- Overrides de la tabla PLE: Q8 ocupa 20,35 GiB adicionales y BF16 sin pérdida 38,15 GiB, ambos en fichero único independiente.
- GPU recomendadas: RTX 5090 (`sm_120a`) y un único DGX Spark (`sm_121a`). No se indica soporte para A100, H100 ni otras GPUs en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB con la configuración por defecto (tabla PLE en RAM del host).
- Opciones de despliegue: runtime NInfer (CLI y servido HTTP compatible con OpenAI y Anthropic). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El artefacto incorpora decodificación especulativa DFlash2 y cabeza MTP para reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer (este) | 35B / 3B | No disponible | Apache 2.0 | Hugging Face, runtime NInfer |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | No disponible en la información | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible en la información | Hugging Face (borrador especulativo) |

La comparativa con alternativas de otros fabricantes (por ejemplo, otros MoE de 30-40B con 3B activos) no está disponible en la información proporcionada. Respecto al modelo base, este artefacto añade cuantización NVFP4/FP8/NF4, empaquetado en fichero único, codificador de visión integrado y decodificación especulativa DFlash2, a cambio de requerir la runtime NInfer y hardware Blackwell.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados (`verified: false`) y provienen de una única fuente (NInfer / EvalScope 1.10.0); deben tratarse como indicativos.
- El artefacto está restringido a GPUs Blackwell (`sm_120a`, `sm_121a`): no es ejecutable en A100, H100 ni GPUs de generaciones anteriores con la runtime NInfer.
- La cuantización NVFP4 de los expertos y FP8 de las proyecciones introduce pérdida de precisión respecto al modelo base; los overrides Q8/BF16 solo afectan a la tabla PLE, no a los expertos.
- La tabla PLE NF4 paginada reside en RAM del host en RTX 5090, lo que añade latencia de acceso y requiere memoria de sistema suficiente (~10,73 GiB).
- El formato `.ninfer` es propietario de la runtime NInfer: no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, tasas de alucinación ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar.
- El tamaño del repositorio (165,0 GB) incluye todos los overrides y artefactos auxiliares; la descarga debe limitarse al fichero deseado.
- La fecha de creación del repositorio (2026-12-04) y los benchmarks AIME 2026 indican un modelo muy reciente; la madurez del ecosistema NInfer y su soporte a largo plazo no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime NInfer: https://github.com/Neroued/ninfer
- Resultados de evaluación: https://github.com/Neroued/ninfer/blob/master/model-cards/Qwen4-35B-A3B-NInfer/evaluation.json
- Manifiesto del artefacto: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer/blob/main/artifact-manifest.json
- Checksums: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer/blob/main/SHA256SUMS
