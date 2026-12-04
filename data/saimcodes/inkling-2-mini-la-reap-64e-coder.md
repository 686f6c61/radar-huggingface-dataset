# saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder

## Resumen

Inkling-2-Mini-LA-REAP-64E-Coder es un checkpoint podado del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por Muhammad Saim (usuario saimcodes) bajo licencia Apache 2.0. Se trata de una variante especializada en codigo, tool calling y agentes de terminal, obtenida aplicando una tecnica propia denominada Loop-Aware REAP (LA-REAP) que reduce uniformemente los expertos enrutados de 128 a 64 por capa, lo que supone una esparsidad de expertos del 50,0% y deja el modelo en aproximadamente 14,15 mil millones de parametros totales.

El modelo conserva la arquitectura original de tipo transformer con mezcla de expertos (MoE) y mecanismo de bucle (looped transformer), ademas de la compatibilidad con el proyector de vision y con el drafter especulativo DSpark (mtp.safetensors). La poda se acompana de un proceso de curacion ("healing") mediante destilacion KL de router y cross-pass sobre 600 secuencias de calibracion descontaminadas (60% codigo, 20% tool calling, 10% matematicas, 10% UI), con el objetivo de recuperar calidad en el dominio del codigo tras la perdida de expertos.

Su relevancia actual radica en que demuestra que es posible comprimir un MoE multimodal de 128 expertos hasta la mitad manteniendo un rendimiento util en tareas de codigo y tool calling, con cuantizaciones GGUF que caben en GPUs de consumo (a partir de 7,74 GB) y con telemetria de rendimiento publicada sobre una RTX 3060 de 12 GB. No obstante, la propia model card documenta una caida notable del rendimiento general respecto al modelo sin podar, lo que lo convierte en una opcion de nicho para despliegues con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y looped transformer; multimodal (image-text-to-text) |
| Parametros totales | 14.154.512.936 (~14,15B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens (segun telemetria de llama-bench y llama-server) |
| Tipos de cuantizacion | Nativa NVFP4/MXFP8; GGUF: IQ4_XS, LA-Q4_Mix, Q4_K_M, Q8_0; companeros mmproj-F16 y dspark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo companero) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini (commit c9d028302cd0), un transformer multimodal con mezcla de expertos y mecanismo de bucle. La intervencion LA-REAP reduce de forma uniforme los expertos enrutados de 128 a 64 por capa (50,0% de esparsidad), preservando la precision de almacenamiento nativa NVFP4/MXFP8, la compatibilidad del proyector de vision y el drafter especulativo DSpark incluido en mtp.safetensors. El checkpoint resultante tiene 14,15B parametros totales y un tamano de repositorio de 12,3 GB.

El proceso de curacion se realizo en dos fases. Primero, una calibracion con 600 secuencias descontaminadas mediante 13-gramas (201.379 tokens en total, con 0 filas filtradas de evaluacion), compuestas por 60% codigo, 20% tool calling, 10% matematicas y 10% UI. Despues, un "healing" de 80 pasos de destilacion KL de router y cross-pass con el objetivo de evitar sobreajuste, que redujo el CodeKLD de 0,2147 a 0,1879 y el CodePPL de 1,5463 a 1,5017. La model card senala que el LoRA de atencion no encontro ningun submodulo no estandar de Inkling2, por lo que el healing se limito a una epoca de router y cross-pass.

## Capacidades

