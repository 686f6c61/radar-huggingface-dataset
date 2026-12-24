# rdtand/Qwen4-35B-A3B-PrismaQuant-URTQ

## Resumen

Qwen4-35B-A3B-PrismaQuant-URTQ es una cuantización de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario rdtand y generada con la herramienta PrismaQuant 1.0 en formato `pqx-1.0`. El modelo original es un transformer híbrido de tipo MoE con 35B parámetros nominales y 3B activos (según la nomenclatura A3B del nombre), que combina capas GatedDeltaNet con atención QSA y 256 expertos MoE. La cuantización aplica asignación de sensibilidad PACT por capa lineal sobre las 40 capas híbridas y los 256 expertos, cubriendo 34,13B parámetros cuantizables sin exclusiones.

La relevancia de esta ficha radica en que un único repositorio aloja múltiples ramas de cuantización con distintos regímenes de bits por parámetro (bpp), desde 2,22 bpp hasta 5,67 bpp, orientadas a ajustar el modelo en tarjetas gráficas de 12, 16, 20 y 24 GB de VRAM discreta. La rama principal (`main`, también `2.69bit-16GB-vram`) ocupa 23,91 GB en disco y emplea decodificación especulativa URTQ-MTP opcional de 260 MB, además de un esquema de precisión de activaciones PACT Universal A8 (BF16/FP8/INT8) en prefill.

