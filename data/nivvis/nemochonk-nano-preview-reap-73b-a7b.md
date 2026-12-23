# nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B

## Resumen

NemoChonk-Nano-Preview-REAP-73B-A7B es una variante podada (pruned) del modelo multimodal Mistral NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario nivvis en Hugging Face. El modelo base, desarrollado por Mistral AI, es un MoE (mixture of experts) con 7B de parámetros activos y capacidades de visión (image-text-to-text); esta versión aplica la técnica de poda REAP para eliminar el 25 % de los expertos enrutados (de 512 a 384 por capa), reduciendo el tamaño a 72,6B de parámetros del modelo de lenguaje (76,8B totales incluyendo visión y MTP).

El objetivo de la poda es hacer que el modelo quepa en hardware de consumo concreto: 2× RTX 5090 (64 GB de VRAM total), manteniendo la caché KV de 620K tokens, la capacidad de visión y la decodificación especulativa MTP de 3 tokens. Los pesos conservan la compresión nativa de Mistral (tronco MXFP8 + expertos enrutados MXFP4 empaquetados) sin requantización, preservándolos bit a bit.

Su relevancia radica en la mejora sobre la metodología REAP original de Cerebras: la variante publicada usa una puntuación ponderada (`weighted_ean_up_rms_sum`) que reduce la divergencia de salida (JSD) un 1,84× frente a la poda REAP vanilla al mismo porcentaje de poda, con una calidad de salida del 85,94 % de coincidencia top-1 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP, variante podada REAP |
| Parametros totales | 72,6B (modelo de lenguaje) / 76,8B (incluyendo visión y MTP) |
| Parametros activos | 7B |
| Longitud de contexto | 262.144 tokens (verificado prefill needle de 48K) |
| Tipos de cuantizacion | MXFP8 (tronco) + MXFP4 empaquetado (expertos enrutados), nativos de Mistral, sin requantizacion |
| Idiomas soportados | En, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Safetensors (3 shards, ~47,4 GiB en disco) |

## Arquitectura y entrenamiento

El modelo deriva de Mistral NemoChonk-Nano-95B-A7B-Preview, un MoE con 28 capas principales más 1 capa MTP (multi-token prediction), con 512 expertos enrutados originales y 7B de parámetros activos por token. La variante REAP-73B-A7B elimina el 25 % de los expertos (512 → 384) en todas las capas MoE, con alineación a tensor parallel hasta TP=16. Conserva la compresión nativa MXFP8 del tronco y MXFP4 empaquetado de los expertos, sin requantización, lo que preserva los pesos bit a bit respecto al modelo base.

La innovación técnica principal es la mejora sobre la metodología REAP de Cerebras: en lugar de la media por token (`sum / freq`), se usa `weighted_ean_up_rms_sum`, una norma de activación ponderada por el router en el espacio Gram post-`routed_expert_norm` × `W_up` (proyección latente 768 → 3072). Usar la energía total en lugar de la media por token evita que expertos atípicos poco frecuentes desplacen a expertos de alta frecuencia en un MoE de 512 expertos. La calibración se realizó sobre 1,05M de tokens (512 × 2048) en 10 dominios con el formato nativo Mistral v15. No se dispone de información sobre el entrenamiento original del modelo base (tokens, dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max; por defecto high)
- Comprensión de imágenes (pipeline image-text-to-text); se puede desactivar con `--language-model-only` si no se necesita
- Tool calling / function calling soportado nativamente en vLLM (`--enable-auto-tool-choice --tool-call-parser mistral`)
- Decodificación especulativa MTP de 3 tokens con tasa de aceptación de 2,1–2,3
- Ventana de contexto extremadamente larga: 262.144 tokens con hasta 620K tokens de caché KV en 2× RTX 5090 (2,36× sobre 256K)
- Multilingüe: más de 40 idiomas, incluido el castellano
- Modo razonamiento con parser específico (`--reasoning-parser mistral`)

## Casos de uso

- Asistentes con documentos muy largos: con 262K de contexto y 620K tokens de caché KV, permite analizar contratos, informes técnicos o bases de código completas en una sola sesión, con prefix caching para reutilizar contexto entre peticiones.
- RAG de alta fidelidad: el prefill needle de 48K tokens verificado garantiza recuperación fiable de información en ventanas grandes, adecuado para sistemas de búsqueda sobre corpus internos.
- Agentes con tool calling: el soporte de function calling y el razonamiento multi-paso con niveles de esfuerzo lo hacen apto para pipelines de agentes que encadenan llamadas a herramientas.
- Atención al cliente multilingüe: soporta más de 40 idiomas con razonamiento configurable, útil para gestionar conversaciones multi-turno en varios mercados desde un único despliegue.
- Análisis de imágenes y documentos multimodales: el pipeline image-text-to-text permite combinar capturas, gráficos o documentos escaneados con instrucciones textuales.
- Inferencia local en estación de trabajo: dimensionado para 2× RTX 5090, permite servir el modelo on-premise sin hardware de centro de datos, con throughput agregado de 235–352 tok/s con 4–9 peticiones concurrentes.
- Generación de código y matemáticas: los benchmarks de dominio muestran JSD muy bajo en código (0,0022) y matemáticas (0,0020) frente al modelo base, indicando fidelidad en estos dominios.