- Generacion de texto y razonamiento general, con especial enfasis en codigo.
- Generacion y edicion de codigo en tareas tipo HumanEval y MBPP.
- Tool calling y function calling, con soporte de esquema JSON (`json_schema`) y modo no restringido.
- Razonamiento matematico basico (evaluado en GSM8K).
- Capacidades de agente de terminal y multi-step reasoning.
- Vision: procesamiento de imagenes mediante el proyector multimodal (mmproj) y evaluacion con Playwright sobre capturas 1280x800.
- Decodificacion especulativa mediante el drafter DSpark (hasta 56,5% de aceptacion con draft_max_2).
- Modo de esfuerzo de razonamiento configurable ("Thinking effort level", p. ej. effort=0 o effort=0.2).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local para equipos con GPUs de consumo: con la cuantizacion IQ4_XS (7,74 GB) el modelo cabe en una RTX 3060 de 12 GB y ofrece unos 54 tok/s de decodificacion con DSpark, lo que permite autocompletado y edicion de codigo en estaciones de trabajo sin GPU de datacenter.
- Automatizacion de agentes de terminal: el modelo esta calibrado especificamente para tool calling y terminal agents, por lo que puede encadenar comandos y llamadas a herramientas en pipelines de automatizacion de operaciones.
- Integracion en pipelines de CI/CD para revision de codigo: su soporte de salida JSON estructurada (100% en Tool-100 con `json_schema`) facilita la generacion de informes parseables por otras herramientas.
- Agentes de navegacion web con vision: la evaluacion con Playwright muestra 5/5 aciertos con Set-of-Marks a 2,89 s por paso, lo que lo hace util para tareas de automatizacion de UI guiadas por capturas de pantalla.
- Prototipado de asistentes multimodales en entornos con VRAM limitada: la combinacion de mmproj F16 (0,639 GB) y cuantizacion Q4 permite desplegar vision y texto en una sola GPU de 12-16 GB.
- Evaluacion e investigacion sobre poda de MoE: el repositorio inkling-prune y la telemetria publicada permiten reproducir el proceso de poda y curacion para estudiar el compromiso entre esparsidad y calidad.
- Despliegue en entornos air-gapped: al ser Apache 2.0 y estar disponible en GGUF, puede ejecutarse con llama.cpp/Ollama sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

Resultados de la suite completa de codigo y tool calling (harness nativo `/completion`, llama-server b12818):

| Modelo | Tamano | HumanEval-164 (effort=0) | MBPP-100 (effort=0) | Tool-100 libre | Tool-100 json_schema | HumanEval-164 (effort=0.2) | GSM8K-60 (effort=0.2) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unpruned 128E UD-IQ2_XXS | 8,49 GB | 88,4% | 82,0% | 100,0% | 100,0% | 60,4% | — |
| LA-REAP-64E-Coder (LA-Q4_Mix) | 8,86 GB | 57,3% | 38,0% | 71,0% | 100,0% | 58,5% | 33,3% |
| LA-REAP-64E-Coder (IQ4_XS) | 7,74 GB | 61,6% | 46,0% | 75,0% | 100,0% | 55,5% | 25,0% |
| Wave 1 LA-REAP-64E General (IQ4_XS) | 7,74 GB | 18,9% | — | — | — | — | — |

Ablacion de esparsidad (tier-0, sin healing):

| Expertos (esparsidad) | KLD medio | Top-1 agree | WikiText-2 PPL | Code KLD | ARC-Challenge (250) | MMLU-Pro 10-way (200) |
|---|---:|---:|---:|---:|---:|---:|
| 128E (0,0%) | 0,0496 | 98,47% | 9,092 | 0,0034 | 95,2% | 36,5% |
| 96E (25,0%) | 0,4397 | 83,12% | 10,945 | 0,0760 | 93,6% | 15,0% |
| 80E (37,5%) | 0,6503 | 78,83% | 12,726 | 0,1682 | 92,0% | 11,5% |
| 64E (50,0%) | 0,8451 | 74,04% | 15,724 | 0,3189 | 71,6% | 12,5% |

Telemetria en RTX 3060 12 GB + 16 GB RAM con IQ4_XS (7,74 GB):

