# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-4B-Tensix-BFP4 es una cuantizacion empaquetada del modelo base Qwen/Qwen3.5-4B, publicada por Xylolabs, pensada para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo emplea formatos de bloque en coma flotante (block floating point) `bfloat4_b` y `bfloat8_b` aplicados a las capas de atencion, DeltaNet y MLP, mientras el resto de pesos permanece en BF16/FP32. El paquete se distribuye como teselas Tensix ("tiles") consumibles por el runtime `tensix-runner` y las librerias `tt-metal`/`ttnn`.

Su relevancia radica en que permite desplegar un modelo multimodal de ~4.000 millones de parametros en hardware de Tenstorrent con un consumo de 69,6 W (un solo chip Blackhole p300c) y hasta 178,04 tokens/s en modulo "steady" con 4 chips, alcanzando una perdida de fidelidad de tan solo 0,04447 KL con `bfp4` y 0,00084 en `bfp8` (medido sobre 16.312 posiciones en ingles y coreano). El paquete `bfp4-packed` ocupa 5,474 GB y `bfp8-packed` 7,258 GB.

Es una pieza orientada a la inferencia en produccion sobre hardware no NVIDIA, con licencia Apache 2.0 heredada del modelo base y con soporte oficial para tareas de image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención estándar, capas DeltaNet y MLP (cuantizadas en BFP); pesos empaquetados como teselas Tensix (`tt-metal`/`ttnn`) |
| Parametros totales | ~4B (según denominación del modelo base Qwen/Qwen3.5-4B; recuento no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible explícitamente; los benchmarks reportan hasta d4096 (4.096 tokens) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point) en atención, DeltaNet y MLP; resto BF16/FP32 |
| Idiomas soportados | no disponibles (BENCHMARKS.md midió posiciones en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`) en teselas Tensix; unpack a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer multimodal del que esta version conserva la topología; el detalle exacto del entrenamiento (tokens, mezcla del dataset, RLHF/DPO) no se documenta en esta card, por lo que solo se dispone del dato de "base_model: Qwen/Qwen3.5-4B" con relacion "quantized". La cuantizacion se aplica hueco a hueco de la red: las proyecciones de atención, las capas DeltaNet y las MLP usan `bfloat4_b` o `bfloat8_b` (formato de bloque en coma flotante con mantisa compartida por bloque, al estilo MicroVision/OCP BFP), mientras que el resto de tensores se mantiene en BF16 o FP32 para preservar precisión en la normalizacion y los embeddings.

La innovacion tecnica clave es el empaquetado nativo para la matriz Tensix de Tenstorrent: los pesos se reordenan en teselas de hardware y se descargan a traves de `tt-metal`/`ttnn` mediante `tensix-runner`. La fidelidad se mide sobre 16.312 posiciones en inglés y coreano (aplicando o no plantilla de chat) con divergencia KL: 0,04447 con `bfp4` frente a 0,00084 con `bfp8`.

## Capacidades

- Generación de texto en la modalidad multimodal del base Qwen3.5-4B (entrada imagen+texto → salida texto).
- Atencion a imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento multi-paso y uso de contexto largo hasta al menos 4.096 tokens (umbral evaluado en benchmarks).
- Modulo de decodificacion con MTP (multi-token prediction) desactivado por defecto en las trazas reportadas; trazado ("traced decode") activable.
- Soporte de chat (plantilla de chat verificada en la medicion KL).
- Inferencia por lotes con batch=1 en las mediciones publicadas.
- Multi-chip (1, 2 y 4 chips Blackhole) con escalado verificado.
- Tool calling / function calling: no disponible explícitamente en la card.
- Capacidades de vision: asumidas por el pipeline heredado del base Qwen3.5-4B; no documentadas en la card.
- Capacidades de audio: no disponible.
- Modo "thinking" / etiquetas think: no disponible.

## Casos de uso

- Despliegue on-premise sobre Tenstorrent Blackhole: ejecutar un modelo multimodal de 4B en un TT-QuietBox 2 con 69,6 W de media y 87,10 tokens/s de decodificacion, adecuado para entornos con restricciones de energia o cadena de suministro no NVIDIA.
- Asistentes de chat y atencion al cliente: conversaciones multi-turno con plantilla de chat sobre el modelo base, con latencias estables (~80-130 tokens/s) y coste energetico medido en 0,75–1,49 J/token.
- Inferencia en produccion con 4 chips: llegar a 178 tokens/s en "steady" con el paquete `bfp4`, escenario viable para APIs internas de baja concurrencia.
- Evaluacion de fidelidad de cuantizacion: usar el par `bfp4`/`bfp8` como referencia para medir impacto de BFP en tareas propias reproduciendo la metodologia KL del autor sobre corpus dominio.
- Prototipado de pipelines imagen-texto sobre hardware Tenstorrent: aprovechar el soporte `tt-forge`/`ttnn` para construir demos de captioning o VQA.
- Integracion en pipelines de agentes locales con `tensix-runner`: automatizar tareas de generacion y razonamiento en entornos de borde/PC con acelerador Tenstorrent, limitando la nube.
- Benchmarking comparativo de cuantizacion BFP4 vs BFP8: usar los datos publicados (pp512, tg128 d0, d4096, steady, W, J/tok) como baseline reproducible en 1, 2 y 4 chips.

## Benchmarks y rendimiento

Metricas de fidelidad reportadas por el autor:

| Paquete | Formato | Tamano empaquetado (GB) | Mean KL (16.312 posiciones EN+KO) |
|---|---|---:|---:|
| `bfp4-packed/` | Attention/DeltaNet/MLP en `bfloat4_b`, resto BF16/FP32 | 5,474 | 0,04447 |
| `bfp8-packed/` | Attention/DeltaNet/MLP en `bfloat8_b`, resto BF16/FP32 | 7,258 | 0,00084 |

Throughput y consumo en Tenstorrent Blackhole p300c (batch=1, 180 W TDP, reloj de serie, traced decode, MTP off, ttnn 0.83.0):

| Paquete | Chips | pp512 | tg128 d0 | d4096 | Steady (tok/s) | Consumo (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: requisito especifico no aplica; se ejecuta sobre Tenstorrent Tensix/Blackhole, no sobre GPU NVIDIA.
- Memoria de dispositivo para carga: expansión del paquete tras unpack a BF16 mediante `tensix_bfp.packed unpack` (tamaño exacto no disponible).
- GPUs recomendadas: no es un modelo para GPU; no disponible como opcion de despliegue con CUDA en la documentacion.
- Aceleradores compatibles: Tenstorrent Blackhole `p300c` (verificado en TT-QuietBox 2 con 1, 2 y 4 chips); `tt-metal`/`ttnn` v0.83.0 documentados.
- Formato de ejecucion: `tensix-runner` v0.2.0 o superior.
- Opciones de despliegue: `tensix-runner`, `tt-metal`, `ttnn`, `tt-forge`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp512 de 3.759,64 (1 chip bfp4), tg128 d0 87,10 tok/s, hasta 178,04 tok/s en "steady" con 4 chips; consumo 69,6–227,6 W según configuracion.
- Viabilidad en GPU de consumo: no aplica; el modelo esta empaquetado para teselas Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware/Despliegue | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tensix-BFP4 | ~4B | no disponible (≥4k evaluados) | Apache 2.0 | Tenstorrent Blackhole, `tensix-runner` | Cuantizacion BFP4/BFP8, 21 descargas, 0 likes |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Apache 2.0 | GPU/CPU estándar (transformers) | Modelo base; precision completa BF16 |
| Otras cuantizaciones del Qwen3.5-4B (GGUF/AWQ/GPTQ) | ~4B | no disponible | Apache 2.0 | llama.cpp, vLLM, Ollama | No verificadas en la informacion disponible |

No se dispone de otros modelos comparables con empaquetado BFP especifico para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce mayor deriva que `bfloat8_b` (KL 0,04447 frente a 0,00084): riesgos de alucinacion y degradacion en tareas sensibles a precision.
- La evaluacion KL se limita a inglés y coreano (16.312 posiciones); no hay validacion publicada para castellano ni otros idiomas.
- Contexto maximo no documentado en la card: el uso mas alla de 4.096 tokens no esta verificado.
- Dependencias estrictas: requiere `tensix-runner` v0.2.0+ y un entorno `tt-metal`/`ttnn` (v0.83.0 en los benchmarks); versiones distintas pueden invalidar la paridad reportada.
- Carga de trabajo: los benchmarks se midieron con batch=1, traced decode y MTP desactivado; el rendimiento con lotes concurrentes no esta documentado.
- Escalado no monotono: en `bfp8-packed` con 4 chips el pp512 cae frente a 2 chips (3.520,26 vs 4.652,04), conviene validar la configuracion elegida.
- Licencia Apache 2.0 heredada del base con cambios indicados en NOTICE; debe verificarse cumplimiento de atribuciones a Qwen.
- Proyecto comunitario independiente: no afiliado, avalado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Traccion baja (21 descargas, 0 likes, creado 2026-11-11): disponibilidad de mantenimiento y soporte a largo plazo incierta.
- Enlace ambiguo en la card: el prompt de "Quickstart" referencia `Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix` mientras que el repo publico es `Xylolabs/Qwen3.5-4B-Tensix-BFP4`; verificar rutas antes de automatizar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Archivo de benchmarks: BENCHMARKS.md (en el propio repositorio)
