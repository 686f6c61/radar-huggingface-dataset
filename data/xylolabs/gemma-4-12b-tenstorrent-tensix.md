# Xylolabs/gemma-4-12B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-12B-Tenstorrent-Tensix` es una distribucion cuantizada de `google/gemma-4-12B` empaquetada en formatos block-floating-point (`bfloat4_b` y `bfloat8_b`) para aceleradores Tenstorrent Tensix (Blackhole/Wormhole). El objetivo no es ofrecer un modelo nuevo, sino un artefacto de pesos listo para ejecutarse sobre el stack `tt-metal`/`ttnn`/`tt-forge` mediante el runner propio `tensix-runner`, evitando la conversion manual de pesos BF16 a formatos BFP nativos del hardware.

El repositorio ocupa 21,9 GB y contiene dos carpetas: `bfp4-packed/` (10,297 GB empaquetados, atencion y MLP en `bfloat4_b`, resto en BF16, KL media de 0,07334) y `bfp8-packed/` (15,746 GB, atencion y MLP en `bfloat8_b`, resto en BF16, KL media de 0,00201). Ambas metricas KL se midieron sobre 8.184 posiciones de texto plano en ingles y coreano. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

Es relevante porque permite desplegar un modelo de 12B con pipeline `any-to-any` (texto e imagen) sobre silicio Tenstorrent con decodificacion codiciosa que coincide 32/32 con Transformers y una PCC minima por capa de 0,999982, con cifras de rendimiento y consumo energetico publicadas para configuraciones de 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de `google/gemma-4-12B` (detalles de arquitectura del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | 12B (segun el nombre del modelo base `gemma-4-12B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` y `bfloat8_b` (atencion y MLP); resto de capas en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetado a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repositorio | 21,9 GB |
| Hardware objetivo | Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2); Wormhole mencionado en marcas registradas |
| Pipeline declarado | `any-to-any` |
| Descargas / likes | 37 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo base `google/gemma-4-12B`, no un entrenamiento nuevo. La cuantizacion aplica formatos block-floating-point propios del hardware Tensix: `bfloat4_b` (4 bits por bloque) y `bfloat8_b` (8 bits por bloque) sobre las matrices de atencion y MLP, manteniendo el resto de parametros en BF16. El proceso se documenta en el repositorio `XylolabsInc/tensix-bfp-gptq`, que sugiere una pipeline de cuantizacion tipo GPTQ adaptada a BFP.

La innovacion tecnica principal es el empaquetado especifico para Tensix: los pesos se almacenan en un layout que el runtime `ttnn` consume directamente, con soporte de `FABRIC_1D_RING` para ejecuciones multi-chip (2 y 4 chips) y decodificacion trazada (traced text decode) con MTP desactivado. La fidelidad numerica se valida comparando la decodificacion codiciosa frente a Transformers (32/32 coincidencias) y midiendo la PCC por capa (minimo 0,999982). No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y decodificacion autoregresiva sobre hardware Tenstorrent Tensix.
- Procesamiento multimodal texto + imagen: el pipeline `any-to-any` y el flag `--image` de `tensix-runner` (v0.2.0 o posterior) habilitan entrada de imagen en Blackhole.
- Ejecucion multi-chip: escalado a 2 y 4 chips con `FABRIC_1D_RING`.
- Dos niveles de precision seleccionables: `bfp4-packed` (menor huella, mayor KL) y `bfp8-packed` (mayor fidelidad, KL 0,00201).
- Decodificacion codiciosa determinista verificada frente a Transformers.
- Capacidades de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponibles en la informacion proporcionada (dependen del modelo base `gemma-4-12B`).

## Casos de uso

- Inferencia en borde con aceleradores Tenstorrent: desplegar un modelo de 12B en un TT-QuietBox 2 (Blackhole `p300c`, 180 W TDP) usando `bfp4-packed` en 1 chip, con 46,30 tok/s en `tg128` y 1,687 J/tok, adecuado para entornos con restricciones energeticas.
- Servicio de chat de baja latencia en configuracion de 2 chips: `bfp4-packed` alcanza 75,61 tok/s en regimen estable y 3.402 tok/s en `pp512`, util para asistentes conversacionales con requisitos de throughput moderado.
- Procesamiento de imagenes en hardware Tenstorrent: el flag `--image` de `tensix-runner` v0.2.0 permite flujos de descripcion de imagenes o VQA sobre Blackhole, aprovechando el pipeline `any-to-any`.
- Evaluacion de fidelidad de cuantizacion: usar `bfp8-packed` (KL 0,00201 sobre 8.184 posiciones) como referencia cuando la precision numerica es critica, por ejemplo en tareas de generacion de codigo o matematicas donde errores de cuantizacion se amplifican.
- Escalado horizontal en 4 chips: `bfp4-packed` en 4 chips ofrece 4.836 tok/s en `pp512` y 79,56 tok/s en regimen estable, adecuado para servir peticiones concurrentes con prefill intensivo.
- Integracion en pipelines de investigacion sobre `tt-metal`/`ttnn`: el repositorio sirve como artefacto de referencia para validar kernels BFP y comparar `bfloat4_b` frente a `bfloat8_b` en condiciones controladas.
- Prototipado de agentes multimodales en entornos air-gapped: al ser pesos locales con licencia Apache 2.0 y runner open source (`tensix-runner`), se puede desplegar sin dependencias de API externas.

## Benchmarks y rendimiento

Rendimiento publicado en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3.402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4.836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1.764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |
| `bfp8-packed/` | 2 | 3.258,12 | 52,48 | 50,02 | 55,52 | 148,1 | 2,667 |
| `bfp8-packed/` | 4 | 3.748,29 | 62,18 | 60,67 | 70,58 | 251,9 | 3,569 |

Metricas de fidelidad de cuantizacion:

| Carpeta | Tamano empaquetado (GB) | KL media | Posiciones evaluadas |
|---|---:|---:|---:|
| `bfp4-packed/` | 10,297 | 0,07334 | 8.184 (ingles y coreano) |
| `bfp8-packed/` | 15,746 | 0,00201 | 8.184 (ingles y coreano) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no aplica VRAM de GPU; el modelo se ejecuta sobre memoria de aceleradores Tenstorrent. Huella empaquetada de 10,297 GB (`bfp4-packed`) y 15,746 GB (`bfp8-packed`).
- Hardware recomendado: Tenstorrent Blackhole `p300c` en TT-QuietBox 2, con configuraciones validadas de 1, 2 y 4 chips.
- GPU consumer: no disponible; el artefacto esta empaquetado para Tensix y no para CUDA.
- Despliegue: `tensix-runner` v0.2.0 o posterior (repositorio `XylolabsInc/tensix-runner`), con `ttnn 0.83.0`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Desempaquetado: `tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para convertir a BF16.
- Consumo y eficiencia: entre 81,9 W (1 chip, `bfp4`) y 251,9 W (4 chips, `bfp8`); eficiencia de 1,687 J/tok en el mejor caso (1 chip, `bfp4-packed`).
- Throughput: 46,30-79,56 tok/s en decodificacion segun chips y formato; 1.764-4.836 tok/s en prefill `pp512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-Tenstorrent-Tensix` (`bfp4`) | 12B | no disponible | BFP `bfloat4_b` empaquetado | Apache 2.0 | Tenstorrent Tensix (Blackhole) |
| `Xylolabs/gemma-4-12B-Tenstorrent-Tensix` (`bfp8`) | 12B | no disponible | BFP `bfloat8_b` empaquetado | Apache 2.0 | Tenstorrent Tensix (Blackhole) |
| `google/gemma-4-12B` (modelo base) | 12B | no disponible | Safetensors BF16 | Apache 2.0 | GPU (CUDA) y otros |
| Cuantizaciones GGUF/AWQ de `gemma-4-12B` | 12B | no disponible | GGUF, AWQ, etc. | Apache 2.0 (heredada) | GPU consumer y CPU |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se han proporcionado datos de otros modelos de la misma categoria en la informacion disponible. La diferencia clave frente al modelo base es el formato BFP especifico de Tensix y el runner asociado; frente a cuantizaciones GGUF/AWQ, el artefacto de Xylolabs no es portable a CUDA.

## Limitaciones y advertencias

- El artefacto esta acoplado al stack Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`, `tensix-runner`); no es utilizable en GPU NVIDIA/AMD ni en CPU sin conversion previa a BF16.
- La cuantizacion `bfp4-packed` introduce una KL media de 0,07334, aproximadamente 36 veces mayor que `bfp8-packed` (0,00201); puede degradar tareas sensibles a la precision numerica.
- La evaluacion de fidelidad KL se limita a 8.184 posiciones de texto plano en ingles y coreano; no hay cobertura documentada de otros idiomas ni de entradas multimodales.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos de contexto maximo, sesgos o tasas de alucinacion en la informacion proporcionada.
- El soporte de imagen requiere `tensix-runner` v0.2.0 o posterior y se ha validado en Blackhole; el comportamiento en Wormhole no esta documentado.
- La licencia Apache 2.0 se hereda del modelo base; el autor declara cambios en `NOTICE`, pero no se detallan en la informacion disponible.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 37 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-tenstorrent-tensix/
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
