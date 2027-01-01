# sync-strata/Melc-v2-M

## Resumen

Melc-v2-M es un paquete de expertos cuantizados en formato FITQ v2.0.0 del modelo Qwen4-35B-A3B, publicado por sync-strata. Se trata de una cuantización de 2,25 bpw de los expertos enrutados de un modelo MoE de 35 000 millones de parámetros totales con 3 000 millones activos, por lo que no es un modelo entrenado desde cero sino una versión comprimida del modelo base de Qwen.

El paquete está diseñado exclusivamente para Sync-Strata v0.3.0 o superior, un fork de Strata, y no es un GGUF autónomo: no se puede cargar en llama.cpp ni en Strata upstream. Requiere descargar además el repositorio compartido sync-strata/Melc-v2-shared, que contiene el tronco, las capas densas y el módulo PLE (y opcionalmente el mmproj de visión de 0,90 GB).

Su relevancia radica en que permite ejecutar un MoE de 35B/3B activos en equipos con 24 GB de RAM y entre 8 y 12 GB de VRAM, con un KL de 0,23871 (val_v4) y más de 305 tok/s de decodificación en una RTX 3080 de 12 GB, lo que lo sitúa como una alternativa equilibrada entre el tier S (1,75 bpw) y el tier L (3,00 bpw).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated DeltaNet + Attention, 40 capas x 256 expertos, D=2048, ff=512 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la información proporcionada (el benchmark de prefill evalúa hasta 220k tokens) |
| Tipos de cuantizacion | FITQ v2.0.0 (fitq2-v200), 2,25 bpw, srow_dtype=fp32, a8_block_size=128 |
| Idiomas soportados | No disponibles (el benchmark val_v4 incluye dominios english, ja_chat, ja_docs, ja_lit y multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete FITQ v2.0.0 (experts.v3.bin, 8,44 GiB); no es GGUF autónomo; requiere repositorio compartido Melc-v2-shared |

Datos adicionales: tamaño del paquete 9,87 GB (9,19 GiB); cuerpo (tronco + denso + expertos, sin PLE) 12,35 GB; total con PLE 23,87 GB; repositorio compartido 15,43 GB (14,37 GiB), incluido el mmproj de visión opcional de 0,90 GB.

## Arquitectura y entrenamiento

Melc-v2-M no es un modelo entrenado, sino una cuantización de los expertos enrutados de Qwen4-35B-A3B, un MoE con 40 capas y 256 expertos por capa, dimensión D=2048 y feed-forward ff=512. La arquitectura del modelo base combina Gated DeltaNet con atención clásica en un esquema híbrido. De los 35B parámetros totales, solo 3B están activos por token, lo que reduce el coste de inferencia.

La cuantización aplica FITQ v2.0.0 a 2,25 bpw con tipo de fila s_row en FP32 y bloques A8 de tamaño 128. El reparto de pesos entre el paquete de expertos (8,44 GiB en experts.v3.bin) y el repositorio compartido (tronco, capas densas y PLE) es la razón por la que el formato no es portable fuera de Sync-Strata v0.3.0+. No sale información sobre datos de entrenamiento, RLHF/DPO ni innovaciones adicionales del modelo base en la información disponible.

## Capacidades

- Generación de texto en inglés, japonés y multilingüe, con dominios evaluados que incluyen documentación, literatura y chat en japonés.
- Generación de código y de JSON estructurado; el benchmark jbench incluye tareas específicas de code y json.
- El modelo base es multimodal: el repositorio compartido Melc-v2-shared incluye un mmproj de visión opcional de 0,90 GB.
- Modo de razonamiento configurable; el benchmark se ejecutó con thinking=none.
- No se confirma en la información disponible soporte de tool calling ni de agentes de múltiples pasos; el dominio agent aparece únicamente como conjunto de evaluación en val_v4.

## Casos de uso

- Asistentes de código en local: con 3B parámetros activos y más de 300 tok/s de decodificación en una RTX 3080, el modelo sirve para autocompletado y generación de código en estaciones de trabajo con 8-12 GB de VRAM.
- Generación de JSON y extracción estructurada: el modelo se evalúa específicamente en la tarea json de jbench, lo que lo hace adecuado para pipelines de extracción de datos donde la salida debe ser JSON válido.
- Chat y documentación en japonés: val_v4 muestra KL de 0,15501 en ja_chat y 0,21255 en ja_docs, mucho mejor que en agent (0,50436), por lo que es adecuado para tareas conversacionales y documentales en japonés.
- Procesamiento de documentos largos: el prefill medido llega hasta 220k tokens (4.645 tok/s en RTX 3080, 11.463 tok/s en RTX 5090), lo que permite analizar documentos extensos en una sola pasada.
- Despliegue en portátiles o GPUs integradas: Melc-v2-S se ha probado en portátiles con memoria unificada de 16-32 GB vía Vulkan, lo que convierte a esta familia en opción para entornos sin GPU dedicada; Melc-v2-M requiere más recursos (24 GB de RAM y 8-12 GB de VRAM recomendados).
- Inferencia sobre AMD Radeon: el modelo es compatible con HIP en Linux (ROCm, RDNA 2/3/4, incluidas RX 9060 XT y R9700), lo que lo hace utilizable en instalaciones sin GPU NVIDIA.
- Uso multimodal opcional: con el mmproj del repositorio compartido, el modelo base puede procesar imágenes junto a texto, siempre que la aplicación Sync-Strata lo soporte.

## Benchmarks y rendimiento

Calidad en val_v4 (320 ventanas, 327.360 posiciones de tokens, profesor Q8_0, métrica kl_renorm, menor es mejor):

| Modelo | Exp BPW | Cuerpo GB | Total GB | kl_renorm [IC95%] | p99 KL | Top-1 | PPL |
|---|---:|---:|---:|---|---:|---:|---:|
| Melc-v2-XL | 4,00 | 19,39 | 30,91 | 0,09910 [0,08789, 0,11030] | 1,4627 | 89,38% | 10,773 |
| Melc-v2-L | 3,00 | 15,37 | 26,89 | 0,14726 [0,13391, 0,16060] | 2,1220 | 86,72% | 10,747 |
| Melc-v2-M | 2,25 | 12,35 | 23,87 | 0,23871 [0,22155, 0,25587] | 3,1950 | 82,86% | 10,828 |
| Melc-v2-S | 1,75 | 10,33 | 21,85 | 0,35009 [0,32842, 0,37177] | 4,1585 | 78,65% | 10,911 |

KL por dominio de Melc-v2-M: agent 0,50436; code 0,10213; docs 0,17194; english 0,29747; ja_chat 0,15501; ja_docs 0,21255; ja_lit 0,20625; multilingual 0,25997.

Referencias en el mismo banco val_v4 para Qwen4-35B-A3B: Upstream Strata Ultra (PLE-Q4) 0,0755 con 27,91 GB de cuerpo; Unsloth UD-Q4_K_XL 0,0842 con 24,11 GB; Upstream Strata Balanced (PLE-Q4) 0,1031 con 22,47 GB; Unsloth UD-IQ4_XS 0,1064 con 19,91 GB; Basalt NVFP4 0,1115 con 21,04 GB; Unsloth UD-IQ3_XXS 0,1358 con 16,72 GB; GSQ-RCO IQ3_S 0,1879 con 16,12 GB; Upstream Strata Compact (PLE-Q4) 0,6795 con 11,32 GB.

Velocidad en jbench (media geométrica de 10 tareas, 3 rondas, max_tokens=512):

| Hardware / SO | Backend | Decode Gmean (tok/s) | en / ja / code / json / copy | Prefill 4k / 32k / 120k / 220k (tok/s) |
|---|---|---:|---|---|
| RTX 3080 12 GB + 32 GB DDR5 (Win 11) | CUDA 13 | 305,9 | 226,1 / 198,4 / 297,9 / 347,3 / 577,1 | 4.627 / 5.580 / 5.220 / 4.645 |
| RTX 5090 32 GB (Linux) | CUDA 13 | 625,7 | 476,1 / 396,2 / 637,2 / 704,8 / 1.131,9 | 10.336 / 15.925 / 11.816 / 11.463 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM y VRAM: 24 GB o más de RAM; 24 GB o más de VRAM recomendados, con 8-12 GB de VRAM como mínimo práctico.
- Almacenamiento: unos 25,3 GB entre paquete y repositorio compartido (24,4 GB si se omite el mmproj de visión); se recomienda NVMe SSD.
- GPU compatibles: NVIDIA RTX 30/40/50 con CUDA 12 o 13; AMD RDNA 2/3/4 con HIP en Linux ROCm (incluidas RX 9060 XT y R9700); Vulkan para NVIDIA, AMD e Intel Xe-LPG y Ryzen iGPU.
- Cabe en GPU de consumo: sí; validado en RTX 3080 de 12 GB (305,9 tok/s de decode) y en RTX 5090 de 32 GB (625,7 tok/s).
- CPU: se requiere AVX2 en Windows 10/11 de 64 bits y Linux de 64 bits.
- Despliegue: exclusivamente mediante Sync-Strata v0.3.0+; no es compatible con llama.cpp, Ollama, vLLM ni Strata upstream.
- Latencia y rendimiento: prefill de 4.627 a 5.580 tok/s en RTX 3080 y de 10.336 a 15.925 tok/s en RTX 5090; la velocidad depende fuertemente de la RAM, el almacenamiento y la carga de fondo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad val_v4 (kl_renorm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Melc-v2-M (FITQ 2,25 bpw) | 35B totales / 3B activos | no disponible | 0,23871 | Apache 2.0 | Sync-Strata v0.3.0+ |
| Upstream Strata Balanced (PLE-Q4) | 35B / 3B | no disponible | 0,1031 | Apache 2.0 (base) | Strata upstream |
| Unsloth UD-Q4_K_XL | 35B / 3B | no disponible | 0,0842 | Apache 2.0 (base) | GGUF, llama.cpp y derivados |
| Unsloth UD-IQ3_XXS | 35B / 3B | no disponible | 0,1358 | Apache 2.0 (base) | GGUF, llama.cpp y derivados |

El KL de Melc-v2-M es peor que el de las cuantizaciones de 3-4 bpw (Strata Balanced, Unsloth UD-Q4_K_XL, UD-IQ3_XXS), pero con un paquete de 2,25 bpw y 12,35 GB de cuerpo; frente al tier S de la propia familia (1,75 bpw, KL 0,35009) mejora un 32% en KL. No es comparable con Balt v2 (Mistral-5-Nano) ni Sync v2 (Qwen3.8-Flash-Next): usan modelos base, tokenizadores y conjuntos de evaluación distintos, por lo que sus valores KL no son intercambiables.

## Limitaciones y advertencias

- Incompatibilidad de formato: no es un GGUF autónomo y no carga en llama.cpp ni en Strata upstream; solo funciona con Sync-Strata v0.3.0+.
- Dependencia de dos repositorios: el paquete y Melc-v2-shared deben estar ambos colocados en el directorio models_dir; un olvido impide la carga del modelo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el KL global de 0,23871 y el p99 de 3,1950 indican una derivación notable respecto al modelo base Q8_0, con el dominio agent especialmente degradado (KL 0,50436).
- Rendimiento por idioma: el inglés (0,29747) y el multilingüe (0,25997) presentan un KL mayor que el japonés (ja_chat 0,15501; ja_docs 0,21255), por lo que el comportamiento relativo cambia según la lengua.
- Velocidad muy dependiente del hardware: las cifras de tok/s se obtuvieron con Ryzen 7 7800X3D, 32 GiB DDR5 y NVMe SSD; en configuraciones inferiores el rendimiento puede caer sustancialmente.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas; el enlace de licencia se distribuye en el repositorio.
- Modelo con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sync-strata/Melc-v2-M
- Repositorio compartido: https://huggingface.co/sync-strata/Melc-v2-shared
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/sync-strata/Melc-v2-M/blob/main/LICENSE
- Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata: https://github.com/Niko1221/Strata
