# Xylolabs/gemma-4-12B-Tensix-BFP4

## Resumen

Xylolabs/gemma-4-12B-Tensix-BFP4 es una cuantizacion empaquetada de google/gemma-4-12B en formatos de bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) disenada especificamente para aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y su proposito es permitir ejecutar el modelo base de 12B parametros sobre hardware Tensix con el runtime `tensix-runner` y kernels `tt-metal`/`ttnn`.

La relevancia de esta ficha es practica: no es un modelo nuevo, sino un artefacto de despliegue que reduce el peso empaquetado a 10,297 GB en BFP4 y 15,746 GB en BFP8, con una divergencia KL media de 0,07334 y 0,00201 respectivamente frente al modelo original en BF16. La decodificacion greedy reproduce exactamente Transformers (32/32, PCC minimo por capa >= 0,999982) en el hardware soportado.

El pipeline declarado es `any-to-any` y el modelo base es multimodal (imagen + texto), pero la informacion disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-12B; cuantizacion block-floating-point sobre atencion y MLP) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; el nombre indica 12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8); resto de capas en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre 8.184 posiciones de texto en ingles y coreano) |
| Licencia | Apache 2.0 (segun el modelo base; cambios en `NOTICE`) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` y `bfp8-packed/`; unpack a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: cuantiza google/gemma-4-12B mediante un esquema de block floating point (BFP) orientado a los bloques Tensix. Las capas de atencion y MLP se almacenan en `bfloat4_b` o `bfloat8_b` y el resto permanece en BF16. Los pesos se distribuyen empaquetados y se desempaquetan a BF16 en tiempo de carga con la herramienta `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

El ajuste de cuantizacion se evalua con divergencia KL sobre 8.184 posiciones de texto plano en ingles y coreano: 0,07334 para BFP4 y 0,00201 para BFP8. La ejecucion se realiza con `tensix-runner` v0.4.0 o superior sobre `ttnn 0.83.0`, con decodificacion de texto trazada y MTP desactivado en las mediciones publicadas. La decodificacion greedy coincide con Transformers en 32 de 32 casos, con PCC minimo por capa de 0,999982. El soporte de imagen + texto (`--image`) esta disponible en Blackhole con `tensix-runner` v0.4.0 o posterior.

## Capacidades

- Generacion de texto autoregresiva en el hardware Tensix soportado, con trazado (`--trace`) y decodificacion greedy verificada frente a Transformers.
- Procesamiento multimodal imagen + texto mediante el flag `--image` en Blackhole con `tensix-runner` v0.4.0 o superior.
- Ejecucion multi-chip: se publican mediciones para 1, 2 y 4 chips Blackhole p300c con topologia `FABRIC_1D_RING`.
- Dos niveles de precision seleccionables: BFP4 (menor huella, mayor KL) y BFP8 (mayor huella, KL cercana a cero).
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, modo thinking ni soporte multilingue mas alla de la evaluacion KL en ingles y coreano.

## Casos de uso

- Inferencia local sobre TT-QuietBox 2: ejecutar gemma-4-12B en 1, 2 o 4 chips Blackhole p300c con `tensix-runner`, usando BFP4 cuando prima el ahorro de memoria (10,297 GB empaquetados) y BFP8 cuando prima la fidelidad (KL 0,00201).
- Despliegue de bajo consumo energetico: con BFP4 en un chip se miden 81,9 W y 1,687 J/token en decodificacion, lo que permite estimar coste energetico por token en entornos con restriccion termica o de potencia.
- Servicio de chat multimodal en hardware Tensix: el pipeline `any-to-any` y el flag `--image` permiten atender consultas que combinan texto e imagen sin salir del acelerador.
- Escalado horizontal por chips: para cargas de mayor throughput, la configuracion de 4 chips en BFP4 alcanza 79,56 tokens/s en regimen estable (Steady) frente a 48,56 en un solo chip.
- Integracion en pipelines de agentes de codigo: la model card incluye un prompt listo para que un agente de codigo descargue el modelo y lo ejecute en `tensix-runner`, util para entornos de evaluacion automatizada.
- Validacion de cuantizacion: usar las metricas KL y la comparacion greedy 32/32 frente a Transformers como referencia para auditar el impacto de BFP4/BFP8 antes de adoptar la cuantizacion en produccion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3.402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4.836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1.764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |
| `bfp8-packed/` | 2 | 3.258,12 | 52,48 | 50,02 | 55,52 | 148,1 | 2,667 |
| `bfp8-packed/` | 4 | 3.748,29 | 62,18 | 60,67 | 70,58 | 251,9 | 3,569 |

Metricas de fidelidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 10,297 | 0,07334 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 15,746 | 0,00201 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix Blackhole p300c (TT-QuietBox 2), con configuraciones validadas de 1, 2 y 4 chips.
- VRAM: no aplica; el modelo se ejecuta sobre memoria Tensix, no sobre GPU convencional. El tamano empaquetado es de 10,297 GB en BFP4 y 15,746 GB en BFP8 (el repositorio completo ocupa 21,9 GB).
- GPU recomendadas: no disponible. No hay soporte documentado para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el artefacto esta orientado a Tensix y no se documenta ruta de ejecucion en GPU.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior, con kernels de `tensix-kernels` (rama v0.4.0) y `ttnn 0.83.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en BFP4 con 1 chip, 46,30 tokens/s a d0 y 42,04 a d4096; en regimen estable, 48,56 tokens/s con 81,9 W y 1,687 J/token. El prefill pp512 alcanza 2.475,90 con 1 chip y 4.836,00 con 4 chips.
- Nota operativa: la primera ejecucion compila los kernels y tarda mas de lo habitual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tensix-BFP4 | no disponible (nombre: 12B) | no disponible | BFP4 / BFP8 sobre atencion y MLP | Apache 2.0 | Hugging Face, 17 descargas, 1 like |
| google/gemma-4-12B (modelo base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-Tensix-BFP8 | no disponible (mismo base) | no disponible | BFP8 sobre atencion y MLP | Apache 2.0 | Misma ficha, carpeta `bfp8-packed/` |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de este artefacto con alternativas de la misma categoria; la unica comparacion publicada es la fidelidad de cuantizacion (KL 0,07334 en BFP4 frente a 0,00201 en BFP8) y el rendimiento en chips Blackhole.

## Limitaciones y advertencias

- El artefacto esta acoplado a hardware Tenstorrent Tensix y a `tensix-runner` v0.4.0 o superior; no se documenta ejecucion en GPU ni en CPU.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,07334 sobre 8.184 posiciones en ingles y coreano, muy superior a la de BFP8 (0,00201); puede degradar tareas sensibles a la precision numerica.
- La evaluacion de fidelidad solo cubre ingles y coreano; no hay datos para castellano ni para otros idiomas.
- No se publican benchmarks de calidad (razonamiento, codigo, matematicas) que permitan estimar el impacto real de la cuantizacion en tareas complejas.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de memoria a partir de el.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 se hereda del modelo base y los cambios se documentan en `NOTICE`; conviene revisar ese archivo antes de uso comercial.
- Al ser un modelo generativo de 12B, mantiene el riesgo habitual de alucinacion del modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Las mediciones publicadas usan MTP desactivado y decodificacion trazada; otros ajustes pueden variar el throughput y el consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
