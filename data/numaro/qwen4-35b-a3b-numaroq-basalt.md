# Numaro/Qwen4-35B-A3B-NumaroQ-Basalt

## Resumen

NumaroQ-Basalt es una familia de cuantizaciones de un solo archivo (`.basalt` v2) del modelo Qwen/Qwen4-35B-A3B, publicada por Numaro para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (`sm_120`). El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros, etiquetado para la tarea `image-text-to-text`, lo que indica que mantiene la torre de visión del modelo original.

El paquete es autocontenido: cada archivo incluye pesos ruteados y densos, tokenizador y plantilla de chat, torre de visión, drafter de bloques RadixArk DFlash 2, drafter MTP de Qwen4 y una tabla n-gram por capas `IQ4_NL` integrada. La relevancia actual del proyecto es que ofrece, como referencia, una familia escalonada de cuantizaciones de 25,31 GB a 38,15 GB, con métricas de fidelidad frente al modelo BF16 de referencia y comparación directa contra la versión oficial de jesdga.

El tier estrella es `NVFP4` (34,25 GB), que ahorra un 7,7 % de divergencia KL respecto a la versión NVFP4 de referencia y consigue 36.894 t/s de prefill y entre 446 y 1.308 t/s de decodificación con DFlash 2 en una RTX PRO 6000 Blackwell. Las cuantizaciones de menor rango (`IQ1_M` a `IQ2_XS`) permiten desplegarlo en GPUs de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE del modelo base Qwen/Qwen4-35B-A3B; cuantizacion en formato Basalt v2 de un solo archivo |
| Parametros totales | 35.000 millones (denominacion del modelo base) |
| Parametros activos | No disponible (la denominacion A3B sugiere ~3.000 millones activos, pero no se detalla en la informacion) |
| Longitud de contexto | No disponible (se citan pruebas de prefill a 16K) |
| Tipos de cuantizacion | NVFP4, Q4_K_M, IQ4_XS, IQ3_S, IQ2_S, IQ2_XS, IQ1_M; tabla n-gram per-layer en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (archivo unico autocontenido) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE multimodelo (pipeline `image-text-to-text`). Sobre él, Numaro aplica cuantizacion de precisión mixta: peso ruteado y denso en el formato cuantizado de cada tier, y una tabla n-gram por capas IQ4_NL que el motor Basalt puede leer desde SSD (por defecto) o cargar en RAM del sistema mediante `--ple-io ram`.

Cada archivo incorpora además dos drafters para decodificacion especulativa: el drafter de bloques RadixArk DFlash 2 y el drafter MTP de Qwen4, más la torre de visión, el tokenizador y la plantilla de chat. Los tags `moe`, `blackwell` y `nvfp4` describen las capacidades principales del formato. La información disponible no describe el entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento multietapa dentro del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión se distribuye incluida en cada archivo `.basalt`.
- Decodificacion especulativa integrada con DFlash 2 y MTP, lo que acelera la generacion en los casos de conversacion, estructura y prosa.
- Perfiles de cuantizacion escalonados para ajustar calidad y VRAM entre 8,02 y 19,27 GiB de expertos.
- Lectura de la tabla n-gram desde SSD o RAM del sistema para reducir uso de VRAM.
- Tokenizador y plantilla de chat incluidos, con compatibilidad directa con Basalt v0.11.0+ sin modificaciones.
- Soporte de KV cache en int8 (`--kv int8`).
- No se indica información sobre tool calling, agentes o capacidades multilingües específicas del paquete.

## Casos de uso

