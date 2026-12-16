# patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-REAP192-GGUF es una cuantización GGUF de un modelo derivado de DeepSeek-V4.1-Flash-1017, publicado por el usuario patrickbdevaney. Se trata de una versión podada (pruned) mediante la técnica REAP, que reduce los expertos enrutados de 384 a 192 por capa en una arquitectura MoE, y cuantizada a un nivel denominado L3 con 2,62 bits por peso de media. El resultado es un modelo de 280.050.599.024 parámetros totales (271,79 B en expertos enrutados, excluyendo tablas Engram, capas MTP y el tower de visión) que ocupa 85,55 GiB en disco en tres splits GGUF.

El modelo está orientado a ejecutarse en una sola máquina con 128 GB de memoria y una unidad NVMe local, específicamente en una Jetson AGX Thor, donde el autor reporta 12,3–12,5 tok/s de decodificación, y 17,3–20,7 tok/s con el drafter DSpark. Incluye un proyector de visión (mmproj) y el drafter propio del modelo base, y requiere una rama específica de llama.cpp que lee las tablas Engram de 189 GiB desde NVMe sin consumir memoria RAM. Es relevante porque permite ejecutar un modelo MoE de gran escala en hardware de borde con memoria limitada, a costa de una poda agresiva de expertos y una cuantización muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`deepseek41`): 40 bloques, embedding 5120, 64 cabezas / 1 KV head, key length 512 |
| Parametros totales | 280.050.599.024 (280,05 B; 271,79 B en expertos enrutados) |
| Parametros activos | 6 expertos enrutados activos + 1 experto compartido por capa (de 192 expertos enrutados por capa) |
| Longitud de contexto | Cabecera: 1.048.576; la rama de llama.cpp limita a 16.384 por defecto; 32.768 validado |
| Tipos de cuantizacion | GGUF L3: 2,62 bpw global; expertos enrutados a 2,46 bpw (IQ3_XXS en capas protegidas 0,1,2,8,14,20,37,38,39; IQ2_XS, IQ2_XXS, IQ2_S en el resto); Q8_0 en attention/compressor/indexer/engram_wkv; Q6_K en shared expert/embeddings/output; BF16 router; F32 hyper-connections/norms/sinks/biases |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (3 splits L3, mmproj BF16, drafter DSpark Q8_0) |

## Arquitectura y entrenamiento

El modelo base es un MoE transformer con 40 bloques, dimensión de embedding 5120, 64 cabezas de atención con 1 sola KV head (GQA extremo) y longitud de clave de 512. Cada capa contiene 384 expertos enrutados, de los que se activan 6 más 1 experto compartido. La versión REAP192 aplica poda de expertos (expert pruning) reduciendo a 192 expertos enrutados por capa, con un conjunto de expertos conservados (keep-set) almacenado en la cabecera GGUF como `deepseek41.reap.keep_ids`. No se aplica ganancia de "heal" sobre la suma enrutada. La cuantización L3 usa precisión mixta: los expertos enrutados se cuantizan a 2,46 bpw de media, con capas protegidas (0, 1, 2, 8, 14, 20, 37, 38, 39) en IQ3_XXS y el resto en IQ2_XS, IQ2_XXS e IQ2_S; el camino denso (attention, compressor, indexer, engram_wkv) va en Q8_0, el experto compartido y embeddings/output en Q6_K, el router en BF16 y las hyper-connections, norms, sinks y biases en F32.

El repositorio incluye además el proyector de visión del modelo base (ViT de 32 capas más aligner, BF16/F32, sin podar) y el drafter DSpark propio del modelo (`dflash`, 3 bloques, 128 expertos MXFP4 cada uno, Q8_0 en el resto, sin podar), que permite decodificación especulativa. Las tablas Engram de 189 GiB se leen desde NVMe mediante una rama de llama.cpp (`deepseek-v4.1-reap-thor`), de modo que no ocupan memoria. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Entrada de imagen y texto (pipeline `image-text-to-text`), gracias al proyector de visión incluido.
- Razonamiento y generación de código, con soporte de tool calling y function calling (la evaluación S10 mide "tool-call decision-token kl32").
- Ejecución de tareas de varios pasos y agentes (evaluación "free-running tasks" con tasas de paso por dominio y guard).
- Decodificación especulativa mediante el drafter DSpark incluido.
- Capacidades multilingües limitadas a en y zh.
- No se dispone de información sobre otras capacidades especiales (audio, thinking mode, etc.).

## Casos de uso

