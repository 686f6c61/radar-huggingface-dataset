# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 es un empaquetado de pesos cuantizados del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, preparado por Xylolabs para su ejecución en NPUs de Tenstorrent (arquitecturas Wormhole y Blackhole). El paquete incluye únicamente el decodificador de texto; la parte de visión del modelo base ha sido omitida. Se distribuye en dos variantes: `text-bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en BF16) y `text-bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en BF16).

La relevancia de esta ficha radica en que demuestra una vía de despliegue de un modelo de 14B en hardware no-GPU mediante formatos de bloque de coma flotante (block floating point) propios del stack `tt-metal`/`ttnn`. El paquete BFP4 ocupa 10,593 GB empaquetados y el BFP8 15,627 GB, con métricas de fidelidad frente al modelo base (KL media de 0,01849 y 0,00046 respectivamente sobre 12.104 posiciones de texto en inglés y coreano).

El modelo base es un transformer de 14B parámetros con licencia Apache 2.0 y soporte para once idiomas. Esta variante está orientada a despliegues en TT-QuietBox 2 (Blackhole p300c) y en sistemas Wormhole, no a inferencia en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto; visión omitida en este paquete) |
| Parametros totales | 14B (según el nombre del modelo base; recuento sin verificar en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP en variante BFP4), `bfloat8_b` (atención y MLP en variante BFP8), resto en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); desembalables a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Ministral-3-14B-Instruct-2512, un transformer de 14B parámetros de Mistral AI. Esta variante no es un reentrenamiento: es una cuantización post-entrenamiento (GPTQ con formatos de bloque de coma flotante) realizada por Xylolabs mediante su herramienta `tensix-bfp-gptq`. El proceso convierte las capas MLP y de atención a formatos `bfloat4_b`/`bfloat8_b` compatibles con las unidades Tensix de Tenstorrent, manteniendo el resto de pesos en BF16.

La fidelidad de la cuantización se mide con la divergencia KL frente al modelo BF16 de referencia sobre 12.104 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat. La variante BFP4 presenta una KL media de 0,01849 y la BFP8 de 0,00046. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su desarrollo.

## Capacidades

- Generación de texto en once idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Razonamiento y generación de código heredados del modelo base Instruct.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tt-metal`, `ttnn` y `tt-forge`.
- Despliegue con paralelismo tensorial (TP1, TP2 y TP4 con `FABRIC_1D_RING`).
- No incluye capacidades de visión: el paquete contiene solo el decodificador de texto.
- No se documentan en la información disponible capacidades de tool calling, agentes o modo de razonamiento explícito; deben asumirse las del modelo base, no verificadas aquí.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: despliegue de un modelo de 14B en TT-QuietBox 2 (Blackhole p300c) con la variante BFP8 para máxima fidelidad (KL 0,00046) o BFP4 para menor huella (10,593 GB empaquetados).
- Servicio de generación de texto multilingüe en entornos con restricciones de consumo energético: la variante BFP4 en un solo chip Blackhole consume 74,8 W con 23,23 tok/s sostenidos, lo que la hace adecuada para despliegues de borde o centros de datos con presupuesto térmico ajustado.
- Evaluación de cuantización BFP: uso del paquete como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` en tareas de generación, comparando la KL frente al modelo BF16.
- Escalado con paralelismo tensorial: despliegue en configuraciones TP2 o TP4 para aumentar el throughput (hasta 28,86 tok/s en BFP4 con 4 chips) en cargas de batch 1 con decodificación trazada.
- Investigación en formatos de bloque de coma flotante: el repositorio y las herramientas `tensix-bfp-gptq` permiten reproducir el pipeline de empaquetado y desembalado a BF16.
- Integración en pipelines de inferencia sobre `ttnn 0.83.0` y `tensix-runner`: uso del comando `tensix-runner run` para pruebas de generación con prompts en los once idiomas soportados.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner 2b70968`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Todas las filas coinciden con la referencia FP32 en 32/32 pasos greedy (`min layer PCC >= 0,999968`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (TT-QuietBox 2 con chips p300c de 180 W TDP).
- Huella empaquetada: 10,593 GB (BFP4) y 15,627 GB (BFP8); no se dispone de estimación de VRAM para GPU porque el formato no está pensado para CUDA.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole con TP1, TP2 y TP4 (`FABRIC_1D_RING`).
- No cabe en GPU de consumo convencional en este formato; el desembalado a BF16 requiere memoria equivalente a un modelo de 14B en BF16.
- Despliegue: `tensix-runner` (versión `2b70968` o posterior) y stack `tt-metal`/`ttnn 0.83.0`; desembalado con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput sostenido medido: 20,66–28,67 tok/s según variante y número de chips; consumo de 70,6–203,3 W y 3,222–7,123 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Formato |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512 (BF16) | 14B | No disponible | Apache 2.0 | GPU / CPU | Safetensors BF16 |
| Este paquete (BFP4/BFP8) | 14B | No disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Safetensors Tensix BFP |
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (BFP8) | 14B | No disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Safetensors Tensix BFP8 |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 14B en la información proporcionada.

## Limitaciones y advertencias

- El paquete omite la torre de visión del modelo base; no es apto para tareas multimodal.
- La cuantización BFP4 introduce una KL media de 0,01849 frente al BF16, mayor que la BFP8 (0,00046); para tareas sensibles a la fidelidad se recomienda BFP8.
- El formato está acoplado al stack de Tenstorrent (`tt-metal`, `ttnn`, `tensix-runner`); no es portable a GPU sin desembalado a BF16.
- La licencia Apache 2.0 del modelo base incluye la restricción de no usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos específicos ni tasas de alucinación en la información disponible.
- La longitud de contexto no está especificada en el repositorio; debe consultarse la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: ./BENCHMARKS.md (relativo al repositorio)
