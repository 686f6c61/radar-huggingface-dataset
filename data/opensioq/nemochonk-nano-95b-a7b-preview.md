# OpenSiOQ/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo vision-language y arquitectura MoE (mixture of experts) desarrollado por Mistral AI. La versión aquí descrita es un repack cuantizado publicado por OpenSiOQ bajo el formato propietario SiOQ v0.9.8, orientado a inferencia con mmap sin copia de memoria (zero-copy) en hardware específico. El modelo original combina 72 capas híbridas GDP con atención DSA, 512 expertos, decodificación especulativa MTP-3 y un codificador visual Pixtral de 30 capas, con 100.160 millones de parámetros totales y una ventana de contexto máxima de 1M tokens.

La relevancia de esta ficha radica en que ofrece una receta de cuantización agresiva (4,6 bits por peso) que reduce el peso a unos 54 GiB, permitiendo ejecutar un modelo de ~100B parámetros en equipos de consumo profesional como Apple Silicon o NVIDIA DGX Spark. El modelo resuelve tareas de generación imagen-texto, razonamiento multimodal y procesamiento de contextos muy largos, con tres variantes de ABI de hardware que comparten pesos lógicos idénticos verificados por SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDP + DSA con MoE (512 expertos) + MTP-3 + Pixtral 30L ViT |
| Parámetros totales | 100,16B |
| Parámetros activos | 7B (A7B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | SiOQ v0.9.8 (4,6 bpw); MXFP4 lossless para expertos, HI6 + LUT int8 para atención/indexer/output, HI6 uniforme para shared experts/FFN denso, BF16/FP32 para embeddings, ViT y routers |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ0001 v0.9.8 (shards con mmap, 4 shards por variante) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 72 capas que combina capas GDP (gated delta product) con atención DSA (dense sparse attention), un mecanismo MoE de 512 expertos con 7B parámetros activos, decodificación especulativa MTP-3 (multi-token prediction de 3 tokens) y un codificador visual Pixtral de 30 capas. El contexto máximo es de 1M tokens, con evaluación NIAH (needle in a haystack) verificada en 128K y 256K.

La cuantización SiOQ v0.9.8 reparte la precisión de forma diferenciada: los expertos enrutados y MTP (93,3% de los parámetros) usan MXFP4 sin pérdida con escalas UE8M0; atención, indexer y output (2,8%) usan HI6 con LUT int8 y rotación ROT_H128; los shared experts y FFN denso (1,2%) usan HI6 uniforme; y embeddings, ViT, routers y normas se mantienen en BF16/FP32. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imágenes mediante el codificador Pixtral 30L ViT.
- Contexto largo de hasta 1M tokens con atención DSA y evaluación NIAH verificada.
- Decodificación especulativa MTP-3 para acelerar la generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo thinking, audio u otras no disponibles.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar hasta 1M tokens de contexto combinando texto e imágenes, adecuado para revisión de informes técnicos, contratos o expedientes con figuras y tablas.
- Generación de descripciones y respuestas sobre imágenes: la pipeline image-text-to-text permite construir asistentes visuales que responden preguntas sobre capturas, diagramas o fotografías.
- Inferencia local en Apple Silicon: la variante 4.6bpw-nax está verificada en Apple M5 Ultra con decodificación de hasta 159,8 tok/s en matemáticas y prefill de 6.174 tok/s a 16K, útil para prototipos y desarrollo en estación de trabajo.
- Despliegue en NVIDIA DGX Spark GB10: la variante 4.6bpw-sm12x permite ejecutar el modelo con 62,7 GiB de VRAM y contexto de 1M, adecuada para entornos de borde con capacidad de razonamiento multimodal en texto.
- Evaluación de modelos cuantizados: los benchmarks quality_suite (228 tareas) y sioq-bench lite permiten comparar la degradación de precisión frente al modelo base en distintas plataformas.
- Investigación en cuantización extrema: la receta diferenciada por tipo de tensor (MXFP4, HI6, BF16) sirve como referencia para estudiar el impacto de la cuantización en modelos MoE de gran escala.
- Procesamiento de contexto largo en texto: la variante sm12x verificada en NIAH 128K/256K permite tareas de recuperación de información en documentos muy extensos.

## Benchmarks y rendimiento

| Plataforma / SKU | quality_suite (228) | sioq-bench lite | MTP-3 Decode | Prefill | Vision y 1M DSA |
|---|---:|---:|---:|---:|---|
| Apple M5 Ultra (4.6bpw-nax) | 201/228 (88,2%) | — | c=1 code 156,7 / math 159,8 tok/s (media 152,6 tok/s, 58,9% acc) | pp16K 6.174 tok/s | Pixtral 30L 2/2 PASS; 1M DSA boot 5,8s (79,2 GiB wired) |
| NVIDIA DGX Spark GB10 (4.6bpw-sm12x) | 202/228 (88,6%) | 46/62 (74,6% macro, 90,2% comp) | c=1 42,0–46,7 tok/s, c=4 72,4 tok/s (65,1% acc) | pp32K 1.840 tok/s | Text-only en CUDA; 1M DSA boot (62,7 GiB VRAM) + 128K/256K NIAH 2/2 PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~54,18 GiB por variante cuantizada a 4,6 bpw; en DGX Spark GB10 el boot con 1M DSA ocupa 62,7 GiB de VRAM; en Apple M5 Ultra, 79,2 GiB wired.
- GPU recomendadas: Apple Silicon (Metal 4.1 NAX, verificado en M5 Ultra), NVIDIA Blackwell / DGX Spark GB10 (sm_121a), AMD Strix Halo gfx1151 (ABI verificado, runtime HIP pendiente).
- Cabe en GPU de consumo: sí, en equipos con al menos ~64 GiB de memoria unificada o VRAM (Apple M5 Ultra, DGX Spark GB10); no cabe en RTX 4090 (24 GiB).
- Opciones de despliegue: runtime TensorFold con formato SiOQ0001 v0.9.8; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; en Apple M5 Ultra, media 152,6 tok/s en decodificación c=1 y 6.174 tok/s de prefill a 16K; en DGX Spark, 42,0–46,7 tok/s c=1 y 72,4 tok/s c=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (SiOQ 4.6bpw) | 100,16B totales / 7B activos | 1M | quality_suite 88,2–88,6% | Apache 2.0 | Hugging Face (OpenSiOQ) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,16B totales / 7B activos | 1M | no disponible | Apache 2.0 | Hugging Face (Mistral AI) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante 4.6bpw-gfx115x (AMD Strix Halo) solo tiene ABI verificado; el soporte de runtime HIP está planificado para una versión posterior.
- En NVIDIA DGX Spark GB10 la variante sm12x es text-only en CUDA; la capacidad de visión no está verificada en esa plataforma.
- La cuantización a 4,6 bpw introduce pérdida de precisión en atención, indexer y shared experts (SQNR de 31,73–32,19 dB), con posible degradación en tareas sensibles.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una preview (v0.9.8) sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el formato SiOQ y el runtime TensorFold son específicos del autor y pueden limitar la portabilidad.
- El contexto de 1M tokens requiere memoria significativa (79,2 GiB wired en Apple M5 Ultra) y no está verificado en todas las variantes de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSiOQ/NemoChonk-Nano-95B-A7B-Preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variantes: subcarpetas 4.6bpw-nax/, 4.6bpw-sm12x/ y 4.6bpw-gfx115x/ dentro del repositorio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
