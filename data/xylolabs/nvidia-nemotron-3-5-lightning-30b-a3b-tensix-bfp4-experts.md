# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts

## Resumen

Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura hibrida del original (attention mas capas Mamba-2 y mezcla de expertos) y redistribuye la precision: los expertos enrutados se almacenan en `bfloat4_b`, mientras que la atencion, las capas Mamba-2 y el experto compartido usan `bfloat8_b`, y el resto de tensores permanecen en `bf16`/`fp32`.

El objetivo es reducir el peso del modelo a 19,554 GB en formato empaquetado y habilitar inferencia de un modelo de 30B con 3B de parametros activos sobre NPUs de Tenstorrent, un ecosistema alternativo a las GPU NVIDIA. La cuantizacion reporta una divergencia media de KL de 0,0377 medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano, frente a la referencia BF16. Es relevante ahora porque demuestra que un MoE de gran tamano puede ejecutarse en hardware no convencional con perdida de calidad medible y trazable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: attention + Mamba-2 + mezcla de expertos (MoE), segun el modelo base |
| Parametros totales | 30B (segun la nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun la nomenclatura del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, Mamba-2 y experto compartido), `bf16`/`fp32` para el resto |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (desempaquetables a BF16 con `tensix-bfp-gptq`); repo con safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 de NVIDIA Nemotron 3.5 Lightning 30B-A3B. La arquitectura heredada combina mecanismos de atencion con capas Mamba-2 (modelos de espacio de estados) y una capa de mezcla de expertos, lo que permite activar solo una fraccion de los parametros por token y reducir el coste computacional frente a un denso de 30B. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta ficha es el esquema de cuantizacion block floating point orientado a Tenstorrent: los expertos enrutados, que concentran la mayor parte del peso, se comprimen a 4 bits por bloque (`bfloat4_b`), mientras que las capas mas sensibles a la precision (atencion, Mamba-2 y experto compartido) se mantienen en `bfloat8_b`. El autor publica la metrica de fidelidad: KL medio de 0,0377 sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, y corrige un valor anterior (0,0328) que se habia medido con un paso de tiempo minimo de Mamba de 0,001 no usado por el modelo oficial. Los pesos se empaquetan como tiles Tensix y se ejecutan con `tensix-runner` sobre TT-NN 0.83.0, con coincidencia greedy-32 frente a transformers (31+1/32 en 1 chip, 30+2/32 en TP2 y TP4, PCC minimo por capa >= 0,999979).

## Capacidades

- Generacion de texto autoregresiva en 6 idiomas (en, es, fr, de, it, ja).
- Razonamiento y generacion de codigo heredados del modelo base (no se detallan capacidades especificas en la informacion disponible).
- Mezcla de expertos con 3B de parametros activos, lo que reduce el coste por token frente a un denso equivalente.
- Inferencia sobre NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Ejecucion distribuida en tensor paralelo (TP2 y TP4) con coincidencia greedy frente a transformers.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole) para servir generacion de texto sin GPU NVIDIA, usando `bfp4-packed/` y `tensix-runner` con 1, 2 o 4 chips.
- Evaluacion de cuantizacion BFP4 en MoE: uso del checkpoint para medir el impacto de `bfloat4_b` en expertos frente a BF16, con la metrica KL publicada como referencia reproducible.
- Prototipado de pipelines de inferencia en TT-NN: integracion del modelo en aplicaciones que ya usan `tt-metal`, `ttnn` o `tt-forge`, aprovechando el empaquetado en tiles Tensix.
- Servicio multilingue en entornos con restricciones de hardware: atencion o generacion en ingles, espanol, frances, aleman, italiano y japones sobre NPUs de bajo consumo (p300c con 180 W TDP).
- Investigacion en arquitecturas hibridas: estudio del comportamiento de capas Mamba-2 y atencion bajo cuantizacion mixta (4 bits en expertos, 8 bits en el resto).
- Desempaquetado y reutilizacion: conversion a BF16 con `tensix-bfp-gptq` para analizar pesos, comparar con el modelo base o adaptar el checkpoint a otros runners.
- Benchmarking de tensor paralelo: comparacion de throughput (pp512, tg128, d4096) entre 1, 2 y 4 chips Blackhole para dimensionar despliegues.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL medio (8.188 posiciones, WikiText-2 test + Wikipedia coreano) | 0,0377 |
| Coincidencia greedy-32 vs transformers (1 chip) | 31+1/32 |
| Coincidencia greedy-32 vs transformers (TP2 y TP4) | 30+2/32 |
| PCC minimo por capa | >= 0,999979 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo esta empaquetado para NPUs Tenstorrent Tensix (Wormhole, Blackhole), no para GPU NVIDIA.
- Tamano del repo: 19,6 GB; carpeta `bfp4-packed/` de 19,554 GB empaquetada.
- Hardware objetivo: Tenstorrent Blackhole (p300c, 180 W TDP) y Wormhole; probado en TT-QuietBox 2 con 1, 2 y 4 chips.
- No cabe en GPU consumer en este formato: los pesos son tiles Tensix empaquetados; para GPU habria que desempaquetar a BF16 con `tensix-bfp-gptq` y usar el modelo base.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) sobre TT-NN 0.83.0; soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Throughput medido: hasta 144,01 tok/s en estado estacionario con 4 chips Blackhole; 97,74 tok/s con 1 chip.
- Eficiencia energetica: 0,690 J/tok con 1 chip; 1,388 J/tok con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B Tensix BFP4 | 30B (3B activos) | no disponible | openmdw-1.1 | Tenstorrent Tensix | Cuantizacion BFP4/BFP8, KL 0,0377 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B (3B activos) | no disponible | openmdw-1.1 | GPU (BF16) | Modelo base sin cuantizar |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible frente a BF16 (KL medio 0,0377); no es una copia exacta del modelo base.
- El checkpoint esta empaquetado en tiles Tensix y no es directamente cargable en transformers sin desempaquetar a BF16.
- El recuento de parametros (30B totales, 3B activos) procede de la nomenclatura del modelo base y no esta verificado.
- No hay datos publicados de benchmarks de calidad (razonamiento, codigo, matematicas) para esta version cuantizada.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia openmdw-1.1 debe revisarse para uso comercial; los scripts auxiliares estan bajo Apache 2.0.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se heredan del modelo base.
- El rendimiento medido corresponde a batch 1 y decodificacion trazada sin MTP; el throughput con lotes mayores o MTP activado no esta publicado.
- El modelo se ha validado en Blackhole; el soporte en Wormhole se menciona como objetivo pero no se aportan metricas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
