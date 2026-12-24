# Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD

## Resumen

NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD es un contenedor `.rad` cuantizado y optimizado para GPUs AMD RDNA4 (`gfx1201`) del modelo Mistral 5 NemoChonk Nano 95B-A7B, desarrollado por el usuario Pearcenator a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de una mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos, con capacidad multimodal de imagen a texto y un bloque de visión Pixtral de 30 capas.

El valor principal del repositorio reside en la receta de conversión: empaqueta el modelo en un contenedor Radiance con pesos `IQ8R` rotados, cabecera LM en `int8` sin rotar, expertos enrutados en `MXFP4` nativos y una lista corta MTP (`draft-vocab`) de 49.152 tokens para decodificación especulativa. Todo ello permite servir el modelo en 4 GPU R9700 de 32 GB en TP4 con alrededor de 12,7 GiB por tarjeta de caché KV.

Es relevante ahora porque demuestra una alternativa viable al ecosistema NVIDIA para modelos MoE grandes en GPUs de consumo/profesionales AMD, con tasas de decodificación superiores a 320 tok/s en TP4 y prefill en torno a 13.000 tok/s a 16K, además de cuantización que preserva la calidad numérica respecto a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión Pixtral de 30 capas) con decodificación especulativa MTP; contenedor Radiance para RDNA4 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 131K tokens (sesiones completas citadas en la model card) |
| Tipos de cuantizacion | IQ8R rotado (w8a8, fwht128, grupo 256), int8 grupo 128 en la cabecera LM, MXFP4 nativo en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.rad` (contenedor Radiance); fichero principal `nemochonk-nano-iq8r-head-tp4.rad` de 54,93 GiB |
| Tamano del repositorio | 118,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Vocabulario | Tekken v15, 262.144 tokens (lista corta MTP de 49.152 tokens) |
| Libreria | radiance |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo transformer con 95,2B parámetros totales y 6,7B activos por token. Incluye un codificador de visión Pixtral de 30 capas, lo que habilita el pipeline imagen-texto-a-texto. La model card del contenedor no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset ni fases de RLHF/DPO), por lo que esos datos no están disponibles.

La innovación del contenedor es la conversión de pesos para Radiance en GPUs AMD RDNA4. Los lineales del tronco y del bloque MTP usan `IQ8R` rotado con `fwht128` y grupo de cuantización 256; los pesos `*blk.*.gdp_out.weight` se rotan con grupo 128 de modo que `K / 4 = 384` divide exactamente en TP1, TP2 y TP4. La cabecera LM (`output.weight`) emplea `int8` sin rotar con grupo 128. Los expertos enrutados conservan `MXFP4` nativo bit a bit. Además, se incluye un bloque MTP con lista corta de vocabulario de 65.536 tokens (49.152 en el corte por defecto) que reduce las lecturas de la cabecera de borrador durante la decodificación especulativa sin perder exactitud en la verificación del tronco.

## Capacidades

- Generación de texto y razonamiento multi-paso (la model card reporta métricas específicas en categorías de razonamiento, código, matemáticas, JSON, edición de ficheros y prosa).
- Comprensión de imágenes (visión Pixtral verificada en las pruebas del autor).
- Llamada a herramientas y salida estructurada, con formato `[TOOL_CALLS]` verificado.
- Decodificación especulativa mediante MTP con lista corta de vocabulario (`draft-vocab`).
- Cuantización compatible con TP1, TP2 y TP4, con determinismo bit a bit en modo greedy (300/300 respuestas idénticas en la prueba reportada).
- Soporte multi-idioma no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131K tokens de contexto, manteniendo historial extenso y usando salidas estructuradas para registrar tickets o consultar sistemas internos.
- Edición de ficheros y generación de código en producción: la model card reporta 372,4 tok/s en la categoría `file_edit` y 339,1 tok/s en `code` (TP4), lo que lo hace apto para asistentes de IDE y pipelines de refactorización con tool calling.
- Procesamiento de documentos con imágenes: el bloque Pixtral permite extraer texto y estructura de capturas, formularios o diagramas y transformarlos en JSON validado.
- Análisis matemático y razonamiento estructurado: la categoría `math` alcanza 364,6 tok/s en TP4 y la salida JSON 389,1 tok/s, adecuado para motores de resolución paso a paso con formato estricto.
- Resumen de documentos largos: el prefill de 13.000 tok/s a 16K y los 336,3 tok/s en resumen permiten ingerir informes extensos y producir resúmenes en tiempos interactivos.
- Despliegue en infraestructura AMD sin NVIDIA: un servidor con 4x Radeon R9700 32 GB puede servir una MoE de 95B con 12,7 GiB por tarjeta de KV y concurrencia c4/c8/c16 reportada.
- Evaluación de calidad numérica en investigación: el contenedor incluye métricas KLD (`0,004457` nats de mediana), acuerdo top-1 del 94,25% y perplejidad 1,0095x frente a BF16, útiles para validar esquemas de cuantización.

## Benchmarks y rendimiento

Resultados reportados por el autor con BetterBench (4x Radeon AI PRO R9700, TP4, 210 W / -70 mV):

| Metrica (BetterBench v26.12.2.2, v2.13.0 + TP4-Lab) | Valor |
|---|---|
| Decodificación combinada global | 321,4 tok/s |
| `code` / `reasoning` | 328,3 / 287,6 tok/s |
| TTFT | 36,0 ms |
| p99 de actualización | 8,7 ms |
| Prefill 16K / 64K | 13.451,5 / 13.195,3 tok/s |
| KV por tarjeta | 12,74 GiB |

| Metrica BetterBench (v2.12.1 + TP4-Lab) | Valor |
|---|---|
| Decodificación combinada global | 329,9 tok/s |
| chat / code / file_edit / json | 325,6 / 339,1 / 372,4 / 389,1 tok/s |
| math / prose / reasoning / summarization | 364,6 / 265,6 / 295,5 / 336,3 tok/s |
| TTFT p50 | 35,9 ms |
| Prefill frío 2K / 8K / 16K / 32K / 64K | 11.602,2 / 13.370,8 / 13.421,5 / 13.423,9 / 13.170,9 tok/s |

| Calidad numérica (BetterBench 0.6.1, 539 posiciones, 16 documentos) | Valor |
|---|---|
| KLD mediana / media | 0,004457 / 0,008149 nats |
| Acuerdo top-1 | 94,25% |
| Perplejidad | 14,2059 frente a 14,0727 (1,0095x) |
| Determinismo greedy TP4 | 300/300 respuestas idénticas |

| Workload (v2.10.1, 4x R9700) | BF16 ref | IQ8R-Head EP4 base | Superopt 210 W | Superopt 250 W |
|---|---|---|---|---|
| Decode combinado | 214,7 tok/s | 232,5 tok/s | 319,2 tok/s | 324,8 tok/s |
| TTFT p50 / p99 | 54 / 13,2 ms | 45 / 11,2 ms | 41 / 9,1 ms | 35 / 8,1 ms |
| Concurrencia c1 / c4 | — / 485,0 | 220,0 / 561,7 | 294,9 / 694,8 | 306,8 / 725,3 |

## Requisitos de hardware

- 4x Radeon AI PRO R9700 32 GB (`gfx1201`, PCIe 4.0 x16): configuración principal `all_vram`, con 16,37 GiB por tarjeta de pesos y 12,16 GiB por tarjeta de KV FP8, suficiente para 15,2 sesiones completas de 131K.
- 2x R9700 32 GB + 128 GB de RAM en modo `expert_tiered`: alternativa con descarga de expertos a memoria del sistema.
- No se indica compatibilidad con GPU de consumo de gama doméstica (RX 7000/9000 de 16 GB o menos) ni con NVIDIA; el pipeline Radiance está orientado a RDNA4.
- Servidores de despliegue: Radiance (`v2.13.0 + TP4-Lab`, ABI 53) con el fix `dsp8_s2 --draft-vocab`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Opciones de paralelismo: TP1, TP2 y TP4; los pesos están rotados para que TP1/TP2/TP4 encajen sin recolocar dimensiones.
- Latencia y throughput medidos: TTFT 36 ms, p99 8,7 ms y más de 320 tok/s en decodificación con 4x R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD (este) | 95,2B totales / 6,7B activos | hasta 131K | 321,4 tok/s decode, 13.451 tok/s prefill 16K en 4x R9700 TP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.rad` |
| NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | no disponible en la ficha (el autor cita 165,60 GiB) | no disponible | 145,2 tok/s single-stream, 4.580 tok/s prefill 16K, 4,04 GiB/card KV en TP4 | no disponible | Hugging Face, formato `.rad` |
| NemoChonk-Flash-422B-IQ3R-RAD | no disponible (176,27 GiB) | no disponible | no disponible | no disponible | Hugging Face, formato `.rad` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base, BF16) | 95,2B / 6,7B activos | no disponible | 214,7 tok/s en la referencia TP4 del autor | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta idiomas soportados ni sesgos conocidos; conviene evaluar el comportamiento multilingüe antes de ponerlo en producción.
- La cuantización introduce una divergencia medible frente a BF16 (KLD mediana de 0,004457 nats, acuerdo top-1 del 94,25%, perplejidad 1,0095x), por lo que hay riesgo de alucinación y desviación en tareas de alta precisión.
- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia open source estándar; deben revisarse sus restricciones comerciales en `LICENSE.md` del repositorio.
- El pipeline Radiance y los presets TP4 son específicos de Hardware AMD RDNA4 (`gfx1201`); el modelo no funciona en vLLM, llama.cpp u otros motores habituales sin reconversión.
- El modelo depende de versiones concretas del runtime (v2.13.0 + TP4-Lab, ABI 53) y del fix `dsp8_s2 --draft-vocab`; versiones anteriores pueden presentar errores o rendimiento inferior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no aporta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K); las cifras disponibles son de rendimiento propio del autor, no de evaluaciones independientes.
- Repositorio de 118,0 GB: el almacenamiento y la carga inicial requieren planificación en infraestructura.
- El modo `expert_tiered` con 2 GPU y RAM es una alternativa pero el autor no publica latencias para esa configuración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Radiance TP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuración TP4: https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-nemochonk-nano-allvram.yaml
- Repositorio anterior: https://github.com/Pearcenator/RadianceNemoChonk
- Pull request upstream de Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1596
- Contenedor Flash 422B Pruned: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Contenedor Flash 422B IQ3R: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
