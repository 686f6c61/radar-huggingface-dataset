# OpenTensorLab/Qwen4-35B-A3B-GPTQ

## Resumen

Qwen4-35B-A3B-GPTQ es una cuantización de pesos en 4 bits (W4A16) del modelo multimodal Qwen4-35B-A3B, desarrollada por OpenTensorLab mediante Intel AutoRound en modo RTN (Round-To-Nearest) con una sola iteración. El modelo base, de arquitectura MoE (Mixture of Experts), cuenta con 35.000 millones de parámetros totales y 3.000 millones activos por token, e incorpora además un embedding N-gram PLE de 20.000 millones de parámetros y una capa MTP (Multi-Token Prediction) de 2.000 millones. La cuantización reduce el peso en disco a 65,8 GB y permite servir el modelo en una única GPU profesional.

El interés de esta ficha radica en que es una de las primeras cuantizaciones publicadas de la familia Qwen4, con soporte explícito para vLLM mediante una imagen Docker específica (`vllm/vllm-openai:qwen4`). El modelo conserva en BF16 los componentes sensibles a precisión (encoder visual, capas de atención lineal Gated DeltaNet, routers MoE, indexadores de Qwen Sparse Attention, cabecera MTP y `lm_head`), cuantizando únicamente los expertos enrutados de las 40 capas MoE y las proyecciones de las 10 capas QSA.

La relevancia actual estriba en que demuestra que un modelo multimodal de 35B con atención dispersa y decodificación especulativa puede desplegarse con 25,84 GiB de pesos en GPU y generar a 300-400 tok/s en un solo acelerador, manteniendo licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Qwen Sparse Attention (QSA), Gated DeltaNet linear attention, Manifold-Constrained Hyper-Connections, Parameterized Lexical Embedding (PLE) y Multi-Token Prediction (MTP) |
| Parametros totales | 35B en el modelo base; 27.873.163.155 en los safetensors del repo cuantizado |
| Parametros activos | 3B por token (más 20B del embedding N-gram PLE y 2B de la capa MTP) |
| Longitud de contexto | Hasta 32k tokens verificados en el ejemplo de despliegue vLLM |
| Tipos de cuantizacion | W4A16, group_size=128, sym=True, formato auto_gptq (GPTQ/RTN) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout auto_gptq); librería transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de mezcla de expertos, cada una con 256 expertos enrutados más expertos compartidos. Incorpora innovaciones destacables: Qwen Sparse Attention (QSA) en 10 capas con indexadores dedicados, capas de atención lineal Gated DeltaNet, conexiones hiperbólicas con restricción de variedad (Manifold-Constrained Hyper-Connections) y un embedding léxico parametrizado (PLE) con una tabla N-gram de 10 millones de entradas. Además, incluye una cabeza de predicción multi-token (MTP) que actúa como modelo borrador para decodificación especulativa.

