# TinoBruno/moecher-nemochonk-nano-95b-a7b-mxfp4

## Resumen

`TinoBruno/moecher-nemochonk-nano-95b-a7b-mxfp4` es un paquete binario nativo de cuantización del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano, desarrollado por Mistral AI en colaboración con NVIDIA), convertido mediante el runtime MinnieTheMoEcher v2.10+ al formato nativo OCP MXFP4 para los expertos y MXFP8/BF16 para el tronco. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con 7.000 millones activos por token, orientado a inferencia multimodal texto-imagen con una ventana de contexto de hasta 1 millón de tokens.

El modelo combina 32 bloques de atención lineal Gated DeltaProduct (GDP) con 8 bloques de atención dispersa estilo DeepSeek (DSA) NoPE MQA, más 28 capas MoE con 512 expertos enrutados cada una (14.848 expertos en total), un codificador de visión Pixtral de 30 capas y predicción multi-token (MTP) de profundidad 3. Su relevancia radica en que el paquete cuantizado ocupa 57,64 GiB y está diseñado para ejecutarse en GPU de consumo de 16-24 GB mediante un esquema de tres niveles (VRAM estática, GTT fijada y DDR5 física), alcanzando más de 1.000 tok/s en prefill sobre una Radeon RX 9070 XT de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 bloques Gated DeltaProduct (atención lineal) + 8 bloques DSA NoPE MQA (atención dispersa) + 28 capas MoE + 4 FFN densos con ReLU² acotada |
| Parametros totales | 95B (aproximado, según nombre del modelo) |
| Parametros activos | 7B (aproximado, según nombre del modelo) |
| Longitud de contexto | Hasta 1M tokens (índice Lightning Top-2048) |
| Tipos de cuantizacion | MXFP4 nativo para expertos (17 B por 32 pesos), MXFP8/BF16 para el tronco, BF16 para visión |
| Idiomas soportados | en, fr, de, es, it, pt, ja, ko, zh |
| Licencia | Mistral 5 Ecosystem Open Weight License |
| Formato de pesos | Binario nativo MinnieTheMoEcher (`resident.bin`, `experts.bin`, `vision.bin`, `tekken.json`, `moecher_manifest.json`) |
| Vocabulario | Tekken v15, 262.144 tokens |
| Tamano del paquete | 57,64 GiB (repo: 61,9 GB) |
| Modalidades | Texto e imagen (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo fusiona 72 subcapas Megatron en 40 bloques decodificadores híbridos sobre conexiones residuales anchas de 3 flujos. La atención se reparte entre 32 capas de Gated DeltaProduct (atención lineal con 24 cabezas, `qk_dim=128`, `v_dim=64`, 3 pasos Householder generalizados por token, conv1d causal de anchura 4 con SiLU y RMSNormGated) y 8 capas de atención dispersa DSA NoPE MQA (16 cabezas Q, 1 cabeza KV, `head_dim=256`, caché KV FP8_DS_MLA de 528 B e indexador Lightning Top-2048 con 4 cabezas FP8/UE8M0). Las capas de alimentación incluyen 4 FFN densos con ReLU² acotada y 28 MoE con 512 expertos enrutados cada uno (14.848 expertos incluyendo MTP), enrutador Top-10 con `NORMALIZED_SIGMOID * 3.16`, cuello de botella latente de 768 y un experto compartido.

El modelo incorpora predicción multi-token secuencial de profundidad 3 (Megatron MTP) con una tasa de aceptación de borrador del 80,1 % y rollback bit-exacto O(1) del GDP. La torre de visión Pixtral de 30 capas se carga de forma perezosa solo ante peticiones multimodales `[IMG]`, sin ocupar VRAM en inferencia de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto en 9 idiomas (inglés, francés, alemán, español, italiano, portugués, japonés, coreano y chino).
- Comprensión y generación multimodal texto-imagen mediante la torre de visión Pixtral de 30 capas.
- Razonamiento de largo alcance gracias a la ventana de contexto de hasta 1M tokens con atención dispersa Top-2048.
- Generación de código, incluyendo HTML/JS de gran longitud según las pruebas de decodificación autoregresiva documentadas.
- Predicción multi-token (MTP) de profundidad 3 para acelerar decodificación autoregresiva.
- Atención lineal eficiente (GDP) que reduce el coste computacional en secuencias largas.
- Capacidad de ejecución híbrida CPU+GPU con carga por niveles de expertos.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de gran extensión gracias a su ventana de hasta 1M tokens y a las capas de atención lineal GDP, que mantienen coste computacional acotado en diálogos largos.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y torre Pixtral permite procesar informes, contratos o manuales técnicos con figuras y tablas intercaladas en una sola pasada.
- Generación de código en producción: la decodificación con MTP de profundidad 3 y la tasa de aceptación del 80,1 % reducen la latencia en tareas de generación de código largo, como se demuestra en la prueba de generación HTML/JS.
- Despliegue en estaciones de trabajo con GPU de consumo: el paquete cuantizado MXFP4 cabe en 16 GB de VRAM con esquema híbrido GPU+DDR5, lo que permite servir un modelo de 95B en hardware de gama entusiasta (RTX 4090, RX 9070 XT).
- Procesamiento por lotes de alto rendimiento: el prefill alcanza 1.034 tok/s en secuencias de 4.096 tokens sobre una RX 9070 XT de 16 GB, adecuado para pipelines de resumen y clasificación masiva.
- Asistentes multilingües para mercados europeos y asiáticos: el soporte nativo de 9 idiomas cubre los principales mercados de la UE más japonés, coreano y chino.
- Investigación en arquitecturas híbridas de atención: el modelo sirve como referencia reproducible para estudiar el equilibrio entre atención lineal GDP y atención dispersa DSA en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones empíricas del runtime MinnieTheMoEcher sobre hardware de consumo:

| Carga de trabajo | Prompt / Salida | Tiempo | Rendimiento | Notas |
|---|---|---|---|---|
| Prefill por lotes (512 tok) | 512 tokens | 0,970 s | 528,04 tok/s | SDMA asíncrono 2x32 + tiles BF16 WMMA 16x16x16 |
| Prefill por lotes (2.048 tok) | 2.048 tokens | 2,063 s | 992,55 tok/s | GDP chunkwise Compact WY de 2 etapas |
| Prefill por lotes (4.096 tok) | 4.096 tokens | 3,961 s | 1.034,06 tok/s | 2,38x más rápido que llama.cpp en RTX 4060 Ti 16GB (434 tok/s) |
| Decodificación autoregresiva + MTP | Código HTML/JS largo | — | 24,94 tok/s | MTP profundidad 3, aceptación de borrador 80,1 % |

Medido en AMD Radeon RX 9070 XT (`gfx1201`) + Ryzen 9 9950X3D + 64 GB DDR5 con `prefill_chunk_m = 4096`, 1.537 expertos en VRAM estática, 3.855 en GTT fijada y 9.456 en DDR5 física.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 57,64 GiB; el tronco residente ocupa 8,28 GiB y los expertos 46,22 GiB, distribuibles entre VRAM, GTT y memoria del sistema.
- GPU recomendadas: RTX 4090, RTX 5090, RTX PRO 6000 (24-96 GB), configuración de doble GPU en pipeline, o GPU de 16 GB combinada con 64 GB de DDR5.
- Compatibilidad con GPU de consumo: sí, en GPUs de 16 GB o más (RX 9070 XT, RTX 4060 Ti 16GB, etc.) mediante el esquema de tres niveles del runtime.
- Opciones de despliegue: MinnieTheMoEcher (C++17 estático) con backend AMD HIP (`gfx11`/`gfx1201`), NVIDIA CUDA (`sm_80`–`sm_120a`) o CPU x86 Zen 5 AVX-512/AVX2. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de hasta 1.034 tok/s en 4.096 tokens; decodificación autoregresiva con MTP de 24,94 tok/s en RX 9070 XT de 16 GB.
- Carga de visión: 3,11 GiB adicionales solo al procesar peticiones multimodales `[IMG]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (original) | 95B / 7B activos | 1M | Mistral 5 Ecosystem Open Weight | Hugging Face (safetensors) |
| Este paquete MXFP4 | 95B / 7B activos | 1M | Mistral 5 Ecosystem Open Weight | Hugging Face (binario MinnieTheMoEcher) |
| DeepSeek-V3 | 671B / 37B activos | 128K | MIT | Hugging Face |
| Qwen3-235B-A22B | 235B / 22B activos | 128K | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a referencias MoE de gran escala; no se dispone de datos de benchmarks para comparar rendimiento real entre ellos.

## Limitaciones y advertencias

- El paquete solo es ejecutable con el runtime MinnieTheMoEcher; no se documenta compatibilidad con otros motores de inferencia como llama.cpp, vLLM u Ollama.
- La licencia Mistral 5 Ecosystem Open Weight License impone restricciones de uso comercial que deben revisarse en el enlace oficial antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El cuantizado a MXFP4 puede degradar ligeramente la calidad respecto al checkpoint original en BF16/MXFP8, aunque el tronco se conserva bit-exacto.
- No se documentan datos de entrenamiento, sesgos conocidos ni tasas de alucinación.
- La ventana de 1M tokens depende del indexador Lightning Top-2048; el rendimiento puede degradarse en posiciones muy lejanas al inicio del contexto.
- El soporte de tool calling y agentes no está confirmado en la documentación.
- El paquete ocupa 57,64 GiB, por lo que requiere almacenamiento y ancho de banda de memoria considerables incluso en configuraciones híbridas.

## Enlaces

- Hugging Face: https://huggingface.co/TinoBruno/moecher-nemochonk-nano-95b-a7b-mxfp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Runtime MinnieTheMoEcher: https://github.com/tinobruno/MinnieTheMoEcher
- Paquete 16 GB de referencia: https://huggingface.co/TinoBruno/moecher-nemochonk-nano-95b-a7b-16g
