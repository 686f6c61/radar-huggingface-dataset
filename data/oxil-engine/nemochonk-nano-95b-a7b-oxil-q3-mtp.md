# oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP

## Resumen

NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP es un empaquetado cuantizado en precisión mixta del modelo base Mistral 5 Nano 95B-A7B (mistralai/NemoChonk-Nano-95B-A7B-Preview), distribuido por el usuario oxil-engine para su uso con el runtime OXIL sobre Apple Silicon mediante Direct Metal 4. Se trata de un transformer MoE de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token, contexto nativo de 1M de tokens y una cabeza especulativa MTP (multi-token prediction) de profundidad 3 integrada en los pesos.

La relevancia de este paquete radica en que comprime el modelo a 44,17 GiB para que quepa íntegramente en un Mac de 64 GB de RAM unificada sin swap, manteniendo el tronco de alta precisión (FP8/BF16) y cuantizando solo los expertos enrutados del MoE a 3 bits. La model card reporta una paridad numérica muy alta frente al modelo original (KL de 3,22e-7) y un 97,56% de pass@1 en HumanEval, lo que lo convierte en una opción práctica para desarrollo local de agentes de código con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención sparse (8x DSA + Lightning Indexer), 32x GDP (Gated DeltaProduct, H=3), Wide Residual de 3 flujos y cabeza MTP depth=3 |
| Parametros totales | 95B (denominación 95B-A7B) |
| Parametros activos | ~7B (denominación A7B) |
| Longitud de contexto | 1M nativo; medido hasta 524K en OXIL |
| Tipos de cuantizacion | Q3 mixto: expertos MoE en 3-bit MSE-clipped affine (group_size=64), tronco en FP8 E4M3 + UE8M0 / BF16 / FP32, MTP nativo MXFP4 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | 5 shards, 44,17 GiB totales, formato propio de OXIL para Metal 4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral 5 Nano con 95B de parámetros totales y ~7B activos. La arquitectura incorpora mecanismos avanzados: atención sparse dinámica (8x DSA con Lightning Indexer), capas GDP (Gated DeltaProduct) en 32 bloques, conexiones Wide Residual de tres flujos, y una cabeza especulativa MTP de profundidad 3 con 512 expertos que permite decodificación especulativa sin modelo draft externo. El paquete OXIL mantiene el tronco (proyecciones grandes, lm_head, routers, embeddings, norms) en FP8/BF16/FP32 y cuantiza únicamente los 28x512 = 14.336 expertos enrutados a 3 bits con clipping MSE.

El proceso de cuantización de oxil-engine está orientado a Metal 4 en Apple Silicon, con tablas de punteros GPU zero-copy. La model card reporta una divergencia KL de 3,22e-7 respecto al modelo nativo MXFP4 y de 8,93e-6 (KV en TQ4) frente a un oráculo FP32 en CPU. No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (low, high, max; etiquetas think).
- Generación de código: 97,56% pass@1 en HumanEval (160/164).
- Razonamiento matemático y algorítmico avanzado (efort high: 4/5 en problemas duros, incluyendo combinatoria modular y LCA con binary lifting).
- Tool calling y function calling nativo (etiquetas TOOL_CALLS y ARGS), con soporte SSE para thinking + tool_use.
- Soporte de agentes multi-paso y compatible con Claude Code y OpenCode mediante endpoints Anthropic /v1/messages y OpenAI /v1/chat/completions.
- Contexto largo hasta 524K tokens medidos con 100% de acierto en NIAH.
- Capacidades multilingües en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Decodificación especulativa nativa MTP depth=3 sin modelo draft externo.
- No incluye visión: el paquete omite intencionadamente los 3,11 GiB del ViT de 30 bloques.

## Casos de uso

