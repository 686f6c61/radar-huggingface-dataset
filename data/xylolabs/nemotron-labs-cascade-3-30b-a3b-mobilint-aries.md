# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES es un paquete de pesos cuantizados del modelo NVIDIA Nemotron-Labs Cascade-3-30B-A3B, un Mixture-of-Experts de 30.000 millones de parametros totales con 3.000 millones activos por token. Lo publica Xylolabs (Jiyong Youn) en formato propietario `.mxqpack` para ejecutarse con el runtime `aries-rt` sobre la NPU Mobilint MLA100 con 16 GiB de memoria.

El modelo base, desarrollado por NVIDIA, esta orientado a coding agentico y razonamiento multi-paso, y se post-entrena desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilacion on-policy multidominio (MOPD). La relevancia de esta variante reside en que empaqueta los pesos en 17,47 GB con una fidelidad respecto al BF16 de KL medio 0,0441 y 91,2 % de coincidencia Top-1, ligeramente mejor que el GGUF `IQ4_NL-mix` de 18,90 GB del mismo modelo base.

Es un proyecto comunitario independiente, no afiliado a Mobilint, Inc., y esta publicado bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (etiqueta `nemotron_h`, arquitectura base de NVIDIA Nemotron 3) |
| Parametros totales | 30B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 para expertos MoE, W8A16O16 (nombre de fichero `w4moe_w8a16o16_global8`); formato propietario `.mxqpack` |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`other`) |
| Formato de pesos | `.mxqpack` (pack para `aries-rt`); existe tambien una version GGUF publicada por el mismo autor |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de tipo `nemotron_h`, con 30B de parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad de un modelo de 30B. El modelo base fue post-entrenado por NVIDIA a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo checkpoint de partida que Nemotron-Cascade 2, y se entreno con Cascade RL y destilacion on-policy multidominio (MOPD) sobre cerca de un millon de entornos y tareas que cubren ingenieria de software, uso de terminal, coding de front-end, ciberseguridad y creacion 3D.

La variante publicada por Xylolabs no altera los pesos semanticos: aplica cuantizacion W4 a los expertos MoE y W8/A16/O16 en el resto, empaquetada en un unico fichero `.mxqpack` de 17,47 GB. El autor reporta una comparacion frente al BF16 sobre WikiText-2, conversacion y texto reservado, con media KL de 0,0441 y Top-1 del 91,2 %, y menciona soporte de modo de razonamiento con etiquetas think (se puede desactivar con `--thought-stub true` si entra en bucle).

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (etiquetas think) activable o desactivable.
- Coding agentico: resolucion de tareas de ingenieria de software, uso de terminal, front-end y ciberseguridad, segun el entrenamiento del modelo base.
- Razonamiento multi-paso y planificacion orientada a agentes.
- Capaz de operar dentro de harnesses de agentes de codigo mediante el prompt de inicio rapido documentado.
- Multilingue: no se detalla la lista de idiomas soportados.
- Vision y audio: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado explicitamente en la ficha.

## Casos de uso

- Asistente de codigo en local sobre NPU: el pack cabe en los 16 GiB de la MLA100 (16.035 MiB) y permite ejecutar un MoE de 30B con 3B activos sin GPU dedicada, usando `aries-rt pack-llm` en modo chat.
- Agentes de codigo en entornos aislados: el modelo base se entreno sobre tareas de terminal y SWE, por lo que encaja en pipelines de resolucion de incidencias y parcheo automatico en entornos controlados.
- Generacion de codigo de front-end: el entrenamiento del base cubre coding de front-end, adecuado para prototipado de componentes a partir de descripciones.
- Tareas de ciberseguridad asistida: el dominio esta incluido en el entrenamiento del base; el paquete permite desplegarlo en equipos con NPU para analisis offline.
- Evaluacion de cuantizacion y deltas de fidelidad: sus metricas KL y Top-1 publicadas frente a BF16 permiten comparar la perdida de calidad de distintos packs y formatos.
- Integracion en el ecosistema Mobilint MLA100: cualquier despliegue que use `aries-open-driver` y `mblt-open-runtime` v0.3.0 o posterior puede consumir el pack directamente.
- Escenarios con presupuesto estricto de memoria: el fichero de 17,47 GB con cuantizacion W4 en expertos y W8/A16/O16 reduce el peaje de memoria frente a pesos BF16.

