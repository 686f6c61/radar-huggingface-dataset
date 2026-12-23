# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8` es una cuantizacion en formato block floating point (BFP) del modelo `Qwen/Qwen2.5-14B-Instruct`, empaquetada en tiles Tensix para su ejecucion sobre aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo lo publica Xylolabs como proyecto comunitario, sin afiliacion con Tenstorrent Inc., y su proposito es permitir la inferencia del modelo Qwen2.5 de 14B parametros en hardware Tensix mediante el stack `tt-metal`/`ttnn` y el runtime `tensix-runner`.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: los pesos se reorganizan en tiles Tensix empaquetados con una precision por carpeta (`bfp8-packed/` y `bfp4-packed/`). La variante BFP8 del titulo usa `bfloat8_b` en atencion y MLP y `bf16` en el resto, con un tamano empaquetado de 17,161 GB y una divergencia KL media de 0,00248 frente a BF16 sobre 16.104 posiciones. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen2.5-14B-Instruct), cuantizado en block floating point para Tensix |
| Parametros totales | 14B (segun el modelo base Qwen2.5-14B-Instruct; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (atencion y MLP) con resto en `bf16` en `bfp8-packed/`; `bfloat4_b` (MLP gate/up), `bfloat8_b` (atencion y MLP down) y resto en `bf16` en `bfp4-packed/` |
| Idiomas soportados | Ingles declarado en la model card; la evaluacion KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`); se pueden desempaquetar a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El artefacto deriva de `Qwen/Qwen2.5-14B-Instruct`, un transformer denso de 14B parametros. Xylolabs no reentrena el modelo: aplica un esquema de cuantizacion en block floating point (BFP) con precision por bloque y reorganiza los pesos en tiles Tensix compatibles con `tt-metal`/`ttnn` y `tt-forge`. Cada carpeta contiene una precision distinta: en BFP8 se cuantizan a `bfloat8_b` las capas de atencion y MLP y el resto permanece en `bf16`; en BFP4 se usa `bfloat4_b` para gate/up del MLP, `bfloat8_b` para atencion y down del MLP, y `bf16` para el resto.

La validacion de la cuantizacion se mide con la divergencia KL media frente a BF16 sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano: 0,00248 para BFP8 y 0,10044 para BFP4. El runtime `tensix-runner` reporta coincidencia greedy-32 con transformers (32/32 con 1 y 2 chips, 31+1/32 con 4 chips) y un PCC minimo por capa de 0,999957. No se dispone de datos sobre el dataset de entrenamiento original de Qwen2.5-14B-Instruct ni sobre fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma declarado en la model card).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-14B-Instruct.
- Soporte de tool calling y function calling segun las capacidades del modelo base.
- Capacidades multilingues limitadas al modelo base; la model card solo declara `en`.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`.
- Decodificacion greedy verificada frente a transformers (32/32 con 1 y 2 chips).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar Qwen2.5-14B-Instruct en Wormhole o Blackhole usando `tensix-runner` con los pesos `bfp8-packed/`, reduciendo el tamano empaquetado a 17,161 GB frente a BF16 y manteniendo una KL media de 0,00248.
- Servicio de generacion de texto en ingles con bajo consumo: en Blackhole p300c (180 W TDP) con 1 chip se miden 1.881,53 tok/s de prefill pp512 y 22,55 tok/s de decode tg128, con 2,996 J/tok, adecuado para cargas interactivas moderadas.
- Escalado horizontal en TT-QuietBox 2: con 4 chips se alcanzan 3.709,43 tok/s de prefill pp512 y 42,06 tok/s de decode tg128, util para servir peticiones concurrentes con latencia controlada.
- Evaluacion de cuantizacion: usar la carpeta BFP8 como referencia de perdida minima (KL 0,00248) y BFP4 (13,764 GB, KL 0,10044) para escenarios con restricciones de memoria mas estrictas.
- Integracion en pipelines de investigacion: desempaquetar a BF16 con `tensix-bfp-gptq` para comparar salidas frente al modelo original en tareas de generacion y razonamiento.
- Prototipado de agentes y tool calling: aprovechar las capacidades del modelo base Qwen2.5-14B-Instruct sobre hardware Tensix para flujos multi-paso en entornos de laboratorio.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), p300c (180 W TDP), batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| `bfp4-packed/` | 2 | 656,57 | 36,57 | 33,09 | 37,40 | 123,1 | 3,291 |
| `bfp4-packed/` | 4 | 4.440,57 | 44,65 | 39,87 | 44,84 | 216,7 | 4,834 |
| `bfp8-packed/` | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |
| `bfp8-packed/` | 2 | 608,54 | 32,91 | 30,23 | 33,60 | 126,6 | 3,770 |
| `bfp8-packed/` | 4 | 3.709,43 | 42,06 | 37,90 | 43,41 | 219,7 | 5,061 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.104 posiciones):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 13,764 | 0,10044 |
| `bfp8-packed/` | 17,161 | 0,00248 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a Blackhole p300c (180 W TDP) en TT-QuietBox 2.
- Tamano empaquetado: 17,161 GB para `bfp8-packed/` y 13,764 GB para `bfp4-packed/`.
- No se proporciona VRAM estimada para GPU convencional; el artefacto esta empaquetado en tiles Tensix y no es directamente ejecutable en GPU sin desempaquetar a BF16.
- Despliegue: runtime `tensix-runner` con kernels `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 mediante `tensix-bfp-gptq`.
- Throughput y latencia: ver tabla de benchmarks (22,55 a 44,65 tok/s de decode segun carpeta y numero de chips; 1.881,53 a 4.440,57 tok/s de prefill pp512).
- Eficiencia energetica: entre 2,809 y 5,061 J/tok segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct Tenstorrent Tensix BFP8 (este) | 14B (base) | no disponible | BFP8/BFP4 empaquetado Tensix | Apache 2.0 | Hugging Face, runtime tensix-runner |
| Qwen/Qwen2.5-14B-Instruct (base) | 14B | no disponible en la informacion proporcionada | BF16 safetensors | Apache 2.0 | Hugging Face, transformers |
| Xylolabs Qwen2.5-14B-Instruct Tenstorrent Tensix BFP4 | 14B (base) | no disponible | BFP4 empaquetado Tensix (13,764 GB) | Apache 2.0 | Hugging Face, runtime tensix-runner |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta empaquetado para NPU Tenstorrent; no es ejecutable directamente en GPU o CPU sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- La model card solo declara ingles (`en`); el rendimiento en otros idiomas no esta garantizado, aunque la evaluacion KL incluye coreano.
- La variante BFP4 introduce una divergencia KL media de 0,10044 frente a BF16, muy superior a la de BFP8 (0,00248); puede degradar la calidad en tareas sensibles.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.
- La longitud de contexto no se especifica en la informacion disponible.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; se debe citar Qwen2.5.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct; no se han publicado evaluaciones especificas de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
