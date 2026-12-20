# TinoBruno/moecher-nemochonk-nano-95b-a7b-16g

## Resumen

`moecher-nemochonk-nano-95b-a7b-16g` es un paquete binario nativo del runtime MinnieTheMoEcher (v2.10+) que convierte los pesos safetensors de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral AI x NVIDIA) a un formato compacto orientado a GPUs de consumo de 16 GB. El modelo subyacente es un Mixture-of-Experts de 95B parametros totales con 7B activos, combinando atencion lineal Gated DeltaProduct, atencion dispersa DeepSeek-style con contexto declarado de hasta 1M tokens, y una torre de vision Pixtral de 30 capas.

El paquete ocupa 53,07 GiB en disco y se reparte en un "trunk" residente de 3,71 GiB, 14.848 expertos enrutados en OCP MXFP4 (46,22 GiB) y un codificador de vision BF16 de 3,11 GiB que se carga de forma perezosa solo en peticiones multimodales. Su relevancia radica en que demuestra inferencia de un modelo de 95B en una unica GPU de 16 GB con decodificacion especulativa mediante Multi-Token Prediction de profundidad 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32x Gated DeltaProduct (atencion lineal) + 8x DeepSeek-style Sparse Attention NoPE MQA + 4x FFN densos Clamped-ReLU^2 + 28x Shortcut Latent MoE, sobre 3-Stream Wide Residual Connections |
| Parametros totales | 95B (14.848 expertos enrutados mas 1 experto compartido por capa) |
| Parametros activos | 7B (Top-10 de 512 expertos por capa) |
| Longitud de contexto | Hasta 1M tokens segun el indexador Lightning Top-2048 del bloque DSA |
| Tipos de cuantizacion | MXFP4 nativo para expertos ([e8m0 + 16B E2M1x2], 17 B por 32 pesos); trunk mixto Q4_0/Q6_K/BF16/F32; vision en BF16 |
| Idiomas soportados | en, fr, de, es, it, pt, ja, ko, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Paquete binario nativo MinnieTheMoEcher (resident.bin, experts.bin, vision.bin, tekken.json, moecher_manifest.json); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base fusiona 72 subcapas Megatron en 40 bloques decodificadores fisicos. La atencion combina 32 bloques de Gated DeltaProduct (24 cabezas, qk_dim 128, v_dim 64, 3 pasos Householder generalizados por token, conv1d causal de ancho 4 con SiLU y RMSNormGated) con 8 bloques de Sparse Attention NoPE MQA (16 cabezas Q / 1 KV, head_dim 256, cache KV FP8_DS_MLA de 528 B y un indexador Lightning de 4 cabezas FP8/UE8M0 Top-2048). El bloque MoE usa 512 expertos enrutados por capa con router `NORMALIZED_SIGMOID * 3.16`, cuello de botella latente de 768 y shortcut_moe_pos1 activado.

Incluye Multi-Token Prediction secuencial de profundidad 3 (Megatron MTP, `mtp_layers.0`) con una tasa de aceptacion de borrador del 80,1% y rollback bit-exacto O(1) del GDP, lo que permite decodificacion especulativa sin perdida de precision. El tokenizador es Tekken v15 con vocabulario de 262.144. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto declarado de hasta 1M tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de vision Pixtral de 30 capas, cargada bajo demanda.
- Codigo y generacion de HTML/JS de forma autoregresiva con MTP (caso medido en la model card).
- Multilingue en 9 idiomas: ingles, frances, aleman, espanol, italiano, portugues, japones, coreano y chino.
- Razonamiento multi-paso y agentes: no se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- Decodificacion especulativa nativa via Depth-3 Megatron MTP con 80,1% de aceptacion de borrador.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 24,94 tok/s en decodificacion autoregresiva con MTP sobre HTML/JS, adecuado para asistentes de codigo en una unica GPU de 16 GB.
- Analisis de documentos largos: el contexto de hasta 1M tokens del bloque DSA permite procesar manuales o repositorios completos sin troceado agresivo.
- Atencion al cliente multilingue: los 9 idiomas soportados cubren mercados europeos y asiaticos con un solo despliegue.
- Procesamiento multimodal en local: la torre Pixtral permite extraer informacion de capturas, facturas o diagramas sin enviar datos a la nube.
- Investigacion sobre MoE en hardware de consumo: el paquete permite experimentar con un 95B-A7B en RTX 5060 Ti / 4060 Ti de 16 GB o Radeon RX 9070 XT sin cluster.
- Prefill por lotes de alta velocidad: 1.034 tok/s con prompts de 4.096 tokens sobre RX 9070 XT, util para indexacion o resumen masivo.
- Despliegue en entornos con memoria limitada: el trunk residente de 3,71 GiB deja la mayor parte de los 16 GB para expertos en VRAM (1.537 expertos estaticos en Tier-1A).

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD Radeon RX 9070 XT (`gfx1201`) + Ryzen 9 9950X3D + 64 GB DDR5:

