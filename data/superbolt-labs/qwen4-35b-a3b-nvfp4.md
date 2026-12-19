# superbolt-labs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización en formato NVFP4 (FP4 de NVIDIA) del modelo Qwen4-35B-A3B, desarrollada por SuperBolt Labs. El modelo base es un MoE híbrido de 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas y una ventana de contexto nativa de 1 millón de tokens, que combina atención dispersa con capas GDN (gated delta network) y admite entrada de imagen y texto.

La cuantización emplea calibración local-Hessian con NVIDIA ModelOpt y se distribuye en cuatro perfiles de precisión ajustados por tarea (`quality_w4a16`, `balanced_w4a8`, `speed_w4a4` y `autoquant_mixed`), con tamaños de entre 25 y 28 GiB. Cada perfil está verificado mediante una matriz de divergencia KL sobre 13.479 tokens de evaluación disjuntos en cinco dominios (código, chat, contexto largo, matemáticas y uso de herramientas) frente al modelo BF16 nativo.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con contexto de 1M en GPUs Blackwell de consumo (RTX 5090 de 32 GiB) con velocidades de decodificación superiores a 300 tok/s en un solo stream, algo inviable con pesos BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (GDN + atención dispersa), 40 capas |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (nativa) |
| Tipos de cuantizacion | NVFP4 (w4a16, w4a8, w4a4, autoquant mixed); KV cache en BF16, FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 / ModelOpt, librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE híbrido que combina capas de atención dispersa con capas GDN (gated delta network), una variante de atención lineal con estado recurrente. Tiene 40 capas y 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. La ventana de contexto nativa es de 1M tokens y el pipeline es image-text-to-text, por lo que admite entradas multimodales de imagen y texto.

Esta versión concreta es una cuantización NVFP4 realizada por SuperBolt Labs con NVIDIA ModelOpt y calibración local-Hessian. Se ofrecen cuatro perfiles de precisión: `quality_w4a16` (pesos FP4, activaciones 16 bits), `balanced_w4a8`, `speed_w4a4` y `autoquant_mixed` (objetivo 5,5B). Según la model card, la verificación se realizó mediante divergencia KL sobre 13.479 tokens disjuntos en cinco dominios frente al BF16 nativo, con umbrales de calidad propios (`PLATINUM` < 0,020, `GOLD` < 0,055, `SILVER` < 0,100). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y uso de herramientas, según la matriz de evaluación de la model card.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Contexto largo nativo de hasta 1M tokens, con evaluación específica del dominio `long_context`.
- Soporte de tool calling / function calling (dominio `tool_use` evaluado).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncar.
- **Generación de código en producción**: con soporte de tool calling y buen rendimiento en el dominio `coding` (KLD 0,0228 en el perfil `quality_w4a16`), puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código.
- **Agentes multi-paso**: la combinación de tool calling, razonamiento y contexto largo permite construir agentes que encadenan llamadas a herramientas y mantienen el estado de la tarea durante muchas iteraciones.
- **Análisis de documentos extensos**: con 1M de contexto y entrada de imagen, es adecuado para procesar informes, contratos o documentación técnica larga, incluyendo páginas escaneadas.
- **Asistente de matemáticas y análisis cuantitativo**: el dominio `math` está evaluado explícitamente (KLD 0,0421 en `quality_w4a16`), lo que lo hace apto para resolución de problemas y explicación de cálculos.
- **Despliegue local en estación de trabajo con RTX 5090**: los perfiles de 25-28 GiB caben en una GPU Blackwell de 32 GiB, permitiendo inferencia privada con más de 300 tok/s en decodificación de un solo stream.
- **Procesamiento por lotes de alto rendimiento**: con concurrencia C=16 se alcanzan 2.050 tok/s agregados en el perfil medido, adecuado para servicios de generación masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona una matriz de divergencia KL frente al BF16 nativo y datos de throughput en RTX 5090.

