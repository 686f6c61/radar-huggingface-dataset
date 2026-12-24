# Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES

## Resumen

Qwen3.5-0.8B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3.5-0.8B, empaquetado por Xylolabs Inc. (Jiyong Youn / hletrd) para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No se trata de un modelo nuevo, sino de una distribucion optimizada para aceleradores NPU: la arquitectura subyacente es la del Qwen3.5-0.8B original, un transformer causal con arquitectura hibrida de Gated DeltaNet (atencion lineal) y Gated Attention, con 0,8B de parametros y una longitud de contexto nativa de 262.144 tokens.

El modelo resuelve un problema muy concreto: ejecutar inferencia de un LLM pequeno sobre hardware NPU en lugar de GPU, con el ahorro de consumo y coste asociado. El bundle incluido usa cuantizacion W8A16 (Global8), ocupa 1,30 GB y consume 735 MiB de DRAM de la NPU, con una fidelidad del 96,88% en top-1 frente al modelo FP32 de referencia.

En el momento de redactar (diciembre de 2026) el repositorio tiene 0 descargas y 0 likes, se creo el 20 de diciembre de 2026 y se actualizo el 22 del mismo mes. Es un proyecto comunitario independiente, sin afiliacion con Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Gated Attention) con encoder de vision en el modelo base; paquete NPU sin encoder de vision en las metricas publicadas |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es un MoE en el bundle; el modelo base Qwen3.5 usa MoE disperso en escalas mayores) |
| Longitud de contexto | 262.144 tokens nativos (segun la model card de Qwen3.5-0.8B) |
| Tipos de cuantizacion | W8A16 (esquema Global8, 8 nucleos, prefill batcheado M=64) |
| Idiomas soportados | Ingles, chino, coreano y multilingues; la model card de Qwen3.5 declara soporte de 201 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU ARIES; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B sigue un layout hibrido con 24 capas, dimension oculta 1024, embedding de tokens de 248.320 (padded), FFN con dimension intermedia 3584 y salida LM atada al embedding. El layout se organiza como `6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`: tres bloques de atencion lineal Gated DeltaNet (16 cabezas lineales para V y 16 para QK, dimension de cabeza 128) seguidos de una capa de Gated Attention (8 cabezas para Q, 2 para KV, dimension de cabeza 256, RoPE de 64). El modelo incluye MTP (multi-token prediction) entrenado en varios pasos.

Qwen3.5 destaca por una fusion temprana de tokens multimodales para alinear vision y lenguaje, y por una escala de reinforcement learning entrenada sobre entornos con millones de agentes. La cuantizacion a W8A16 Global8 se ha realizado con el compilador `aries-open-compiler` de Xylolabs para el runtime `aries-open-runtime`. Las metricas del bundle se midieron en una MLA100 con PCIe 4.0 x8, firmware 1.2.8, CPU Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS, con decodificacion greedy y prefill batcheado `M=64`, sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente al modelo FP32 de Hugging Face.

## Capacidades

- Generacion de texto autoregresiva multilingue (ingles, chino, coreano y multilingue amplio).
- Razonamiento y codigo heredados del modelo base Qwen3.5-0.8B, que la model card del base referencia en benchmarks de razonamiento, coding, agentes y comprension visual.
- Capacidades de agente y multi-step reasoning por el entrenamiento RL del modelo base.
- Soporte MTP (multi-token prediction) en el modelo base.
- El modelo base incluye encoder de vision; el bundle NPU publicado reporta metricas solo de chat de texto (EN+KO) y WikiText-2.
- Compatible con tool calling a nivel de modelo base (no se documenta explicitamente en la model card del bundle).

## Casos de uso

