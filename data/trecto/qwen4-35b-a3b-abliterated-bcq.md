# Trecto/Qwen4-35B-A3B-abliterated-BCQ

## Resumen

`Trecto/Qwen4-35B-A3B-abliterated-BCQ` es una cuantización en formato BCQ (BC-250-native Quantization) del modelo MoE `orcarouter/Qwen4-35B-A3B-abliterated`, publicada por el usuario Trecto. El modelo base es una variante "abliterated" (sin las capas de rechazo habituales) de Qwen4-35B-A3B, un transformer MoE con 35B de parámetros totales y aproximadamente 3B activos por token, orientado a generación de texto en inglés y chino.

La particularidad de esta ficha es el formato de pesos: BCQ es un codec propietario diseñado para ejecutarse en hardware AMD RDNA2/Vulkan con memoria unificada (concretamente la placa AMD BC-250, con 15,34 GiB de UMA), mediante el runtime PreonStar (`p36`). El repositorio empaqueta el modelo en unos 11,98 GiB de pesos residentes en GPU más 10,13 GiB de tabla n-gram PLE mapeada desde host, con soporte opcional de decodificación especulativa MTP y hasta 192K de contexto.

Es relevante porque demuestra una vía de despliegue de un MoE de 35B en hardware de gama baja con memoria unificada, algo inviable con cuantizaciones estándar como GGUF Q4 en ese tipo de placas, a costa de depender de un runtime y un formato no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas GatedDeltaNet + Qwen Sparse Attention, 256 expertos enrutados, hyper-connections de 4 flujos, tabla PLE n-gram de 160M filas |
| Parámetros totales | 35B (aprox.; 32,21B en expertos enrutados) |
| Parámetros activos | 3B (según el nombre A3B del modelo base) |
| Longitud de contexto | Hasta 192K (Q8_0 en K / Q4_0 en V) según la model card; por defecto 32K en el runtime |
| Tipos de cuantización | BCQ con codecs XCOAL: `pv2` (2,125 bpw), `pv25` (2,625 bpw), `nf4b` (4,125 bpw); trunk en `q8r` (8,125 bpw) y `q6r` (6,125 bpw); media 2,670 bpw en expertos |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ (safetensors por componente: `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `experts_00..39.safetensors`) + `ple_ngram.bin` + `bcq.json` |

## Arquitectura y entrenamiento

El modelo base combina 40 capas híbridas de GatedDeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention (QSA), con 256 expertos enrutados por capa, hyper-connections de 4 flujos y una tabla PLE (probabilistic lookup embedding) de n-gramas con 160.003.584 filas. Incluye además una capa opcional de Multi-Token Prediction (MTP) para decodificación especulativa. La variante "abliterated" elimina los mecanismos de rechazo del modelo original mediante edición de pesos; no se dispone de detalles del proceso de entrenamiento original (número de tokens, composición del dataset ni si hubo RLHF/DPO).

La cuantización BCQ aplica una receta mixta: expertos enrutados a 2,670 bpw de media con codebooks vectoriales 2D globales (`cb_gu`, `cb_dn`), rotaciones de signo WHT-32 Hadamard por capa y asignación de bits ponderada por sensibilidad con Hessian (GPTQ secuencial con damping adaptativo por experto y refinado de escalas en 3 iteraciones). El trunk sensible (routers, proyecciones de atención, hyper-connections, shared expert, `lm_head`) se mantiene en `q8r`/`q6r`, y las normas y parámetros de convolución en f16/f32/bf16. `lm_head` usa FlashHead con 512 × 485 clusters de k-means esférico. La verificación de empaquetado (`verify-pack`) reporta PASS en las 40 capas con diferencias máximas de 4,77e-7 en 642 tensores del trunk y 3,58e-7 en 560 matrices de expertos muestreadas.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas (el modelo base Qwen4-35B-A3B está orientado a tareas de razonamiento; la model card reporta KLD bajo en dominio "Reasoning": 0,055 con 94,3% de acuerdo top-1).
- Generación de código (KLD 0,072, acuerdo top-1 93,4%).
- Procesamiento de documentos y conocimiento general (KLD 0,065 en Docs y 0,191 en Wiki).
- Modo "uncensored"/abliterated: sin las capas de rechazo del modelo original, lo que permite respuestas sin filtros de seguridad.
- Decodificación especulativa mediante capa MTP opcional (`--mtp-draft 5 --mtp-margin 1.0`).
- Atención dispersa QSA con contexto largo (hasta 192K).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue en placas AMD BC-250 o hardware RDNA2 con memoria unificada: el formato BCQ y el runtime PreonStar permiten ejecutar un MoE de 35B en 15,34 GiB de UMA con pesos residentes de 11,98 GiB, algo imposible con GGUF Q4 estándar en ese hardware.
- Inferencia local con contexto largo: con hasta 192K tokens de contexto y QSA, es adecuado para análisis de documentos extensos o conversaciones multi-turno con historial amplio en inglés o chino.
- Generación de código en entornos sin GPU de datacenter: el modelo mantiene un KLD de 0,072 en código respecto al profesor FP32, por lo que puede usarse como asistente de programación local en una BC-250.
- Investigación sobre cuantización extrema de MoE: el repositorio incluye métricas detalladas de KLD, verificación de empaquetado y receta completa, útil para estudiar asignación de bits ponderada por sensibilidad en modelos de mezcla de expertos.
- Experimentación con modelos sin censura: la variante abliterated permite estudiar comportamiento de modelos sin capas de rechazo en tareas de red teaming o evaluación de seguridad.
- Prototipado de decodificación especulativa: la capa MTP opcional (259,7 MiB) permite medir ganancias de throughput (~135-143 t/s frente a ~93-103 t/s en decodificación plana) en hardware de gama baja.
- Evaluación de codecs GPU-native: los codecs XCOAL (`pv2`, `pv25`, `nf4b`) y FlashHead son un caso de estudio de compresión de pesos con codebooks vectoriales para hardware Vulkan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización frente al profesor FP32:

| Métrica | Valor |
|---|---|
| KLD eval all-32 (`ref_top64`) | 0,2025 (p99 3,324; acuerdo top-1 86,9%) |
| KLD eval non-chat | 0,1159 (acuerdo top-1 89,2%) |
| KLD dominio Reasoning | 0,055 (top-1 94,3%) |
| KLD dominio Docs | 0,065 (top-1 90,5%) |
| KLD dominio Code | 0,072 (top-1 93,4%) |
| KLD dominio Wiki | 0,191 (top-1 86,1%) |
| KLD dominio Multilingual | 0,208 (top-1 79,9%) |
| Throughput decodificación plana | ~93-103 t/s |
| Throughput con MTP draft | ~135-143 t/s |
| Throughput a 123K con QSA | ~71,5 t/s |

## Requisitos de hardware

- VRAM/unified memory: 11,98 GiB de pesos residentes en GPU (trunk 1,485 GiB + expertos 10,013 GiB + `lm_head` 0,481 GiB) más 259,7 MiB opcionales de MTP; la tabla PLE n-gram (10,13 GiB) y `embed_tokens` (970 MiB) se mapean desde host, no ocupan VRAM.
- Hardware objetivo: AMD BC-250 (RDNA2, GFX1013, 40 CUs, 15,34 GiB de memoria unificada) con Vulkan/RADV.
- GPU recomendadas: específicamente la AMD BC-250; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en la BC-250; en GPUs NVIDIA no hay soporte documentado del formato BCQ.
- Opciones de despliegue: exclusivamente PreonStar (`p36`) con backend Vulkan; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~93-103 t/s en decodificación plana, ~135-143 t/s con MTP draft, ~71,5 t/s a 123K de contexto con QSA (cifras del autor en BC-250).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-abliterated-BCQ | 35B (3B activos) | Hasta 192K | BCQ (PreonStar/Vulkan) | Apache-2.0 | Hugging Face, 60 descargas |
| Trecto/Qwen4-35B-A3B-BCQ | 35B (3B activos) | Hasta 192K | BCQ (PreonStar/Vulkan) | Apache-2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B (3B activos) | No disponible | FP32/estándar | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | No disponible | Estándar | Apache-2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el formato BCQ y la dependencia del runtime PreonStar; el modelo base abliterated y el original Qwen4-35B-A3B comparten arquitectura y parámetros, pero no son ejecutables en BC-250 sin cuantización adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una variante abliterated, es esperable una menor alineación de seguridad, aunque no se documenta.
- Riesgo de alucinación: no evaluado en la model card; el KLD de 0,2025 en eval all-32 indica cierta degradación respecto al profesor FP32, especialmente en multilingüe (KLD 0,208, acuerdo top-1 79,9%).
- Limitaciones de contexto o idioma: solo inglés y chino; el rendimiento multilingüe es el dominio con mayor degradación por cuantización.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la variante abliterated puede incumplir políticas de uso responsable del modelo original; conviene revisar los términos de Qwen antes de producción.
- Dependencia de hardware y runtime: el formato BCQ solo es ejecutable en PreonStar sobre Vulkan/RDNA2; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama, lo que limita su portabilidad.
- Madurez del proyecto: 60 descargas y 0 likes en Hugging Face; el runtime PreonStar y el codec BCQ son proyectos del mismo autor, con riesgo de mantenimiento y de compatibilidad futura.
- La capa MTP requiere `p36 feat/bcq P9+`; versiones anteriores del runtime no la soportan.
- El contexto máximo de 192K depende de la configuración Q8_0 en K y Q4_0 en V y del headroom de UMA; no está garantizado en todas las configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-abliterated-BCQ
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Variante no abliterated en BCQ: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Codec BCQ: https://github.com/Trecto34/bcq-quant
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