El proceso de cuantización emplea Intel AutoRound 0.18.0.dev355 en modo RTN con `iters=1`, sin el refinamiento SignRound multi-iteración. Se calibró sobre `NeelNanda/pile-10k` con 256 muestras y longitud de secuencia 2048. Se cuantizaron 30.760 de las 31.434 capas lineales: los expertos enrutados de las 40 capas MoE y las proyecciones q/k/v/o de las 10 capas QSA. El resto se preservó en BF16 por precisión y compatibilidad con kernels (encoder visual, `linear_attn`, routers, expertos compartidos, hiper-conexiones, indexadores QSA, PLE, MTP y `lm_head`). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`: xhigh, high, low, off).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), gracias al encoder visual preservado en BF16.
- Generación de código y matemáticas, con soporte para tool calling y function calling (parsers `qwen4` en vLLM).
- Soporte de agentes y razonamiento multi-paso mediante `--enable-auto-tool-choice` y modo thinking.
- Decodificación especulativa con MTP (3 tokens borrador, aceptación media de 2,39-2,85 tokens).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: embedding N-gram PLE de 20B parámetros con 10M entradas, offloaded a RAM host por vLLM.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o imágenes junto a texto en conversaciones multi-turno, aprovechando los 32k tokens de contexto y el modo thinking para respuestas razonadas.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines CI/CD mediante la API OpenAI-compatible de vLLM, con `reasoning_effort` ajustable para equilibrar latencia y calidad.
- Agentes autónomos con uso de herramientas: la combinación de function calling, razonamiento multi-paso y decodificación especulativa MTP permite bucles agente-herramienta con throughput de 300-400 tok/s en un solo stream.
- Análisis de documentos con imágenes: al conservar el encoder visual en BF16, es adecuado para extraer información de facturas, gráficos o diagramas junto a texto largo.
- Asistente de razonamiento técnico: el modo thinking con `reasoning_effort=xhigh` sirve para tareas de matemáticas, depuración o planificación que requieren cadenas de razonamiento largas.
- Despliegue en una sola GPU profesional: con 25,84 GiB de pesos y 54,24 GiB de caché KV fp8, permite servir hasta 57,6 conversaciones concurrentes a 32k contexto en una RTX PRO 600.
- Prototipado e investigación: al ser Apache 2.0 y estar cuantizado en W4A16, facilita experimentación con modelos MoE multimodales sin infraestructura de múltiples GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos son de inferencia:

| Métrica | Valor |
|---|---|
| Pesos en GPU + memoria no-torch | 25,84 GiB |
| Memoria pico de activación + CUDA graphs | 5,29 GiB (3,41 + 1,88) |
| Caché KV fp8 disponible | 54,24 GiB (1.843.200 tokens, 57,60x concurrencia a 32K) |
| Aceptación MTP media | 2,39-2,85 tokens por paso |
| Throughput single-stream | 300-400 tok/s |
| GPU de referencia | RTX PRO 600, `--gpu-memory-utilization 0.90`, `--max-model-len 32k` |

## Requisitos de hardware

- VRAM estimada para inferencia: ~26 GiB para pesos (W4A16) más activaciones y CUDA graphs (~5,3 GiB), con caché KV fp8 adicional según concurrencia y contexto.
- GPU recomendadas: RTX PRO 600 (verificada), A100 80GB, H100 80GB; se requiere una GPU con al menos ~40 GiB libres para el despliegue de referencia.
- Cabe en GPU consumer de gama alta (RTX 4090 24GB) solo con contexto reducido y baja concurrencia; el ejemplo verificado usa una RTX PRO 600.
- Opciones de despliegue: vLLM exclusivamente, mediante la imagen `vllm/vllm-openai:qwen4` (las versiones estables de vLLM aún no incluyen `Qwen4MoeForConditionalGeneration`). Requiere `--dtype bfloat16`, `--trust-remote-code` y `--kv-cache-dtype fp8`.
- Latencia y throughput: 300-400 tok/s single-stream con MTP (`num_speculative_tokens=3`); no se dispone de datos de latencia por token ni de throughput agregado a alta concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ (este) | 35B totales / 3B activos (MoE) | 32k verificado | Apache 2.0 | safetensors GPTQ W4A16 | Hugging Face, vLLM imagen qwen4 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización RTN con `iters=1` no aplica el refinamiento SignRound multi-iteración, por lo que la pérdida de calidad frente al modelo base puede ser mayor que en cuantizaciones AutoRound estándar; no se han publicado evaluaciones comparativas.
- Requiere una imagen Docker específica de vLLM (`vllm/vllm-openai:qwen4`); las versiones estables no soportan la arquitectura Qwen4 MoE + QSA + PLE.
- Obligatorio `--dtype bfloat16`: el kernel QSA lanza `NotImplementedError` en float16.
- El embedding N-gram PLE de 10M entradas se offloadea a RAM host, lo que incrementa los requisitos de memoria del sistema anfitrión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de robustez para esta cuantización.
- Idiomas soportados no disponibles en la información; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias (vLLM custom) deben verificarse por separado.
- El throughput de 300-400 tok/s corresponde a single-stream en una RTX PRO 600; el rendimiento agregado a alta concurrencia no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTensorLab/Qwen4-35B-A3B-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper AutoRound: https://arxiv.org/abs/2309.05516
- RunPod: https://runpod.io