- Despliegue multimodal en estaciones Blackwell: la torre de visión va integrada en el archivo `.basalt`, de modo que el modelo puede recibir imágenes y texto en el mismo endpoint sin componentes externos, usando `basalt serve` con `--kv int8`.
- Servicio de chat con alto rendimiento en una RTX PRO 6000: el tier NVFP4 ofrece 36.894 t/s de prefill y entre 446 y 1.308 t/s de decodificación con DFlash 2, adecuado para servidores de conversación con muchas peticiones simultáneas.
- Inferencia en GPU de 16 GB (RTX 5070 Ti o 5080): el tier IQ3_S ocupa 14,73 GiB de expertos, manteniendo una fidelidad cercana a 4 bits (KLD 0,07835 y 92,95 % de coincidencia top-1), lo que permite un modelo MoE de 35B en un equipo de escritorio.
- Inferencia en GPU de 12 GB (RTX 5070): los tiers IQ2_XS (9,89 GiB de expertos) e IQ1_M (8,02 GiB) liberan VRAM para el KV cache en contextos largos, con una degradación de PPL de 1,22 y 1,37 respectivamente.
- Evaluación de calidad de cuantizaciones: el modelo permite reproducir la suite `jesdga/basalt-quality-v2` de 417 conversaciones con `basalt-bench` para medir KLD, coincidencia top-1 y ratio de perplejidad frente al BF16.
- Procesamiento de documentos con imagen: al combinar visión, ventana de 16K en pruebas y prefill rápido, es viable extraer información de capturas o formularios en lotes dentro de un pipeline batch.
- Elección de tier orientada a producto: el repo ofrece alternativas de alta fidelidad (Q4_K_M, KLD 0,05021) o de menor huella (IQ1_M) para ajustar el coste de infraestructura según el requisito de calidad.
- Comprobación de integridad en despliegue: los checksums SHA-256 publicados permiten validar cada archivo antes de cargarlo en producción.

## Benchmarks y rendimiento

Todas las mediciones se realizaron con `basalt-bench` v0.11.0, `--kv int8 --ple-io ram`, sobre una RTX PRO 6000 Blackwell y la suite de 417 conversaciones (205.459 tokens asistente puntuados) de `jesdga/basalt-quality-v2`. La referencia de KLD es `jesdga/Qwen4-35B-A3B-NVFP4.basalt`.

