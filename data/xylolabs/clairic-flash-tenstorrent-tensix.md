# Xylolabs/clairic-flash-Tenstorrent-Tensix

## Resumen

clairic-flash-Tenstorrent-Tensix es una version cuantizada en formato block-floating-point (BFP) del modelo Cloudflare/clairic-flash, preparada por Xylolabs para ejecutarse directamente sobre aceleradores Tenstorrent Tensix (familia Blackhole) mediante el stack tt-metal/ttnn. El repositorio empaqueta los pesos como tiles nativos de `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que el dispositivo los carga sin conversion en tiempo de ejecucion.

La relevancia de esta variante es que demuestra la ruta de despliegue de un modelo de generacion de texto bfloat16 sobre hardware que no es GPU: en una unica chip Blackhole p300c a 180 W TDP se alcanzan 2.786 tok/s en prefill (pp512) con la variante BFP8 y 101,97 tok/s de decodificacion en 4 chips, con paridad greedy 32/32 frente a la referencia en CPU. Buena parte del interes tecnico esta en la metodologia de cuantizacion BFP y en los datos de fidelidad medidos (KL media frente a BF16 y PCC minima por capa).

No se dispone de informacion publica en esta ficha sobre arquitectura interna, numero de parametros, longitud de contexto del modelo base ni idiomas soportados (la model card solo cubre el empaquetado y el rendimiento sobre Blackhole). El repositorio ocupa 20,4 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Cloudflare/clairic-flash; el repo contiene pesos cuantizados en tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas se ejecutan con `max_seq=4224`) |
| Tipos de cuantizacion | block-floating-point: `ttnn.bfloat4_b` (MLP) y `ttnn.bfloat8_b` (atencion / capas lineales del decoder); capas de normalizacion y embeddings en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles empaquetados para ttnn (dos carpetas: `bfp4-packed/` y `bfp8-packed/`) |
| Revision del modelo base | `36ad68b9` |
| Tamano del repositorio | 20,4 GB (`bfp4-packed/`: 9,029 GB; `bfp8-packed/`: 11,445 GB) |
| Fidelidad BFP4 frente a BF16 | KL media 0,032305; Top-1 91,99 % |
| Fidelidad BFP8 frente a BF16 | KL media 0,001155; Top-1 98,64 % |

## Arquitectura y entrenamiento

El repositorio no publica detalles de arquitectura ni de entrenamiento del modelo base: es un artefacto de cuantizacion post-entrenamiento (relacion `quantized` respecto a Cloudflare/clairic-flash) orientado a la ejecucion en Tensor Cores de Tensix. Las capas lineales se representan en bloque de coma flotante: en la variante BFP4 las capas MLP usan `bfloat4_b` mientras que la atencion permanece en `bfloat8_b`; en la variante BFP8 todas las capas lineales del decoder usan `bfloat8_b`. Normalizaciones y embeddings se mantienen en `bf16` en ambas variantes.

La cuantizacion se valida frente a la referencia en BF16 midiendo divergencia KL de la distribucion de salida y coincidencia Top-1: BFP8 queda en KL 0,001155 y 98,64 % Top-1, mientras BFP4 sube a KL 0,032305 y 91,99 % Top-1. La paridad greedy en generacion es completa (32/32) en los seis escenarios medidos, con PCC por capa minima de 0,999993 (BFP8) y 0,999994 (BFP4). Segun la model card, BFP4 ahorra 2,4 GB y decodifica entre un 22 % y un 24 % mas rapido en una sola chip, a cambio de una KL 28 veces mayor. No se documenta el dataset de entrenamiento, el proceso de RLHF/DPO ni innovaciones como decodificacion especulativa (MTP aparece desactivado en las mediciones).

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`), validada con prompts cortos de explicacion tecnica.
- Inferencia en decodificacion por lotes de 1 (batch 1) sobre Tenstorrent Blackhole.
- Ejecucion con trazas (`--trace`) y kernels compilados (`tensix-runner` con `tensix-kernels`).
- Escalado multi-chip: los datos publicados cubren configuraciones de 1, 2 y 4 chips, incluido `FABRIC_1D_RING`.
- Tool calling, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Despliegue de generacion de texto en aceleradores Tenstorrent: el repositorio ofrece pesos listos para carga directa en dispositivo con `tensix-runner`, evitando conversion intermedia y permitiendo servir el modelo en Blackhole p300c a 76,9 W (BFP4, 1 chip).
- Evaluacion de hardware alternativo a GPU para inferencia: con 55,49 tok/s de decodificacion en 1 chip (BFP4) y 101,97 tok/s en 4 chips (BFP8), sirve para caracterizar el rendimiento real de Blackhole frente a GPUs en cargas de generacion largo plazo.
- Benchmarking de tecnicas de cuantizacion en bloque: los valores de KL media y Top-1 permiten comparar BFP4 y BFP8 contra BF16 como linea base en estudios de compresion de modelos.
- Inferencia de bajo consumo energetico: los datos de energia (1,359 J/token con BFP4 en 1 chip) permiten dimensionar despliegues donde la restriccion es el presupuesto termico o electrico, no la latencia.
- Prototipado en entornos con presupuesto de memoria limitado: la variante BFP4 ocupa 9,029 GB empaquetados frente a 11,445 GB de BFP8, lo que facilita caber en configuraciones de un solo dispositivo.
- Integracion en pipelines de generacion con prompts y respuestas cortas: las pruebas de pp512 y tg128 muestran un regimen estable de decodificacion sostenida (56,56 tok/s BFP4 en 1 chip; 115,77 tok/s en 4 chips) adecuado para tareas de resumen o clasificacion generativa.

