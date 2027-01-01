# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion empaquetada del modelo base Qwen/Qwen3.5-4B, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole, TT-QuietBox 2). El paquete incluye pesos en formato block floating point (`bfloat4_b` y `bfloat8_b`) almacenados como tiles de Tensix, con el resto de capas en BF16/FP32, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de desplegar un modelo multimodal de 4.000 millones de parametros en hardware no-GPU de Tenstorrent con un coste energetico bajo: la variante BFP4 reporta 92,52 tok/s en regimen estable con un solo chip Blackhole a 69,6 W (0,752 J/tok), y 178,04 tok/s con cuatro chips. La variante BFP8 reduce la degradacion de calidad (KL media de 0,00084 frente a 0,04447 en BFP4) a cambio de un mayor tamano y menor rendimiento.

Es relevante ahora porque es de los primeros paquetes publicados de Qwen3.5-4B optimizado especificamente para el stack tt-metal/ttnn de Tenstorrent, con trazabilidad de calidad (KL sobre 16.312 posiciones en ingles y coreano) y binarios listos para `tensix-runner`. No se dispone de datos confirmados sobre el numero de parametros activos ni sobre la arquitectura interna del modelo base (no se indica si es MoE o denso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-4B; la model card menciona capas Attention, DeltaNet y MLP) |
| Parametros totales | no disponible (el ID indica 4B en el modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) en Attention, DeltaNet y MLP; `bfloat8_b` (BFP8) en Attention, DeltaNet y MLP; resto en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); safetensors en el repositorio; desembalables a BF16 con `tensix_bfp.packed unpack` |

Datos adicionales del repositorio: tamano del repo 9,3 GB; tamano empaquetado 5,474 GB (BFP4) y 7,258 GB (BFP8); pipeline declarado `image-text-to-text`; libreria `transformers`.

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base ni describe la arquitectura completa de Qwen3.5-4B. Los unicos detalles tecnicos disponibles son los de la cuantizacion: se aplica block floating point de 4 y 8 bits a las capas de Attention, DeltaNet y MLP, dejando el resto de tensores en BF16/FP32, y los pesos resultantes se almacenan como tiles nativos de Tensix para su consumo directo por `ttnn`. La mencion a DeltaNet sugiere la presencia de capas de atencion lineal hibridas en el modelo base, aunque no se especifica su proporcion ni su configuracion.

No se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documenta decodificacion especulativa (MTP aparece desactivado en las mediciones), ni tecnicas de atencion alternativa, ni detalles de contexto.

La cuantizacion emplea la herramienta `tensix-bfp-gptq` (empaquetado/desempaquetado) y los kernels de `tensix-kernels` (rama v0.4.0). La calidad se mide con divergencia KL sobre 16.312 posiciones en ingles y coreano, en modo texto plano y con plantilla de chat, obteniendo 0,04447 para BFP4 y 0,00084 para BFP8 (menor es mejor).

## Capacidades

- Generacion de texto autoregresiva (pipeline declarado `image-text-to-text`, por lo que se espera soporte de entrada de imagen ademas de texto, si bien no se detalla en la model card).
- Razonamiento y conversacion con plantilla de chat (evaluada en el calculo de KL).
- Capacidades multilingues: la evaluacion incluye ingles y coreano; el resto de idiomas no esta documentado.
- Inferencia en aceleradores Tenstorrent Blackhole (p300c) mediante `tensix-runner` y `ttnn`.
- Ejecucion en oTensix con el nombre corto `qwen3.5:4b`.
- Decodificacion con traza (`--trace`) y trazado de kernels (`--kernels`).
- No se documenta soporte de tool calling, function calling, agentes, vision estructurada ni modo thinking en la informacion disponible.

## Casos de uso

