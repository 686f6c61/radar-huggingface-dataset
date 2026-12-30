# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 es una distribucion de pesos cuantizados en formato de bloque (block floating point) del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, empaquetada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Se trata del decodificador de texto en su variante BFP4: las capas MLP se almacenan en `bfloat4_b`, las de atencion en `bfloat8_b` y el resto de tensores permanece en BF16.

El paquete esta pensado para el stack nativo de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`) y se ejecuta mediante `tensix-runner` (v0.4.0 o posterior), con una huella de 10,593 GB en disco para la carpeta `text-bfp4-packed/`. Incluye ademas una variante BFP8 de 15,627 GB con mayor fidelidad numerica.

Su relevancia practica reside en que demuestra inferencia de un modelo de 14B en NPUs de Tenstorrent con decodificacion especulativa desactivada (MTP off) y trazas completas, reportando throughput y consumo energetico medidos por chip: hasta 28,86 tok/s en generacion con 4 chips Blackhole `p300c` y 3,222 J/tok con un solo chip en la variante BFP4. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: Ministral-3-14B-Instruct-2512-BF16) |
| Parametros totales | No disponible (el recuento del repo es 14B segun el nombre; no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b` y atencion en `bfloat8_b` con resto en BF16 (variante BFP4); atencion y MLP en `bfloat8_b` con resto en BF16 (variante BFP8) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`text-bfp4-packed/` y `text-bfp8-packed/`); unpack a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO) en la informacion proporcionada. Lo que si detalla la model card es la transformacion aplicada: la cuantizacion en bloque BFP generada por Xylolabs (proyecto `tensix-bfp-gptq`) y el empaquetado en trazados Tensix optimizados para Wormhole y Blackhole mediante `ttnn`/`tt-forge`.

La variante BFP4 declara una divergencia media de KL de 0,01849 frente al BF16 de referencia, mientras que la BFP8 queda en 0,00046. La medicion de KL cubre 12.104 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El runner reporta coincidencia con la referencia FP32 en 32/32 pasos de decodificacion greedy, con MTP desactivado y decodificacion trazada a batch 1.

## Capacidades

- Generacion de texto en 11 idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Decodificacion a batch 1 con trazas completas en Tenstorrent.
- Soporte de plantilla de chat, evaluada junto al texto plano en la medicion de KL.
- Ejecucion como decodificador de texto dedicado (vision u otras modalidades no se mencionan).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Compatible con el orquestador `oTensix` bajo el nombre `ministral3:14b`.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat self-hosted en hardware Tenstorrent: desplegar el decodificador sobre una o varias tarjetas Blackhole `p300c` con `tensix-runner` y exponer la generacion a batch 1, con throughput sostenido de ~20,7 tok/s (BFP8) o ~23,2 tok/s (BFP4) en un chip.
- Prototipado en Wormhole y Blackhole: usar el paquete empaquetado para validar pipelines de `ttnn` sin necesidad de recompilar pesos, y comprobar trazados con `--trace` en la primera ejecucion.
- Investigacion en cuantizacion de bajo bit: comparar la variante BFP4 (KL 0,01849) frente a BFP8 (KL 0,00046) sobre textos en ingles y coreano usando los mismo 12.104 posiciones reportadas.
- Evaluacion energetica de inferencia: medir consumo por token con la lectura de potencia integrada (3,222 J/tok en un chip BFP4; 7,123 J/tok en cuatro chips BFP8) para estudios de eficiencia.
- Integracion con agentes de codigo: utilizar el prompt de inicio rapido para que un agente consultado descargue la carpeta `text-bfp8-packed/` y ejecute `tensix-runner` sobre el hardware disponible.
- Generacion multilingue en entornos con recursos limitados: el modelo cubre 11 idiomas y cabe en configuraciones de 1 a 4 chips, con una carpeta BFP4 de 10,593 GB frente a 15,627 GB de la BFP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad numerica (KL) y de rendimiento por hardware. Se reproducen a continuacion.

| Variante | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| text-BFP4 (`text-bfp4-packed/`) | 10,593 | 0,01849 |
| text-BFP8 (`text-bfp8-packed/`) | 15,627 | 0,00046 |

