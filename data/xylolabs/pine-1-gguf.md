# Xylolabs/Pine-1-GGUF

## Resumen

Pine-1-GGUF es la version cuantizada en formato GGUF de Pine-1, un modelo multimodal de tipo Mixture-of-Experts desarrollado por Xylolabs a partir de Qwen4-35B-A3B. El modelo esta orientado a razonamiento, generacion de codigo y coreano, admite entrada de imagenes y texto (pipeline image-text-to-text) y declara una ventana de contexto de 1 millon de tokens. El repositorio GGUF esta preparado para ejecutarse con llama.cpp e incluye la cabeza MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo MoE de gran tamano (56.376.690.560 parametros totales segun los metadatos del Hub) en configuraciones de consumo, con cuantizaciones Q4_K_M de 35,72 GB y un requisito estimado de VRAM de unos 24,2 GB usando `--lazy-mode auto`, que lee desde disco una tabla n-gram de 20B de parametros bajo demanda. La licencia Apache-2.0 y la compatibilidad con endpoints OpenAI facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B; head MTP nativa; multimodal imagen-texto |
| Parametros totales | 56.376.690.560 (metadatos del Hub; la model card describe el modelo base como 35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | Q4_K_M (35,72 GB), Q8_0 en 2 partes (59,99 GB); mmproj en Q8_0 (0,61 GB) y BF16 (0,90 GB); MTP head en Q4_K_M (1,27 GB), Q8_0 (2,01 GB) y BF16 (3,76 GB); fichero imatrix (0,39 GB) |
| Idiomas soportados | no disponible (la model card menciona coreano e ingles en benchmarks) |
| Licencia | Apache-2.0, Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc. |
| Formato de pesos | GGUF (safetensors disponible en el modelo base Xylolabs/Pine-1) |

## Arquitectura y entrenamiento

Pine-1 es un modelo MoE entrenado por Xylolabs a partir de Qwen4-35B-A3B, orientado a razonamiento, codigo y coreano. La model card indica que el modelo lee imagenes, dispone de una ventana de contexto de 1M de tokens y una head MTP nativa. En los GGUF la head MTP se distribuye tambien como fichero independiente (`mtp-Pine-1-*.gguf`) para decodificacion especulativa en llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`).

No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO. La cabecera del repositorio incluye un fichero `imatrix-Pine-1.gguf` (0,39 GB) para generar otras cuantizaciones, lo que sugiere un proceso de cuantizacion con calibracion basada en importancia. La model card menciona una tabla n-gram de 20B que se lee de disco bajo demanda con `--lazy-mode auto`, una innovacion orientada a reducir la huella de VRAM en inferencia local.

## Capacidades

- Generacion de texto y razonamiento con niveles configurables de esfuerzo: `reasoning_effort` en `low`, `high`, `xhigh` y `none` (sin etiquetas think activas).
- Generacion y asistencia de codigo, evaluada en LiveCodeBench v6 y HumanEval+.
- Razonamiento matematico y cientifico (AIME, MATH-500, GPQA, HLE).
- Comprension visual: entrada de imagenes y texto (pipeline image-text-to-text; requiere el fichero `mmproj`).
- Multilingue, con fuerte especializacion en coreano (CLIcK, KMMLU-Pro, KoBALT, HAE-RAE, CSAT) y supresion de mezcla de idiomas segun la model card.
- Tool calling y function calling (BFCL, AutomationBench).
- Decodificacion especulativa mediante head MTP nativa.
- Compatibilidad con la API de endpoints tipo OpenAI a traves de llama-server (`/v1/chat/completions`).
- Modo conversacional e integracion con agentes de codigo.

## Casos de uso

- Atencion al cliente automatizada: con 1M de tokens de contexto puede mantener conversaciones multi-turno largas y consultar historiales extensos sin truncar, usando `reasoning_effort` bajo para respuestas rapidas y alto para casos complejos.
- Asistente de codigo en local: su rendimiento en HumanEval+ (91,8 %) y LiveCodeBench v6 (58,9 %) permite integrarlo en editores y pipelines de CI/CD con llama-server y la API compatible con OpenAI.
- Procesamiento de documentos con imagenes: combinando el fichero `mmproj` con el modelo principal en llama.cpp, puede extraer informacion de capturas, formularios o graficos para tareas de extraccion estructurada.
- Agentes de automatizacion: con BFCL (80,6 %) y AutomationBench (41,7 % en 1.0, 53,3 % en 1.5) puede actuar como agente con uso de herramientas en flujos multi-paso, aunque por debajo de Qwen4 en AutomationBench 1.5.
- Aplicaciones en coreano: el modelo esta optimizado para evitar mezcla de idiomas (0 respuestas con caracteres chinos frente a 151 de Qwen4 en 200 prompts coreanos) y obtiene 82,2 en CLIcK y 71,4 en KMMLU-Pro, adecuado para productos dirigidos al mercado coreano.
- Tutor o asistente educativo: sus resultados en MATH-500 (84,3 %), GPQA (84,6 %) y CSAT 2027 (315,5/352,5) lo hacen util para resolucion guiada de problemas con modo de razonamiento.
- Inferencia local en estaciones de trabajo: el build Q4_K_M (35,72 GB, ~24,2 GB de VRAM con `--lazy-mode auto`) permite desplegarlo en una unica GPU consumer de gama alta o en dos GPUs con menos memoria repartiendo la carga.
- Decodificacion especulativa en produccion: la head MTP incluida puede reducir latencia en generacion larga activando `--spec-type draft-mtp`.

## Benchmarks y rendimiento

Los resultados siguientes corresponden a Pine-1 en BF16 (no a los ficheros GGUF), en modo greedy y con MTP desactivado, segun la model card:

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar 4.5 | Mi:dm 3.0 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|
| AIME 26 / GPQA | 85,6 / 84,6 | 93,3 / 85,1 | 90,0 / 86,9 | 93,3 / 80,3 | 73,3 / 78,3 | 60,0 / 61,1 |
| MATH-500 / HLE | 84,3 / 16,8 | 81,0 / 17,8 | 79,0 / 31,2 | 88,2 / 14,0 | 86,8 / 11,4 | 86,4 / 11,0 |
| MMLU-Pro / SuperGPQA | 82,6 / 61,8 | 84,6 / 66,5 | 82,7 / 59,8 | 80,4 / 59,8 | 79,2 / 53,4 | 74,8 / 49,7 |
| LCB v6 / HumanEval+ | 58,9 / 91,8 | 56,6 / 91,8 | 71,4 / 94,5 | 55,4 / 95,1 | 59,4 / 89,6 | 41,7 / 90,2 |
| IFEval EN / IFBench | 88,4 / 47,7 | 89,6 / 45,9 | 96,3 / 86,9 | 86,7 / 81,1 | 74,8 / 48,0 | 83,7 / 48,0 |
| CLIcK / KMMLU-Pro | 82,2 / 71,4 | 82,7 / 72,2 | 90,8 / 75,6 | 84,9 / 72,5 | 81,0 / 68,0 | 74,2 / 61,4 |
| KoBALT / HAE-RAE | 60,1 / 69,0 | 60,1 / 66,6 | 65,4 / 68,2 | 58,9 / 71,5 | 48,9 / 62,3 | 36,1 / - |
| AutomationBench 1.0 / BFCL | 41,7 / 80,6 | 46,7 / 77,8 | 13,3 / 75,4 | 1,7 / 65,1 | - / 78,6 | - / 80,6 |
| AutomationBench 1.5 / MMMU-Pro | 53,3 / 69,7 | 82,2 / 72,3 | - | - | - | - |

La model card aclara que, con limites equivalentes, Pine-1 supera a Qwen4 por 3 puntos en MATH-500 y queda por debajo en AIME, HMMT, SuperGPQA, MMMU-Pro y AutomationBench; el resto, incluido CSAT, queda dentro de 4 puntos. Solar 4.5 va por delante en IFBench y LiveCodeBench. CSAT 2027 (preguntas de texto, sobre 352,5): Solar 327,7, Pine-1 315,5, Qwen4 304,4, Mi:dm 303,7, EXAONE 263,5, Kanana 217,8.

Calidad de las cuantizaciones GGUF respecto a Pine-1 BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 59,99 GB | 0,01012 | 95,79 % | 0,00496 | 0,01051 | 0,00853 | 7/7 |
| Q4_K_M | 35,72 GB | 0,01628 | 94,63 % | 0,00833 | 0,02200 | 0,01554 | 7/7 |

Respuestas finales con caracteres chinos en 200 prompts cotidianos en coreano: Q8_0 = 0, Q4_K_M = 1, Pine-1 BF16 = 0, Solar Mini 4.5 = 0, Kanana-2 Think = 0, Mi:dm K 3.0 Pro = 3, Qwen4-35B-A3B = 151.

## Requisitos de hardware

- VRAM estimada con `--lazy-mode auto`: ~24,2 GB para Q4_K_M (35,72 GB en disco) y ~38,5 GB para Q8_0 (59,99 GB en disco).
- Se recomienda almacenamiento NVMe rapido, ya que la tabla n-gram de 20B se lee desde disco bajo demanda en modo lazy.
- El build Q4_K_M cabe en una unica GPU consumer de gama alta (24 GB), aunque con margen ajustado; para Q8_0 hacen falta GPUs de datacenter como A100 80 GB o H100 80 GB, o reparto entre varias GPUs.
- Despliegue: llama.cpp mediante `llama-server -hf Xylolabs/Pine-1-GGUF:Q4_K_M --jinja --port 8080`; compatible con la API OpenAI de chat completions. La model card menciona Ollama 0.40.25 (no acepta `xhigh` en `reasoning_effort`).
- Para multimodalidad hay que cargar aparte el fichero `mmproj-Pine-1-Q8_0.gguf` (0,61 GB) o `mmproj-Pine-1-BF16.gguf` (0,90 GB).
- Decodificacion especulativa opcional: `--spec-type draft-mtp --spec-draft-n-max 3` con la head MTP en Q4_K_M (1,27 GB), Q8_0 (2,01 GB) o BF16 (3,76 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: temperatura 0,6 y top-p 0,95 con razonamiento activo; temperatura 0,7 y top-p 0,80 con razonamiento desactivado (`reasoning_effort: none`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (MMLU-Pro / GPQA) | Codigo (LCB v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pine-1 (este repo, GGUF) | 56,376 B totales (base descrito como 35B-A3B) | 1M (modelo base) | 82,6 / 84,6 | 58,9 | Apache-2.0 | GGUF en Hugging Face; safetensors en Xylolabs/Pine-1 |
| Qwen4-35B-A3B | 35B-A3B (MoE) | no disponible | 84,6 / 85,1 | 56,6 | no disponible | modelo base en Qwen/Qwen4-35B-A3B |
| Solar 4.5 / Solar Mini 4.5 | no disponible | no disponible | 82,7 / 86,9 | 71,4 | no disponible | mencionado en benchmarks |
| Mi:dm K 3.0 Pro | no disponible | no disponible | 80,4 / 80,3 | 55,4 | no disponible | mencionado en benchmarks |
| EXAONE-4.5 | no disponible | no disponible | 79,2 / 78,3 | 59,4 | no disponible | mencionado en benchmarks |
| Kanana-2 Think | no disponible | no disponible | 74,8 / 61,1 | 41,7 | no disponible | mencionado en benchmarks |

Pine-1 destaca sobre Qwen4 en MATH-500 y en reduccion de mezcla de idiomas en coreano (0 frente a 151 respuestas con caracteres chinos), y queda por debajo en AutomationBench 1.5 y MMMU-Pro. En parametros y contexto no se dispone de datos comparables para el resto de modelos citados.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a Pine-1 en BF16, no a los GGUF; la model card advierte explicitamente de ello.
- La cuantizacion Q4_K_M introduce degradacion medible: Mean KL 0,01554 y Top-1 94,63 % frente a 0,00853 y 95,79 % en Q8_0; puede afectar a tareas sensibles a precision.
- Los parametros totales del Hub (56.376.690.560) no coinciden con la descripcion de la model card (35B-A3B); conviene verificar el reparto real de parametros activos antes de planificar capacidad.
- Rendimiento inferior a Qwen4 en AIME, HMMT, SuperGPQA, MMMU-Pro y AutomationBench 1.5; inferior a Solar 4.5 en IFBench y LiveCodeBench.
- La informacion disponible no detalla sesgos conocidos ni riesgo de alucinacion; el modo sin razonamiento (`reasoning_effort: none`) puede aumentar la probabilidad de errores en tareas complejas.
- La composicion del dataset y los idiomas oficialmente soportados no estan disponibles; la evaluacion se centra en coreano e ingles.
- El despliegue con `--lazy-mode auto` depende de lectura desde disco de una tabla de 20B, lo que puede penalizar latencia si el almacenamiento no es rapido.
- Ollama 0.40.25 no acepta el valor `xhigh` en `reasoning_effort`.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; debe conservarse el aviso de Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Pine-1-GGUF
- Modelo base en BF16: https://huggingface.co/Xylolabs/Pine-1
- Modelo origen Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks completos (15 modelos): https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Web de Xylolabs: https://xylolabs.com/en/
- Imagenes de benchmarks: https://huggingface.co/Xylolabs/Pine-1/resolve/main/assets/pine-1-benchmarks.png
- Grafica de mezcla de idiomas: https://huggingface.co/Xylolabs/Pine-1/resolve/main/assets/language-mixing.png
- Precisión por cuantizacion (Mean KL): https://huggingface.co/Xylolabs/Pine-1-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Precisión por cuantizacion (Top-1): https://huggingface.co/Xylolabs/Pine-1-GGUF/resolve/main/accuracy-top1-dark.png
- Ilustracion del modelo: https://huggingface.co/Xylolabs/Pine-1/resolve/main/assets/pine-1-hero.png
