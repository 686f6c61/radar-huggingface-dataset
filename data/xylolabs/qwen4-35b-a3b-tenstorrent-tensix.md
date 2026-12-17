# Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen4-35B-A3B-Tenstorrent-Tensix es una version cuantizada en formato block-floating-point (BFP) del modelo Qwen4-35B-A3B de Qwen (Alibaba), preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn`. El paquete incluye los pesos del modelo de lenguaje, del codificador de vision (`model.visual.*`) y del modulo MTP base (`mtp.*`), empaquetados en tiles con `tensix_pack.json` para los tipos `ttnn.bfloat4_b` y `ttnn.bfloat8_b`.

El modelo base Qwen4-35B-A3B es un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado para inferencia eficiente y despliegue autoalojado. La arquitectura Qwen4 combina atencion lineal con atencion dispersa (sparse attention) y embeddings de n-gramas, lo que reduce drasticamente el tamano de la cache KV y permite una ventana de contexto nativa de 1.000.000 de tokens.

La relevancia de esta ficha radica en que no es un checkpoint generico para GPU, sino una distribucion especifica para hardware Tenstorrent: el autor publica mediciones reales de rendimiento y consumo energetico en Blackhole p300c (TT-QuietBox 2) con 1, 2 y 4 chips, ademas de metricas de degradacion por cuantizacion (KL sobre WikiText-2, top-1 y PCC del codificador de vision). Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal + atencion dispersa y embeddings de n-gramas (arquitectura Qwen4) |
| Parametros totales | 35B (segun nombre del modelo, Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nombre del modelo, A3B) |
| Longitud de contexto | 1.000.000 de tokens nativa (modelo base Qwen4) |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MoE enrutado y PLE), `bfloat8_b` (atencion densa, GDN, expertos compartidos, `lm_head`, ViT), `bf16` para tensores de control |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed/`, con `tensix_pack.json`); descomprimibles a safetensors BF16 para `transformers` |
| Tamano del repo | 64,2 GB |
| Tamano del paquete `bfp4-packed/` | 59,80 GiB |
| Modelo base | Qwen/Qwen4-35B-A3B (commit `e45bb9529f`) |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole); stack `tt-metal`/`ttnn` 0.83.0 |
| Pipeline | text-generation (incluye vision encoder) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, que combina capas de atencion lineal con capas de atencion dispersa. Esta hibridacion persigue dos objetivos: acelerar la inferencia en secuencias largas y reducir de forma sustancial la huella de memoria de la cache KV, lo que permite sostener una ventana de contexto nativa de 1.000.000 de tokens. Adicionalmente, Qwen4 incorpora embeddings de n-gramas para mejorar la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador.

Al ser un modelo Mixture-of-Experts, solo se activan una fraccion de los parametros por token (3B activos de 35B totales), lo que abarata la inferencia respecto a un modelo denso del mismo tamano. El checkpoint incluye ademas un codificador de vision (`model.visual.*`) y un modulo MTP base (`mtp.*`), lo que indica soporte multimodal (imagen + texto) y la posibilidad de decodificacion especulativa mediante MTP (multi-token prediction), aunque los benchmarks publicados por Xylolabs corresponden a decodificacion plana sin MTP.

En cuanto a la cuantizacion aplicada por Xylolabs, se usa block-floating-point nativo de Tensix: los pesos de los expertos MoE enrutados y del modulo PLE se almacenan en `bfloat4_b`, mientras que la atencion densa, las capas GDN (gated delta network), los expertos compartidos, el `lm_head` y el ViT se almacenan en `bfloat8_b`; los tensores de control permanecen en `bf16`. El paquete `bfp4-packed/` organiza los pesos en tiles segun `tensix_pack.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en contextos muy largos (hasta 1.000.000 de tokens nativos en el modelo base).
- Capacidades de codigo, matematicas y tareas agenticas de largo horizonte, segun los destacados publicados por Qwen para la serie Qwen4.
- Procesamiento multimodal imagen + texto: el checkpoint incluye el codificador de vision (`model.visual.*`) y el autor reporta ejecuciones con `--image` en Blackhole con `tensix-runner` `75a66da` o superior.
- Modo de razonamiento con niveles de esfuerzo (thinking levels) mencionado en la model card del modelo base, con etiquetas think.
- Soporte de decodificacion especulativa mediante el modulo MTP base incluido en el paquete (`mtp.*`), aunque las mediciones publicadas son sin MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: mencionado de forma generica para la serie Qwen4 (aplicaciones agenticas de largo horizonte), sin detalles especificos para esta variante cuantizada.

## Casos de uso

