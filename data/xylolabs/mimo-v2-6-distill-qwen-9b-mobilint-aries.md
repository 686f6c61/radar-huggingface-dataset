# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES

## Resumen

Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). El modelo subyacente es un modelo agéntico de 9.000 millones de parametros desarrollado por Xiaomi MiMo mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo, y cubre programacion, tareas agénticas generales, programacion visual y ciberseguridad.

La relevancia de este repositorio concreto reside en que traslada dicho modelo a hardware acelerador especializado (NPU) con cuantizacion W8A16, sin necesidad de GPU. El autor publica metricas de degradacion de calidad frente al checkpoint en FP32 (KL de 0,0012 en WikiText-2 y 0,0024 en chat EN+KO) y de rendimiento en vivo sobre MLA100.

La distribucion se realiza bajo licencia MIT y el repositorio ocupa 10,1 GB. Esta orientado a desarrolladores que despliegan inferencia de texto en dispositivos con NPU ARIES y a investigadores que necesitan un checkpoint agéntico de 9B ejecutable en arquitecturas no-CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (tags del repo: qwen3_5, gdn) |
| Parametros totales | 9B (segun denominacion del modelo) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (esquema Global8, 8 nucleos); fichero `mimo_v26_9b_w8a16o16_global8.mxqpack` |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko), multilingue |
| Licencia | MIT |
| Formato de pesos | `.mxqpack` (bundle Movilint ARIES); modelo base en safetensors en Hugging Face |
| Tamano del repositorio | 10,1 GB |
| Tarea (pipeline) | text-generation |
| Autores | Xiaomi MiMo (modelo base); Xylolabs Inc. (cuantizacion y empaquetado, Jiyong Youn / hletrd) |
| Dependencias de runtime | aries-open-compiler (`ce5b43b`), aries-open-runtime (`>= 2933c50`), aries-open-driver (`13c3856`), `aries-rt` v0.2.1 o superior |

## Arquitectura y entrenamiento

El modelo base, MiMo-V2.6-Distill-Qwen-9B, es un modelo de 9B construido mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo. La informacion disponible no detalla la arquitectura interna mas alla de su herencia de Qwen3.5; los tags del repositorio incluyen `qwen3_5` y `gdn`, pero no se proporciona descripcion tecnica de capas, atencion o innovaciones concretas. El checkpoint SFT se publica como punto de partida para investigacion abierta en aprendizaje por refuerzo para agentes.

La mezcla de datos de SFT abarca 77,4 B de tokens totales, de los cuales 27,2 B son tokens con perdida (loss-bearing). La composicion por dominio es: Code 23,2 B (29,9%), Cyber 11,0 B (14,2%), General 22,0 B (28,5%) y Visual 21,2 B (27,4%). La informacion disponible no menciona uso de RLHF/DPO en este checkpoint SFT. Si se describe un parser de razonamiento (`mimo`) y la opcion `enable_thinking` del chat template para activar el modo de razonamiento.

La version ARIES presentada aqui no modifica la arquitectura: es una cuantizacion W8A16 compilada mediante aries-open-compiler y empaquetada para la NPU MLA100, utilizada mediante aries-rt.

## Capacidades

- Generacion de texto en ingles, chino, coreano y modo multilingue.
- Razonamiento con modo de pensamiento opcional: el chat template admite `enable_thinking` y exponer `reasoning_content` (etiquetas think en la salida).
- Programacion de software: tareas tipo SWE (repositorios, parches) y programacion visual.
- Tareas agénticas generales: ejecucion de terminal, uso de herramientas y flujos de varios pasos (segun benchmarks AutomationBench, Terminal Bench y Toolathlon).
- Seguridad y ciberseguridad: entrenado con un dominio especifico (Cyber) y evaluado en MiMo Cyber (mini).
- Integracion con tool calling mediante chat template y parser de razonamiento en servidores compatibles con OpenAI (documentado con SGLang para el modelo base).
- Modo chat nativo en el runtime ARIES (`aries-rt --chat`) y en servidores tipo OpenAI si se usa el checkpoint original.
- No se menciona soporte de audio ni de vision en sentido estricto; el dominio "Visual" aparece en el entrenamiento del modelo base, pero la informacion disponible no describe capacidades multimodales verificadas en este bundle.

