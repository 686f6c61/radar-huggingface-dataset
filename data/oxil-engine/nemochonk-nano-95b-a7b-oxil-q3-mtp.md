# oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP

## Resumen

NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP es un empaquetado cuantizado en precisión mixta del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (familia Mistral 5 Nano, configuración 95B-A7B con arquitectura MoE) publicado por oxil-engine. Está construido específicamente para el runtime OXIL sobre Apple Silicon con Direct Metal 4, sin dependencia de libmlx, y está pensado para ejecutarse 100 % residente en un Mac de 64 GB con 0 MB de swap.

El paquete ocupa 44,17 GiB repartidos en 5 shards. Los expertos enrutados (28 x 512 = 14.336 expertos) se cuantizan a 3 bits con recorte MSE y group_size=64, mientras que el tronco de alta precisión (8x DSA, 32x GDP H=3, lm_head, routers, embeddings y normas) se preserva en FP8 E4M3 + UE8M0, BF16 o FP32. Incluye además una cabeza especulativa MTP depth=3 integrada con 512 expertos en MXFP4 nativo.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 95B parámetros totales con 7B activos y contexto nativo de 1M tokens en hardware de consumo Apple Silicon, con paridad numérica medida frente al modelo nativo (KL = 3,22e-7) y soporte de tool calling, modo de razonamiento y decodificación especulativa sin modelo borrador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 8x DSA (Dynamic Sparse Attention + Lightning Indexer), 32x GDP (Gated DeltaProduct, H=3), Wide Residual de 3 streams y cabeza especulativa MTP depth=3 integrada |
| Parametros totales | 95B (según nomenclatura del modelo base 95B-A7B) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1M nativo (medido en el pack hasta 524K+ con KV cache TQ4) |
| Tipos de cuantizacion | Q3 mixed: expertos MoE en 3-bit MSE-clipped affine (group_size=64, escala y sesgo BF16); tronco en FP8 E4M3 + UE8M0 (bloque 32), BF16/FP32; MTP en MXFP4 nativo; KV cache TQ4 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (tag `license: other`) |
| Formato de pesos | Shards propietarios OXIL para Direct Metal 4 (5 shards, 44,17 GiB); no se indica disponibilidad en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parámetros totales con 7B activos, perteneciente a la familia Mistral 5 Nano. La arquitectura combina atención dispersa dinámica (8 capas DSA con Lightning Indexer), capas Gated DeltaProduct (32 capas con H=3) y conexiones residuales de tres streams (Wide Residual). El pack cuantizado mantiene los expertos enrutados (28 capas x 512 expertos) en 3 bits con recorte MSE y preserva en alta precisión las proyecciones grandes, routers, embeddings, normas y la cabeza lm_head.

La innovación principal del paquete es la integración de una cabeza de predicción multi-token (MTP depth=3) con 512 expertos en MXFP4 nativo, que actúa como modelo borrador para decodificación especulativa sin necesidad de un draft model externo. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización se validó frente a un oráculo CPU FP32 (KL = 5,63e-7 con FP8 KV y KL = 8,93e-6 con TQ4 KV) y frente al modelo nativo MXFP4 (KL = 3,22e-7, top1 coincidente).

## Capacidades

