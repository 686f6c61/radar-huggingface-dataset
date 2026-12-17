# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una exportación cuantizada de `microsoft/Phi-4-mini-reasoning` realizada por Xylolabs, empaquetada en formato *tile-packed block-floating-point* para aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole). El objetivo es ejecutar un modelo de razonamiento de tamaño compacto sobre hardware de Tenstorrent con precisión reducida (BFP4/BFP8) sin salir del ecosistema `tt-metal`/`ttnn`.

La cuantización aplica `bfloat4_b` a las capas MLP, `bfloat8_b` a la atención y deja el resto en `bf16`, empaquetado en *tiles* nativos de Tensix. El repositorio ocupa 4,7 GB y se distribuye en la carpeta `bfp4-packed/`. La licencia es MIT, heredada del modelo base.

Es relevante porque demuestra que modelos de razonamiento tipo Phi-4-mini pueden ejecutarse en NPUs de Tenstorrent con pérdida de calidad medida (KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano), y porque publica cifras de rendimiento y energía reales sobre Blackhole p300c, algo poco habitual en cuantizaciones para hardware no-GPU.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `microsoft/Phi-4-mini-reasoning`; cuantización *tile-packed block-floating-point*) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (no indicada en la model card; depende del modelo base) |
| Tipos de cuantización | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto), empaquetado en *tiles* Tensix; desempaquetable a `bf16` |
| Idiomas soportados | `en` (la evaluación KL incluye también posiciones en coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en *tiles* Tensix (`bfp4-packed/`); conversión a `bf16` para Transformers mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (no un reentrenamiento) de `microsoft/Phi-4-mini-reasoning`, un transformer de razonamiento de tamaño mini. La innovación de esta exportación no está en el entrenamiento sino en el formato de pesos: *block-floating-point* empaquetado en *tiles* Tensix, con precisión diferenciada por tipo de capa (MLP en 4 bits, atención en 8 bits, resto en `bf16`). El pipeline de cuantización se publica en `tensix-bfp-gptq`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF/DPO. La model card tampoco detalla innovaciones de decodificación especulativa ni atención lineal; el único dato de fidelidad numérica es el KL medio de 1,1629 sobre 16.192 posiciones (WikiText-2 y Wikipedia en coreano), que mide la divergencia respecto al modelo base en `bf16`.

## Capacidades

- Generación de texto y razonamiento multi-paso (herencia del modelo base Phi-4-mini-reasoning, que emplea etiquetas think para el modo de razonamiento).
- Generación de código y matemáticas, según las capacidades del modelo base (no se detallan benchmarks en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: etiquetado como `en`; la evaluación KL incluye posiciones en coreano, pero no se declara soporte multilingüe oficial.
- Capacidad especial: ejecución nativa en NPUs Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor parallelism (TP2 y TP4) en Blackhole.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: el modelo está pensado para ejecutarse en NPUs Blackhole/Wormhole con `tensix-runner`, lo que permite desplegar razonamiento de tamaño mini en entornos sin GPU.
- Evaluación de cuantización BFP4/BFP8: sirve como referencia para medir la pérdida de calidad (KL) al aplicar precisión reducida por capa en NPUs, gracias a las tablas de `BENCHMARKS.md`.
- Prototipado en TT-QuietBox 2: con 1 chip se obtienen 5.876 tok/s en prefill (pp512) y 117,64 tok/s en decode (tg128), suficiente para experimentación interactiva de razonamiento.
- Despliegue de bajo consumo energético: 0,653 J/tok en 1 chip Blackhole p300c (77,2 W), adecuado para entornos con restricciones de energía.
- Benchmarking de tensor parallelism: las filas TP2 (123,62 tok/s) y TP4 (135,20 tok/s) permiten estudiar escalado de decode en múltiples chips.
- Investigación en formatos de pesos: el repositorio incluye herramientas para desempaquetar a `bf16` y comparar con el modelo base en Transformers, útil para estudios de fidelidad de cuantización.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode simple, `--kernels` trazado, `ttnn 0.83.0`; paridad greedy 32/32 en 1 chip, eager==traced 32/32 y PCC mínimo por capa 0,999986 en 2/4 chips):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Fidelidad de la cuantización:

| Carpeta | Precisión | Tamaño (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 4,689 | 1,1629 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: no disponible; el modelo está empaquetado para NPUs Tenstorrent, no para GPU.
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole), ejecutadas con `tensix-runner` `e4361257` o posterior y `ttnn 0.83.0`.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (TP1, TP2, TP4).
- GPU consumer: no aplica; para GPU habría que desempaquetar a `bf16` y ejecutar el modelo base con Transformers.
- Opciones de despliegue: `tensix-runner` (nativo Tensix); `transformers` tras desempaquetar con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: pp512 de 5.876 tok/s (1 chip) y 2.732 tok/s (2 chips); tg128 de 117,64 tok/s (1 chip), 123,62 tok/s (2 chips) y 135,20 tok/s (4 chips); consumo de 77,2 W (1 chip) a 209,9 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tensix-BFP4-MLP (este) | no disponible | no disponible | MIT | NPU Tenstorrent Tensix | Hugging Face (Xylolabs) |
| `microsoft/Phi-4-mini-reasoning` (base) | no disponible en la información | no disponible | MIT | GPU/CPU (Transformers) | Hugging Face (Microsoft) |
| Otras cuantizaciones de Phi-4-mini-reasoning (GGUF, AWQ, GPTQ) | no disponible | no disponible | MIT (heredada) | GPU/CPU | no disponible en la información |

No se dispone de datos de benchmarks de tareas para comparar rendimiento frente a alternativas; la única comparación cuantitativa disponible es el KL medio de 1,1629 frente al modelo base en `bf16`.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al modelo base: KL medio de 1,1629 sobre 16.192 posiciones, lo que puede degradar tareas sensibles a precisión numérica.
- El modelo está etiquetado solo en inglés (`en`); no se declara soporte multilingüe oficial pese a incluir coreano en la evaluación KL.
- Requiere hardware Tenstorrent Tensix y `tensix-runner` `e4361257` o posterior; no es ejecutable directamente en GPU sin desempaquetar a `bf16`.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT heredada del modelo base; se debe citar `microsoft/Phi-4-mini-reasoning` y revisar `NOTICE` para los cambios.
- Riesgo de alucinación: no se documenta en la model card; aplican las limitaciones generales de los modelos de razonamiento de tamaño mini.
- Las cifras de rendimiento son de batch 1 y decode simple; no se han publicado mediciones con batching ni con longitudes de contexto largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de ejecución: https://github.com/XylolabsInc/tensix-runner
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