## Benchmarks y rendimiento

Mediciones sobre Tenstorrent Blackhole `p300c` a 180 W TDP, batch 1, `max_seq=4224`, MTP desactivado:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 2.929,27 | 55,49 | 54,59 | 56,56 | 76,9 | 1,359 | 32/32 greedy (PCC min 0,999994) |
| `bfp4-packed/` | 2 | 4.267,75 | 81,02 | 79,52 | 86,69 | 136,5 | 1,575 | 32/32 greedy (PCC min 0,999994) |
| `bfp4-packed/` | 4 | 1.789,47 | 93,21 | 93,78 | 115,77 | 237,6 | 2,052 | 32/32 greedy (PCC min 0,999994) |
| `bfp8-packed/` | 1 | 2.786,32 | 45,31 | 44,41 | 45,61 | 74,6 | 1,637 | 32/32 greedy (PCC min 0,999993) |
| `bfp8-packed/` | 2 | 3.985,19 | 68,81 | 66,67 | 72,74 | 138,8 | 1,907 | 32/32 greedy (PCC min 0,999993) |
| `bfp8-packed/` | 4 | 5.178,31 | 101,97 | 100,40 | 109,04 | 247,9 | 2,273 | 32/32 greedy (PCC min 0,999993) |

| Metrica de fidelidad | BFP4 | BFP8 |
|---|---:|---:|
| KL media frente a BF16 | 0,032305 | 0,001155 |
| Top-1 frente a BF16 | 91,99 % | 98,64 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole, con pruebas en TT-QuietBox 2 (chip p300c, 180 W TDP) en configuraciones de 1, 2 y 4 chips. No se documenta soporte en Wormhole ni en GPU convencionales.
- Memoria en dispositivo: `bfp4-packed/` ocupa 9,029 GB empaquetados y `bfp8-packed/` 11,445 GB; no se indica la huella exacta en VRAM/DRAM del dispositivo mas alla de estos tamanos.
- GPU de consumo: no aplica; el artefacto esta empaquetado en tiles ttnn y no es cargable directamente en CUDA.
- Software de despliegue: `tensix-runner` (>= v0.4.0) con `tensix-kernels`, y descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: entre 45,31 y 101,97 tok/s en decodificacion segun variante y numero de chips; prefill entre 1.789,47 y 5.178,31 tok/s. La primera ejecucion recompila kernels y tarda mas.
- Consumo: de 74,6 W (BFP8, 1 chip) a 247,9 W (BFP8, 4 chips); eficiencia de 1,359 a 2,273 J/token.

## Comparativa con modelos similares

| Aspecto | clairic-flash BFP4 (este repo) | clairic-flash BFP8 (este repo) | Cloudflare/clairic-flash (base BF16) |
|---|---|---|---|
| Formatos | `bfloat4_b` + `bfloat8_b` mixtos | `bfloat8_b` lineales | safetensors BF16 |
| Tamano empaquetado | 9,029 GB | 11,445 GB | no disponible |
| Fidelidad (KL vs BF16) | 0,032305 | 0,001155 | referencia |
| Decodificacion, 1 chip | 55,49 tok/s | 45,31 tok/s | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | apache-2.0 segun metadatos del repo derivado |

No se dispone de informacion sobre otros modelos cuantizados comparables para Tensix en la documentacion proporcionada.

## Limitaciones y advertencias

- Los pesos estan empaquetados en formato Tensix/ttnn: no son cargables en GPUs NVIDIA o AMD ni mediante llama.cpp/vLLM sin una nueva conversion y cuantizacion desde el modelo base.
- La cuantizacion BFP4 degrada la distribucion de salida de forma apreciable (KL 0,032305 y 91,99 % Top-1 frente a BF16); la paridad greedy 32/32 se ha medido en un conjunto limitado de 32 tokens, no en generacion abierta extensa.
- El escalado a 4 chips con BFP4 reduce el prefill (1.789,47 tok/s frente a 2.929,27 en un chip), por lo que la configuracion multi-chip no es monotonicamente mejor en todas las metricas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento fuera de 4.224 tokens de secuencia.
- Licencia Apache 2.0 en este repositorio; el uso comercial queda sujeto tambien a las condiciones del modelo base Cloudflare/clairic-flash, cuyas limitaciones no se detallan aqui.
- Proyecto comunitario independiente: segun la model card, no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los datos de rendimiento corresponden a versiones concretas de `tensix-runner` (fuentes del 15 al 18 de diciembre de 2026) y pueden variar con versiones posteriores de kernels y firmware.
- El repositorio no registra descargas ni likes; la validez de las pruebas no ha sido verificada de forma independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq
