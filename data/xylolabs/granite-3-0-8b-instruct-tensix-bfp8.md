# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8 es una cuantizacion de ibm-granite/granite-3.0-8b-instruct preparada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base es un transformer denso de 8.000 millones de parametros instruido por IBM, y esta variante aplica quantizacion en bloque de punto flotante (block floating point) en formato `bfloat8_b` (y opcionalmente `bfloat4_b`) sobre las capas de atencion y MLP, manteniendo el resto en BF16.

La relevancia de esta publicacion es que permite ejecutar un modelo de 8B en hardware no-GPU de Tenstorrent con un impacto numerico muy bajo: el KL medio reportado frente al modelo original es de 0,00120 en la variante `bfp8-packed` y 0,06716 en `bfp4-packed`, medido sobre 16.248 posiciones de texto en ingles y coreano. Se distribuye en dos carpetas empaquetadas (5,292 GB en `bfloat4_b` y 9,277 GB en `bfloat8_b`), con licencia Apache 2.0 heredada del modelo base y soporte de ejecucion mediante la herramienta `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-3.0-8b-instruct) |
| Parametros totales | 8B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | block floating point `bfloat8_b` y `bfloat4_b` (atencion y MLP); resto en BF16 |
| Idiomas soportados | no disponible de forma explicita (la evaluacion KL cubre ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas empaquetadas `bfp8-packed/` y `bfp4-packed/`) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento del modelo `ibm-granite/granite-3.0-8b-instruct`. La arquitectura subyacente es un transformer denso de 8B parametros con instruccion (instruct) segun la denominacion del modelo base; Xylolabs no documenta en la ficha cambios en la arquitectura del transformer, solo el formato numerico de los pesos. Las capas de atencion y MLP se almacenan en block floating point (`bfloat8_b` o `bfloat4_b`, segun la carpeta), mientras que el resto de tensores se mantienen en BF16.

El proceso de cuantizacion se describe en el repositorio `tensix-bfp-gptq` y se evalua mediante divergencia KL sobre 16.248 posiciones de WikiText-2 (ingles) y Wikipedia coreana, tanto en texto plano como dentro de la plantilla de chat. Para `bfp8-packed` se reporta un KL medio de 0,00120 y para `bfp4-packed` de 0,06716. No se proporcionan detalles sobre el dataset de entrenamiento original, el numero de tokens, ni sobre procesos de RLHF/DPO del modelo base en esta ficha.

## Capacidades

- Generacion de texto con plantilla de chat instruct, heredada del modelo base granite-3.0-8b-instruct.
- Capacidades multilingues parcialmente verificadas: la evaluacion KL cubre ingles y coreano; el listado completo de idiomas no esta disponible.
- Ejecucion de decodificacion autoregresiva sobre NPU Tenstorrent Tensix (Wormhole y Blackhole), con soporte de tensor parallelism (TP1, TP2, TP4).
- Compatibilidad con decodificacion trazada ("plain traced decode") en `tensix-runner`; soporte de MTP (multi-token prediction) desactivado por defecto.
- Capacidad de des-empaquetado a BF16 mediante `python -m tensix_bfp.packed unpack` para su uso en otros entornos.
- No se documentan en la ficha capacidades de vision, audio, tool calling ni agentes; cualquier capacidad de ese tipo dependeria del modelo base y no esta verificada aqui.

## Casos de uso

- Despliegue de un asistente conversacional 8B sobre NPU Tenstorrent: usando la carpeta `bfp8-packed/` en un TT-QuietBox 2 (Blackhole p300c) con TP4 se obtienen 33,51 tok/s en tg128 con KV vacia, suficiente para chat interactivo con impacto negligible de la cuantizacion (KL 0,00120).
- Inferencia privada en servidor sin GPU: la variante `bfp8-packed/` con un solo chip Blackhole consume 68 W y alcanza 28,62 tok/s en generacion, lo que permite ejecutar el modelo en entornos con restricciones termicas o de consumo energetico.
- Evaluacion de calidad numerica de cuantizaciones BFP: el repositorio `tensix-bfp-gptq` y el `BENCHMARKS.md` permiten reproducir la comparativa KL entre `bfloat4_b` y `bfloat8_b` frente al BF16 original, útil para estudios de precision numerica en formatos de bloque.
- Procesamiento de texto coreano e ingles a gran volumen: la evaluacion realizada por el autor confirma que la cuantizacion mantiene calidad en ambos idiomas, por lo que es una opcion razonable para moderacion, resumen o clasificacion en esos idiomas sin GPU.
- Prototipado sobre hardware Tenstorrent: con `tensix-runner` (v0.2.0 o superior) y los comandos `hf download` + `tensix-runner run` se puede levantar un endpoint de generacion en Blackhole p300c con batch 1 sin GPU dedicada.
- Benchmarking de inferencia multi-chip: el soporte de TP1/TP2/TP4 permite medir escalado en `tt-metal/ttnn` (por ejemplo, pasar de 28,65 tok/s sostenidos con 1 chip a 33,23 tok/s con 4 chips) en estudios de rendimiento de fabricacion `FABRIC_1D_RING`.
- Generacion embebida cuando el presupuesto de memoria es limitado: la variante `bfp4-packed/` ocupa 5,292 GB empaquetados y ofrece un ahorro de espacio significativo respecto a BF16, a costa de un KL medio de 0,06716 frente a 0,00120 en bfp8.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre Blackhole `p300c` (180 W TDP, relojes stock, batch 1, decode trazado, MTP off, `ttnn 0.83.0`, `tensix-runner` de 2026-12-19; TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

Datos de fidelidad frente al modelo original:

| Carpeta | Formato atencion/MLP | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` | 5,292 | 0,06716 |
| `bfp8-packed/` | `bfloat8_b` | 9,277 | 0,00120 |