- Ejecución local en Jetson AGX Thor: el modelo está optimizado para una máquina con 128 GB de memoria y NVMe, con 12,3–12,5 tok/s (17,3–20,7 con DSpark), lo que lo hace adecuado para inferencia en hardware de borde sin GPU de datacenter.
- Asistentes conversacionales en inglés y chino: la plantilla de chat V4.1 está embebida en la cabecera y el modelo soporta conversaciones multi-turno con contexto de 16.384 tokens por defecto (32.768 validado).
- Pipelines con tool calling: la evaluación de tool-call decision-token sugiere uso en agentes que invocan funciones; puede integrarse en flujos de automatización donde se requiera decidir cuándo llamar a una herramienta.
- Generación de código en local: el modelo soporta generación de código y tareas KernelBench, aunque el autor advierte de mayor tendencia a bucles en generaciones largas (truncation 0,116 en esta familia).
- Procesamiento de imágenes con texto: el proyector mmproj (ViT de 32 capas) permite tareas image-text-to-text, como descripción de imágenes o preguntas sobre capturas.
- Experimentación en investigación sobre poda de expertos: el repositorio documenta keep-set, precisión por tensor y gates de release, útil para reproducir y comparar técnicas REAP.
- Despliegue en hardware alternativo: el repositorio incluye recetas de portabilidad (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD e Intel, lo que permite evaluar el modelo en otras plataformas.
- Evaluación de cuantizaciones extremas: con 2,62 bpw global, sirve para estudiar el impacto de cuantizaciones muy agresivas en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas internas de fidelidad respecto al modelo sin podar:

| Metrica | REAP192 (L3) | U312 (referencia Thor) |
|---|---|---|
| L1 kl32 (69 filas held-out) | 0,764 | 0,490 |
| Tool-call decision-token kl32 (2.122 llamadas) | 0,1469 | 0,0649 |
| Pooled domain pass rate (1.922 items) | 0,407 | 0,460 |
| Guard | 0,744 | 0,816 |
| Truncation en código largo | 0,116 | 0,163 |
| KernelBench L1 | 0,32 | 0,18 |
| Top-1 agreement (gate de release) | 0,7725 (CI 95% 0,712–0,829; floor 0,78) | no disponible |
| kl32 (gate de release) | 0,508 (pasa) | no disponible |
| Decode en Thor | 12,3–12,5 tok/s; 17,3–20,7 con DSpark | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: 85,55 GiB para los tres splits L3, más 0,91 GiB del mmproj y 7,43 GiB del drafter DSpark; las tablas Engram de 189 GiB se leen desde NVMe y no ocupan memoria.
- Hardware objetivo: Jetson AGX Thor con 128 GB de memoria y NVMe local.
- GPU recomendadas: no se especifican GPU de datacenter; el repositorio incluye recetas (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Cabe en consumer GPU: no disponible (no se confirma que quepa en RTX 4090 u otras consumer; el tamaño de 85,55 GiB excede la VRAM de una RTX 4090 de 24 GB).
- Opciones de despliegue: llama.cpp en la rama `deepseek-v4.1-reap-thor` (requerida para leer Engram desde NVMe); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 12,3–12,5 tok/s en Jetson AGX Thor; 17,3–20,7 tok/s con el drafter DSpark (medido por el autor el 2026-10-30).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAP192-GGUF (este repo) | 280,05 B (271,79 B enrutados) | 16.384 por defecto (32.768 validado; cabecera 1.048.576) | 12,3–12,5 tok/s en Thor; 17,3–20,7 con DSpark | MIT | GGUF en Hugging Face |
| REAP192-MXFP4 (master) | no disponible | no disponible | gate amendado tras resultado | MIT | Hugging Face |
| U312-Thor | no disponible | no disponible | mejor fidelidad (L1 kl32 0,490 vs 0,764); solo Thor CUDA server, sin GGUF | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | referencia sin podar | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización L3 falló su gate de release pre-registrado en top-1 agreement (0,7725 frente a un mínimo de 0,78; CI 95% 0,712–0,829); se publicó como "near-miss" tras pasar el smoke test de generación. El nivel L2 de mayor precisión falló ambos criterios y no se publicó.
- La poda REAP reduce los expertos enrutados a la mitad (192 de 384), lo que degrada la fidelidad respecto al modelo sin podar (L1 kl32 0,764 frente a 0,490 de U312).
- Mayor tendencia a bucles en generación de código largo (truncation 0,116) y peor rendimiento en KernelBench L1 (0,32 frente a 0,18 de U312).
- Contexto efectivo limitado a 16.384 tokens por defecto en la rama de llama.cpp, muy por debajo de los 1.048.576 que declara la cabecera; 32.768 está validado.
- Idiomas soportados únicamente en y zh; no se garantiza rendimiento en otros idiomas.
- Requiere una rama específica de llama.cpp (`deepseek-v4.1-reap-thor`) y lectura de tablas Engram desde NVMe; no funciona con llama.cpp estándar ni con otros runtimes habituales.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base y las tablas Engram provienen de DeepSeek-V4.1-Flash-1017, cuyos términos no se detallan en la información disponible.
- Riesgo de alucinación no cuantificado en la información disponible.
- Las recetas de portabilidad a otras plataformas están investigadas pero no probadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Master MXFP4: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
- Build recomendado Thor (U312): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Dataset de scores U312: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
- Rama de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repositorio de documentación y portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Write-up S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