- **Despliegue en dispositivos edge con NPU**: el bundle esta pensado para ejecutarse en la MLA100 en lugar de GPU, con 735 MiB de DRAM de NPU, lo cual permite integrar un LLM en un terminal de borde con alto rendimiento por vatio.
- **Chatbot multilingue de bajo coste**: los idiomas soportados (EN, ZH, KO y multilingues) y el contexto nativo de 262.144 tokens permiten conversaciones multi-turno largas en dispositivos sin GPU.
- **Prototipado rapido de agentes**: el modelo base Qwen3.5 esta orientado a agentes y entornos multi-paso; el bundle permite probar flujos de agente en NPU antes de pasar a modelos mayores.
- **Generacion de codigo asistida en entornos cautivos**: para flujos de autocompletado de codigo locales donde no hay GPU, el modelo 0,8B es suficiente para sugerencias cortas con latencia medida de 52,31 tok/s y TTFT de 275 ms a 128 tokens.
- **Atencion al cliente automatizada en asiatico oriental**: al cubrir ZH y KO, es util para sistemas de soporte en coreano o chino desplegados en hardware local.
- **Procesamiento por lotes en NPU con prefill batcheado M=64**: el esquema Global8 permite servir varios prompts simultaneamente ("8-core batched prefill"), util para trabajos offline de resumen o generacion masiva.

## Benchmarks y rendimiento

Datos medidos por el autor en la MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, greedy decode, Global8 8-core, prefill M=64) frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Tamaño del bundle | 1,30 GB |
| DRAM de NPU | 735 MiB |
| WikiText-2 (256 tokens) | KL 0,0017, top-1 96,88% |
| Chat EN+KO | KL 0,0024, top-1 96,88% |
| Throughput decodificacion | 52,31 tok/s |
| TTFT a 128 tokens | 275 ms |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **Hardware objetivo**: NPU Mobilint ARIES (MLA100), con interfaz PCIe 4.0 x8 y firmware 1.2.8.
- **DRAM de NPU**: 735 MiB para el bundle W8A16 Global8 (tamano en disco 1,30 GB).
- **Host probado**: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- **GPU**: no aplica; el bundle `.mxqpack` no se ejecuta en GPU, no se puede cargar con vLLM, llama.cpp, Ollama ni TGI sin reempaquetar los pesos.
- **Software requerido**: `aries-rt` v0.1.5 o posterior, `aries-open-driver` y `aries-open-runtime` en `/dev/aries0`. Versiones anteriores rechazan ciertos textos en hindi, bengali y vietnamita y coreano descompuestos.
- **Latencia y throughput**: 52,31 tok/s en decodificacion greedy; TTFT de 275 ms para 128 tokens en prefill M=64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Mobilint-ARIES | 0,8B | 262.144 | `.mxqpack` (NPU) | Apache-2.0 | NPU ARIES MLA100 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | 262.144 | safetensors (Transformers) | Apache-2.0 | GPU/CPU, vLLM, SGLang |
| Otros paquetes NPU de 0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos cuantizados para NPU en la informacion proporcionada.

## Limitaciones y advertencias

- Es un paquete cuantizado a W8A16 (Global8) sobre NPU; la fidelidad reportada es del 96,88% en top-1 frente a FP32, por lo que hay perdida de calidad frente al modelo original.
- El bundle publicado no expone metricas de vision; aunque el modelo base es multimodal, este paquete solo se evalua en texto (EN+KO y WikiText-2).
- La ejecucion depende del runtime `aries-rt` v0.1.5 o posterior; las versiones anteriores rechazan texto en hindi, bengali y vietnamita/coreano descompuestos.
- No se ejecuta en GPU ni en frameworks estandar (vLLM, llama.cpp, Ollama, TGI); el formato `.mxqpack` es propietario del ecosistema Xylolabs/Mobilint.
- El modelo base Qwen3.5-0.8B esta orientado a prototipado, fine-tuning y desarrollo, no a produccion a gran escala.
- El proyecto es comunitario e independiente; no esta respaldado por Mobilint, Inc. y no se ha verificado su soporte a largo plazo.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del paquete.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Documentacion de metricas del bundle: BENCHMARKS.md y MANIFEST dentro del repositorio