| Release | Tamano archivo | VRAM expertos | KLD vs BF16 (↓) | Top-1 igual (↑) | Ratio PPL (↓) | Prefill 16K | DFlash 2 (conv/struct/prose) | Decode simple (`--spec 0`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NumaroQ-Q4_K_M | 38,15 GB | 19,27 GiB | 0,05021 (−29,6 %) | 94,56 % | 1,0309 | 20.140 t/s | 425,7 / 872,2 / 357,6 t/s | 288,7 t/s |
| NumaroQ-IQ4_XS | 34,90 GB | 16,16 GiB | 0,06457 (−9,5 %) | 93,74 % | 1,0503 | 24.596 t/s | 484,2 / 931,3 / 394,8 t/s | 251,1 t/s |
| NumaroQ-NVFP4 | 34,25 GB | 16,88 GiB | 0,06585 (−7,7 %) | 93,90 % | 1,0390 | 36.894 t/s | 639,6 / 1.308,2 / 446,4 t/s | 321,6 t/s |
| jesdga NVFP4 (referencia) | 34,38 GB | 16,88 GiB | 0,07136 | 93,65 % | 1,0459 | 36.411 t/s | 616,7 / 1.297,8 / 432,5 t/s | 324,2 t/s |
| NumaroQ-IQ3_S | 32,77 GB | 14,73 GiB | 0,07835 | 92,95 % | 1,0666 | 20.140 t/s | 403,0 / 944,6 / 417,1 t/s | 300,4 t/s |
| NumaroQ-IQ2_S | 28,51 GB | 10,88 GiB | 0,16361 | 89,34 % | 1,1776 | 18.950 t/s | 443,3 / 1.015,7 / 407,3 t/s | 290,0 t/s |
| NumaroQ-IQ2_XS | 27,45 GB | 9,89 GiB | 0,19667 | 88,16 % | 1,2219 | 18.716 t/s | 450,6 / 1.033,4 / 386,9 t/s | 294,9 t/s |
| NumaroQ-IQ1_M | 25,31 GB | 8,02 GiB | 0,29724 | 85,09 % | 1,3706 | 19.527 t/s | 482,3 / 1.047,0 / 400,9 t/s | 281,0 t/s |

Nota: el tamano de archivo incluye la tabla n-gram IQ4_NL de ~11,5 GB, que reside en SSD o RAM del sistema y no ocupa VRAM de GPU.

## Requisitos de hardware

- GPU objetivo: NVIDIA Blackwell `sm_120` (RTX 5090, RTX PRO 4500–6000, RTX 5070 Ti, RTX 5080, RTX 5070).
- 24–32 GB o más (RTX 5090 / RTX PRO 4500–6000): `NVFP4` (16,88 GiB de expertos, mayor velocidad nativa FP4), `Q4_K_M` (19,27 GiB, máxima fidelidad) o `IQ4_XS` (16,16 GiB).
- 16 GB (RTX 5070 Ti / 5080): `IQ3_S` (14,73 GiB) o `IQ2_S` (10,88 GiB con margen para KV largo).
- 12 GB (RTX 5070): `IQ2_XS` (9,89 GiB) o `IQ1_M` (8,02 GiB).
- Tabla n-gram de ~11,5 GB: en streaming desde SSD (por defecto) o en RAM del sistema con `--ple-io ram`; no consume VRAM. Para la decodificación más rápida se recomienda `--ple-io ram`.
- Motor de despliegue: Basalt v0.11.0+ (`basalt serve` / `basalt-bench`). No se describe soporte para vLLM, llama.cpp, Ollama o TGI en este paquete; para GPUs no Blackwell, Apple Silicon, AMD o CPU el autor remite a `Numaro/Qwen4-35B-A3B-NumaroQ-GGUF`.
- Rendimiento medido en RTX PRO 6000: prefill de 36.894 t/s (NVFP4) a 18.716 t/s (IQ2_XS) a 16K; decodificación de 321,6 t/s (NVFP4, sin drafter) hasta 1.308,2 t/s en conversación con DFlash 2.
- KV cache en int8 para reducir huella de memoria; no hay datos de latencia o throughput publicados para GPUs de menos VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|---|
| NumaroQ Qwen4-35B-A3B (NVFP4) | 35B MoE | No disponible (pruebas a 16K) | Apache 2.0 | `.basalt` v2, Basalt | KLD 0,06585; PPL 1,0390; 36.894 t/s prefill | Hugging Face (Numaro) |
| jesdga Qwen4-35B-A3B-Basalt (NVFP4) | 35B MoE | No disponible | No indicada en la información | `.basalt`, Basalt | KLD 0,07136; PPL 1,0459; 36.411 t/s prefill | Hugging Face (jesdga) |
| NumaroQ Qwen4-35B-A3B (Q4_K_M) | 35B MoE | No disponible | Apache 2.0 | `.basalt` v2, Basalt | KLD 0,05021; PPL 1,0309; 20.140 t/s prefill | Hugging Face (Numaro) |
| NumaroQ Qwen4-35B-A3B-NumaroQ-GGUF | 35B MoE | No disponible | Apache 2.0 (presumible, no se detalla) | GGUF, motores GGUF | No disponible en la información | Hugging Face (Numaro); dirigido a GPU no Blackwell, Apple Silicon, AMD y CPU |

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell (`sm_120`); en otras arquitecturas hay que usar la variante GGUF publicada por el mismo autor.
- La tabla n-gram de ~11,5 GB reside en SSD o RAM; en modo streaming puede impactar latencia y necesita espacio de disco suficiente (el repo total ocupa 255,6 GB).
- Los tiers de 2 y 1 bit (`IQ2_S`, `IQ2_XS`, `IQ1_M`) tienen degradaciones notables de fidelidad: KLD de 0,164 a 0,297 y coincidencia top-1 de 88,16 % a 85,09 %, con ratio de PPL hasta 1,3706.
- La longitud de contexto y los parámetros activos no se detallan; las cifras de rendimiento corresponden a un hardware concreto (RTX PRO 6000) y no se extrapolan a GPUs de menor VRAM.
- No hay información sobre idiomas soportados, datos de entrenamiento, sesgos o alucinación del modelo base; las conclusiones sobre sesgos son las heredadas de Qwen/Qwen4-35B-A3B.
- Licencia Apache 2.0 verificada en metadatos; conviene revisar el `LICENSE` incluido en el repo.
- El paquete depende de Basalt v0.11.0+; otras versiones del motor pueden no ser compatibles.
- La información de disponibilidad y calidad del repo es muy reciente (creado el 25 de diciembre de 2026) y con pocos indicadores de la comunidad (2.330 descargas, 1 like).
- No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Numaro/Qwen4-35B-A3B-NumaroQ-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia oficial NVFP4: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante GGUF: https://huggingface.co/Numaro/Qwen4-35B-A3B-NumaroQ-GGUF
- Dataset de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio del autor: https://numaro.tech
