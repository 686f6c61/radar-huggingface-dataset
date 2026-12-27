# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix es un empaquetado de pesos cuantizados del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicado por Xylolabs (comunidad independiente) para su ejecucion en NPUs Tenstorrent de arquitectura Tensix, tanto Wormhole como Blackhole. No es un modelo nuevo entrenado desde cero, sino una conversion a formatos block-floating-point nativos de Tenstorrent (`bfloat4_b` y `bfloat8_b`) del decoder de texto del modelo base, con el objetivo de ejecutarlo directamente sobre el stack `tt-metal`/`ttnn`/`tt-forge`.

El repo incluye dos variantes: `text-bfp4-packed` (10.593 GB empaquetados, MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en BF16) y `text-bfp8-packed` (15.627 GB, atencion y MLP en `bfloat8_b`, resto en BF16). La relevancia reside en que permite desplegar un modelo de 14B en hardware acelerador de Tenstorrent con degradacion controlada del "Mean KL" frente al BF16 de referencia (0.01849 en bfp4 y 0.00046 en bfp8 sobre 12.104 posiciones), y con metricas de throughput y consumo energetico medidas en Blackhole `p300c`.

El modelo hereda del base las capacidades de generacion de texto e instrucciones multilingues (11 idiomas: en, fr, es, de, it, pt, nl, zh, ja, ko, ar) y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Ministral 3, derivado del base) con pesos cuantizados a block-floating-point Tensix |
| Parametros totales | 14B (segun nombre del modelo base; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no especificada en la model card) |
| Tipos de cuantizacion | `bfloat4_b` (4-bit block-float) y `bfloat8_b` (8-bit block-float) combinados con BF16 para capas no cuantizadas |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en directorios `text-bfp4-packed/` y `text-bfp8-packed/` (unpackable a BF16 via `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Ministral-3-14B-Instruct-2512-BF16`, un transformer decoder-only de 14B parametros afinado para seguimiento de instrucciones. La reproduccion de Xylolabs no modifica pesos ni entrenamiento: parte del BF16 oficial y aplica cuantizacion por bloques con formatos `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits) en atencion y capas MLP, manteniendo las demas capas en BF16. El proceso, implementado en `tensix-bfp-gptq`, consulta GPTQ para calibrar la cuantizacion y genera artefactos empaquetados listos para cargar en el stack `ttnn` de Tenstorrent.

La evaluacion de fidelidad publicada en el repo reporta el "Mean KL" frente a la referencia BF16 sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat). Los valores son 0.00046 para `text-bfp8-packed` y 0.01849 para `text-bfp4-packed`, lo que mide la divergencia distribucional introducida por la cuantizacion. No se documenta en la informacion proporcionada el numero de tokens de entrenamiento del modelo base ni si uso RLHF/DPO (esa informacion corresponderia a la card del modelo de Mistral AI).

## Capacidades

- Generacion de texto y seguimiento de instrucciones (pipeline `text-generation`).
- Soporte multilingue en 11 idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y el stack `tt-metal`/`ttnn`/`tt-forge`.
- Dos niveles de cuantizacion (`bfloat4_b`/`bfloat8_b`) que permiten priorizar fidelidad (bfp8) o reduccion de huella (bfp4).
- Desempeno verificado con coincidencia exacta 32/32 en greedy decoding contra la referencia FP32 (`min layer PCC >= 0.999968` en Blackhole).
- Soporte de MTP desactivado por defecto en las mediciones ("MTP off"); no se documenta comportamiento de tool calling, agentes ni razonamiento extendido en la informacion disponible.

## Casos de uso

- **Inferencia de bajo consumo en edge/on-prem con NPU Tenstorrent**: el modelo esta preparado para correr en Blackhole `p300c` a 70.6-203.3 W segun numero de chips, con 3.222-7.123 J/token, lo que lo hace adecuado para despliegues donde el consumo energetico y la ubicacion en el rack importan.
- **Servicio de chat multilingue interno**: soporta 11 idiomas y usa la plantilla de chat del Ministral-3, por lo que puede atenderse usuarios en espanol, frances, aleman, italiano, portugues, neerlandes, chino, japones, coreano o arabe sin modelos adicionales.
- **Generacion de texto en un solo chip (batch 1)**: con `text-bfp8-packed` en un unico chip Blackhole se miden 20.77 tok/s en decodificacion (`tg128 d=0`), adecuado para aplicaciones single-user o juguetes de prototipo con presupuesto reducido.
- **Despliegue escalado en 4 chips (TP4)**: la configuracion de 4 chips `p300c` con `FABRIC_1D_RING` supera 4.200 tok/s en `pp512` y ~28 tok/s en decodificacion, util para servir un asistente de generacion de codigo o documentacion en workloads con concurrencia moderada.
- **Prototipado de pipelines LLM sobre tt-metal**: sirve como modelo de referencia para desarrolladores que quieran validar kernels o integraciones en `ttnn` sin reentrenar; la variante bfp8 tiene KL muy baja (0.00046) y se comporta como el BF16 para pruebas funcionales.
- **Evaluacion comparativa de cuantizacion en hardware Tensix**: al publicar dos variantes (bfp4 y bfp8) con metricas de throughput, potencia y KL, permite medir el compromiso fidelidad/huella/energia directamente en el hardware objetivo.
- **Ejecucion con un agente de codigo**: la model card sugiere un prompt de "quickstart con agentes" que instruye a un agente a descargar el repo y lanzarlo via `tensix-runner`, lo que puede automatizar el despliegue de pruebas.

## Benchmarks y rendimiento

Datos medidos en Tenstorrent Blackhole `p300c` (`180 W` TDP, relojes de fabrica, batch 1, decodificado trazado plano, MTP off, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19; TP4 con `FABRIC_1D_RING`). Todas las filas coinciden con la referencia FP32 en 32/32 pasos greedy con `min layer PCC >= 0.999968`.

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Fidelidad frente a referencia (KL medio sobre 12.104 posiciones en ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| `text-bfp4-packed/` | MLP bfloat4_b, atencion bfloat8_b, resto BF16 | 10,593 | 0,01849 |
| `text-bfp8-packed/` | Atencion y MLP bfloat8_b, resto BF16 | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos pertenecen al modelo base y no se reproducen en la card del derivado. El repo remite a `BENCHMARKS.md` para detalles y rivales.

## Requisitos de hardware

- **Aceleradores objetivo**: NPUs Tenstorrent Wormhole y Blackhole; las cifras publicadas se han medido en Blackhole `p300c` (`180 W` TDP) y en TT-QuietBox 2 con 4 chips.
- **VRAM equivalente**: no aplica, al ejecutarse sobre memoria de NPU. El repo empaquetado ocupa 23,5 GB en total; carpeta bfp4 10,593 GB (empaquetada) y carpeta bfp8 15,627 GB (empaquetada). El desempaquetado a BF16 via `tensix_bfp.packed unpack` puede requerir mas espacio.
- **Escalado**: la card documenta ejecuciones en 1, 2 y 4 chips Blackhole; el throughput crece de ~20,77 a ~28,72 tok/s en `tg128 d=0` (bfp8) al pasar de 1 a 4 chips. No se documenta ejecucion en GPU consumer (RTX 4090) ni en A100/H100; el objetivo es exclusivamente hardware Tenstorrent.
- **Software**: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`, `tt-metal` y `tt-forge`, ademas de `tensix-bfp-gptq` para el desempaquetado.
- **Latencia/throughput**: `pp512` ~3.173-4.238 tok/s; `tg128` entre 19,78 y 28,86 tok/s segun chips y carpeta; `tg128 d=4096` entre 19,78 y 27,01 tok/s. Energia por token entre 3,222 y 7,123 J.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix | 14B | No disponible | Tensix bfp4/bfp8 | Apache 2.0 | HF (28 descargas, 0 likes) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (base) | 14B | No disponible en la info | safetensors BF16 | Apache 2.0 | HF oficial |
| Ministral 3 14B en formato GGUF (terceros) | 14B | No disponible | GGUF Q4/Q8 | segun repo derivado | HF (terceros) |
| Modelos 14B comparables en NVIDIA CPU/GPU | 14B | No disponible en la info | safetensors/various | variable | variable |

Dentro de la categoria "derivados cuantizados del Ministral 3 14B", este repo se distingue por apuntar a hardware Tenstorrent en lugar de GPU o CPU, y por incluir metricas de KL, potencia y energia propias. No se dispone en la informacion proporcionada de cifras de calidad comparables (MMLU, HumanEval) para contrastar entre derivados.

## Limitaciones y advertencias

- Solo se libera el **decoder de texto**; no se incluye cabeza de vision, embeddings multimodales ni componentes que pudiera tener el base, por lo que el comportamiento es de generacion de texto.
- La cuantizacion introduce divergencia frente al BF16: el Mean KL es 0.01849 en bfp4 y 0.00046 en bfp8 sobre 12.104 posiciones evaluadas en ingles y coreano, no sobre todos los idiomas.
- La ejecucion esta restringida al ecosistema Tenstorrent (`tensix-runner`, `ttnn 0.83.0`, `tt-metal`, `tt-forge`); no es un checkpoint generico cargable en vLLM, llama.cpp, Ollama, TGI ni en GPU NVIDIA/AMD de forma directa.
- Las mediciones son con batch 1, decodificado trazado plano y MTP desactivado; el throughput con MTP o batching no esta documentado.
- El repo declara ser proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- La licencia Apache 2.0 heredada incorpora ademas la condicion del base: no usar el modelo de forma que infrinja, se apropie indebidamente o viole derechos de terceros, incluidos derechos de propiedad intelectual. Los cambios respecto al base estan en `NOTICE`.
- Repo con muy poca traccion (28 descargas, 0 likes) y actualizacion reciente (2026-12-24); no hay garantias de mantenimiento ni soporte a largo plazo.
- La longitud de contexto y el comportamiento de tool calling/agentes del base no estan documentados en esta card; hay que consultar la del modelo original.
- No se publican benchmarks generales (MMLU, HumanEval, GSM8K) para este derivado, solo KL y throughput/energia.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md` (en el repo): https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
