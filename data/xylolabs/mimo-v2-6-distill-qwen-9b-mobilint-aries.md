# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES

## Resumen

MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` que prepara el modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (9B de parametros) para ejecutarse sobre el acelerador NPU Mobilint MLA100 (familia ARIES). El autor del paquete es Xylolabs Inc. (concretamente Jiyong Youn), como proyecto comunitario independiente, no afiliado a Mobilint.

El modelo base es un checkpoint de ajuste supervisado (SFT) de Xiaomi MiMo derivado de Qwen3.5-9B y entrenado con datos generados por MiMo para tareas agenticas: programacion, ciberseguridad, automatizacion general y codigo visual. La relevancia de esta publicacion radica en que demuestra que un modelo de 9B con modo de razonamiento puede desplegarse en hardware NPU periferico (PCIe 4.0 x8) con consumo energético bajo (25 W de media) y precision cuantizada W8A16.

El bundle se distribuye cuantizado a W8A16 con el esquema Global8 (8 nucleos NPU), con una fidelidad declarada frente a FP32 de KL 0.0012 sobre WikiText-2 (98,05 % top-1) y KL 0.0024 sobre prompts de chat en ingles y coreano (96,88 % top-1). El repositorio ocupa 10,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag `qwen3_5`, componente `gdn`); modelo base MiMo-V2.6-Distill-Qwen-9B |
| Parametros totales | ~9B |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (esquema Global8, empaquetado `.mxqpack`); pesos en 8 bits, activaciones en 16 bits |
| Idiomas soportados | Ingles, chino, coreano, multilingue |
| Licencia | MIT |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARES/MLA100, generado con aries-open-compiler); el modelo base se distribuye en safetensors para SGLang |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B parte de Qwen3.5-9B y se obtiene mediante ajuste supervisado sobre datos generados por MiMo. El repositorio etiqueta la arquitectura con las claves `qwen3_5` y `gdn`, lo que evidencia una variante de Qwen3.5, pero no se detalla en la informacion disponible la composicion interna completa (capas, atencion, uso de mecanismos hibridos o de estado).

El entrenamiento SFT empleo una mezcla ponderada de 77,4B tokens totales, de los cuales 27,2B son tokens con perdida (loss-bearing). La distribucion por dominio es: codigo 23,2B (29,9 %), ciberseguridad 11,0B (14,2 %), general 22,0B (28,5 %) y visual 21,2B (27,4 %). La model card indica que el checkpoint SFT busca servir como punto de partida para investigacion abierta en RL agentico; no se reporta en la informacion disponible el uso de RLHF o DPO posterior para este checkpoint concreto. El paquete ARIES se genera desde la revision `4ebd504350` del modelo base mediante `aries-open-compiler` (`ce5b43b`).

## Capacidades

- Generacion de texto con modo de razonamiento explicito mediante etiquetas think (el base model admite `enable_thinking: true` y parser de razonamiento `mimo` en SGLang).
- Programacion y tareas de ingenieria de software (SWE Verified, SWE Pro, MiMo Code).
- Ciberseguridad ofensiva y defensiva evaluada en MiMo Cyber (mini).
- Tareas agenticas generales: automatizacion (AutomationBench), terminal (Terminal Bench 2.1), uso de herramientas (Toolathlon-Verified), OfficeQA y JobBench.
- Codigo visual (MiMo Visual Coding (mini)).
- Soporte multilingue declarado en ingles, chino, coreano y multilingue.
- Uso mediante runtime especifico (`aries-rt` v0.2.1 o superior) sobre dispositivo `/dev/aries0`; la plantilla de chat se aplica automaticamente con `--chat`.

## Casos de uso

- Asistentes de programacion sobre NPU periferica: el paquete permite delegar generacion de codigo y tareas de edicion en un MLA100 por PCIe, liberando la GPU principal para otras cargas; el modelo base obtiene 61,1 en SWE Verified y 44,6 en SWE Pro.
- Evaluacion de codigo en pipelines de CI: el modelo puede generar y revisar codigo en modo razonamiento con un pico de consumo de 25 W, adecuado para entornos con restricciones de energia o racks compartidos.
- Agentes de automatizacion de tareas en terminal: con 37,1 en Terminal Bench 2.1 y 35,2 en Toolathlon-Verified, puede encadenar llamadas a herramientas dentro de un bucle agentico controlado por el runtime.
- Analisis basico de seguridad y triaje de alertas: aunque el rendimiento en ciberseguridad sigue siendo modesto (31,3 en MiMo Cyber mini), el modelo sirve como filtro inicial en pipelines de revision automatica.
- Procesamiento documental (OfficeQA, JobBench): con 19,5 y 18,3 respectivamente, es viable como asistente de extraccion y comparacion de documentos en ingles y chino.
- Asistentes multilingues en ingles, chino y coreano: el paquete conserva la calidad de chat con KL 0,0024 frente a FP32 sobre prompts EN+KO, lo que permite usarlo como endpoint local para usuarios de esas tres lenguas.
- Prototipado de investigacion en RL agentico: el checkpoint SFT del base model se publica explicitamente como base para experimentos de RL; el paquete ARIES permite inferencia rapida y de bajo coste durante el bucle de evaluacion.

## Benchmarks y rendimiento

Resultados publicados del modelo base (Xiaomi MiMo) frente a Qwen3.5-9B:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---:|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Los benchmarks marcados como (mini) son conjuntos internos segun la model card.

Metricas del paquete ARIES medidos en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, prefill `M=64` con Global8):

| Metrica | Valor |
|---|---:|
| Cyber | 31,3 |
| Tamano del archivo | 10,08 GB |
| DRAM NPU utilizada | 7,43 GiB |
| WikiText-2 (256 tokens) KL / top-1 | 0,0012 / 98,05 % |
| Chat EN+KO KL / top-1 | 0,0024 / 96,88 % |
| Throughput `tg128` | 7,30 tok/s |
| TTFT@12 | 441,2 ms |
| Consumo medio | 25,00 W |
| Energia por token | 3,424 J/tok |

## Requisitos de hardware

- Unidad NPU: Mobilint MLA100 (familia ARIES) sobre PCIe 4.0 x8; requiere firmware 1.2.8 segun el entorno de medida.
- Memoria del dispositivo: ~7,43 GiB de DRAM NPU ocupada por el bundle W8A16 Global8.
- Memoria del host: 64 GB DDR5 en la configuracion medida; no se especifica minimo.
- CPU: Ryzen 5 9600X en la medida; no se indica requisito minimo.
- Sistema operativo: Ubuntu 26.04.1 LTS en la medida.
- Software: `aries-open-compiler` (`ce5b43b`), `aries-open-runtime` (v0.2.1 o posterior) y `aries-open-driver` (`13c3856`); el dispositivo debe aparecer como `/dev/aries0`.
- Rendimiento esperado: 7,30 tok/s en `tg128`, TTFT de 441,2 ms a 12 tokens de prefill y 3,424 J/tok.
- Despliegue alternativo del modelo base (sin cuantizar): SGLang con soporte Qwen3.5 (`--reasoning-parser mimo`); no se reportan requisitos de VRAM para esta ruta en la informacion disponible.
- No cabe en GPU consumer por la ruta ARIES: el formato `.mxqpack` es especifico de la NPU MLA100. El modelo base si podria ejecutarse en GPUs convencionales mediante SGLang, pero no se documenta aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES (este) | ~9B (W8A16) | no disponible | SWE Pro 44,6; Terminal Bench 2.1 37,1 | MIT | Hugging Face, formato `.mxqpack` para MLA100 |
| MiMo-V2.6-Distill-Qwen-9B (base) | ~9B | no disponible | mismos resultados SFT; FP32/safetensors | MIT | Hugging Face, SGLang |
| Qwen3.5-9B | ~9B | no disponible | SWE Pro 32,0; Terminal Bench 2.1 27,0 | no disponible | Hugging Face |
| MiMo-V2.6-Pro-RL | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado en la model card) |

## Limitaciones y advertencias

- El paquete `.mxqpack` es un formato especifico de Mobilint MLA100 y no se puede cargar en GPUs convencionales; la portabilidad esta limitada al runtime `aries-rt` v0.2.1 o posterior.
- La model card advierte de que, con versiones anteriores de `aries-rt`, `--chat` no aplica la plantilla de chat del modelo, lo que degrada la calidad de las respuestas.
- El proyecto es comunitario e independiente: no esta afiliado, patrocinado ni respaldado por Mobilint Inc.; ARIES y Mobilint son marcas registradas de Mobilint.
- La licencia del paquete es MIT, pero la model card del autor del modelo base declara "Use Restrictions" sin detallar el contenido; conviene revisar el repositorio de XiaomiMiMo antes de usos comerciales.
- El modelo no tiene evaluacion de sesgo publicada; al derivarse de Qwen3.5 con SFT sobre datos generados por MiMo, puede heredar sesgos de ambos.
- Riesgo de alucinacion presente como en cualquier modelo de 9B; en tareas de codigo y ciberseguridad conviene validar las salidas antes de aplicarlas.
- Los benchmarks marcados como (mini) son conjuntos internos de Xiaomi MiMo y no son reproducibles de forma independiente.
- La longitud de contexto no esta declarada en la informacion disponible, por lo que no se debe asumir una ventana concreta en produccion.
- El rendimiento en la NPU es modesto (7,30 tok/s) y puede limitar aplicaciones interactivas en tiempo real; use como backend asincrono o por lotes.
- El ratio de calidad del paquete se midio sobre 256 tokens de WikiText-2 y prompts EN+KO; no hay datos publicados de KL para otros idiomas o tareas de codigo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revision concreta del modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/tree/4ebd5043501b335f24e4968767f3995ab43e60a4
- Repositorio de compilador: https://github.com/XylolabsInc/aries-open-compiler
- Repositorio de runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de la NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- Checkpoint MiMo-V2.6-Pro-RL (citado en la bibliografia): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