- Inferencia autoalojada sobre hardware Tenstorrent: el caso principal de este checkpoint es ejecutar Qwen4-35B-A3B en aceleradores Blackhole o Wormhole mediante `tensix-runner`, evitando GPUs NVIDIA. El autor reporta 77-78 tok/s sostenidos con 2 y 4 chips a 99-188 W, lo que lo hace adecuado para despliegues con restricciones de consumo energetico.
- Procesamiento de documentos extensos: gracias a la ventana de 1.000.000 de tokens del modelo base y a la cache KV reducida de la arquitectura hibrida, puede analizar contratos, informes o repositorios completos en una sola pasada sin troceado agresivo.
- Asistentes de codigo en entornos de desarrollo: el modelo base esta orientado a tareas de programacion, incluido desarrollo frontend y herramientas creativas (3D, videojuegos), segun los destacados de Qwen4; la variante cuantizada permite integrarlo en estaciones de trabajo con aceleradores Tenstorrent.
- Analisis de imagenes con texto asociado: al incluir el codificador de vision cuantizado en `bfloat8_b` (PCC medio 0,997678 respecto al original), puede realizar descripcion de imagenes, extraccion de informacion de capturas o revision de interfaces graficas.
- Flujos agenticos de largo horizonte: la combinacion de contexto de 1M tokens, modo de razonamiento con niveles de esfuerzo y MTP disponible lo hace apto para tareas que requieren muchas iteraciones con estado persistente, como automatizacion de flujos de trabajo de conocimiento.
- Evaluacion de cuantizacion en produccion: el paquete publica metricas de degradacion (KL 0,100983 en WikiText-2, top-1 88,16%; held-out KL 0,108900, top-1 84,80%), lo que permite a equipos de investigacion comparar el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 antes de adoptar la cuantizacion en sus propios pipelines.
- Despliegue en clústeres multi-chip: con TP2 y TP4 medidos, es util para servir el modelo en nodos TT-QuietBox 2 con paralelismo tensorial, por ejemplo para atencion a usuarios concurrentes con requisitos de eficiencia energetica (0,756 J/tok en 1 chip pre-pack).

## Benchmarks y rendimiento

Calidad de cuantizacion del paquete `bfp4-packed/`:

| Metrica | Valor |
|---|---|
| WikiText-2 KL | 0,100983 |
| WikiText-2 top-1 | 88,16% |
| Held-out KL | 0,108900 |
| Held-out top-1 | 84,80% |
| Vision encoder (109 lineales `bfloat8_b`) PCC medio | 0,997678 |
| Vision encoder rel L2 medio | 0,05672 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana sin MTP, `ttnn 0.83.0`):

| Configuracion | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| pre-pack grid (`bfp4`) | 1 | 1.453 | 74,38 | 73,88 | 55,8 | 0,756 |
| `bfp4-packed/` | 2 (TP2) | 538 | 61,23 | 77,81 | 99,5 | 1,279 |
| `bfp4-packed/` | 4 (TP4) | 1.802 | 70,86 | 78,29 | 188,2 | 2,403 |
| pre-pack grid (`bfp4`) | 4 (TP4) | 1.852 | 75,38 | 75,42 | 178,3 | 2,364 |

Nota del autor: `bfp4-packed/` con 2 y 4 chips coincide con eager en 32/32 casos sobre el commit `f80b900`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: el paquete `bfp4-packed/` ocupa 59,80 GiB, por lo que requiere al menos esa capacidad de memoria en el acelerador o en el nodo que lo aloja. No se dispone de cifras de memoria por chip en la informacion proporcionada.
- GPU: el checkpoint no esta pensado para GPU; esta empaquetado para Tenstorrent Tensix. Para GPU se usaria el modelo base Qwen/Qwen4-35B-A3B en BF16 o cuantizaciones estandar (no disponibles en esta informacion).
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP) y, segun las etiquetas, tambien Wormhole. Mediciones publicadas con 1, 2 (TP2) y 4 (TP4) chips.
- Cabe en consumer GPU: no disponible; el formato esta disenado para tensores Tensix, no para CUDA.
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs) sobre `tt-metal`/`ttnn` 0.83.0; tambien es posible desempaquetar a safetensors BF16 con `python -m tensix_bfp.packed unpack` y cargar en `transformers`, vLLM, SGLang o TokenSpeed (compatibilidad indicada para el modelo base).
- Latencia y throughput: 73,88 tok/s sostenidos en 1 chip a 55,8 W (0,756 J/tok); 77,81 tok/s en TP2 a 99,5 W; 78,29 tok/s en TP4 a 188,2 W. Prefill pp512 entre 538 y 1.852 tok/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware / formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / 3B activos | 1.000.000 (modelo base) | Apache 2.0 | Tensix BFP (`bfloat4_b`/`bfloat8_b`), safetensors empaquetados | Cuantizado para Tenstorrent; incluye vision y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | Safetensors BF16 para Transformers, vLLM, SGLang, TokenSpeed | Checkpoint original sin cuantizar |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Modelo insignia ultra-disperso de la serie Qwen4 para aplicaciones agenticas; solo mencionado en la model card |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Version previa de la familia Qwen mencionada como origen de la adopcion comunitaria de la arquitectura Qwen4 |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion block-floating-point introduce degradacion medible: KL de 0,100983 en WikiText-2 y top-1 de 88,16% (84,80% en held-out) frente al modelo BF16, y error relativo L2 medio de 0,05672 en el codificador de vision. Para tareas sensibles a precision conviene validar contra el checkpoint base.
- El checkpoint esta empaquetado para Tensix; no es directamente cargable en `transformers` ni en GPUs sin desempaquetar a BF16, lo que multiplica el espacio en disco y memoria respecto a los 59,80 GiB del paquete.
- Los benchmarks de rendimiento publicados son de decodificacion plana sin MTP y con batch 1; el throughput con lotes mayores o con MTP activado no esta medido en la informacion disponible.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o tasas de alucinacion para esta variante cuantizada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue de esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las notas de cambios en `NOTICE`.
- El modelo base esta orientado a tareas agenticas de largo horizonte y contexto de 1M tokens; en despliegues con ventanas muy grandes, el consumo de memoria y la latencia de prefill pueden crecer aunque la cache KV sea reducida por la arquitectura hibrida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq` (activos y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` (referenciado dentro del repositorio de Hugging Face)
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado, modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