## Casos de uso

- Despliegue en borde con NPU ARIES (MLA100): ejecutar el modelo en servidores o dispositivos con esta NPU usando `aries-rt`, evitando GPU CUDA. El bundle W8A16 ocupa 7,43 GiB de DRAM de NPU y ofrece 7,30 tok/s con 25 W.
- Asistentes de programacion integrados en IDE o CI/CD: el modelo base esta afinado en tareas SWE y de terminal, por lo que puede generar parches y ejecutar agentes de codigo en pipelines automatizados.
- Automatizacion de operaciones de terminal y scripting: casos como ejecutar comandos y comprobar resultados se apoyan en resultados relativamente altos en Terminal Bench 2.1 (37,1) frente a Qwen3.5-9B (27,0).
- Flujos agénticos con uso de herramientas (tool calling): el checkpoint base expone `enable_thinking` y parser `mimo`, y se evalua en Toolathlon-Verified (35,2), por lo que es adecuado para orquestadores que requieren llamadas estructuradas a herramientas.
- Agentes de ciberseguridad y analisis defensivo/ofensivo controlado: entrenado con 11 B de tokens en dominio Cyber y evaluado en MiMo Cyber (mini) con 31,3 frente a 5,7 del base; util para tareas de analisis de codigo y deteccion de vulnerabilidades.
- Automatizacion de tareas de oficina y ofimatica: resultados en OfficeQA (19,5) y JobBench (18,3) indican que puede encarar consultas y flujos de trabajo administrativos.
- Inferencia soberana o en regiones con restricciones de hardware: al ser un bundle offline con licencia MIT, permite desplegar un modelo de 9B agéntico sin dependencia de API en la nube y con requisitos de energia bajos (25 W medidos).

## Benchmarks y rendimiento

El repositorio publica metricas del bundle cuantizado frente al modelo en FP32 (evaluacion en WikiText-2 de 256 tokens y prompts de chat EN+KO) y datos de rendimiento en vivo sobre MLA100:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8, 8 nucleos) |
| Tamano del fichero | 10,08 GB |
| DRAM de NPU | 7,43 GiB |
| Calidad WikiText-2 | KL 0,0012 (98,05% top-1) |
| Calidad chat EN+KO | KL 0,0024 (96,88% top-1) |
| Throughput `tg128` | 7,30 tok/s |
| TTFT@12 | 441,2 ms |
| Consumo | 25,00 W |
| Eficiencia | 3,424 J/tok |
| Entorno de medida | MLA100 PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, prefill batcheado M=64 |

Resultados del modelo base SFT publicados en el informe tecnico de MiMo-V2.6 (avg@3 o avg@1 segun el caso):