| Perfil | Tamano | KLD Coding | KLD Tool | KLD Chat | KLD Math | KLD Long-Ctx | Mean KLD | Top-1 | PPL (ref 3,827) | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `quality_w4a16` (main) | ~25 GiB | 0,0228 | 0,0226 | 0,0402 | 0,0421 | 0,0759 | 0,0427 | 92,91% | 3,829 | GOLD |
| `balanced_w4a8` | ~25 GiB | 0,0217 | 0,0246 | 0,0446 | 0,0428 | 0,0814 | 0,0454 | 92,40% | 3,828 | GOLD |
| `speed_w4a4` | ~25 GiB | 0,0333 | 0,0332 | 0,0634 | 0,0590 | 0,1220 | 0,0656 | 91,23% | 3,860 | SILVER |
| `autoquant_mixed` | ~28 GiB | 0,0486 | 0,0476 | 0,0874 | 0,0720 | 0,1642 | 0,0883 | 89,23% | 3,813 | SILVER |

Throughput verificado en RTX 5090 32 GiB con Hyperflare + DFlash2 (`k=7`):

| KV Cache | Prefill 8K | Prefill 32K | Decode C=1 8K | Decode C=1 32K | Agregado C=16 8K | TTFT 8K |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 26.506 tok/s | 27.055 tok/s | 328,7 tok/s | 360,0 tok/s | 2.050,3 tok/s | 309 ms |
| FP8 | 27.390 tok/s | 28.169 tok/s | 337,2 tok/s | 316,8 tok/s | 2.075,9 tok/s | 299 ms |
| NVFP4 | 27.160 tok/s | 27.160 tok/s | 305,1 tok/s | 305,1 tok/s | 2.019,6 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: 25-28 GiB para los pesos según perfil; el KV cache se añade aparte y puede configurarse en BF16, FP8 o NVFP4.
- GPU objetivo: Blackwell SM120/SM121/SM100 (RTX 5090, B200 y equivalentes). El formato NVFP4 requiere soporte nativo de FP4 en hardware.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB con los perfiles de 25-28 GiB, dejando margen para KV cache.
- Opciones de despliegue: Hyperflare, TensorRT-LLM y vLLM según la model card; los scripts de arranque (`flare-nvfp4-5090.sh`) están en el repositorio `superbolt-labs/recipes` de GitHub.
- Latencia y throughput: TTFT de 299-309 ms a 8K y decodificación de 305-360 tok/s en C=1 en RTX 5090; 2.020-2.076 tok/s agregados con C=16.
- Existe una familia de formatos alternativa para otros motores: GGUF (llama.cpp/Ollama), MXFP8 (vLLM/SGLang) y EXL3 (ExLlamaV3/TabbyAPI).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 nativo) | 35B totales / 3B activos | 1M | BF16 safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-NVFP4 (este) | 35B / 3B activos | 1M | NVFP4, 25-28 GiB | Apache 2.0 | Hugging Face (superbolt-labs) |
| Qwen4-35B-A3B-GGUF | 35B / 3B activos | 1M | GGUF (Q2_K_XL a Q8_0, 24,0-55,9 GiB) | Apache 2.0 | Hugging Face (superbolt-labs) |
| Qwen4-35B-A3B-MXFP8 | 35B / 3B activos | 1M | MXFP8-W8A16, 76 GiB | Apache 2.0 | Hugging Face (superbolt-labs) |
| Qwen4-35B-A3B-EXL3 | 35B / 3B activos | 1M | EXL3, 8,6-24,4 GiB VRAM activa | Apache 2.0 | Hugging Face (superbolt-labs) |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto al BF16 nativo; el perfil `autoquant_mixed` alcanza un Mean KLD de 0,0883 y un Top-1 de 89,23%, con degradación notable en contexto largo (KLD 0,1642).
- El formato NVFP4 está restringido a hardware Blackwell (SM120/SM121/SM100); no es ejecutable en GPUs Ampere, Ada u Hopper sin conversión previa.
- Los umbrales de calidad (`PLATINUM`, `GOLD`, `SILVER`) son criterios propios de SuperBolt Labs, no estándares externos.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- La model card incluye etiquetas de razonamiento tipo think que pueden afectar el formato de salida si el cliente no las procesa.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de la familia: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Repositorio de recetas y scripts: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script de arranque: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/flare-nvfp4-5090.sh
- GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- MXFP8: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- EXL3: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
