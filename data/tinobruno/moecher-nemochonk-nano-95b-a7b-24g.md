# TinoBruno/moecher-nemochonk-nano-95b-a7b-24g

## Resumen

`TinoBruno/moecher-nemochonk-nano-95b-a7b-24g` es un paquete binario nativo de cuantizacion hibrida generado por el runtime MinnieTheMoEcher (v2.10+) a partir del modelo oficial `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI. No es un modelo entrenado desde cero, sino una conversion del checkpoint original en safetensors a un formato propietario de dos ficheros (`resident.bin` y `experts.bin`) que combina un tronco en Q8_0/BF16/F32 con expertos enrutados en OCP MXFP4 nativo.

El modelo base es un Mixture-of-Experts de 95.000 millones de parametros totales y 7.000 millones activos por token, con arquitectura hibrida que alterna atencion lineal Gated DeltaProduct, atencion dispersa estilo DeepSeek y capas MoE, ademas de una torre de vision Pixtral de 30 capas y prediccion multi-token (MTP). El paquete ocupa 55,06 GiB y esta disenado para ejecutarse en GPUs de consumo de 24-32 GB (RTX 3090, 4090, 5090, RX 7900 XTX) con 64 GB de RAM DDR5, descargando expertos de forma escalonada entre VRAM, GTT y memoria del sistema.

Es relevante porque permite servir un modelo de 95B en hardware de gama alta de consumo con velocidades de prefill superiores a 1.000 tok/s segun las mediciones del autor, algo que con un checkpoint en BF16 completo seria inviable en esas GPU. La contrapartida es que requiere un runtime especifico (MinnieTheMoEcher) en lugar de los ecosistemas habituales de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal Gated DeltaProduct (32 bloques) + atencion dispersa DeepSeek-style NoPE MQA (8 bloques) + 4 FFN densos + 28 MoE con shortcut latente; MTP de profundidad 3; torre de vision Pixtral de 30 capas |
| Parametros totales | 95B (denominacion del checkpoint base) |
| Parametros activos | 7B (denominacion A7B del checkpoint base) |
| Longitud de contexto | Hasta 1.000.000 de tokens con el indexador Lightning Top-2048 (segun model card) |
| Tipos de cuantizacion | Tronco hibrido Q8_0/BF16/F32; expertos en OCP MXFP4 nativo (17 B por 32 pesos); vision en BF16 |
| Idiomas soportados | en, fr, de, es, it, pt, ja, ko, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Formato binario propietario MinnieTheMoEcher (`resident.bin`, `experts.bin`, `vision.bin`, `tekken.json`, `moecher_manifest.json`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint base fusiona 72 subcapas Megatron en 40 bloques decodificadores fisicos sobre 3 flujos de conexiones residuales anchas. La atencion combina 32 bloques de Gated DeltaProduct lineal (24 cabezas, `qk_dim = 128`, `v_dim = 64`, 3 pasos Householder generalizados por token, `conv1d` causal de anchura 4 con SiLU y `RMSNormGated`) con 8 bloques de atencion dispersa DeepSeek-style NoPE MQA (16 cabezas Q, 1 KV, `head_dim = 256`, cache KV `FP8_DS_MLA` de 528 B y un indexador Lightning Top-2048 en FP8/UE8M0). Las capas de alimentacion son 4 FFN densos con `ReLU²` clampado y 28 MoE con bottleneck latente de 768 dimensiones, 512 expertos enrutados por capa en MXFP4 (14.848 enrutados en total, incluido MTP), router `NORMALIZED_SIGMOID * 3.16` con Top-10, `shortcut_moe_pos1 = true` y un experto compartido.

El modelo incorpora prediccion multi-token secuencial de profundidad 3 (`mtp_layers.0`), que el autor reporta con una tasa de aceptacion de borrador del 80,1 % en decodificacion autoregresiva. La torre de vision Pixtral se carga de forma perezosa solo cuando hay peticiones multimodales con marcador `[IMG]`, consumiendo 0 B de VRAM en inferencia de texto. El tokenizador es Tekken v15 con vocabulario de 262.144 entradas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en nueve idiomas (en, fr, de, es, it, pt, ja, ko, zh).
- Comprension de imagenes y texto combinados mediante la torre Pixtral (`image-text-to-text`).
- Razonamiento de multiples pasos y contexto largo gracias a la atencion dispersa con indexador Lightning hasta 1M de tokens.
- Generacion de codigo y tareas tecnicas, apoyada en el contexto extendido y la prediccion multi-token.
- Decodificacion especulativa nativa mediante MTP de profundidad 3 con rollback bit-exacto O(1) del GDP.
- Inferencia hibrida GPU/RAM/NVMe con gestion de expertos en tres niveles (Tier-1A VRAM estatica, Tier-2A GTT fijada, Tier-2B DDR5 fisica).
- No se documenta explicitamente soporte de tool calling ni de function calling en la model card.

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de contexto de hasta 1M tokens y la torre Pixtral permiten procesar informes tecnicos, planos o contratos con figuras en una sola pasada sin trocear el contenido.
- Generacion de codigo asistida en local: el modelo puede ejecutarse en una RTX 4090 o RX 7900 XTX con 64 GB de RAM, ofreciendo un asistente de programacion privado sin depender de APIs externas.
- Atencion al cliente multilingue: los nueve idiomas soportados y el contexto largo permiten mantener conversaciones multi-turno con historial extenso y referencias a documentacion previa.
- Procesamiento de imagenes medicas o industriales en entornos con requisitos de privacidad: al ejecutarse en hardware local, los datos no salen del entorno, util para revision de capturas o inspeccion visual.
- Investigacion academica sobre arquitecturas hibridas: el paquete expone un GDP lineal y atencion dispersa DSA en un formato binario documentado, util como referencia reproducible para estudiar estas tecnicas.
- Despliegue en estaciones de trabajo con GPU de 24 GB: el paquete esta dimensionado para RTX 3090/4090/5090 y RX 7900 XTX, permitiendo servir un modelo de 95B en un equipo de sobremesa.
- Generacion de codigo HTML/JS de gran extension: el autor reporta 24,94 tok/s en decodificacion autoregresiva con MTP sobre RX 9070 XT, adecuado para tareas interactivas de generacion de codigo.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del paquete hermano de 16 GB (`moecher-nemochonk-nano-95b-a7b-16g`) sobre una AMD Radeon RX 9070 XT (`gfx1201`) con Ryzen 9 9950X3D y 64 GB DDR5, con `prefill_chunk_m = 4096`, 1.537 expertos Tier-1A en VRAM, 3.855 expertos Tier-2A en GTT y 9.456 expertos Tier-2B en DDR5 (Tier-3 NVMe = 0):

| Carga | Prompt / salida | Tiempo | Throughput | Notas |
|---|---|---|---|---|
| Prefill por lotes (512 tok) | 512 tokens | 0,970 s | 528,04 tok/s | SDMA asincrono 2x32 + WMMA BF16 16x16x16 |
| Prefill por lotes (2.048 tok) | 2.048 tokens | 2,063 s | 992,55 tok/s | GDP Chunkwise Compact WY en dos etapas |
| Prefill por lotes (4.096 tok) | 4.096 tokens | 3,961 s | 1.034,06 tok/s | Comparado con 434 tok/s de llama.cpp en RTX 4060 Ti 16GB |
| Decodificacion autorregresiva + MTP | Codigo HTML/JS largo | — | 24,94 tok/s | MTP de profundidad 3 con 80,1 % de aceptacion |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 55,06 GiB, pero el diseno de tres niveles permite operar con 24-32 GB de VRAM descargando expertos a RAM DDR5 (64 GB recomendados).
- GPU objetivo segun el autor: NVIDIA RTX 3090, RTX 4090, RTX 5090 y AMD Radeon RX 7900 XTX.
- Cabe en GPU de consumo: si, en las anteriores; no esta pensado para GPUs de 16 GB (existe una variante especifica de 16 GB).
- Runtime: MinnieTheMoEcher (C++17 estatico) con soporte HIP `gfx11`/`gfx1201`, CUDA `sm_80`-`sm_120a` y x86 Zen 5 AVX-512/AVX2; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Throughput de referencia: prefill superior a 1.000 tok/s en RX 9070 XT con 4.096 tokens; decodificacion de 24,94 tok/s con MTP.
- Latencia: no disponible de forma desglosada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `TinoBruno/moecher-nemochonk-nano-95b-a7b-24g` | 95B totales / 7B activos | Hasta 1M tokens | mistral-5-ecosystem-open-weight-license | Runtime MinnieTheMoEcher |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales / 7B activos | Hasta 1M tokens | mistral-5-ecosystem-open-weight-license | Safetensors, ecosistema Mistral |
| `TinoBruno/moecher-nemochonk-nano-95b-a7b-16g` | 95B totales / 7B activos | Hasta 1M tokens | mistral-5-ecosystem-open-weight-license | Runtime MinnieTheMoEcher, orientado a 16 GB |

## Limitaciones y advertencias

- El paquete requiere el runtime MinnieTheMoEcher, lo que limita la portabilidad frente a formatos estandar como GGUF o safetensors.
- El formato binario propietario no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia open source clasica; conviene revisar sus terminos antes de uso comercial.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras) que permitan verificar el rendimiento frente a otros modelos.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso directo en pipelines de agentes.
- El rendimiento medido corresponde a un paquete hermano de 16 GB sobre RX 9070 XT; las cifras en el paquete de 24 GB pueden variar.
- El autor reporta 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.
- La fecha de creacion del repositorio es 2026-12-20, posterior a la fecha actual en el momento de la consulta; conviene verificar la integridad del artefacto.
- El riesgo de alucinacion y los sesgos heredados del modelo base no estan documentados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TinoBruno/moecher-nemochonk-nano-95b-a7b-24g
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Runtime MinnieTheMoEcher: https://github.com/tinobruno/MinnieTheMoEcher