| Dominio | Benchmark | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
| --- | --- | ---: | ---: |
| Code | SWE Verified (avg@3) | 60,0 | 61,1 |
| Code | SWE Pro (avg@3) | 32,0 | 44,6 |
| Code | MiMo Code (mini) (avg@3) | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) (avg@3) | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 (avg@1) | 5,0 | 30,3 |
| General | Terminal Bench 2.1 (avg@1) | 27,0 | 37,1 |
| General | Toolathlon-Verified (avg@1) | 25,9 | 35,2 |
| General | OfficeQA (avg@1) | 9,0 | 19,5 |
| General | JobBench (avg@1) | 2,6 | 18,3 |
| General | MiMo General (mini) (avg@1) | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) (avg@1) | 61,7 | 64,0 |

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES MLA100. Consumo de DRAM de NPU medido: 7,43 GiB para el bundle W8A16 Global8.
- No es un bundle CUDA: la ejecucion requiere `aries-open-driver`, `aries-open-runtime` (`v0.2.1` o superior) y `aries-rt` sobre `/dev/aries0`. La GPU no es un requisito para esta variante; para el modelo base en safetensors se puede usar SGLang con una GPU, aunque la informacion disponible no detalla requisitos de VRAM.
- Consumo y eficiencia medidos en MLA100: 25 W y 3,424 J/tok; no se ha publicado un perfil de latencia para GPUs consumer.
- Opciones de despliegue: `aries-rt` (binario de runtime) con `aries-rt pack-llm ... --chat`; para el modelo base, SGLang con soporte Qwen3.5 y parser `mimo` (`sglang serve --model-path ... --reasoning-parser mimo`).
- Descarga: `hf download Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES --local-dir mimo-v26-9b-aries`.
- Throughput y latencia medidos: 7,30 tok/s (`tg128`), TTFT@12 de 441,2 ms.
- El bundle no cabe en GPUs consumer con menos de ~8 GB de memoria si se intenta portar (no se documenta portabilidad); no se dispone de estimaciones para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES (este bundle) | 9B | No disponible | W8A16, KL Wiki 0,0012; 7,30 tok/s en MLA100 | MIT | Hugging Face (formato `.mxqpack`) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base SFT) | 9B | No disponible | SWE Verified 61,1; Terminal Bench 37,1 | No detallada en la informacion disponible | Hugging Face (safetensors) |
| Qwen3.5-9B | 9B | No disponible | SWE Verified 60,0; Terminal Bench 27,0 | No detallada en la informacion disponible | Hugging Face |

No se dispone de datos para otras alternativas agénticas de 9B (formato NPU, licencia y contexto no documentados en la informacion proporcionada).

## Limitaciones y advertencias

- Rendimiento en NPU limitado: 7,30 tok/s en MLA100 es siginificativamente menor que el throughput tipico de GPUs modernas; evaluar si el caso de uso exige baja latencia.
- Requiere hardware y firmware concretos: MLA100, firmware 1.2.8, aries-rt >= 0.2.1, aries-open-driver y aries-open-runtime; las versiones antiguas de aries-rt no aplican el chat template (`--chat`) correctamente.
- Solo se documenta el bundle W8A16 Global8; no se han publicado existencias de otras cuantizaciones (4 bits, etc.) ni metricas de portabilidad a CUDA.
- Calidad cuantizada verificada con top-1 del 98,05% (WikiText-2) y 96,88% (chat EN+KO): puede haber degradacion acumulada en tareas agénticas largas no evaluadas en el bundle.
- Idiomas certificados limitados a EN, ZH y KO; no se garantiza calidad en castellano, aunque el tag `multilingual` esta presente.
- Riesgo de alucinacion propio de modelos de 9B y de tareas agénticas con uso de herramientas; conviene validar acciones antes de ejecutarlas.
- La model card especifica varios benchmarks internos (marcados con `†`), por lo que no son comparables fuera del informe tecnico de MiMo.
- Licencia MIT, pero el proyecto es una iniciativa comunitaria independiente no afiliada, avalada ni esponsorizada por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc. y existen obligaciones de identificacion de marca al distribuir.
- No se dispone de informacion sobre datos de entrenamiento mas alla del desglose de tokens por dominio: no se documentan sesgos, filtros ni politicas de datos.
- Contexto maximo no disponible: no se puede asumir una ventana concreta para produccion sin verificarla antes.

## Enlaces

- Repositorio Hugging Face (bundle): https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- aries-open-compiler: https://github.com/XylolabsInc/aries-open-compiler
- aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- tensix-bfp-gptq (assets del repo): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros del repositorio (BENCHMARKS.md, MANIFEST, LICENSE, NOTICE): incluidos en la raiz del repositorio de Hugging Face
- Documentacion de SGLang para el modelo base: https://docs.sglang.io/get_started/install.html
- Informe tecnico de MiMo-V2.6 (referenciado en la model card; enlace no disponible)
