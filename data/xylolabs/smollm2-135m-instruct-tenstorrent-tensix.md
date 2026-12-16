# Xylolabs/SmolLM2-135M-Instruct-Tenstorrent-Tensix

## Resumen

SmolLM2-135M-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo SmolLM2-135M-Instruct de HuggingFaceTB, empaquetada especificamente para las NPU Tensix de Tenstorrent (Blackhole y Wormhole). El trabajo lo realiza Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y redistribuye los pesos en formato de tiles Tensix con precision block-floating-point (BFP4 y BFP8) listos para ejecutarse con el stack tt-metal/ttnn.

El modelo base es un transformer de 135 millones de parametros entrenado sobre 2 billones de tokens y ajustado con SFT y DPO para seguir instrucciones. Esta version cuantizada reduce el tamano empaquetado a 0,233 GB (BFP4) y 0,264 GB (BFP8), lo que permite desplegar generacion de texto en aceleradores Tenstorrent con un consumo de 38-40 W por chip y un throughput de decodificacion de aproximadamente 234-301 tokens por segundo en Blackhole p300c.

Es relevante porque demuestra la viabilidad de ejecutar LLMs pequenos en hardware NPU alternativo a GPU con cuantizacion de bloque y un pipeline de inferencia propio (tensix-runner), abriendo la puerta a despliegues en el borde con requisitos de energia muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (attention `bfloat8_b`, MLP `bfloat4_b`, embeddings/norms/head `bf16`) y BFP8 (attention y MLP `bfloat8_b`, embeddings/norms/head `bf16`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros. El modelo base fue entrenado sobre 2 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios de HuggingFaceTB. La version instruct se obtuvo mediante SFT sobre datasets publicos y curados (smol-smoltalk), seguido de DPO con UltraFeedback.

La aportacion especifica de esta ficha es la cuantizacion block-floating-point para Tensix: se empaquetan los pesos en tiles nativos de la NPU, con una precision por carpeta. En BFP4 la atencion usa `bfloat8_b` y el MLP `bfloat4_b`, manteniendo embeddings, normalizaciones y cabeza en `bf16`. En BFP8 tanto atencion como MLP usan `bfloat8_b`. La evaluacion de la cuantizacion se realizo sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat, reportando KL medio frente a BF16 de 0,10968 (BFP4, top-1 81,90%) y 0,00393 (BFP8, top-1 96,14%).

## Capacidades

- Generacion de texto en modo chat con plantilla de conversacion.
- Razonamiento basico y respuesta a preguntas (limitado por el tamano de 135M).
- Generacion de codigo y matematicas a nivel elemental, segun las capacidades del modelo base.
- Soporte de function calling solo en la variante 1.7B del modelo base, no en 135M.
- Capacidades multilingues limitadas; el modelo base no declara un conjunto de idiomas en esta ficha.
- Ejecucion en aceleradores Tenstorrent Tensix (Blackhole, Wormhole) mediante `tensix-runner`.
- Decodificacion trazada (plain traced decode) con MTP desactivado en las mediciones reportadas.

## Casos de uso

- Inferencia en el borde con NPU Tenstorrent: desplegar un asistente de texto en Blackhole o Wormhole con 38-40 W por chip, util en entornos con restricciones de energia o sin GPU.
- Prototipado de pipelines tt-metal/ttnn: usar el modelo como referencia para validar kernels y el stack de cuantizacion BFP antes de escalar a modelos mayores.
- Generacion de texto de baja latencia en batch 1: con 234-301 tok/s de decodificacion en Blackhole p300c, es adecuado para tareas interactivas de un solo usuario.
- Clasificacion y etiquetado de texto ligero: tareas de resumen corto, reescritura o extraccion de entidades donde 135M es suficiente y el coste energetico importa.
- Evaluacion de cuantizacion: comparar BFP4 frente a BFP8 con las metricas KL y top-1 publicadas para decidir el compromiso precision/tamano en produccion.
- Educacion e investigacion en hardware alternativo: reproducir el flujo `hf download` + `tensix-runner run` para estudiar cuantizacion de bloque en NPU.
- Chat embebido en dispositivos: al ocupar 0,233-0,264 GB empaquetado, cabe en memoria on-chip de NPU compactas para asistentes de texto simples.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 11.292,92 | 296,40 | 255,55 | 374,84 | 38,5 | 0,103 |
| `bfp8-packed/` | 1 | 10.584,98 | 301,45 | 234,71 | 356,09 | 40,4 | 0,114 |

Calidad de cuantizacion frente a BF16 (8.188 posiciones, WikiText-2 test + Wikipedia coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 |
|---|---:|---:|---:|
| `bfp4-packed/` | 0,233 | 0,10968 | 81,90% |
| `bfp8-packed/` | 0,264 | 0,00393 | 96,14% |

Coincidencia greedy-32 frente a transformers: 32/32 en `bfp4-packed` (PCC por capa >= 0,999990) y 31/32 en `bfp8-packed` (1 paso casi empate, PCC por capa >= 0,999993).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/hardware objetivo: NPU Tenstorrent Tensix (Blackhole y Wormhole); no es un modelo pensado para GPU convencional en este formato empaquetado.
- Memoria empaquetada: 0,233 GB (BFP4) y 0,264 GB (BFP8) en disco; el modelo base de 135M en BF16 ocupa aproximadamente 0,27 GB.
- GPU recomendadas: no aplica para esta distribucion; para el modelo base en GPU cabe en cualquier GPU consumer con mas de 1 GB de VRAM (RTX 3060, RTX 4090, etc.) via transformers.
- Cabe en consumer GPU: si se usa el modelo base original, si; esta version Tensix requiere NPU Tenstorrent.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; para el modelo base, transformers, TRL CLI y Transformers.js.
- Latencia y throughput: prefill pp512 de 10.585-11.293 tok/s, decode tg128 de 296-301 tok/s, sostenido de 356-375 tok/s, energia de 0,103-0,114 J/tok en Blackhole p300c.
- Consumo: 38,5 W (BFP4) y 40,4 W (BFP8) por chip en las mediciones reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-Tenstorrent-Tensix (BFP4) | 135M | no disponible | 374,84 tok/s sostenido en Blackhole, KL 0,10968 | Apache 2.0 | Hugging Face (Xylolabs) |
| SmolLM2-135M-Instruct (base, BF16) | 135M | no disponible | referencia BF16; ejecutable en GPU/CPU via transformers | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-360M-Instruct | 360M | no disponible | mayor calidad que 135M, mas coste | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | soporta function calling; mayor huella | Apache 2.0 | Hugging Face (HuggingFaceTB) |

## Limitaciones y advertencias

- Modelo de 135M: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones muy limitada frente a modelos de mayor tamano; riesgo alto de alucinacion en preguntas abiertas.
- La cuantizacion BFP4 introduce una perdida notable de calidad (KL 0,10968, top-1 81,90%); BFP8 es mucho mas fiel (KL 0,00393, top-1 96,14%) a cambio de un 13% mas de tamano.
- El formato empaquetado es especifico de Tensix: no es directamente cargable en transformers, vLLM ni llama.cpp; requiere `tensix-runner` y `tensix-kernels`.
- No se declaran idiomas soportados en la ficha; el modelo base esta orientado principalmente al ingles.
- La evaluacion de cuantizacion se hizo sobre WikiText-2 y Wikipedia en coreano con plantilla de chat; no cubre otros dominios.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se documentan en `NOTICE` (Copyright 2026 Jiyong Youn y Xylolabs Inc.).
- Las mediciones de rendimiento son en batch 1 con decodificacion trazada y MTP desactivado; el throughput puede variar con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-135M-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning alignment-handbook: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
