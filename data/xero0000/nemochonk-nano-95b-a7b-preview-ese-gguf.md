# xero0000/NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF es una cuantización mixta asimétrica en formato GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario xero0000. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token, derivado del ecosistema Mistral, que incorpora una capa MTP (Multi-Token Prediction) nativa de 3 tokens para decodificación especulativa.

La cuantización está específicamente diseñada para el motor Expert Streaming Engine (ESE) v2.5.0 o superior, y aplica una estrategia de cuantización consciente de la activación ReLU² de los expertos enrutados: mantiene los tensores densos en Q8_0/F32, los tensores `ffn_up_exps` en MXFP4 nativo y cuantiza únicamente `ffn_down_exps` a IQ3_K con subescalas no lineales por cada 16 elementos, calibrado con una imatrix de 64 fragmentos y cobertura del 100 % de los 704 expertos.

El resultado es un archivo GGUF único de 47,13 GiB que, según el autor, mantiene una perplejidad en WikiText-2 de 6,230 frente a 6,175 de la referencia canónica Q8_0 + MXFP4 (un incremento del 0,90 %), con una tasa de acuerdo en el token top-1 del 95,65 % y una velocidad de generación de 26,26 tokens por segundo en un rig de tres GPU de consumo. Su relevancia radica en que permite ejecutar un modelo MoE de 95B en hardware de consumo mediante streaming de expertos, algo inviable con cuantizaciones convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) híbrida con GDP, NoPE MQA, activación ReLU² con softcap y capa MTP nativa de 3 tokens |
| Parametros totales | 95B |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | Hasta 131.072 tokens (128K) con FlashKV y streaming híbrido de expertos en CPU |
| Tipos de cuantizacion | Q8_0/F32 (tensores densos), MXFP4 (ffn_up_exps), IQ3_K con subescalas no lineales por cada 16 elementos (ffn_down_exps) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (archivo único de 47,13 GiB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con expertos enrutados que utilizan una activación ReLU al cuadrado con softcap (`relu(16 * tanh(x / 16))²`), en lugar del SwiGLU habitual. Incluye además componentes GDP (Gated Delta Points o similar, denominación del autor), atención MQA (Multi-Query Attention) sin codificación posicional (NoPE), expertos compartidos y una capa MTP (Multi-Token Prediction) nativa que predice 3 tokens de forma reciclada, identificada como `blk.40.*` y compuesta por NoPE MQA, experto compartido y 512 expertos enrutados en MXFP4.

El proceso de cuantización aplicado por xero0000 se basa en el hecho de que, al elevarse al cuadrado la salida de `ffn_up_exps`, el error de cuantización en esa proyección se amplifica y causa aproximadamente el 73 % de la degradación de perplejidad, mientras que `ffn_down_exps` contribuye en torno al 27 % de forma lineal. Por ello, la receta mantiene los 992 tensores densos, GDP, MQA, compartidos, router, normalización, embeddings y salida en Q8_0 o F32, deja `ffn_up_exps` en MXFP4 nativo y cuantiza solo `ffn_down_exps` a IQ3_K. La imatrix de calibración cubre 704 de 704 entradas (el 100 % de los 512 expertos enrutados por capa MoE) en 64 fragmentos. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con soporte de razonamiento multi-paso.
- Decodificación especulativa nativa mediante la capa MTP de 3 tokens (`--spec-type mtp`), con aceleraciones declaradas de 2,2 a 2,7 veces cuando los expertos caben en VRAM.
- Streaming de expertos desde RAM o CPU para ejecutar el modelo en configuraciones de poca VRAM.
- Soporte de contexto largo de hasta 131.072 tokens mediante FlashKV y streaming híbrido de expertos en CPU.
- Plantilla de chat oficial de Mistral 5 incluida (`nemochonk.jinja`) para uso con `--jinja --chat-template-file`.
- Capacidades de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia de un modelo MoE de 95B en hardware de consumo: mediante el streaming de expertos de ESE v2.5.0 y la cuantización mixta, el modelo puede ejecutarse en rigs con 24-25 GiB de VRAM repartidos en varias GPU de consumo, algo imposible con cuantizaciones estándar de 95B.
- Generación de texto con contexto largo: la ventana de 131.072 tokens con FlashKV permite tareas de resumen de documentos extensos, análisis de repositorios completos o conversaciones multi-turno de larga duración.
- Decodificación especulativa de alto rendimiento: la capa MTP nativa de 3 tokens permite acelerar la generación entre 2,2 y 2,7 veces en configuraciones con todos los expertos en VRAM, útil en servicios interactivos con requisitos de baja latencia.
- Re-cuantización comunitaria: el archivo `nemochonk_95b.imatrix.dat` (271 MiB, 704/704 entradas) permite a la comunidad generar nuevas cuantizaciones con cobertura completa de expertos.
- Investigación sobre cuantización consciente de activaciones no lineales: el modelo sirve como caso de estudio de cómo la activación ReLU² amplifica el error de cuantización en proyecciones up y justifica estrategias asimétricas.
- Despliegue en entornos con RAM limitada mediante streaming híbrido CPU: la opción `ESE_EXPERT_HYBRID_CPU=1` con `--n-cpu-moe 41` permite descargar capas MoE a CPU y mantener solo los tensores densos en GPU.

## Benchmarks y rendimiento

El autor publica resultados medidos sobre WikiText-2 (24 fragmentos) con KLD frente a la referencia canónica Q8_0 + MXFP4, y velocidad de generación en un rig de tres GPU de consumo (Ryzen 9 5950X, 46 GiB de RAM, RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB) con ESE v2.5.0:

| Receta / archivo | Tamano | WikiText-2 PPL | ΔPPL | KLD medio | Top-1 igual | tg256 (ESE v2.5.0) | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| Canonico Q8_0 + MXFP4 (referencia) | 49,70 GiB | 6,175 | base | 0,0000 | 100,0 % | 17,20 tok/s | Referencia |
| Q8_MXFP4Up_IQ3KDown-MTP (recomendado) | 47,13 GiB | 6,230 | +0,055 (+0,90 %) | 0,0106 | 95,65 % | 26,26 tok/s (~32-34 en caliente) | Recomendado |
| Q8_0 + MXFP4 (down) + IQ3_K (up) | 45,43 GiB | 6,378 | +0,203 (+3,29 %) | 0,0356 | 92,68 % | no disponible | Descartado |
| Q8_0 + IQ3_K (up+down) compacto | 41,17 GiB | 6,452 | +0,277 (+4,49 %) | 0,0454 | 91,49 % | 31,04 tok/s (~38-40 en caliente) | Compacto |
| Q8_0 + MXFP4 (up) + IQ3_S (down) | 45,43 GiB | 6,789 | +0,614 (+9,94 %) | 0,1005 | 86,54 % | no disponible | Descartado |
| Q8_0 + IQ3_KT | 38,15 GiB | 7,042 | +0,867 (+14,0 %) | 0,1427 | 84,49 % | no disponible | Descartado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF completo ocupa 47,13 GiB (45,43 GiB del tronco más 1,70 GiB de la capa MTP). En modo de streaming de expertos, el autor indica que puede ejecutarse en rigs de 24-25 GiB de VRAM repartidos entre varias GPU de consumo.
- Configuración de referencia probada por el autor: Ryzen 9 5950X, 46 GiB de RAM y tres GPU de consumo (RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB, RTX 3080 10 GB), con `--n-cpu-moe 41`, `--expert-l2-ram-mib 28000` y `ESE_EXPERT_HYBRID_CPU=1`.
- GPU recomendadas: no disponible información sobre GPU de centro de datos (A100, H100). Para decodificación especulativa con MTP a `n_max=3` se requiere que todos los expertos quepan en VRAM.
- Cabe en GPU de consumo: sí, mediante streaming de expertos en configuraciones multi-GPU; en una sola GPU de consumo no es viable por tamaño.
- Opciones de despliegue: exclusivamente mediante Expert Streaming Engine (ESE) v2.5.0 o superior, que extiende llama-server/llama.cpp con soporte para `nemochonk`, GDP híbrido `r=2`, NoPE MQA, MoE ReLU²-softcap, pre-tokenizador nativo `tekken-num3` en C++, cuantizaciones IQ3_K con subescalas por cada 16 elementos y rollback MTP consciente de Householder. No es compatible con versiones estándar de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: 26,26 tok/s en `tg256` (32-34 tok/s en caliente) con la receta recomendada; 31,04 tok/s (38-40 tok/s en caliente) con la variante compacta Q8_0 + IQ3_K; 17,20 tok/s con la referencia canónica. La decodificación especulativa con MTP ofrece entre 2,2 y 2,7 veces de aceleración cuando los expertos caben en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF (este) | 95B totales / ~7B activos | 131.072 tokens | Mistral 5 Ecosystem Open-Weight | GGUF, requiere ESE v2.5.0+ | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Pesos originales del modelo base | Hugging Face |
| Referencia canonica Q8_0 + MXFP4 del mismo modelo | 95B totales / ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | GGUF, 49,70 GiB | Derivada del mismo base |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~95B con ~7B activos) en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización solo es compatible con Expert Streaming Engine v2.5.0 o superior; no funciona con llama.cpp estándar, Ollama, vLLM ni TGI, lo que restringe severamente su portabilidad.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de cualquier despliegue en producción.
- La degradación de perplejidad es del 0,90 % frente a la referencia canónica y la tasa de acuerdo en el token top-1 es del 95,65 %, lo que implica aproximadamente un 4,35 % de divergencias en la predicción del siguiente token.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.
- Los benchmarks publicados se limitan a perplejidad y KLD en WikiText-2; no hay evaluación en tareas estándar como MMLU, HumanEval o GSM8K.
- El uso de decodificación especulativa con MTP a `n_max=3` en configuraciones de streaming de expertos puede provocar presión de desalojo en L1, por lo que el autor recomienda `n_max=1` en ese escenario.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni idiomas soportados del modelo base.
- El rendimiento depende críticamente de la colocación de capas MoE entre GPU; en rigs con slots PCIe secundarios lentos el autor recomienda fijar capas concretas a cada GPU mediante `-ot`.
- La capa MTP (`blk.40.*`) solo se carga si se pasa `--spec-type mtp`; en caso contrario se omite sin coste adicional de VRAM o RAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xero0000/NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Expert Streaming Engine (ESE): https://github.com/xero00000/expert-streaming-engine
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/xero0000/NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF/blob/main/LICENSE.md