## Benchmarks y rendimiento

Resultados de calidad publicados por el autor (eval_v3, 73.728 tokens held-out, vocabulario completo de 262K, comparado contra el modelo base Nano):

| Variante | % poda | Disco / VRAM (GiB) | JSD ↓ | KL ↓ | Top-1 ↑ | JSD term | JSD swe | JSD math | JSD code | JSD c4en | JSD mult |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Nano (E=512) | 0,0 % | 59,0 / 57,6 | 0,0000 | 0,0000 | 100,00 % | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| REAP vanilla E=408 | 20,3 % | 49,5 / 48,2 | 0,0673 | 0,5275 | 80,32 % | 0,0051 | 0,0162 | 0,0038 | 0,0019 | 0,0417 | 0,0707 |
| REAP vanilla E=384 | 25,0 % | 47,4 / 46,1 | 0,0784 | 0,6077 | 78,12 % | 0,0065 | 0,0205 | 0,0049 | 0,0027 | 0,0525 | 0,0990 |
| REAP-77B-A7B (weighted, E=408) | 20,3 % | 49,5 / 48,2 | 0,0352 | 0,2610 | 87,73 % | 0,0018 | 0,0090 | 0,0012 | 0,0013 | 0,0144 | 0,0190 |
| Esta versión (weighted, E=384) | 25,0 % | 47,4 / 46,1 | 0,0425 | 0,3141 | 85,94 % | 0,0024 | 0,0080 | 0,0020 | 0,0022 | 0,0196 | 0,0287 |

Rendimiento verificado en 2× RTX 5090: 619.673 tokens de caché KV (2,36× sobre 256K), 235–352 tok/s agregados con 4–9 peticiones concurrentes, aceptación MTP de 2,1–2,3. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: ~46,1 GiB para los pesos (23,0 GiB por GPU en 2 GPUs); ~24,6 GiB por GPU cargado en vLLM incluyendo MTP, dejando 3,62 GiB por GPU para caché KV (619.673 tokens en 2× RTX 5090 de 32 GB)
- GPUs recomendadas: 2× RTX 5090 (SM120, requiere parche sm120.patch y CUDA 13.0+); GPUs de centro de datos H100/H200/B200/GB200 no necesitan el parche; la variante hermana REAP-283B requiere 2× 96 GB
- Cabe en GPUs de consumo: sí, específicamente dimensionado para 2× RTX 5090 (64 GB totales)
- Despliegue: vLLM mediante el fork de preview `mistral/Mistral5-NemoChonk-Preview` (commit 16916ca); el vLLM upstream estándar aún no soporta Mistral 5. No se menciona soporte para llama.cpp, Ollama o TGI
- Throughput: 235–352 tok/s agregados con 4–9 peticiones concurrentes; prefill verificado con needle de 48K tokens
- Ajustes recomendados en 32 GB: `--no-enable-extensible-kv-cache` (evita reserva de 5,2 GiB al arrancar), `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` y `expandable_segments:True` (evitan OOM en prefill de contexto largo)

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Poda | Contexto | VRAM pesos | Licencia |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-Preview-REAP-73B-A7B (este) | 76,8B totales | 7B | 25 % REAP mejorado | 262K | ~46,1 GiB | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 76,8B LM+visión+MTP | 7B | Sin podar (512 expertos) | no disponible | 57,6 GiB | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-Preview-REAP-77B-A7B | ~77B | 7B | 20,3 % REAP mejorado | no disponible | 48,2 GiB | no disponible |
| NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8 | 283B | 24B | 34,4 % REAP + MXFP8 | no disponible | 158,5 GiB | no disponible |

Comparado con el modelo base, esta versión sacrifica un 14 % de coincidencia top-1 (85,94 % vs 100 %) a cambio de un 20 % menos de VRAM y caber en 2× RTX 5090. Frente a la variante REAP-77B (poda del 20,3 %), ofrece menor calidad (JSD 0,0425 vs 0,0352) pero menor huella de memoria.

## Limitaciones y advertencias

- La poda del 25 % reduce la fidelidad de salida: solo el 85,94 % de coincidencia top-1 respecto al modelo base, con mayor degradación en el dominio multilingüe (JSD 0,0287) que en código o matemáticas
- Requiere el fork de preview de vLLM de Mistral con commit específico; el vLLM estándar no es compatible, lo que añade fricción de mantenimiento en producción
- En GPUs Blackwell de consumo (SM120) es necesario aplicar un parche de 4 archivos y usar CUDA 13.0+, lo que limita la portabilidad
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; deben revisarse los términos exactos en LICENSE.md antes de uso comercial
- Riesgo de alucinación, sesgos y limitaciones de idioma específicos del modelo: no disponibles en la información proporcionada
- El modelo base es un preview de Mistral, por lo que tanto la arquitectura como el soporte de inferencia pueden cambiar
- El prefill needle solo está verificado hasta 48K tokens; el comportamiento con contexto cercano a 262K no está documentado

## Enlaces

- Modelo: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM para Mistral 5: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Variante hermana Flash: https://huggingface.co/nivvis/NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8
- Variante hermana Nano 77B: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-77B-A7B (enlace truncado en la model card)
- Licencia: LICENSE.md en el repositorio del modelo
- Parche SM120: archivo sm120.patch incluido en el repositorio del modelo
