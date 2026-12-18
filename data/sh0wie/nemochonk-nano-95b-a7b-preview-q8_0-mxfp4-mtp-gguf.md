# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral AI, con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token. Esta ficha corresponde a la cuantización GGUF publicada por el usuario sh0wie, que convierte el checkpoint oficial para su uso en llama.cpp (Metal, CUDA, Vulkan y CPU) manteniendo intactos los expertos nativos en MXFP4 y los pesos de Multi-Token Prediction (MTP).

La relevancia de esta conversión concreta radica en su estrategia de cuantización selectiva: en lugar de reconvertir todo el modelo a BF16 (lo que desperdiciaría memoria y ancho de banda) o de recuantizar los expertos MXFP4 (lo que degradaría la precisión), solo el tronco denso se cuantiza de BF16 a Q8_0. Esto reduce los bytes de pesos activos leídos por token de 9,61 GB a 5,53 GB (-42,5%) y permite ejecutar el modelo en Macs de 64 GB de RAM unificada o en una única GPU de 80 GB.

El modelo soporta 50 idiomas, incluyendo español, y está orientado a generación de texto conversacional con capacidades de razonamiento y decodificación especulativa nativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con tronco denso, capas recurrentes GDP y capa MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B (10 expertos activos por token de 512 enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tronco denso Q8_0; expertos MoE nativos MXFP4; normas, routers, biases y proyecciones SSM en F32 |
| Idiomas soportados | 50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (archivo único de 51,39 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parámetros totales y 6,7B activos, organizado en 28 capas MoE en el tronco más una capa MTP adicional (`blk.40`). Cada token activa 10 de los 512 expertos enrutados. La arquitectura incorpora capas recurrentes GDP (probablemente una variante de state space model) y proyecciones de estado SSM, además de un mecanismo nativo de Multi-Token Prediction (MTP) que permite decodificación especulativa dentro de llama.cpp con `--spec-type draft-mtp`.

El checkpoint oficial de Mistral AI almacena el tronco denso en FP8 y los expertos MoE enrutados en MXFP4 nativo. Esta conversión GGUF preserva byte a byte los 58 tensores de expertos MXFP4 (46,22 GiB) y los 27 tensores de la capa MTP, cuantizando únicamente los 405 tensores del tronco denso, atención, GDP recurrente, expertos compartidos, embeddings y `lm_head` a Q8_0 (4,98 GiB). Los 612 tensores pequeños (normas, routers, biases, proyecciones SSM) se mantienen en F32 (0,18 GiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en 50 idiomas, incluyendo español.
- Razonamiento multi-paso con soporte de `reasoning_effort` y `reasoning_budget_tokens` nativo en llama.cpp.
- Decodificación especulativa mediante Multi-Token Prediction (MTP) nativo, con parámetros configurables (`mtp`, `p`, `b`).
- Ejecución en paralelo con múltiples slots (4x 32K u 8x 16K) y guardado/restauración de estado de slot para prefix forking.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de edición de código en flujos agénticos (medido en el benchmark del autor con prompts de código).
- No se menciona soporte explícito de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente de código en local para Apple Silicon: el modelo puede ejecutarse en un Mac con 64-128 GB de RAM unificada usando llama.cpp con Metal, ofreciendo decodificación de 46-57 tok/s en un solo hilo y hasta 100 tok/s agregados en 8 slots paralelos, adecuado para edición de código interactiva sin depender de la nube.
- Edición agéntica de código en paralelo: con 4-8 slots concurrentes y prefix forking, el modelo puede gestionar múltiples sesiones de reparación de código simultáneas (el autor midió 91,40 tok/s de pico agregado en 3 lanes paralelos), útil en pipelines de CI/CD o entornos de desarrollo multi-agente.
- Despliegue en una GPU de 80 GB: el archivo GGUF de 51,39 GiB cabe en una A100/H100 de 80 GB con margen para KV cache, permitiendo servir el modelo con llama.cpp en CUDA para aplicaciones de generación de texto en producción.
- Razonamiento con presupuesto controlado: el soporte nativo de `reasoning_budget_tokens` permite limitar el coste computacional en tareas de razonamiento, útil en aplicaciones donde la latencia y el consumo de tokens deben acotarse.
- Aplicaciones multilingües: con 50 idiomas soportados, el modelo puede atender consultas y generar contenido en español, francés, alemán, japonés, árabe, hindi y otros, sin necesidad de modelos separados por idioma.
- Evaluación e investigación de MoE cuantizado: este GGUF sirve como referencia para estudiar el impacto de la cuantización selectiva (Q8_0 en tronco + MXFP4 nativo) frente a cuantizaciones completas Q4_K_M/Q3_K_M, con datos de rendimiento medidos en M4 Max.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Max (128 GB, 546 GB/s) con prompts deterministas de código (`temperature=0`, `reasoning_effort=low`, `max_tokens=1536`, 4 probes emparejados):

| Configuracion | 1-Lane Mediana (AL medio) | 1-Lane Pico | 4-Lane Agregado (por lane) | 4-Lane Decode puro (por lane) | 8-Lane Decode puro (por lane) | RAM pico |
|---|---:|---:|---:|---:|---:|---:|
| llama.cpp BF16 trunk + MXFP4 (mtp=1, p=0.75, b=512) | 38,14 tok/s (1,66) | 41,68 tok/s | 26,67 tok/s (10,18) | Serializado | N/A | 58,23 GiB |
| llama.cpp BF16 trunk + MXFP4 (mtp=3, p=0.50, b=2048) | 40,40 tok/s (2,54) | 43,22 tok/s | 39,46 tok/s (16,49) | N/A | N/A | 59,34 GiB |
| llama.cpp este GGUF Q8_0 (mtp=0) | 41,09 tok/s (1,00) | 43,72 tok/s | 50,89 tok/s (23,98) | 87,72 tok/s (21,93) | N/A | 54,76 GiB |
| llama.cpp este GGUF Q8_0 (mtp=1, p=0.0) | 46,39 tok/s (1,77) | 48,40 tok/s | 57,84 tok/s (26,53) | 85,85 tok/s (21,46) | N/A | 55,24 GiB |
| llama.cpp este GGUF Q8_0 (mtp=3, p=0.0) | 57,49 tok/s (2,60) | 58,98 tok/s | 52,66 tok/s (25,09) | 58,43 tok/s (14,61) | N/A | 56,55 GiB |
| llama.cpp este GGUF Q8_0 + adaptive-mtp.patch (4x 32K) | 57,39 tok/s (2,60) | 64,86 tok/s | 63,16 tok/s (27,28) | 87,75 tok/s (21,94) | N/A | 56,48 GiB |
| llama.cpp este GGUF Q8_0 + adaptive-mtp.patch (8x 16K) | 51,66 tok/s (2,60) | 55,46 tok/s | 50,35 tok/s (22,46) | 76,76 tok/s (19,19) | 100,35 tok/s (12,54) | 56,36 GiB |
| Referencia: MLX + oMLX BF16 safetensors (mtp=3, 1-slot) | 49,27 tok/s (2,56) | 56,07 tok/s | N/A | N/A | N/A | 58,79 GiB |
| Referencia: MLX + oMLX Q8-trunk safetensors (mtp=3, 1-slot) | 68,27 tok/s (2,63) | 77,14 tok/s | N/A | N/A | N/A | 54,41 GiB |

En turnos agénticos de edición de código en vivo con llama.cpp y este GGUF (~5,5K de contexto de prompt) se alcanzaron 69,76 tok/s de decode completo por turno (pico de 71,30 tok/s en 3 s, AL 3,82) en 1 lane y 91,40 tok/s de pico agregado en 3 lanes paralelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 54,8 a 56,5 GiB de RAM pico medidos en M4 Max con 4x 32K u 8x 16K slots y 0 swap. El archivo GGUF ocupa 51,39 GiB en disco. Los pesos activos por token son 5,53 GB (frente a 9,61 GB en la versión BF16).
- GPU recomendadas: una GPU de 80 GB (A100, H100) con margen para KV cache; Apple Silicon con 96 GB o 128 GB de RAM unificada para 4-8 slots paralelos; Mac de 64 GB para un solo slot con margen ajustado.
- ¿Cabe en consumer GPU? No en GPUs consumer típicas (24 GB o menos) por el tamaño de 51,39 GiB. Requiere GPU de 80 GB o Apple Silicon de 64 GB o más.
- Opciones de despliegue: llama.cpp (Metal, CUDA, Vulkan, CPU), con soporte de `--spec-type draft-mtp` para decodificación especulativa y `adaptive-mtp.patch` para ajuste adaptativo. También existe la alternativa MLX + oMLX sobre los safetensors originales (solo Apple Silicon, ~19% más rápido en single-stream).
- Latencia y throughput: ver tabla de benchmarks. En 1 lane, 41-57 tok/s según configuración MTP; en 4 lanes, 50-63 tok/s agregados; en 8 lanes, hasta 100,35 tok/s agregados en decode puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (medido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview Q8_0 GGUF (este) | 95,2B totales / 6,7B activos | No disponible | 57,49 tok/s 1-lane (M4 Max, mtp=3); 100,35 tok/s 8-lane agregado | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (sh0wie) |
| NemoChonk-Nano-95B-A7B-Preview BF16 trunk GGUF | 95,2B totales / 6,7B activos | No disponible | 40,40 tok/s 1-lane (M4 Max, mtp=3); 58,23-59,34 GiB RAM pico | mistral-5-ecosystem-open-weight-license | GGUF estándar (no este build) |
| NemoChonk-Nano-95B-A7B-Preview safetensors (MLX + oMLX) | 95,2B totales / 6,7B activos | No disponible | 68,27 tok/s 1-lane (M4 Max, mtp=3); 54,41 GiB RAM pico | mistral-5-ecosystem-open-weight-license | Safetensors en Hugging Face (mistralai) |

No se dispone de datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K) ni de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo base de Mistral AI, se aplican los sesgos habituales de los datos de entrenamiento web.
- Riesgo de alucinación: no se han publicado métricas de fidelidad o tasas de alucinación en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está especificada; los benchmarks usan slots de 32K y 16K, pero no se confirma el máximo oficial.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y debe revisarse el archivo LICENSE.md para condiciones de uso comercial, redistribución y atribución.
- Caveats para producción: el modelo requiere al menos 64 GB de RAM unificada o una GPU de 80 GB; en Mac de 64 GB el margen es ajustado para un solo slot. La decodificación especulativa MTP requiere llama.cpp con soporte de `--spec-type draft-mtp` y, para el ajuste adaptativo, el parche `adaptive-mtp.patch`. La cuantización Q8_0 del tronco está pensada para igualar la precisión del checkpoint FP8 original, pero no se han publicado evaluaciones de calidad (perplejidad, benchmarks) que lo confirmen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face (no se proporciona URL directa en la información disponible)