Rendimiento medido en Blackhole `p300c` (TT-QuietBox 2), batch 1, decodificacion trazada, MTP desactivado y `ttnn 0.83.0`:

| Variante | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-BFP8 | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| text-BFP8 | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| text-BFP8 | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| text-BFP4 | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| text-BFP4 | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| text-BFP4 | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Cada fila coincide con la referencia FP32 en 32/32 pasos greedy. En la configuracion de 4 chips se usa paralelismo tensorial TP4 con `FABRIC_1D_RING`.

## Requisitos de hardware

- NPU Tenstorrent Wormhole o Blackhole. El benchmark se ejecuta en chips Blackhole `p300c` con TDP de 180 W.
- No es compatible con GPU NVIDIA ni AMD: el paquete esta empaquetado para Tensix y no se menciona ruta alternativa de ejecucion.
- Despliegue realista con 1, 2 o 4 chips: el caudal pasa de ~23,2 a ~28,9 tok/s (sostenido ~28,7 tok/s) al escalar de 1 a 4 chips en BFP4.
- Espacio en disco: 10,593 GB para `text-bfp4-packed/` y 15,627 GB para `text-bfp8-packed/`; el repositorio completo ocupa 23,5 GB.
- Software: `tensix-runner` v0.4.0 o posterior, `ttnn 0.83.0` (version del benchmark), `tt-metal`, `tt-forge`; unpack a BF16 con `python -m tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq`.
- Latencia y throughput: prefill de ~3.173-4.238 tok/s segun variante y numero de chips; generacion de 20,7-28,9 tok/s en d=0 y 19,8-27,0 tok/s en d=4096.
- La primera ejecucion compila los kernels y tarda mas.

## Comparativa con modelos similares

Se compara la variante BFP4 empaquetada con su modelo base cuantizado y con la variante BFP8 del mismo repositorio. No se dispone de datos de modelos comparables externos en la informacion proporcionada.

| Modelo | Cuantizacion | Tamano empaquetado | Hardware | Sustained (tok/s) | KL medio | Licencia |
|---|---|---:|---|---:|---:|---|
| Ministral-3-14B-Instruct-2512-BF16 | BF16 | No disponible | No disponible | No disponible | No disponible | apache-2.0 |
| Text-BFP8 (Xylolabs) | Atencion y MLP `bfloat8_b` | 15,627 GB | Blackhole p300c, 1-4 chips | 20,66-28,55 | 0,00046 | apache-2.0 |
| Text-BFP4 (Xylolabs) | MLP `bfloat4_b`, atencion `bfloat8_b` | 10,593 GB | Blackhole p300c, 1-4 chips | 23,23-28,67 | 0,01849 | apache-2.0 |

La BFP4 reduce ~32 % el tamano empaquetado y mejora ~12 % el tok/s en un chip respecto a la BFP8 (23,32 frente a 20,77 tok/s), a costa de un KL medio ~40 veces mayor (0,01849 frente a 0,00046).

## Limitaciones y advertencias

- El paquete solo contiene el decodificador de texto; no se describe soporte de vision ni multimodalidad.
- La cuantizacion BFP4 introduce error numerico apreciable: KL medio de 0,01849 frente a 0,00046 en BFP8. Para tareas sensibles a la fidelidad conviene la variante BFP8.
- Todo el rendimiento reportado es a batch 1, MTP desactivado y decodificacion trazada; el comportamiento con batching concurrente no esta documentado.
- No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion proporcionada, por lo que no es posible validar calidad cualitativa.
- La ejecucion depende de hardware Tenstorrent y del stack `ttnn`/`tensix-runner`; no se documenta ruta en GPU consumer.
- Licencia Apache 2.0, pero la model card del base exige no usar el modelo de manera que infrinja o vulneren derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion proporcionada. Un modelo de 14B cuantizado a 4 bits en bloque en las capas MLP es especialmente propenso a deriva en instrucciones largas y en calculo numerico; conviene validar en el dominio objetivo.
- No se indica contexto maximo disponible, por lo que no se debe asumir soporte de ventanas largas mas alla de las longitudes probadas (512 de prefill y 4096 + 128 de generacion).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Orquestador oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md (referido en la model card): ./BENCHMARKS.md dentro del repositorio del modelo
