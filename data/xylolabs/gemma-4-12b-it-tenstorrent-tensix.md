# Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` es un export cuantizado del modelo base `google/gemma-4-12B-it`, empaquetado en formato de bloques de coma flotante (block-floating-point, BFP) con disposición de tiles específica para las NPU Tensix de Tenstorrent. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y no es un modelo nuevo: es una redistribución optimizada para hardware de inferencia de Tenstorrent (Blackhole y Wormhole) mediante el runtime `tensix-runner` y la librería `tt-metal`/`ttnn`.

El problema que resuelve es la brecha entre los pesos estándar en `bf16` y el formato nativo de los núcleos Tensix, que operan con tiles y precisiones `bfloat4_b` y `bfloat8_b`. El repositorio ofrece dos carpetas: `bfp4-packed/` (10,297 GB, atención y MLP en `bfloat4_b`) y `bfp8-packed/` (15,747 GB, atención y MLP en `bfloat8_b`), manteniendo en `bf16` la cabeza atada, visión, audio y el resto de componentes. La relevancia actual es que permite ejecutar un modelo de 12B con pipeline `any-to-any` sobre aceleradores de Tenstorrent con consumo medido de 74,1 W en un solo chip Blackhole p300c.

El modelo conserva la licencia Apache 2.0 declarada por el modelo base y se distribuye en `safetensors` con empaquetado propio, por lo que requiere desempaquetado a `bf16` para usarse con Transformers 5.10+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base `google/gemma-4-12B-it`; export cuantizado en tiles BFP para Tensix) |
| Parametros totales | 12B (segun el identificador del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en atencion y MLP; `bf16` en cabeza atada, vision, audio y resto |
| Idiomas soportados | No disponibles (la evaluacion de KL y top-1 cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con empaquetado tile BFP (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repositorio | 21,9 GB |
| Tamano por carpeta | `bfp4-packed/`: 10,297 GB; `bfp8-packed/`: 15,747 GB |
| Runtime requerido | `tensix-runner` commit `e4361257` o posterior; `ttnn 0.83.0` |
| Pipeline | `any-to-any` |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí documenta la model card es el proceso de cuantización: los pesos de atención y MLP se convierten a formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) y se empaquetan en tiles compatibles con los núcleos Tensix, mientras que la cabeza atada, los módulos de visión y audio y el resto de parámetros permanecen en `bf16`. El repositorio asociado `tensix-bfp-gptq` implementa el pipeline de cuantización y el desempaquetado (`python -m tensix_bfp.packed unpack`).

La innovación técnica destacable es la doble precisión seleccionable por carpeta: `bfp4-packed/` reduce el peso a 10,297 GB con una pérdida medible (KL media 0,12030, top-1 87,96 % sobre 8.048 posiciones de chat en inglés y coreano), mientras que `bfp8-packed/` sube a 15,747 GB con una degradación mínima (KL media 0,00183, top-1 98,35 %). El empaquetado en tiles evita conversiones en tiempo de ejecución sobre el hardware Tensix.

## Capacidades

- Generación de texto y conversación con plantilla de chat (`-it`), evaluada sobre posiciones de plantilla de chat en inglés y coreano.
- Pipeline `any-to-any`, lo que implica soporte multimodal de entrada y salida; la model card menciona explícitamente módulos de visión y audio mantenidos en `bf16`.
- Razonamiento y matemáticas: no hay datos específicos en la información disponible.
- Generación de código: no hay datos específicos en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la evaluación cubre inglés y coreano; el resto de idiomas no está documentado.
- Ejecución en NPU Tensix con precisión mixta seleccionable (`bfloat4_b` o `bfloat8_b`) y soporte de tensor parallelism en 2 y 4 chips Blackhole.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el export está pensado para ejecutarse con `tensix-runner` sobre chips Blackhole p300c o Wormhole, sustituyendo a GPUs en entornos donde ya existe hardware Tensix. Un solo chip ofrece 45,53 tok/s de generación con `bfp4-packed/` a 74,1 W.
- Servicio de chat de bajo consumo energético: con 1,587 J/token en `bfp4-packed/` sobre un chip, es adecuado para despliegues con restricciones de potencia o refrigeración, como edge computing en rack o nodos TT-QuietBox 2.
- Escalado horizontal con tensor parallelism: las carpetas `bfp4-packed/` admiten TP2 y TP4, alcanzando 77,15 tok/s con 4 chips, lo que permite servir cargas concurrentes mayores sin cambiar de modelo.
- Evaluación de calidad de cuantización: los datos de KL media y top-1 permiten a un equipo decidir entre `bfp4-packed/` (menor huella, mayor pérdida) y `bfp8-packed/` (casi sin pérdida, 5,45 GB más) según el caso de uso.
- Integración en pipelines de Transformers: tras desempaquetar a `bf16` con `tensix_bfp.packed unpack`, los pesos pueden cargarse en Transformers 5.10+ para validación, fine-tuning ligero o comparación con el modelo base en GPU.
- Procesamiento multimodal en hardware Tensix: al mantener visión y audio en `bf16`, el export conserva las capacidades `any-to-any` del modelo base para tareas de descripción de imagen o transcripción, aunque no hay benchmarks publicados de esas rutas.
- Investigación en formatos de bloque de coma flotante: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` frente a `bfloat8_b` en modelos de 12B.

## Benchmarks y rendimiento

Calidad de cuantización (KL media y top-1 sobre 8.048 posiciones de plantilla de chat en inglés y coreano, WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 10,297 | 0,12030 | 87,96 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 15,747 | 0,00183 | 98,35 |

Rendimiento en Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, `--kernels` trazado, `ttnn 0.83.0`, solo ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.189 | 45,53 | 44,23 | 74,1 | 1,587 |
| `bfp4-packed/` | 2 | 2.969 | 58,04 | 53,08 | 116,7 | 1,934 |
| `bfp4-packed/` | 4 | 4.864 | 77,15 | 73,56 | 233,0 | 2,777 |
| `bfp8-packed/` | 1 | 2.159 | 31,86 | 29,73 | 76,4 | 2,299 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c, Wormhole). No está pensado para GPU NVIDIA/AMD en su formato empaquetado.
- VRAM equivalente: no aplica; el modelo se ejecuta en memoria de la NPU Tensix. El peso en disco es de 10,297 GB (`bfp4-packed/`) o 15,747 GB (`bfp8-packed/`).
- Configuraciones medidas: 1 chip Blackhole p300c (45,53 tok/s en `bfp4-packed/`), 2 chips con TP2 (58,04 tok/s) y 4 chips con TP4 (77,15 tok/s).
- Consumo: 74,1 W con 1 chip en `bfp4-packed/`; 116,7 W con 2 chips; 233,0 W con 4 chips; 76,4 W con 1 chip en `bfp8-packed/`.
- Eficiencia energética: 1,587 J/token (1 chip, `bfp4-packed/`), 2,299 J/token (1 chip, `bfp8-packed/`).
- Despliegue: `tensix-runner` (commit `e4361257` o posterior) con descarga vía `hf download --include "bfp4-packed/*"`. Para Transformers 5.10+ es necesario desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- No cabe en GPU de consumo en formato empaquetado; la ruta alternativa es desempaquetar a `bf16` y usar vLLM, llama.cpp, Ollama o TGI, aunque no se documentan requisitos ni rendimiento para esas rutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` (`bfp4-packed/`) | 12B | No disponible | Safetensors tile BFP | Apache 2.0 | Tenstorrent Tensix |
| `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` (`bfp8-packed/`) | 12B | No disponible | Safetensors tile BFP | Apache 2.0 | Tenstorrent Tensix |
| `google/gemma-4-12B-it` (modelo base) | 12B | No disponible | Safetensors `bf16` | Apache 2.0 | GPU/CPU genéricos |

No se dispone de datos de benchmarks de tareas ni de modelos comparables de terceros en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El export está acoplado al hardware Tenstorrent Tensix y al runtime `tensix-runner` (commit `e4361257` o posterior); no es directamente ejecutable en GPU sin desempaquetar a `bf16`.
- La cuantización `bfloat4_b` en `bfp4-packed/` introduce una pérdida medible: top-1 del 87,96 % frente al 98,35 % de `bfp8-packed/`, con KL media 0,12030 frente a 0,00183. Para tareas sensibles a la precisión conviene `bfp8-packed/`.
- Los benchmarks de rendimiento publicados cubren únicamente la ruta de texto; no hay datos de latencia ni throughput para visión o audio pese al pipeline `any-to-any`.
- La evaluación de calidad se limita a 8.048 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano); no hay cobertura de otros idiomas, de código ni de matemáticas.
- No se documentan sesgos, tasas de alucinación ni comportamiento en contextos largos más allá de la medición a `d4096`.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Aunque la licencia declarada es Apache 2.0, los cambios respecto al modelo base se listan en `NOTICE`; conviene revisar ese archivo y citar `google/gemma-4-12B-it` según indica la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización y desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` dentro del repositorio del modelo
