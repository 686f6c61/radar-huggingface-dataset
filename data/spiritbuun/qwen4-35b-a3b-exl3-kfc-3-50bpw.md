# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.50bpw es una cuantización de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, un transformer MoE (mixture of experts) de la familia Qwen4 con 35B parámetros totales y 3B activos por token. La cuantización ha sido desarrollada por el usuario spiritbuun mediante la técnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina BlockLDLQ bidireccional con asignación fraccionaria óptima de bits por experto y calibración logit-KL.

El checkpoint está orientado a inferencia en GPUs de consumo y entornos con VRAM limitada: el núcleo del decodificador ocupa 14,86 GiB de VRAM, frente a los 18,15 GB de pesos en disco. Incluye una tabla PLE `ng8` sin pérdida alojada en RAM del host (20,80 GB) y una cabeza MTP de decodificación especulativa destilada on-policy de 254 MiB, lo que permite acelerar la generación sin coste adicional de VRAM en GPU.

Su relevancia radica en que, según la model card, domina la frontera de Pareto en calidad frente a cuantizaciones EXL3, EXLR8, REXL3, FITQ y TQ existentes, igualando cuantizaciones GGUF dinámicas de Unsloth con entre 5 y 7 GiB menos de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP de decodificación especulativa |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-KFC a 3,50 bpw con expertos MoE de bits mixtos (`K ∈ {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}`), `lm_head` a K=8, `embed_tokens` y vision encoder en BF16, tabla PLE `ng8` sin pérdida en RAM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 `mul1` trellis tensors), librería `exllamav3` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos por token. Esta cuantización aplica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina BlockLDLQ bidireccional con Kronecker-Fisher, asignación fraccionaria globalmente óptima de bits por experto (`mul1`), calibración logit-KL con `svh` de coste cero en bytes, tabla PLE `ng8` residente en host y una cabeza MTP (`c93e56`) destilada on-policy de 254 MiB para decodificación especulativa.

El checkpoint conserva intactos el `embed_tokens` en BF16, el encoder visual `model.visual` en BF16 y el `lm_head` a K=8 (`hK8`). Los expertos MoE usan bits mixtos por experto, incluyendo valores semienteros (2,5 y 3,5), lo que requiere motores EXL3 con soporte de `MultiLinear` despachado por experto en `BlockSparseMLP`. La evaluación de calibración se realizó sobre un conjunto held-out de 33 modelos y 10 familias (`sealed_v3_140`, 286.580 tokens en 7 dominios).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B; sin datos específicos publicados).
- Generación de código (heredada del modelo base; sin datos específicos publicados).
- Capacidades de visión: el checkpoint incluye el encoder visual `model.visual` en BF16.
- Decodificación especulativa mediante cabeza MTP destilada on-policy (254 MiB).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con 14,86 GiB de VRAM para el núcleo del decodificador, el modelo cabe en GPUs de 24 GB (RTX 4090, RTX 3090) dejando margen para el contexto KV y el encoder visual, lo que permite servir un MoE de 35B en hardware de escritorio.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con la ventana de contexto del modelo base (no disponible en la información), manteniendo la tabla PLE en RAM del host sin penalizar la VRAM.
- Generación de código asistida: integrable en entornos de desarrollo locales con `buun-llama-cpp` o `REXL3`, aprovechando la decodificación especulativa MTP para reducir la latencia por token en completado de código.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible de la técnica EXL3-KFC, con métricas publicadas de KLD mediana (0,009935) y flips de alta confianza `p≥0,90` (0,065%) sobre el conjunto `sealed_v3_140`.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad frente al modelo base en dominios específicos, dado que la model card publica comparativas con EXLR8, REXL3, FITQ y TQ.
- Servicio local con API OpenAI-compatible: el servidor `llama-server` de `buun-llama-cpp` expone el modelo en el puerto 8080 con `-ngl 99 -fa on`, apto para prototipado y herramientas de desarrollo que consuman endpoints de chat.
- Procesamiento de documentos con imágenes: el encoder visual BF16 permite tareas de comprensión de imagen-texto en el mismo despliegue, siempre que la VRAM disponible cubra el encoder además del núcleo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval) sobre el conjunto held-out `sealed_v3_140` (140 documentos × 2.048 tokens = 286.580 tokens, 7 dominios):

