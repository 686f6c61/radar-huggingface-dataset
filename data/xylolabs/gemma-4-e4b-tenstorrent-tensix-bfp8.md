# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8` es una exportación cuantizada de `google/gemma-4-E4B` preparada por Xylolabs para ejecutarse sobre aceleradores Tensix de Tenstorrent (arquitectura Blackhole y Wormhole) mediante el runtime `tensix-runner`. El modelo no es un entrenamiento nuevo: se trata del modelo base de Google reempaquetado en mosaicos (tiles) Tensix y cuantizado en formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`), que son los tipos nativos de los núcleos Tensix.

El repositorio publica dos variantes: `bfp4-packed/` (11,775 GB, atención y MLP en `bfloat4_b`, resto en `bf16`) y `bfp8-packed/` (13,720 GB, atención y MLP en `bfloat8_b`, resto en `bf16`). La variante `bfloat8_b` preserva la calidad del modelo original con una divergencia media de KL de 0,00186 frente a BF16 sobre 8.176 posiciones de texto en inglés y coreano, mientras que la variante `bfloat4_b` presenta una KL media de 0,05101.

Su relevancia radica en que permite desplegar un modelo multimodal con pipeline `any-to-any` sobre hardware no-GPU de Tenstorrent, con mediciones de rendimiento y consumo energético publicadas (por ejemplo, 3.174 tok/s de prefill y 54,84 tok/s de decodificación en una sola chip Blackhole p300c con 64,4 W en la variante `bfp8-packed`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E4B`; exportación en mosaicos Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP), `bfloat8_b` (atención y MLP), `bf16` (resto de capas); block floating point |
| Idiomas soportados | no disponible (la evaluación de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

Esta ficha describe una exportación cuantizada, no un entrenamiento nuevo. El modelo base es `google/gemma-4-E4B`, del que no se especifican en la información disponible el número de parámetros, la arquitectura interna (transformer denso o MoE), la longitud de contexto ni el pipeline de entrenamiento o alineación.

La innovación técnica de esta versión es el empaquetado en mosaicos Tensix y la cuantización en formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`), que son los tipos numéricos nativos de los núcleos Tensix de Tenstorrent. La cuantización se aplica únicamente a las capas de atención y MLP, dejando el resto en `bf16`. El repositorio asociado `tensix-bfp-gptq` permite desempaquetar los pesos a `bf16` mediante `python -m tensix_bfp.packed unpack`. La ejecución requiere `tensix-runner` en versión `e4361257` o superior, y las capacidades de imagen y audio requieren `75a66da` o superior.

## Capacidades

- Generación de texto y decodificación autoregresiva en inglés y coreano (idiomas cubiertos en la evaluación de calidad).
- Pipeline multimodal `any-to-any`: el model card documenta soporte de imagen (`--image`) y audio (`--audio`) en Blackhole con `tensix-runner` `75a66da` o superior.
- Coincidencia exacta con `transformers` en 32 de 32 tokens greedy, lo que indica fidelidad de la cuantización en decodificación.
- Ejecución en Tenstorrent Tensix (Blackhole p300c, Wormhole) mediante `tt-metal`, `ttnn` y `tt-forge`.
- Soporte de paralelismo de tensor (TP2, TP4) para escalar en varias chips.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo de razonamiento ni etiquetas think.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo `any-to-any` (texto, imagen y audio) sobre chips Blackhole p300c o Wormhole sin depender de GPU NVIDIA, usando `tensix-runner` como runtime.
- Servicio de generación de texto de baja latencia en edge: con 54,84 tok/s de decodificación y 64,4 W de consumo en una sola chip Blackhole p300c (`bfp8-packed`), es adecuado para despliegues con restricciones energéticas.
- Evaluación de cuantización de bloque: comparar `bfloat4_b` frente a `bfloat8_b` midiendo la divergencia KL frente a BF16 (0,05101 frente a 0,00186) para decidir el equilibrio calidad/tamaño en producción.
- Escalado con paralelismo de tensor: usar TP2 o TP4 para aumentar el throughput de prefill (hasta 3.812 tok/s en TP4 con `bfp4-packed`) en cargas de trabajo con prompts largos.
- Investigación en formatos numéricos de bajo bit: el repositorio `tensix-bfp-gptq` permite desempaquetar a `bf16` y analizar el impacto de `bfloat4_b`/`bfloat8_b` en capas de atención y MLP.
- Prototipado de aplicaciones coreano-inglés: la evaluación de KL cubre WikiText-2 y Wikipedia en coreano, lo que respalda su uso en tareas bilingües de esos dos idiomas.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`, `f80b900`) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`, `f80b900`) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Calidad de cuantización (KL media frente a BF16 sobre 8.176 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Formato | Tamaño (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

Todas las filas coinciden con `transformers` en 32 de 32 tokens greedy.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole). No es un modelo para GPU convencional.
- Tamaño en disco: 11,775 GB (`bfp4-packed/`) y 13,720 GB (`bfp8-packed/`); el repositorio completo ocupa 16,0 GB.
- VRAM en GPU: no aplica; el modelo está empaquetado para memoria de Tensix.
- Runtime: `tensix-runner` `e4361257` o superior; imagen y audio requieren `75a66da` o superior; `ttnn 0.83.0` en las mediciones publicadas.
- Escalado: TP2 y TP4 sobre varias chips Blackhole (TT-QuietBox 2).
- Throughput medido: prefill entre 2.028 y 4.865 tok/s según variante y modo; decodificación entre 25,4 y 76,81 tok/s.
- Consumo: entre 54,5 W y 193,8 W según configuración; eficiencia energética de 0,870 J/tok en el mejor caso (`bfp4-packed`, 1c traced con kernels).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8` | no disponible | no disponible | Tenstorrent Tensix (Blackhole/Wormhole) | Apache 2.0 | safetensors en tiles Tensix, `bfloat4_b`/`bfloat8_b` |
| `google/gemma-4-E4B` (base) | no disponible | no disponible | GPU/CPU genéricos | no disponible en esta ficha | safetensors |
| Otras exportaciones cuantizadas de `gemma-4-E4B` | no disponible | no disponible | GPU/CPU | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de alternativas comparables en el mismo hardware ni de otros formatos de cuantización del modelo base.

## Limitaciones y advertencias

- La variante `bfloat4_b` introduce una divergencia media de KL de 0,05101 frente a BF16, aproximadamente 27 veces mayor que la de `bfloat8_b` (0,00186); para tareas sensibles a la calidad conviene usar `bfp8-packed/`.
- El modelo está acoplado a hardware y runtime específicos: requiere Tenstorrent Tensix y `tensix-runner` `e4361257` o superior; no se puede ejecutar en GPU convencional sin desempaquetar a `bf16` con `tensix-bfp-gptq`.
- La evaluación de calidad solo cubre inglés y coreano; no hay datos de otros idiomas.
- No se documentan en la información disponible la longitud de contexto, el número de parámetros ni los datos de entrenamiento del modelo base, lo que limita la evaluación de riesgos de alucinación y sesgos.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 aplica a esta exportación; los cambios respecto al modelo base se listan en `NOTICE`. Conviene verificar la licencia del modelo base `google/gemma-4-E4B` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks completas: `BENCHMARKS.md` en el repositorio del modelo