## Benchmarks y rendimiento

No hay en la informacion disponible una tabla de benchmarks de tareas (MMLU, HumanEval, GSM8K) con resultados numericos comparables; la tabla de resultados del modelo base aparece truncada y sin valores. Si se publican las siguientes metricas de fidelidad de cuantizacion frente al BF16:

| Build | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLA100 `.mxqpack` | 17,47 GB | 0,0540 | 0,0337 | 0,0446 | 0,0441 | 91,2 % |
| IQ4_NL-mix GGUF (Cha0tikdxv, referencia citada) | 18,90 GB | no disponible | no disponible | no disponible | 0,0473 | no disponible |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria: el pack ocupa 16.035 MiB de los 16 GiB de la tarjeta MLA100, es decir, queda un margen minimo de aproximadamente 349 MiB (`1024 - 16.035 + 16.384 = 349 MiB`), por lo que no es desplegable en memoria mas pequena.
- Hardware objetivo: NPU Mobilint MLA100 (tag `aries`, `mla100`, `npu`). No se documenta soporte en GPU NVIDIA o AMD para este `.mxqpack`.
- Software: `aries-open-driver` y `mblt-open-runtime` v0.3.0 o posterior; el paquete se carga con `aries-rt pack-llm`.
- Cabe en GPU de consumo: no aplica a este formato; existe una publicacion GGUF del mismo autor para otros runtimes, sin requisitos detallados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Opciones de despliegue: `aries-rt` sobre MLA100; GGUF alternativo publicado por Xylolabs para runtimes compatibles con GGUF.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar con el GGUF cuantizado del mismo modelo base:

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-Cascade-3-30B-A3B Mobilint-ARIES (`.mxqpack`) | 30B totales / 3B activos | no disponible | Mean KL 0,0441, Top-1 91,2 %, 17,47 GB | OpenMDW-1.1 | Hugging Face, runtime `aries-rt` |
| Cha0tikdxv Nemotron-Cascade-3-30B-A3B GGUF `IQ4_NL-mix` | 30B totales / 3B activos | no disponible | Mean KL 0,0473, 18,90 GB | no disponible en la informacion | Hugging Face |
| Xylolabs Nemotron-Cascade-3-30B-A3B GGUF | 30B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face |

Las comparaciones de rendimiento con Qwen3.6, Qwen3.8, Muse Glimmer-30B o Inkling2 Mini que aparecen en la ficha del modelo base no incluyen valores numericos en la informacion disponible.

## Limitaciones y advertencias

- El pack esta pensado para la NPU MLA100 con `aries-rt`; no se garantiza su uso en GPU ni en otros aceleradores.
- El margen de memoria en la MLA100 es de unos 349 MiB, por lo que no hay holgura para sobrecarga adicional.
- El modo de razonamiento puede entrar en bucles; el autor recomienda `--thought-stub true` para forzar respuestas directas.
- La cuantizacion introduce desviacion respecto al BF16 (Mean KL 0,0441, Top-1 91,2 %); no es un modelo equivalente bit a bit al original.
- Sesgos conocidos, riesgos de alucinacion y limitaciones de idioma: no documentados en la informacion disponible.
- Licencia OpenMDW-1.1: los pesos, la arquitectura y el tokenizador son copyright de NVIDIA Corporation, y la cuantizacion y el empaquetado de Jiyong Youn y Xylolabs Inc.; deben revisarse los terminos del acuerdo y del fichero NOTICE antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- El repositorio se reconstruyo el 2026-12-28 sin cambios en pesos, tamano ni resultados; las descargas anteriores siguen funcionando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Checkpoint base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Version GGUF de Xylolabs: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- GGUF de comparacion (Cha0tikdxv): https://huggingface.co/Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-mobilint-aries/
- Repositorio `mblt-open-suite`: https://github.com/XylolabsInc/mblt-open-suite
- Driver `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Runtime `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de NVIDIA sobre Nemotron Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Resultados detallados de cuantizacion: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES/blob/main/BENCHMARKS.md