- Servicio de chat en hardware Tenstorrent: el modelo puede servirse en oTensix con el identificador `qwen3.5:4b`, aprovechando un chip Blackhole a 92,52 tok/s en regimen estable para cargas de baja concurrencia sin GPU.
- Inferencia a escala media con escalado horizontal por chips: con cuatro Blackhole se alcanzan 178,04 tok/s estables, adecuado para endpoints de generacion de texto internos con presupuesto energetico ajustado (1,163 J/tok en BFP4).
- Escenarios con restriccion termica o energetica: las mediciones de 69,6 W (1 chip BFP4) permiten despliegues en entornos con limites estrictos de potencia, como nodos perifericos o equipos con refrigeracion limitada.
- Evaluacion de calidad tras cuantizacion en pipelines de investigacion: la diferencia de KL entre BFP4 (0,04447) y BFP8 (0,00084) permite elegir configuracion segun tolerancia de error, usando BFP8 cuando se requiere fidelidad cercana al modelo base.
- Despliegue multimodal de bajo coste (image-text-to-text): si se confirma el soporte de imagen del modelo base, la variante BFP4 reduciendo el peso a 5,474 GB hace viable servir tareas de descripcion de imagen o VQA en Blackhole sin requerir GPUs.
- Desarrollo y prueba de kernels con traza: el flujo con `--trace --kernels` permite medir el rendimiento de cada operacion (pp512, tg128, d4096) en un entorno reproducible, util para optimizacion de compilacion de kernels Tensix.
- Prototipado con agentes de codigo: el quickstart por prompt para agentes permite automatizar la descarga, compilacion y ejecucion del modelo en un entorno nuevo con un solo comando, adecuado para pruebas de integracion en laboratorios de hardware.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, frecuencias de fabrica, batch 1, decode con traza, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Estable (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Calidad de cuantizacion (KL media frente al modelo base, menor es mejor):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 5,474 | 0,04447 |
| `bfp8-packed/` | 7,258 | 0,00084 |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips.
- Tamano de pesos empaquetados: 5,474 GB (BFP4) y 7,258 GB (BFP8); el repositorio completo ocupa 9,3 GB.
- No es un formato ejecutable en GPU NVIDIA/AMD de forma nativa: los pesos son tiles Tensix y requieren el stack tt-metal/ttnn.
- Despliegue: `tensix-runner` (v0.4.0 o superior), `tensix-kernels` (rama v0.4.0), `tensix-bfp-gptq` para desempaquetado, y `oTensix` (nombre corto `qwen3.5:4b`).
- La primera ejecucion compila los kernels y tarda mas; conviene tenerlo en cuenta en etapas de CI o arranque en frio.
- Rendimiento estimado en un solo Blackhole: 92,52 tok/s en BFP4 y 73,94 tok/s en BFP8 en regimen estable.
- La longitud de contexto no se documenta, pero las mediciones incluyen d4096 (sugiriendo manejo de 4.096 tokens en decode) con ligeras perdidas respecto a d0 (83,13 tok/s en BFP4 frente a 87,10 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | no disponible (base 4B) | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-4B (base) | no disponible (base 4B) | no disponible | no disponible | Apache 2.0 | GPU / CPU estandar |
| Qwen3.5-4B-Tensix-BFP8 | no disponible (base 4B) | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Tenstorrent Blackhole |
| Otras cuantizaciones GGUF/AWQ de Qwen3.5-4B | no disponible | no disponible | GGUF/AWQ | depende del publicador | GPU consumer / CPU |

No se dispone de un benchmark comun (MMLU, HumanEval, etc.) que permita comparar el rendimiento de razonamiento frente al modelo base o a cuantizaciones de terceros. La unica referenca cuantitativa de fidelidad es la KL reportada: 0,04447 en BFP4 y 0,00084 en BFP8, lo que indica que BFP8 es practicamente indistinguible del modelo base en la evaluacion realizada.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas del dataset base ni comportamientos conocidos de alucinacion; no se pueden evaluar esos aspectos sin informacion adicional.
- La cuantizacion BFP4 introduce degradacion medible (KL 0,04447) respecto al modelo base; para tareas sensibles se recomienda BFP8.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- Exclusivo para hardware Tenstorrent; no se puede ejecutar en GPU/CPU sin realizar la conversion a un formato distinto.
- La primera ejecucion compila kernels y puede ser lenta; en despliegues con arranque frecuente conviene precompilar.
- Los modelos base y cuantizado se distribuyen bajo Apache 2.0, pero se requiere citar a Qwen/Qwen3.5-4B en trabajos derivados.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documenta comportamiento de tool calling ni de agentes, por lo que no se debe asumir soporte sin verificar.
- El numero real de parametros activos y el contexto maximo no estan disponibles; no se deben inferir a partir del identificador ni del tamano del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- oTensix: https://github.com/XylolabsInc/oTensix