El modelo está pensado para servir con vLLM mediante el plugin `vllm-pqx >= 0.2.0`, con soporte anunciado también para MLX y SGLang. La licencia es Apache-2.0 y los idiomas declarados son inglés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GatedDeltaNet + QSA con MoE (256 expertos) |
| Parametros totales | 35B nominales (6.645.780.096 según metadatos del Hub; 34,13B cuantizables) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | URTQ (Unrotated Continuous-Rate Trellis Quantization) de precisión mixta; ramas de 2,22, 2,69, 3,45, 4,10 y 5,67 bpp; activaciones PACT Universal A8 (BF16/FP8/INT8) en prefill |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX / safetensors (formato `pqx-1.0`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que alterna capas GatedDeltaNet (una variante de atención lineal con estado recurrente) con capas de atención QSA, y utiliza un bloque MoE con 256 expertos. La cuantización PrismaQuant aplica asignación de sensibilidad PACT por capa lineal sobre las 40 capas híbridas y los 256 expertos, con 0 hojas excluidas de la cuantización sobre 34,13B parámetros cuantizables. El códec binario usa el token `utq1` para compatibilidad con `vllm-pqx >= 0.2.0`.

La rama principal incorpora además SVH-QAD y un esquema de precisión de activaciones PACT Universal A8 en prefill: 208 proyecciones densas en `fp8_e4m3`, 19 en `int8` y 23 en `bf16`; la decodificación (M <= 256), `lm_head`, los expertos MoE enrutados, la visión y el MTP permanecen en BF16 A16. La rama `5.67bit-lossless-vision` mantiene activaciones puras A16. Se declara una KL bruta de 0,0179 frente a 0,0176 del suelo FP16↔BF16 sin cuantizar en esa rama. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y multilingüe.
- Razonamiento y tareas de lenguaje general (pipeline `text-generation`).
- Soporte de decodificación especulativa mediante URTQ-MTP opcional (260 MB).
- Ramas con visión: `3.45bit-20GB-vram-vision`, `4.10bit-24GB-vram-vision` y `5.67bit-lossless-vision`, con visión BF16 completa (+0,89 GB).
- Precisión de activaciones configurable en prefill (PACT Universal A8) para reducir coste de cómputo.
- Compatibilidad con vLLM vía `vllm-pqx`; soporte MLX y SGLang anunciado como incorporación en curso al mismo repositorio.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue de un modelo MoE de 35B en GPU de gama consumidora de 16 GB: la rama `main` (`2.69bit-16GB-vram`) ocupa 23,91 GB en disco pero mantiene las tablas de embedding y engramas (10,56 GB a K=4) en RAM de host, de modo que el cuerpo del modelo cabe en 12,3 GiB de VRAM.
- Inferencia en Apple Silicon o sistemas de memoria unificada (DGX Spark, Strix Halo): al no haber separación entre VRAM y RAM del sistema, tanto el cuerpo como las PLE residen en memoria unificada, y el runtime MLX del repositorio permite servir el modelo sin offloading manual.
- Servicio de generación de texto con vLLM en producción: la integración plug-and-play con `vllm-pqx >= 0.2.0` detecta automáticamente el modo de memoria y coloca `embed_tokens` y `ngram_embedding.safetensors`, lo que simplifica el despliegue en clústeres con GPU NVIDIA `sm_80` a `sm_120` o AMD RDNA 3/3.5/4.
- Reducción de coste energético y de huella de disco: las ramas de 2,22 bpp (21,89 GB) y 2,69 bpp (23,91 GB) permiten servir el modelo en tarjetas de 12 y 16 GB respectivamente, con menor ancho de banda de memoria consumido por paso de decodificación.
- Aplicaciones multimodales con entrada de imagen: las ramas con visión BF16 completa (+0,89 GB) permiten procesar imágenes sin cuantizar el codificador visual, manteniendo fidelidad de representación.
- Aceleración de decodificación en entornos con margen de VRAM: el módulo URTQ-MTP de 260 MB añade decodificación especulativa en las ramas de 20 y 24 GB sin cambiar el cuerpo cuantizado.
- Evaluación comparativa de métodos de cuantización: al publicar todas las permutaciones de bits, visión y MTP en ramas de un mismo repositorio, resulta adecuado para medir el compromiso entre bpp, KL frente al modelo sin cuantizar y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de fidelidad declarada es la KL bruta de 0,0179 de la rama `5.67bit-lossless-vision` frente al suelo de 0,0176 entre FP16 y BF16 sin cuantizar. El autor menciona además mediciones de throughput, trabajo por julio y KL en una sección de la model card no incluida en la información proporcionada.

## Requisitos de hardware

- VRAM objetivo por rama: 12 GB (`2.22bit-12GB-vram`), 16 GB (`main` / `2.69bit-16GB-vram`), 20 GB (`3.45bit-20GB-vram` y `3.45bit-20GB-vram-vision`), 24 GB (`4.10bit-24GB-vram` y `4.10bit-24GB-vram-vision`); la rama `5.67bit-lossless-vision` no declara tier de VRAM.
- Tamaño total en disco por rama: 21,89 GB, 23,91 GB, 27,44 GB, 28,33 GB, 30,21 GB, 31,10 GB y 5,67 bpp respectivamente.
- Offloading a RAM de host: `embed_tokens` (1,02 GB) y `ngram_embedding.safetensors` (10,56 GB a K=4, 20,80 GB a K=8) se pueden mantener en RAM fijada, fuera de la ruta caliente de matmul; con ello la rama de 16 GB cabe en 12,3 GiB de VRAM en una tarjeta de 16 GB.
- GPU compatibles: NVIDIA `sm_80` (A100), `sm_86` (RTX 3090/A6000), `sm_89` (RTX 4090/L40S), `sm_90` (H100), `sm_100` y `sm_120`/`sm_121a` (Blackwell), con kernels CUDA `cu130` precompilados; AMD ROCm 7.14 en `gfx1100`, `gfx1151`, `gfx1200` y `gfx1201` (RDNA 3, 3.5 y 4).
- Modos de activación: `nvfp4` (Blackwell) e `iu4` (RDNA 4) no están soportados en esta versión; el esquema es Universal A8.
- Opciones de despliegue: vLLM con plugin `vllm-pqx >= 0.2.0` y `vllm >= 0.36`; MLX y SGLang anunciados. Requiere Linux (`x86_64` o `aarch64`) y Python 3.10 a 3.14.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PrismaQuant-URTQ (este) | 35B (3B activos) | no disponible | Apache-2.0 | Hugging Face, ramas por bpp | Cuantización URTQ de precisión mixta, formato pqx-1.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache-2.0 | Hugging Face | Modelo sin cuantizar, referencia de fidelidad FP16/BF16 |
| 5.67bit-lossless-vision (misma familia) | 35B (3B activos) | no disponible | Apache-2.0 | Rama del mismo repo | KL bruta 0,0179 frente al suelo 0,0176 |
| 2.22bit-12GB-vram (misma familia) | 35B (3B activos) | no disponible | Apache-2.0 | Rama del mismo repo | 21,89 GB total, texto únicamente |

No se dispone de datos sobre otros modelos comparables de la misma categoría (MoE de aproximadamente 35B con 3B activos y arquitectura híbrida DeltaNet) en la información proporcionada.

## Limitaciones y advertencias

- Las ramas de 2,22, 2,69, 3,45 y 4,10 bpp son solo texto; la visión requiere las ramas con sufijo `-vision`.
- Los modos de activación `nvfp4` para Blackwell e `iu4` para RDNA 4 no están soportados en esta versión; solo se ofrece PACT Universal A8 o A16 puro.
- Las ramas de baja tasa (2,22 y 2,69 bpp) implican mayor pérdida de fidelidad que la rama de 5,67 bpp; el autor no publica curvas de KL completas por rama en la información disponible.
- El offloading de `embed_tokens` y engramas a RAM de host puede penalizar el throughput en tarjetas de VRAM discreta con memoria no fijada o insuficiente.
- Requiere Linux, `vllm >= 0.36` y `vllm-pqx >= 0.2.0` (`pqx-ext >= 0.3.0`); no hay información de funcionamiento en otros sistemas operativos.
- El modelo base es de tipo MoE con 256 expertos: el enrutamiento puede introducir variabilidad entre ejecuciones; no se documentan evaluaciones de sesgo ni de alucinación.
- El tamaño de contexto no está especificado en la información disponible, por lo que no se puede garantizar el comportamiento en contextos largos.
- Los parámetros totales declarados en el nombre (35B) no coinciden con los 6.645.780.096 parámetros de los metadatos del Hub; debe verificarse la especificación real de pesos antes de dimensionar infraestructura.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las restricciones de la licencia del modelo base Qwen/Qwen4-35B-A3B, no incluidas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rdtand/Qwen4-35B-A3B-PrismaQuant-URTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio PrismaQuant: https://github.com/RobTand/prismaquant
- Plugin vLLM: https://github.com/RobTand/vllm-pqx
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
