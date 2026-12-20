# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

Xylolabs/granite-4.2-8b-Tensix-BFP8 es una cuantizacion del modelo base ibm-granite/granite-4.2-8b realizada por Xylolabs para aceleradores Tenstorrent Tensix (Blackhole y Wormhole), empleando formatos de coma flotante por bloques (block floating point) `bfloat8_b` y `bfloat4_b`. El repositorio redistribuye los pesos originales en dos carpetas empaquetadas (`bfp8-packed/` y `bfp4-packed/`) junto con el codigo y las utilidades necesarias para ejecutarlos sobre `ttnn` y `tt-metal` mediante `tensix-runner`.

El proposito del proyecto es doble: por un lado, ofrecer una via de despliegue del modelo Granite 4.2 de 8 000 millones de parametros en hardware no-GPU (NPUs Tensix de Tenstorrent), y por otro, cuantificar la perdida de calidad introducida por cada formato de cuantizacion mediante la divergencia KL sobre 16 216 posiciones de texto en ingles y coreano. El modelo conserva la licencia Apache 2.0 del modelo base y soporta 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).

Es relevante ahora porque demuestra una alternativa practica de inferencia de LLM en silicio especifico de Tenstorrent con metricas publicadas de rendimiento (hasta 5 411 tok/s en prefill y ~34 tok/s en decodificacion con 4 chips Blackhole p300c) y de fidelidad numerica (PCC minimo por capa de 0,999865), algo poco comun en cuantizaciones para hardware no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: ibm-granite/granite-4.2-8b) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (carpeta `bfp8-packed/`) y `bfloat4_b` (carpeta `bfp4-packed/`); capas de atencion y MLP cuantizadas, resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/` (requieren desempaquetado a BF16 con `python -m tensix_bfp.packed unpack`) |

Tamano del repositorio: 14,6 GB. Tamano empaquetado por variante: `bfp4-packed/` 6,135 GB; `bfp8-packed/` 10,119 GB.

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del modelo base ibm-granite/granite-4.2-8b. No se ha reentrenado ni ajustado con datos adicionales: los pesos originales se transforman a formatos de coma flotante por bloques `bfloat8_b` y `bfloat4_b` en las capas de atencion y MLP, manteniendo el resto de tensores en BF16. La cuantizacion se implementa con la herramienta `tensix-bfp-gptq` de Xylolabs y esta pensada para los bloques de matriz de los NPUs Tensix, que operan de forma nativa sobre formatos BFP.

La fidelidad de la cuantizacion se mide con la divergencia KL sobre 16 216 posiciones de texto (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat): 0,00487 para `bfloat8_b` y 0,13995 para `bfloat4_b`. Ademas, el autor reporta una paridad greedy de 30+2/32 con el modelo base y un PCC minimo por capa de 0,999865 para la variante `bfp8-packed/` en Blackhole. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en 12 idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c y, segun los tags, Wormhole) mediante `ttnn` y `tt-metal`.
- Soporte de dos niveles de precision: `bfloat8_b` (mayor fidelidad, KL 0,00487) y `bfloat4_b` (menor huella, KL 0,13995).
- Ejecucion en modo traced decode y con paralelismo tensorial (TP4 con `FABRIC_1D_RING` en Blackhole).
- Capacidades heredadas del modelo base (razonamiento, codigo, tool calling, agentes, modo thinking) no verificadas en esta cuantizacion por falta de datos en la informacion proporcionada.

## Casos de uso

- Despliegue en servidores con aceleradores Tenstorrent Blackhole: el modelo se ejecuta con `tensix-runner` sobre 1, 2 o 4 chips, ofreciendo hasta 5 411 tok/s en prefill y 34,31 tok/s en decodificacion (tg128, d=0) con 4 chips, adecuado para servicios de generacion de texto en entornos con NPUs Tensix en lugar de GPU.
- Evaluacion de cuantizacion BFP en pipelines de investigacion: las metricas de KL y PCC publicadas permiten comparar `bfp8-packed/` frente a `bfp4-packed/` y decidir el compromiso entre calidad (KL 0,00487 frente a 0,13995) y huella (10,119 GB frente a 6,135 GB).
- Inferencia de bajo consumo energetico: con 1 chip Blackhole p300c a 67,1 W (bfp4) o 69,7 W (bfp8) y 2,22-2,50 J/token, es apto para entornos con restricciones termicas o de presupuesto electrico.
- Asistentes multilingues en produccion: el soporte de 12 idiomas permite atender consultas en espanol, frances, aleman, arabe, coreano, japones y chino con un unico modelo cuantizado sobre NPU.
- Prototipado de aplicaciones de chat sobre plantilla de conversacion: las metricas KL incluyen evaluaciones con plantilla de chat, de modo que el modelo es valido para dialogos multi-turno en los idiomas cubiertos.
- Integracion en entornos de investigacion sobre silicio abierto: al ser un proyecto comunitario independiente con licencia Apache 2.0, permite reproducir y extender el pipeline `tensix-bfp-gptq` para otras variantes del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (batch 1, traced decode, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4 176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4 348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5 411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5 357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

Metricas de fidelidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 6,135 | 0,13995 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 10,119 | 0,00487 |

La KL cubre 16 216 posiciones de ingles y coreano (WikiText-2 test, Wikipedia en coreano), en texto plano y con plantilla de chat. `bfp8-packed/` en `tensix-runner 2b70968` a 180 W TDP reporta paridad greedy 30+2/32 y PCC minimo por capa de 0,999865. `bfp4-packed/` en 1 chip a 125 W TDP reporta 32/32. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole `p300c`; los tags mencionan tambien Wormhole). No es un modelo pensado para GPU convencional, aunque los pesos pueden desempaquetarse a BF16.
- Numero de chips: 1 chip para `bfp4-packed/` y `bfp8-packed/`; 2 y 4 chips con TP para `bfp8-packed/`.
- Potencia: 67,1 W (bfp4, 1 chip), 69,7 W (bfp8, 1 chip), 101,4 W (2 chips), 180,9 W (4 chips).
- VRAM/DRAM estimada: no disponible en la informacion proporcionada.
- Despliegue: `tensix-runner` (version `2b70968` o posterior), con `ttnn 0.83.0` y `tt-metal`; descarga con `hf download` y desempaquetado con `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: prefill 4 176-5 411 tok/s; decodificacion 26,38-34,31 tok/s segun chips y profundidad de contexto (d=0 o d=4096); energia 2,22-5,31 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tensix-BFP8 | no disponible (base 8B) | no disponible | KL 0,00487 (bfp8) / 0,13995 (bfp4); ~34 tok/s decodificacion en 4 chips Blackhole | Apache 2.0 | Hugging Face, 63 descargas |
| ibm-granite/granite-4.2-8b | 8B (segun nombre) | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones BFP para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (cuantizaciones para NPU Tensix o cuantizaciones GGUF/AWQ del mismo modelo base) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce una divergencia KL de 0,13995, aproximadamente 28 veces mayor que `bfloat8_b` (0,00487); no es recomendable para tareas sensibles a la fidelidad sin validacion previa.
- El modelo esta disenado para NPUs Tensix; ejecutarlo en GPU requiere desempaquetar a BF16, con el coste de memoria correspondiente.
- Las metricas de KL solo cubren ingles y coreano; el comportamiento en el resto de idiomas soportados no esta cuantificado.
- No hay datos publicados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere `tensix-runner` `2b70968` o posterior y `ttnn 0.83.0`; versiones anteriores pueden no ser compatibles.
- El repositorio tiene 63 descargas y 0 likes, por lo que la validacion externa es limitada.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada (heredados del modelo base).
- Licencia Apache 2.0 permite uso comercial; los cambios respecto al modelo base se documentan en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8/blob/main/BENCHMARKS.md