Notas: KL medida sobre 16.248 posiciones de WikiText-2 test y Wikipedia coreana, en texto plano y con plantilla de chat. TP4 coincide con FP32 en 32/32 pasos greedy (PCC minima por capa 0,999976); 1 chip y TP2 coinciden con eager en 32/32. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, concretamente Wormhole y Blackhole; el benchmark publicado se ha realizado en Blackhole `p300c` (180 W TDP).
- Tamano de pesos empaquetados: 9,277 GB en `bfp8-packed/` y 5,292 GB en `bfp4-packed/`. El repositorio completo ocupa 13,8 GB (incluye ambas carpetas).
- No se describe soporte de ejecucion en GPU NVIDIA/AMD; el repositorio esta orientado a `tensix-runner` y `tt-metal`/`ttnn`, no a vLLM, llama.cpp, Ollama o TGI.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4 con `FABRIC_1D_RING`). TP4 aporta 33,51 tok/s en tg128 frente a 28,62 tok/s con un solo chip.
- Latencia y throughput en prefijo: pp512 de 4.314 a 5.310 tok/s segun numero de chips; con d=4096 la generacion queda en 26,77-31,05 tok/s.
- Consumo: 68 W, 100,6 W y 182,5 W respectivamente para 1, 2 y 4 chips, con energias de 2,372, 3,296 y 5,492 J/tok.
- Requisito de software: `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0` (segun el benchmark); para des-empaquetar a BF16, `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- No se documenta latencia ni requisitos de memoria para despliegue fuera de Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8 | 8B (base) | no disponible | KL 0,00120 (`bfp8`); 28,62-33,51 tok/s tg128 en Blackhole p300c | apache-2.0 | Hugging Face (25 descargas, 0 likes a fecha de consulta) |
| ibm-granite/granite-3.0-8b-instruct (modelo base) | 8B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun la ficha del derivado) | Hugging Face |
| Xylolabs/granite-3.0-8b-instruct-Tensix-BFP4 (`bfp4-packed`) | 8B (base) | no disponible | KL 0,06716; tamano 5,292 GB | apache-2.0 | Incluida en el mismo repositorio |

No se dispone de datos de benchmarks de tareas del modelo base ni de cuantizaciones alternativas (GPTQ, AWQ, etc.) en la informacion proporcionada, por lo que no es posible comparar rendimiento en tareas mas alla de la divergencia KL y las metricas de tokens/segundo en Tensix.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia numerica residual: KL media de 0,00120 en `bfp8-packed` y 0,06716 en `bfp4-packed`. La variante `bfloat4_b` deberia validarse por tarea antes de usarse en produccion.
- La evaluacion de calidad se limita a 16.248 posiciones en ingles y coreano (WikiText-2 y Wikipedia); no hay evaluacion en tareas (razonamiento, codigo, matematicas) ni en otros idiomas.
- No se documentan sesgos conocidos del modelo base en la ficha; al tratarse de un derivado cuantizado, hereda los del modelo original.
- La longitud de contexto no esta indicada en la informacion disponible; las mediciones de tg128 solo cubren hasta d=4096.
- Requiere `tensix-runner` v0.2.0 o superior y hardware Tenstorrent Wormhole/Blackhole; no es directamente un modelo utilisable en GPU sin des-empaquetado previo a BF16.
- La ficha del repositorio esta redactada para Tensix y usada en algunos ejemplos con el nombre del repositorio antiguo (`...Tensix` frente a `Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8`); verificar la carpeta descargada antes de pasar el path a `tensix-runner`.
- El repositorio muestra una actividad muy baja (25 descargas, 0 likes) y el autor declara ser un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.
- Licencia Apache 2.0 heredada; no se indican restricciones adicionales del autor en la ficha, aparte de las marcas registradas de Tenstorrent y del `NOTICE` con los cambios respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Runner de Tensix: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa dentro del repo): `./BENCHMARKS.md`
