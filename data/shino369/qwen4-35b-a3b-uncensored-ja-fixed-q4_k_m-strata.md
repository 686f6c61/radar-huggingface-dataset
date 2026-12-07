# SHINO369/Qwen4-35B-A3B-Uncensored-ja-fixed-Q4_K_M-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed-Q4_K_M-Strata es una cuantizacion Q4_K_M empaquetada especificamente para el motor de inferencia Strata, derivada del fine-tune japones sin censura `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed`, que a su vez parte del modelo base `Qwen/Qwen4-35B-A3B`. El autor de este repositorio es SHINO369, y su aportacion se limita a la conversion a GGUF Q4_K_M, el troceado y empaquetado para Strata, las plantillas de configuracion y los benchmarks empiricos. La arquitectura subyacente es un transformer de tipo MoE con 35.037.607.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), con capacidades multimodales de imagen-texto y un cabezal MTP (multi-token prediction) para decodificacion especulativa.

El motivo de existir de este build es tecnico: el GGUF MXFP4 publicado por el autor original no dispone de kernel en los backends de Strata (clasificado como `CASE C` por la herramienta `qwen4_intake.py`), por lo que se recuantizaron los pesos BF16 originales a Q4_K_M (5,12 BPW, clasificado como `CASE B` en la forma `q4_lite`) y se dividieron en `trunk40.gguf` mas un paquete `pack-q4km/`. Con ello el modelo se ejecuta a aproximadamente 240-270 tokens por segundo en una unica RTX 5090 de 32 GiB, con expertos residentes en GPU y contexto de hasta 1M tokens.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran tamano con pocos parametros activos, fine-tunes especializados en japones con soporte de tool calling, y motores de inferencia alternativos a llama.cpp que aprovechan el layout de pesos para optimizar el reparto CPU/GPU. No obstante, el formato esta pensado exclusivamente para el motor Strata y no es compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con MTP y vision; 40 capas en el trunk, 256 expertos por capa |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | Aproximadamente 3B (sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 1M tokens (configuraciones de 128k, 256k y 1m incluidas) |
| Tipos de cuantizacion | Q4_K_M (5,12 BPW) en el trunk; expertos en Q4_K/Q6_K; fallbacks `per_layer_token_embd` a q5_0 y `blk.1.ple_conv1d` a f16; MTP en Q8_0 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Other (no comercial; heredada del fine-tune upstream) |
| Formato de pesos | GGUF (`trunk40.gguf`) + paquete binario Strata (`pack-q4km/`: `dense.bin`, `expert-profile.bin`, tokenizer, manifiestos) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 40 capas en el trunk, 256 expertos por capa y un perfil uniforme de expertos (40x256). Incorpora un modulo de vision (`mmproj`) para entrada imagen-texto, un cabezal MTP que permite decodificacion especulativa y un componente PLE (probablemente un adaptador de embedding por capa) en la capa 1. El fine-tune japones anade capacidades de tool calling y elimina restricciones de censura respecto al modelo original.

Los datos de entrenamiento del fine-tune, segun los datasets declarados en la model card, incluyen `llm-jp/magpie-sft-v1.0`, `llm-jp/oasst2-33k-ja`, `llm-jp/oasst1-21k-ja`, `llm-jp/databricks-dolly-15k-ja`, `llm-jp/llm-jp-4.1-thinking-sft-data` y `Tonari-no-usagi/Japanese_Function_Calling_Dataset`. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica de este repositorio concreto es el pipeline de cuantizacion y empaquetado: conversion BF16 a GGUF (912 tensores, `block_count=41`), cuantizacion Q4_K_M con llama.cpp b13019, validacion con `qwen4_intake.py`, troceado con `qwen4_split_gguf.py` (1.021 tensores, 320 splits) y empaquetado con `iq_pack.py --compat-bf16` (901 tensores, 252 servidos nativamente y 384 convertidos por compatibilidad, con error maximo de desquantizacion de 0,0152).

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento multi-paso con modo thinking (el fine-tune incluye datos de `llm-jp-4.1-thinking-sft-data`).
- Tool calling y function calling, entrenado explicitamente con el dataset japones de function calling.
- Comprension de imagenes (pipeline image-text-to-text, vision CPU/GPU mediante `mmproj`).
- Decodificacion especulativa mediante cabezal MTP con aceptacion de draft del 26-34% (`--spec 4`).
- Contexto largo de hasta 1M tokens para documentos extensos o conversaciones prolongadas.
- Comportamiento sin censura en las respuestas (fine-tune uncensored).
- Soporte de agentes multi-paso gracias a tool calling y contexto extendido.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multi-turno con contexto de hasta 128k o 256k tokens, adecuado para historiales largos de soporte y consultas con documentacion adjunta.
- Generacion de codigo con tool calling: puede integrarse en pipelines que invocan funciones externas (APIs, ejecutores de codigo) gracias al entrenamiento especifico en function calling japones.
- Procesamiento de documentos japoneses con imagenes: la entrada imagen-texto permite extraer informacion de formularios, facturas o capturas y responder preguntas sobre ellas.
- Asistentes de investigacion con contexto largo: la configuracion de 1M tokens permite cargar corpus completos o libros tecnicos y hacer preguntas sobre ellos sin troceado.
- Traduccion y adaptacion de contenido ja-en: el modelo maneja ambos idiomas y puede usarse para localizacion de documentacion tecnica o contenido editorial.
- Despliegue en estacion de trabajo unica: con una RTX 5090 de 32 GiB y el motor Strata se obtienen 240-270 tok/s, suficiente para prototipado rapido y demos interactivas sin infraestructura de servidor.
- Experimentacion con decodificacion especulativa: el cabezal MTP incluido permite evaluar tecnicas de aceleracion en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones locales de throughput y uso de memoria, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput de generacion | ~240-270 tok/s | RTX 5090 (32 GiB), Strata 0.1.75.1, MTP Q8_0 `--spec 4` |
| Aceptacion de draft MTP | ~26-34% | Misma configuracion |
| VRAM de GPU | 32.607 MiB (RTX 5090) | Windows 11, driver 610.88, CUDA 13 |
| RAM del sistema | 64 GiB DDR5 (61,66 GiB utilizables) | AMD Ryzen 9 9950X3D |
| Tamano del trunk | 21,44 GB (19,97 GiB) | `trunk40.gguf` |
| Tamano del paquete denso | 809,7 MB | `pack-q4km/dense.bin` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el trunk Q4_K_M ocupa 19,97 GiB; con el paquete denso, tokenizer y margen de trabajo se recomienda al menos 24-32 GiB de VRAM para mantener los expertos en GPU.
- GPU recomendadas: RTX 5090 (32 GiB) validada por el autor; previsiblemente tambien A100 40/80 GB, H100 y RTX 4090 24 GB con reparto parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 5090 con configuracion completa; en RTX 4090 24 GB probablemente requiera la configuracion `lowram-128k` con expertos parcialmente en CPU (no verificado en la informacion disponible).
- Opciones de despliegue: exclusivamente el motor Strata (`strata` / `strata.exe`) con `serve/server.py`; para llama.cpp estandar deben usarse los repositorios upstream BF16 o MXFP4.
- Latencia y throughput: ~240-270 tok/s en RTX 5090 con MTP activado; el resto de configuraciones no dispone de cifras publicadas.
- Configuraciones incluidas: `strata-256k`, `strata-128k`, `strata-lowram-128k`, `strata-1m` y `strata-loop-256k`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| Este modelo (Q4_K_M Strata) | 35B totales, ~3B activos | Hasta 1M | Other (no comercial) | Solo motor Strata |
| `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed` (upstream BF16) | 35B totales, ~3B activos | No disponible | Other (no comercial) | Safetensors BF16, 113,65 GB |
| `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF` | 35B totales, ~3B activos | No disponible | Other (no comercial) | GGUF MXFP4, compatible con llama.cpp |
| `Qwen/Qwen4-35B-A3B` (base original) | 35B totales, ~3B activos | No disponible | Apache-2.0 | Safetensors, uso comercial permitido |

La diferencia clave frente a los upstream es el formato: este build solo funciona con Strata, mientras que el MXFP4 y el BF16 son compatibles con llama.cpp. La licencia no comercial del fine-tune japones es la restriccion mas relevante frente al base Apache-2.0.

## Limitaciones y advertencias

- Licencia no comercial: el fine-tune upstream restringe el uso comercial; este repositorio hereda esa licencia (`other`), por lo que no debe usarse en produccion comercial sin autorizacion.
- Formato propietario del motor: `trunk40.gguf` y `pack-q4km/` no son compatibles con llama.cpp estandar; requieren Strata.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado ni garantizado.
- Modelo sin censura: puede generar contenido ofensivo, ilegal o danino; requiere filtros y moderacion en cualquier despliegue publico.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por el contexto largo de hasta 1M tokens donde la atencion puede degradarse.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo dia (2026-12-07): no hay validacion comunitaria independiente.
- Los benchmarks de rendimiento proceden de un unico equipo (RTX 5090, Windows 11) y no se han replicado en otras plataformas.
- El error maximo de desquantizacion del paquete denso es 0,0152, lo que introduce una pequena perdida de precision respecto al BF16 original.
- No se dispone de datos de calidad (MMLU, HumanEval) para evaluar la degradacion introducida por la cuantizacion Q4_K_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SHINO369/Qwen4-35B-A3B-Uncensored-ja-fixed-Q4_K_M-Strata
- Modelo base del fine-tune: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- Version MXFP4 del fine-tune: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF
- Base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata (repositorio): https://github.com/Niko1221/Strata
- Assets Strata para Qwen4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Drafter MTP: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