| Metrica | EXL3-KFC-3.50 (este repo) | EXLR8-4.00 | TurboDerp-4.17 | aktor-FITQ-4.00 |
|---|---:|---:|---:|---:|
| Core GPU VRAM | 14,86 GiB | 17,46 GiB | 17,50 GiB | 16,54 GiB |
| Med KLD ↓ | 0,009935 | 0,010372 | 0,011315 | 0,011141 |
| Mean KLD ↓ | 0,03819 | no disponible | 0,03948 | no disponible |
| Flips `p≥0,90` ↓ | 0,065% | 0,062% | no disponible | 0,095% |

Resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.): no se han publicado en la información disponible.

## Requisitos de hardware

- VRAM para el núcleo del decodificador (40 capas de texto + `lm_head`): 14,86 GiB.
- VRAM completa en GPU (núcleo + `embed_tokens` BF16 + encoder visual BF16 + MTP de 254 MiB): 16,88 GiB.
- RAM del host: aproximadamente 21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB), que se mantiene fuera de la GPU.
- Disco: 18,15 GB de pesos; 38,95 GB incluyendo la tabla PLE.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 3090 (24 GB) caben con margen para contexto KV; A100/H100 sobran holgadamente. En GPUs de 16 GB no cabe la configuración completa con encoder visual.
- Opciones de despliegue: `buun-llama-cpp` (recomendado, con soporte nativo de MTP especulativo y PLE en host) y `REXL3`. ExLlamaV3 estándar (v1.7.4) soporta Qwen4-35B-A3B, PLE `ng8`, MTP y pesos `mul1` semienteros, pero requiere despacho `MultiLinear` por experto en `BlockSparseMLP` para cargar los expertos de bits mixtos a velocidad completa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Core GPU VRAM | Med KLD ↓ | Flips `p≥0,90` ↓ | Licencia |
|---|---|---:|---:|---:|---|
| EXL3-KFC-3.50 (este repo) | EXL3-KFC 3,50 bpw | 14,86 GiB | 0,009935 | 0,065% | Apache 2.0 |
| EXLR8-4.00 (kindlingai) | EXLR8 4,00 bpw | 17,46 GiB | 0,010372 | 0,062% | no disponible |
| TurboDerp-4.17 | EXL3 4,17 bpw | 17,50 GiB | 0,011315 | no disponible | no disponible |
| aktor-FITQ-4.00 | FITQ 4,00 bpw | 16,54 GiB | 0,011141 | 0,095% | no disponible |
| Unsloth UD-Q4_K_M / UD-Q4_K_XL | GGUF dinámico | 6,3–7,3 GiB más que EXL3-KFC-3.50 | no disponible | no disponible | no disponible |

Según la model card, EXL3-KFC-3.50 iguala a EXLR8-4.00 en Mean KLD y flips de alta confianza usando 2,60 GiB menos de VRAM, y supera a TurboDerp-4.17 y aktor-FITQ-4.00 en KLD mediana con 2,64 y 1,68 GiB menos de VRAM respectivamente.

## Limitaciones y advertencias

- Compatibilidad de motor restringida: los expertos MoE con bits mixtos por experto y valores semienteros (2,5 y 3,5) requieren motores EXL3 con soporte de `MultiLinear` despachado por experto; ExLlamaV3 estándar v1.7.4 necesita parche para cargar a velocidad completa.
- La tabla PLE `ng8` (20,80 GB) debe residir en RAM del host; sin al menos ~21 GiB de RAM libre el despliegue no es viable.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo base y está marcado como no verificado en Hugging Face.
- Riesgo de alucinación: inherente al modelo base; no hay datos específicos publicados para esta cuantización.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La evaluación de fidelidad se limita a 286.580 tokens en 7 dominios; el rendimiento en tareas downstream no está medido en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3.00 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Tier 3.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor REXL3: https://github.com/REXL3/REXL3