- Agentes de código local en Mac: con 97,56% en HumanEval y soporte de tool calling, puede ejecutar flujos tipo Claude Code u OpenCode en un Mac de 64 GB, con latencias de 42-61 tok/s en decodificación.
- Análisis de repositorios y documentos extensos: el contexto de 1M (medido hasta 524K con NIAH 100%) permite procesar codebases completas o libros técnicos sin troceado.
- Atención al cliente multilingüe: conversaciones multi-turno en 10 idiomas con ventana de contexto amplia y HotSession que reduce el TTFT a 29 ms en 16K.
- Asistencia matemática y algorítmica: resolución de problemas combinatorios y de grafos en modo effort=high, útil en entornos de investigación sin conexión.
- Generación de código en pipelines CI/CD: integrable vía API OpenAI-compatible para revisión de código, generación de tests y refactorización.
- Edición de contexto largo en caliente: el modo HYPIC-M5 permite editar y reempalmar 221K tokens en GPU con TTFT de 73,6 s, útil para agentes que modifican archivos grandes.
- Servicio de inferencia en batching: continuous batching a B=4/B=8 con 78-83 tok/s, adecuado para equipos pequeños que comparten un Mac como servidor local.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| HumanEval (164/164, effort=low, temp=0.0) | 160/164 (97,56% pass@1), 36,86 tok/s medio |
| Razonamiento duro y algoritmos (effort=high) | 4/5 pass |
| Agentic tool calling y Claude Code | PASS |
| Paridad KL vs nativo MXFP4 | 3,22e-7 (top1= match) |
| Paridad KL vs oráculo FP32 (FP8 KV / TQ4 KV) | 5,63e-7 / 8,93e-6 |
| NIAH 32K | 2/2 (100%), 205 tok/s prefill, 49,8 tok/s decode |
| NIAH 128K (131.211 tok) | 2/2 (100%), 171 tok/s prefill, 43,0 tok/s decode |
| NIAH 268K cold restart | 2/2 (100%), 21,5 s TTFT, 32,8 tok/s decode |
| NIAH 268K HYPIC-M5 mid-edit | 2/2 (100%), 73,6 s TTFT, 35,0 tok/s |
| NIAH 524K (524.194 tok) | 2/2 (100%), 103,1 tok/s prefill, 20,6 tok/s decode |
| Cold load (mmap) | 0,6-1,2 s, 0 MB swap |
| Decode corto (B=1, MTP depth=3) | 61,1 tok/s (thinking off) / 42,2-52,3 tok/s (on) |
| Continuous batching (B=4 / B=8) | 78,8 / 83,7 tok/s |
| Warm turn-2 HotSession TTFT (16K / 128K / 268K) | 29,3 ms / 595,6 ms / 1.139,6 ms |

Todos los datos medidos en Apple M1 Max 64 GB, GPU de 32 núcleos, macOS 27.0.1, OXIL v0.1.9, KV cache TQ4.

## Requisitos de hardware

- VRAM/RAM unificada: 44,17 GiB de pesos, más KV cache TQ4 (14,8 MiB a corto contexto; 860 MiB en 128K; 1,85 GiB en 524K). Diseñado para un Mac de 64 GB con 0 MB de swap.
- GPU recomendadas: Apple Silicon M1 a M6 con Metal 4 y macOS 26/27. El benchmark de referencia usa M1 Max de 32 núcleos.
- No cabe en GPU consumer NVIDIA de gama alta (24 GB) por tamaño del paquete; requiere hardware Apple Silicon de 64 GB o superior.
- Opciones de despliegue: exclusivamente OXIL v0.1.9+ (instalable vía Homebrew). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al depender de Direct Metal 4 y del formato propio OXIL.
- Latencia y throughput: cold load 0,6-1,2 s; decode 42-61 tok/s (B=1) y 78-83 tok/s en batching; TTFT de 29 ms en 16K en caliente y hasta 1.139 ms en 268K.
- Alternativa oficial: la variante mistral5-native (59 GiB) para Macs de 96-128 GB incluye visión; hay una variante FITQ t2.5/t2 (~29-36 GiB) anunciada para 36-48 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP | 95B totales / ~7B activos | 1M nativo (524K medido) | mistral-5-ecosystem-open-weight-license | OXIL sobre Apple Silicon |
| Mistral 5 Nano 95B-A7B Preview (nativo) | 95B / ~7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, 59 GiB, incluye visión |
| Variante OXIL FITQ t2.5/t2 (anunciada) | 95B / ~7B activos | 1M | mistral-5-ecosystem-open-weight-license | Próximamente, ~29-36 GiB |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sin visión: el paquete omite los pesos del ViT de 30 bloques; no puede procesar imágenes.
- Dependencia total de OXIL: no es un formato estándar (no GGUF ni safetensors convencional) y requiere el runtime OXIL v0.1.9+ en macOS Apple Silicon.
- Cuantización agresiva en expertos MoE a 3 bits: aunque la paridad reportada es alta (KL 3,22e-7), el comportamiento en dominios fuera de los benchmarks evaluados no está verificado.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar los términos del LICENSE.md antes de uso comercial; no es una licencia open source estándar.
- Riesgo de alucinación no cuantificado en la model card; los benchmarks se centran en código, matemáticas y NIAH.
- Idioma: 10 idiomas declarados, pero no hay evaluación por idioma; el rendimiento en idiomas distintos del inglés no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete recién publicado sin validación comunitaria.
- No hay información sobre sesgos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime OXIL: https://oxil.dev
