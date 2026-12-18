# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix es un empaquetado de pesos cuantizados del modelo Qwen/Qwen3.8-27B, publicado por Xylolabs, preparado específicamente para su ejecución en aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante el stack TT-Metal/TT-NN. No es un modelo nuevo, sino una conversión cuantizada orientada a hardware: los tensores se almacenan en formatos de bloque de punto flotante (bfloat4_b y bfloat8_b) y se distribuyen en dos variantes (`bfp4-packed/` y `bfp8-packed/`).

El modelo base Qwen3.8-27B es un modelo denso de 27.000 millones de parámetros, multimodal nativo (lenguaje y visión), con 64 capas y una arquitectura híbrida que alterna Gated DeltaNet (atención lineal) y Gated Attention, lo que le permite gestionar contexto largo con menor coste computacional. La ficha se centra en el paquete de Xylolabs, pero incluye los datos técnicos del modelo base disponibles en la model card.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 27B en NPUs de Tenstorrent con cuantización de bloque agresiva (19,4 GB en BFP4 frente a 32,8 GB en BFP8), con métricas de degradación publicadas (KL media de 0,02894 en BFP4 y 0,00074 en BFP8) y benchmarks de throughput en configuraciones de 1, 2 y 4 chips.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con encoder de visión |
| Parámetros totales | 27B (modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16; empaquetado de bloque de punto flotante |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); conversión a BF16 con `tensix-bfp-gptq` |
| Dimensión oculta | 5120 |
| Capas | 64 (layout: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Embedding de tokens | 248.320 (con padding) |
| Cabezas DeltaNet | 48 para V y 16 para QK, dimensión 128 |
| Cabezas de atención | 24 para Q y 4 para KV, dimensión 256 |
| Tamaño del repo | 47,9 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de 64 capas con un patrón repetido 16 veces: tres bloques de Gated DeltaNet seguidos de un bloque de Gated Attention, cada uno con su FFN asociado. La Gated DeltaNet es un mecanismo de atención lineal con 48 cabezas para V y 16 para QK (dimensión 128), mientras que la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión 256. Este diseño reduce el coste cuadrático de la atención en secuencias largas. Incluye además un encoder de visión para entrada de imagen y vídeo.

El entrenamiento del modelo base comprende fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. Entre las innovaciones destaca el control flexible del modo de razonamiento: el modo de pensamiento está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y se puede conservar el contexto de razonamiento de mensajes previos mediante `preserve_thinking`. La cuantización de Xylolabs usa GPTQ sobre formatos de bloque (BFP) adaptados a Tensix, con descompresión a BF16 disponible.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con control de profundidad (`reasoning_effort`).
- Comprensión nativa de imagen y vídeo (pipeline `image-text-to-text`), incluyendo diagramas STEM, documentos y vídeos de hasta una hora según la model card.
- Programación y tareas profesionales, con mejoras declaradas en coding y trabajo profesional.
- Ejecución agéntica autónoma: planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Control flexible del modo de pensamiento: activable/desactivable por petición y con retención de contexto de razonamiento (`preserve_thinking`).
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Soporte de tool calling / function calling: no se menciona explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en NPUs de Tenstorrent: despliegue en Wormhole o Blackhole (TT-QuietBox 2) usando `tensix-runner`, con 1, 2 o 4 chips y throughput medido de hasta 51,56 tok/s en tg128 con 4 chips en BFP4.
- Asistentes multimodales en local: procesamiento de imágenes y vídeos (diagramas, documentos, vídeos de larga duración) en entornos con NPU Tenstorrent, aprovechando el encoder de visión nativo.
- Agentes autónomos de larga duración: tareas multi-paso con planificación y manejo de feedback del entorno, ajustando la profundidad de razonamiento con `reasoning_effort`.
- Generación de código en pipelines de desarrollo: integración en harnesses y herramientas de desarrollo compatibles, con modo de pensamiento desactivable para reducir latencia en tareas simples.
- Investigación y trabajo profesional asistido: análisis de documentos y diagramas STEM con razonamiento configurable.
- Evaluación de cuantización de bloque: uso de las variantes BFP4/BFP8 para medir el compromiso entre tamaño (19,4 GB vs 32,8 GB) y fidelidad (KL media 0,02894 vs 0,00074) en hardware Tensix.
- Despliegue con memoria limitada: la variante BFP4 permite cargar el modelo en 19,4 GB empaquetados, adecuada para configuraciones de un solo chip Blackhole.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con límite de placa de 180 W, batch 1, decodificación trazada simple (MTP desactivado):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| Xylolabs BFP4 | Attention, DeltaNet y MLP en `bfloat4_b`; LM head en `bfloat8_b`; resto `bf16` | 19,414 | 0,02894 |
| Xylolabs BFP8 | Attention, DeltaNet y MLP en `bfloat8_b`; resto `bf16` | 32,770 | 0,00074 |

Verificación de fidelidad: en configuraciones de 1 y 2 chips, la decodificación greedy-32 coincide con transformers (32/32, PCC por capa >= 0,999978). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (TT-QuietBox 2); no está pensado para GPU convencionales.
- Memoria: 19,414 GB empaquetados en BFP4 y 32,770 GB en BFP8; el repo completo ocupa 47,9 GB.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole p300c con límite de 180 W por placa.
- Throughput: de 21,26 tok/s (1 chip, BFP4, tg128) a 51,56 tok/s (4 chips, BFP4, tg128); en BFP8 con 4 chips, 38,72 tok/s.
- Eficiencia energética: entre 3,550 y 6,564 J/tok según configuración.
- Despliegue: `tensix-runner` (repositorios `tensix-runner` y `tensix-kernels`) sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Soporte de imagen y texto (`--image`) en Blackhole con `tensix-runner` a partir del commit `75a66da`.
- No cabe en GPU de consumo: los formatos no son GGUF ni compatibles con llama.cpp/Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B-Tenstorrent-Tensix (BFP4) | 27B | No disponible | safetensors Tensix, 19,4 GB, NPU Tenstorrent | Apache 2.0 | Hugging Face (120 descargas) |
| Xylolabs Qwen3.8-27B-Tenstorrent-Tensix (BFP8) | 27B | No disponible | safetensors Tensix, 32,8 GB, NPU Tenstorrent | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Transformers (BF16), GPU/CPU | Apache 2.0 | Hugging Face; compatible con vLLM, SGLang, TokenSpeed |

No se dispone de datos de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Específico de hardware: los pesos empaquetados solo se ejecutan en NPUs Tenstorrent con `tensix-runner`; no son directamente utilizables en GPU ni en ecosistemas estándar sin desempaquetar a BF16.
- La variante BFP4 introduce degradación medible (KL media 0,02894 frente a 0,00074 en BFP8); para tareas sensibles a la precisión conviene BFP8.
- La model card no detalla sesgos conocidos, riesgo de alucinación ni composición del dataset de entrenamiento.
- Idiomas soportados no disponibles en la información proporcionada.
- Longitud de contexto no disponible; el servicio en la nube de Qwen menciona 1M de contexto por defecto, pero no se confirma para estos pesos locales.
- Soporte de tool calling no confirmado explícitamente en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 (igual que el modelo base); las modificaciones se documentan en `NOTICE`.
- Los benchmarks publicados son de batch 1 y decodificación simple con MTP desactivado; no representan escenarios de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- README del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