| Configuracion | Prefill / decodificacion | Aceptacion DSpark | VRAM pico (MiB) | RSS pico (MiB) |
|---|---:|---:|---:|---:|
| llama-bench 4K | 1090,1 pp / 52,2 tg | — | 9243 | 982 |
| llama-bench 16K | 676,8 pp / 47,1 tg | — | 9599 | 1405 |
| llama-bench 32K | 517,5 pp / 43,0 tg | — | 9871 | 1760 |
| llama-bench 64K | 352,5 pp / 36,7 tg | — | 10415 | 2415 |
| llama-server + mmproj + no_draft (16K) | 51,5 tok/s | — | 9763 | 1091 |
| llama-server + mmproj + draft_max_2 (16K) | 54,0 tok/s | 56,5% | 11199 | 1319 |
| llama-server + mmproj + draft_max_3 (16K) | 52,8 tok/s | 48,5% | 11203 | 1322 |
| Playwright 1280x800 Set-of-Marks | 5/5 (100%) a 2,89 s/paso | — | — | — |
| Playwright 1280x800 pixeles crudos | 1/5 (20%) a 15,58 s/paso | — | — | — |

## Requisitos de hardware

- VRAM estimada: 7,74 GB (IQ4_XS), 8,86 GB (LA-Q4_Mix), 9,31 GB (Q4_K_M), 14,81 GB (Q8_0). Sumar 0,639 GB para mmproj F16 y 0,504 GB para el drafter DSpark Q8_0 si se usan vision y decodificacion especulativa.
- GPU recomendadas: RTX 3060 12 GB (verificada con telemetria), GPUs de 12-16 GB para LA-Q4_Mix y Q4_K_M, GPUs de 24 GB para Q8_0.
- Cabe en GPU de consumo: si, desde una RTX 3060 de 12 GB con IQ4_XS; para Q8_0 se necesita una GPU de 24 GB (p. ej. RTX 3090/4090).
- Opciones de despliegue: llama.cpp / llama-server (probado con build b12818), Ollama (formato GGUF), y transformers con safetensors para el checkpoint nativo.
- Latencia y throughput medidos en RTX 3060 12 GB: 51,5 tok/s sin drafter y 54,0 tok/s con draft_max_2 a 16K de contexto; prefill de 1090,1 tok/s a 4K y 352,5 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Inkling-2-Mini-LA-REAP-64E-Coder (IQ4_XS) | ~14,15B totales (MoE 64E) | 64K | 61,6% | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Inkling-2-Mini sin podar (128E, UD-IQ2_XXS) | ~28B aprox. (MoE 128E) | no disponible | 88,4% | Apache 2.0 (heredada) | Hugging Face |
| LA-REAP-64E General Wave 1 (IQ4_XS) | ~14,15B totales (MoE 64E) | no disponible | 18,9% | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- La poda del 50% de expertos provoca una caida significativa del rendimiento general: MMLU-Pro 10-way baja del 36,5% (128E) al 12,5% (64E) y ARC-Challenge del 95,2% al 71,6% en la ablacion tier-0.
- En HumanEval-164 el modelo podado y curado alcanza 61,6% frente al 88,4% del modelo sin podar, y en MBPP-100 cae a 46,0% frente a 82,0%.
- El tool calling libre (sin esquema) baja al 75,0% en IQ4_XS frente al 100,0% del modelo sin podar; con `json_schema` se mantiene en el 100,0%.
- GSM8K-60 con effort=0,2 cae al 25,0% (IQ4_XS), lo que limita su uso en tareas matematicas.
- La especializacion en codigo es intencionada: el modelo esta calibrado con un 60% de secuencias de codigo, lo que puede degradar el rendimiento en otros dominios.
- La curacion se limito a una epoca de router y cross-pass porque el LoRA de atencion no encontro submodulos no estandar de Inkling2; el healing es por tanto parcial.
- En agentes visuales, el modo de pixeles crudos rinde muy mal (1/5 aciertos, 15,58 s por paso) frente a Set-of-Marks (5/5, 2,89 s por paso), por lo que se recomienda este ultimo.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a modelos de este tamano y nivel de compresion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no hay garantia de calidad fuera del ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Modelo con solo 21 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- Repositorio GGUF con vision y DSpark: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Toolkit de poda y reproduccion: https://github.com/saim-x/inkling-prune
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