- Generación de texto conversacional en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Generación de código: 160/164 en HumanEval (97,56 % pass@1) con effort=low y temperatura 0,0.
- Razonamiento complejo y algoritmia: 4/5 en pruebas de razonamiento duro con effort=high, incluyendo cálculo modular combinatorio y LCA con binary lifting.
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking: false` (0 tokens de razonamiento filtrados).
- Tool calling y function calling con etiquetas [TOOL_CALLS] y [ARGS], con streaming SSE de thinking y tool_use.
- Soporte de agentes: compatible con Claude Code mediante endpoint nativo Anthropic /v1/messages, GitHub Copilot CLI con BYOK y OpenCode mediante OpenAI /v1/chat/completions.
- Contexto largo: ventana nativa de 1M tokens, con pruebas de NIAH a 32K y sesiones calientes medidas hasta 268K.
- Decodificación especulativa MTP depth=3 integrada, sin modelo borrador externo.
- Batching continuo con secuencias de longitud irregular (B=4, B=8) y modo SWARM B=3.
- No incluye visión: el pack omite intencionadamente los pesos ViT de 30 bloques (3,11 GiB) del modelo base.

## Casos de uso

- Agente de programación en local sobre Mac: el pack se integra con Claude Code, OpenCode y Copilot CLI mediante los endpoints /v1/messages y /v1/chat/completions, con tool calling nativo y decodificación especulativa que mantiene 42-61 tok/s en decodificación de código con razonamiento activado o desactivado.
- Asistencia sobre repositorios grandes: con contexto nativo de 1M tokens y KV cache TQ4 (860 MiB a 128K, 1.278 MiB a 268K), el modelo puede cargar múltiples ficheros fuente y mantener TTFT de 595,6 ms a 128K en sesiones calientes.
- Análisis de documentos extensos y resúmenes multi-turno: el contexto de hasta 524K+ medido permite procesar libros técnicos, contratos o informes completos sin troceado, con 0 MB de swap en un Mac de 64 GB.
- Servidor de inferencia personal con batching: el batching continuo con secuencias irregulares alcanza 78,8 tok/s con B=4 y 83,7 tok/s con B=8, adecuado para servir a varios usuarios o procesos en una estación de trabajo.
- Automatización de tareas de razonamiento matemático y algorítmico: el modo effort=high resuelve problemas de combinatoria modular y estructuras de datos, útil en pipelines de verificación de soluciones o generación de tests.
- Atención al cliente multilingüe: el soporte de 10 idiomas y las conversaciones multi-turno con contexto largo permiten gestionar hilos de soporte con historial extenso y llamadas a herramientas para consultar sistemas internos.
- Evaluación y benchmarking de cuantizaciones: las métricas de paridad numérica (KL frente a oráculo FP32 y frente al modelo nativo) permiten usar el pack como referencia para validar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M1 Max de 64 GB (GPU de 32 núcleos, macOS 27.0.1, OXIL v0.1.9, kv=tq4):

| Prueba | Resultado |
|---|---|
| Paridad CPU FP32 vs Metal 4 (FP8 KV) | KL = 5,63e-7, 5/5 top-5 |
| Paridad CPU FP32 vs Metal 4 (TQ4 KV) | KL = 8,93e-6, top1 coincidente |
| Logits KL vs modelo nativo MXFP4 | 3,22e-7, top1 coincidente |
| HumanEval (164 problemas, effort=low, temp=0.0) | 160/164 (97,56 % pass@1), 36,86 tok/s de media |
| Razonamiento duro y algoritmia (effort=high) | 4/5 aprobados |
| Agentic tool calling y Claude Code | PASS |
| Carga en frío (mmap zero-copy) | 0,6-1,2 s |
| Prefill en frío 1K / 16K | 168,2 tok/s / 223,3 tok/s |
| Decodificación de código B=1 (MTP depth=3, thinking off / on) | 61,1 tok/s / 42,2-52,3 tok/s |
| Batching continuo B=4 / B=8 / SWARM B=3 | 78,8 / 83,7 / 69,8 tok/s |
| TTFT en sesión caliente 16K / 128K / 268K | 29,3 ms / 595,6 ms / 1.139,6 ms |
| NIAH 32K | 2/2 (100 %), prefill 205 tok/s |
| M5 Pro 64 GB (prueba independiente, v0.2.1+) | 727 tok/s prefill 14,8K en frío, 59,0 tok/s decodificación, 80/80 (100 %) precisión texto/código |

## Requisitos de hardware

- VRAM/unified memory: 44,17 GiB de pesos en 5 shards; recomendado Mac de 64 GB para mantener el modelo residente con 0 MB de swap y contexto de 128K-524K.
- Alternativa de menor huella: el pack mistral5-q2.5 (34,94 GiB, 2,60 bpw FITQ Trellis) está pensado para Mac de 48 GB o más.
- Alternativa de mayor fidelidad: el pack mistral5-native (59,0 GiB, MXFP4 + FP8 oficial) requiere Mac de 96-128 GB y añade los pesos ViT de visión.
- GPU compatibles: Apple Silicon M1 a M6 con macOS 26/27 (Direct Metal 4); no se indica soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Mac de 64 GB (M1 Max medido); no aplica a RTX 4090 ni similares por la dependencia de Metal 4.
- Opciones de despliegue: runtime OXIL v0.1.9+ (instalación vía Homebrew: `brew install zach0028/oxil/oxil`), con endpoints compatibles OpenAI /v1/chat/completions y Anthropic /v1/messages. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 61,1 tok/s en M1 Max con MTP depth=3 (thinking off) y 59,0 tok/s en M5 Pro; prefill de 168-223 tok/s en M1 Max y 727 tok/s en M5 Pro a 14,8K; TTFT de 29,3 ms a 16K y 595,6 ms a 128K en sesión caliente.
- KV cache: 59,1 MiB a 16K, 860 MiB a 128K y 1.278 MiB a 268K con TQ4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP (este) | 95B totales, 7B activos | 1M nativo | Q3 mixed, 44,17 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime OXIL |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | 1M nativo | MXFP4 + FP8 oficial, 59,0 GiB, incluye visión | licencia del modelo base | Hugging Face |
| NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP | 95B totales, 7B activos | 1M nativo | 2,60 bpw FITQ Trellis, 34,94 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime OXIL |

No se dispone en la información proporcionada de datos de benchmarks comparativos frente a modelos de otras familias (por ejemplo, otros MoE de tamaño similar), por lo que la comparación se limita a los tres packs del mismo modelo base.

## Limitaciones y advertencias

- Sin capacidades de visión: el pack omite los pesos ViT de 30 bloques (3,11 GiB); para tareas multimodales hay que usar el pack mistral5-native.
- Dependencia de plataforma: solo funciona con el runtime OXIL sobre Apple Silicon con Direct Metal 4; no hay formato GGUF, safetensors estándar ni soporte documentado para vLLM, llama.cpp o TGI.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (etiquetada como `other`); es necesario revisar los términos antes de cualquier uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinación en la información disponible.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Cuantización agresiva en expertos: los expertos MoE están en 3 bits, lo que puede degradar tareas sensibles a precisión numérica fina; el autor reporta KL = 3,22e-7 frente al modelo nativo, pero no hay evaluación exhaustiva por dominio.
- Contexto efectivo: aunque el contexto nativo es de 1M, las mediciones publicadas llegan a 268K de TTFT y NIAH a 32K; el rendimiento más allá de 524K no está verificado en la información disponible.
- Modo de razonamiento: con thinking activado la decodificación baja de 61,1 a 42,2-52,3 tok/s; conviene desactivarlo en tareas de baja latencia.
- Estado del proyecto: el runtime OXIL está en versiones tempranas (v0.1.9-v0.2.3) y parte de las métricas provienen de pruebas del propio autor o de contribuciones comunitarias.

## Enlaces

- Hugging Face: https://huggingface.co/oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack Q2.5 alternativo: https://huggingface.co/oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP
- Repositorio GitHub (Apache-2.0): https://github.com/zach0028/oxil
- Sitio del proyecto: https://oxil.dev
- Leaderboard de Mac: https://oxil.dev/leaderboard
- Benchmarks comunitarios: https://github.com/zach0028/oxil/discussions/3
- Artículo sobre contexto de 500K en NVMe: https://oxil.dev/writing/500k-cold-resume
- Notas de versión v0.2.3: https://oxil.dev/releases/v0-2-3