| Carga | Prompt / salida | Tiempo | Throughput |
|---|---|---|---|
| Prefill por lotes (512 tok) | 512 tokens | 0,970 s | 528,04 tok/s |
| Prefill por lotes (2.048 tok) | 2.048 tokens | 2,063 s | 992,55 tok/s |
| Prefill por lotes (4.096 tok) | 4.096 tokens | 3,961 s | 1.034,06 tok/s |
| Decodificacion autoregresiva + MTP | HTML/JS largo | no disponible | 24,94 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB para el paquete compacto (trunk 3,71 GiB + vision 3,11 GiB cargado bajo demanda + expertos en VRAM/GTT).
- RAM del sistema: 64 GB DDR5 recomendados, o 32 GB con Tier-3 en NVMe.
- GPUs objetivo: AMD Radeon RX 9070 XT / RX 7900 GRE (RDNA 3/4, gfx11/gfx1201) y NVIDIA RTX 5060 Ti / 4060 Ti 16 GB (CUDA sm_80 a sm_120a).
- CPU: x86 Zen 5 con AVX-512 o AVX2 como alternativa pura en CPU.
- Despliegue: runtime MinnieTheMoEcher (C++17 estatico), con servidor y Studio Web UI; no compatible con vLLM, llama.cpp, Ollama ni TGI al usar un formato binario propietario.
- Reparto de expertos medido: 1.537 en Tier-1A VRAM estatica, 3.855 en Tier-2A GTT fijada y 9.456 en Tier-2B DDR5 fisica, con Tier-3 NVMe a 0.
- Throughput: hasta 1.034 tok/s en prefill y 24,94 tok/s en decodificacion con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| moecher-nemochonk-nano-95b-a7b-16g | 95B totales / 7B activos | Hasta 1M | Mistral 5 Ecosystem Open Weight | Paquete binario MinnieTheMoEcher |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | Hasta 1M | Mistral 5 Ecosystem Open Weight | Safetensors en HF |
| Alternativas MoE de ~100B (p. ej. Mixtral 8x22B) | 141B / 39B activos | 64K | Apache 2.0 | GGUF y safetensors |

No se dispone de datos de rendimiento comparativo frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones comerciales; revisar el texto completo antes de uso en produccion.
- El paquete solo es ejecutable con MinnieTheMoEcher; no hay conversion a GGUF ni compatibilidad con ecosistemas estandar de inferencia.
- El rendimiento declarado se midio en un unico equipo (RX 9070 XT); no hay datos en GPU NVIDIA ni en CPU.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- El contexto de 1M tokens depende del indexador Lightning Top-2048; no se detalla la degradacion de precision en longitudes extremas.
- La torre de vision se carga solo en peticiones multimodales, pero su huella de 3,11 GiB reduce la VRAM disponible para expertos.
- El modelo base es una version Preview; puede cambiar sin aviso.
- No se documenta soporte de tool calling, function calling ni agentes, lo que limita su uso en pipelines que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/TinoBruno/moecher-nemochonk-nano-95b-a7b-16g
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Runtime MinnieTheMoEcher: https://github.com/tinobruno/MinnieTheMoEcher
