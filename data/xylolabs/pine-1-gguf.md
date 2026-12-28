# Xylolabs/Pine-1-GGUF

## Resumen

Pine-1-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Pine-1, desarrollado por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) de 35B de parametros totales con 3B activos (nomenclatura 35B-A3B), derivado del Qwen4-35B-A3B de Qwen mediante entrenamiento adicional orientado a razonamiento, codigo y coreano. Lee imagenes, dispone de 1M tokens de contexto y una cabeza MTP (multi-token prediction) nativa pensada para decodificacion especulativa en llama.cpp.

La relevancia de esta release reside en que expone la capacidad multimodal del modelo base en un formato ejecutable con llama.cpp y Ollama, con cuantizaciones calibradas via imatrix y evaluadas frente al BF16 original con metricas de divergencia KL. El repo acumula 6138 descargas desde su publicacion el 19 de diciembre de 2026, con un tamano total de 104.7 GB y pesos completos de 56.376.690.560 parametros con los metadatos del Hub.

El modelo esta orientado a cargas de trabajo de agentes, function calling, razonamiento matematico y procesamiento de imagenes, con especial enfasis en el idioma coreano y control de mezcla linguistica en respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), nomenclatura 35B-A3B, con cabeza MTP nativa; proyector de vision para entrada de imagen |
| Parametros totales | 35B segun la model card; 56.376.690.560 en metadatos de pesos completos del Hub (incluye proyector y cabeza MTP) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens en el modelo base; 256K practicos en perfiles de 32 GB y 48 GB+ segun la tabla de hardware de la card |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q8_0/BF16 para proyector de vision, Q4_K_M/Q8_0/BF16 para cabeza MTP |
| Idiomas soportados | Coreano e ingles documentados en benchmarks; multilingue segun el modelo base (no detallado) |
| Licencia | Apache-2.0 (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.) |
| Formato de pesos | GGUF para llama.cpp (archivos mmproj y mtp separados) |

## Arquitectura y entrenamiento

Pine-1 parte del modelo Qwen4-35B-A3B de Qwen y se reentrena desde ahi para tareas de razonamiento, generacion de codigo y coreano. La arquitectura es MoE con 35B parametros totales y 3B activos por token, lo que permite mantener un coste de inferencia bajo pese al tamano del modelo completo. Incluye un proyector multimodal para entrada de imagenes (pipeline image-text-to-text) y una cabeza MTP nativa que llama.cpp puede usar para decodificacion especulativa con el flag `--spec-type draft-mtp --spec-draft-n-max 3`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si documenta una innovacion practica: el control de mezcla linguistica en respuestas coreanas, evaluada con un test de 200 prompts cotidianos en el que Pine-1 y sus cuantizaciones Q8_0 y Q4_K_M producen cero respuestas con caracteres chinos o japoneses, frente a 151 del Qwen4-35B-A3B original y 3 del Mi:dm K 3.0 Pro. Este es un punto diferenciador relevante para despliegues en produccion en coreano.

Las cuantizaciones GGUF se calibran con un archivo `imatrix-Pine-1.gguf` de 0.39 GB y se validan contra el BF16 con metricas de divergencia KL sobre WikiText-2 y datos held-out, ademas de agreement top-1. La Q8_0 (59.99 GB) alcanza un mean KL de 0.00854 y la Q4_K_M (35.72 GB) de 0.01534.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con modo thinking configurablevia `reasoning_effort` en tres niveles (low, high, xhigh) y modo de thinking desactivado (none).
- Generacion y depuracion de codigo (LiveCodeBench v6, HumanEval+, IFBench).
- Matematicas competitivas y de nivel universitario (AIME 2026, MATH-500).
- Razonamiento visual: lectura de imagenes y comprension multimodal image-text-to-text (MMMU-Pro).
- Function calling y tool calling (BFCL v4).
- Agentic workflows y automatizacion de tareas multi-paso (AutomationBench 1.0 y 1.5).
- Seguimiento de instrucciones complejas (IFEval, IFBench).
- Capacidad multilingue con soporte destacado de coreano (CLIcK, KMMLU-Pro, KoBALT-700, HAE-RAE 1.1) y evaluacion especifica con examenes CSAT 2027.
- Decodificacion especulativa via cabeza MTP nativa en llama.cpp.

## Casos de uso

- Atencion al cliente automatizada en coreano: el modelo gestiona conversaciones multi-turno con hasta 256K tokens de contexto en cuantizaciones Q4_K_M/Q8_0 y no mezcla caracteres chinos o japoneses en las respuestas, un problema frecuente en modelos base bilingues coreano-ingles.
- Agentes de automatizacion de tareas: con BFCL v4 en 80.6 y AutomationBench 1.5 en 53.3, se puede integrar en pipelines que encadenan llamadas a APIs externas y razonamiento multi-paso.
- Asistencia de programacion en IDE: soporta tool calling y puede integrarse en extensiones tipo Copilot que ejecuten comandos y editen archivos, con calidad de codigo medida en HumanEval+ 91.8 y LiveCodeBench v6 58.9.
- Procesamiento documental con imagenes: el proyector multimodal permite extraer contenido de capturas, facturas y formularios escaneados via pipeline image-text-to-text.
- Tutorizacion y resolucion de problemas matematicos: los resultados en MATH-500 (84.3) y AIME 2026 (85.6) permiten usarlo como asistente paso a paso, con el modo thinking activado para problemas de mayor complejidad.
- Analisis de imagenes medicas o tecnicas con texto asociado: el soporte de MMMU-Pro (69.7) hace viable tareas de descripcion detallada y respuesta a preguntas visuales en onboarding interno.
- Evaluacion educativa en coreano: la puntuacion de 315.5 sobre 352.5 en CSAT 2027 y su rendimiento en KMMLU-Pro (71.4) permiten construir bancos de preguntas y asistentes de estudio en ese idioma.
- Servicios de inferencia en produccion con llama.cpp: la disponibilidad de GGUF Q4_K_M (35.72 GB) y Q8_0 (59.99 GB) junto con los archivos mtp independientes permite desplegar en un solo servidor comercial sin GPU de clase H100.

## Benchmarks y rendimiento

Resultados del BF16 sobre el modelo original, no de los archivos GGUF (porcentaje, mayor es mejor):

| Benchmark | Pine-1 | Qwen4-35B-A3B | Solar Mini 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2026 | 85.6 | 93.3 | 90.0 | 93.3 | **96.7** | 73.3 | 60.0 |
| GPQA Diamond | 84.6 | 85.1 | **86.9** | 80.3 | 79.8 | 78.3 | 61.1 |
| MATH-500 | 84.3 | 81.0 | 79.0 | 88.2 | **91.2** | 86.8 | 86.4 |
| HLE, texto | 16.8 | 17.8 | **31.2†** | 14.0† | 13.2 | 11.4 | 11.0 |
| MMLU-Pro | 82.6 | **84.6** | 82.7 | 80.4 | 80.1 | 79.2 | 74.8 |
| SuperGPQA | 61.8 | **66.5** | 59.8 | 59.8 | 58.2 | 53.4 | 49.7 |
| LiveCodeBench v6 | 58.9 | 56.6 | **71.4** | 55.4† | 57.7 | 59.4 | 41.7 |
| HumanEval+ | 91.8 | 91.8 | 94.5 | **95.1** | 91.5 | 89.6 | 90.2 |
| IFEval | 88.4 | 89.6 | **96.3** | 86.7 | 93.8 | 74.8 | 83.7 |
| IFBench | 47.7 | 45.9 | **86.9** | 81.1 | 77.3 | 48.0 | 48.0 |
| BFCL v4 | 80.6 | 77.8 | 75.4† | 65.1† | **82.1** | 78.6 | 80.6 |
| AutomationBench 1.0 | 41.7 | **46.7** | 13.3 | 1.7 | 10.0 | - | - |
| AutomationBench 1.5 | 53.3 | **82.2** | - | - | - | - | - |
| MMMU-Pro | 69.7 | **72.3** | - | - | - | - | - |
| CLIcK | 82.2 | 82.7 | **90.8** | 84.9 | 83.1 | 81.0 | 74.2 |
| KMMLU-Pro | 71.4 | 72.2 | **75.6** | 72.5 | 72.5 | 68.0 | 61.4 |
| KoBALT-700 | 60.1 | 60.1 | **65.4** | 58.9 | 53.0 | 48.9 | 36.1 |
| HAE-RAE 1.1 | 69.0 | 66.6 | 68.2 | **71.5** | 65.2 | 62.3 | - |
| 2027 CSAT (de 352.5) | 315.5 | 304.4 | **327.7** | 303.7 | 304.1 | 263.5 | 217.8 |

Comparativa de cuantizaciones GGUF contra BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Mean KL |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 59.99 GB | 0.01012 | 95.79% | 0.00498 | 0.01051 | 0.00854 |
| Xylolabs Q4_K_M | 35.72 GB | 0.01628 | 94.63% | 0.00774 | 0.02200 | 0.01534 |

Test de mezcla linguistica (respuestas con caracteres chinos o japoneses en 200 prompts cotidianos en coreano, menor es mejor):

| Q8_0 | Q4_K_M | Pine-1 BF16 | Solar Mini 4.5 | Kanana-2 Think | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 3 | 151 |

La model card indica expresamente que Pine-1 va por detras de Qwen4 en AIME, SuperGPQA y AutomationBench, y que Solar Mini 4.5 lidera en 9 de las 19 filas; Pine-1 no lidera en ninguna.

## Requisitos de hardware

- VRAM para Q4_K_M: 35.72 GB de pesos, perfil de 32 GB con contexto de hasta 256K segun la tabla de la card (contando KV cache, proyector de vision y 1 GB de buffers; la tabla n-gram de 11.6 a 21.8 GB no se cuenta porque llama.cpp la lee de disco).
- VRAM para Q8_0: 59.99 GB de pesos, perfil recomendado de 48 GB en adelante con contexto de 256K.
- Archivos auxiliares: `mmproj-Pine-1-Q8_0.gguf` (0.61 GB) o BF16 (0.90 GB) para procesar imagenes; `mtp-Pine-1-Q4_K_M.gguf` (1.27 GB), Q8_0 (2.01 GB) o BF16 (3.76 GB) para decodificacion especulativa.
- No cabe en GPU de consumo de 24 GB con cuantizaciones tan grandes; solo es viable con cuantizaciones mas agresivas no publicadas por Xylolabs en esta card, o con offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/Pine-1-GGUF:Q4_K_M --jinja --port 8080 --alias Pine-1`), Ollama y el Model Zoo de Xylolabs. Ollama 0.40.25 no acepta `reasoning_effort: xhigh`.
- Decodificacion especulativa: `--spec-type draft-mtp --spec-draft-n-max 3`.
- Throughput y latencia concretos: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Pine-1-GGUF | 35B (56.4B con proyector y MTP) | 3B | 1M base / 256K practicos | Apache-2.0 | Hugging Face, llama.cpp, Ollama | Multimodal (imagen+texto), cabeza MTP nativa |
| Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | Hugging Face | Modelo base; supera a Pine-1 en AIME, SuperGPQA y AutomationBench pero mezcla mucho caracteres chinos o japoneses en coreano (151/200) |
| Solar Mini 4.5 | no disponible | no disponible | no disponible | no disponible | no disponible en esta informacion | Lidera 9 de 19 benchmarks frente a Pine-1 |
| Mi:dm K 3.0 Pro | no disponible | no disponible | no disponible | no disponible | no disponible en esta informacion | Mejor HAE-RAE (71.5) y HumanEval+ (95.1) |
| Raon-1 | no disponible | no disponible | no disponible | no disponible | no disponible en esta informacion | Lidera AIME 2026 (96.7) y BFCL v4 (82.1) |

La comparativa directa con modelos cerrados de la misma categoria (Llama, Claude, Gemini) no esta en la informacion disponible; la card solo compara con los seis modelos coreanos y Qwen4.

## Limitaciones y advertencias

- En benchmarks cuantitativos Pine-1 no supera a ninguno de los modelos comparados en la card: va por detras de Qwen4 en AIME, SuperGPQA y AutomationBench, y Solar Mini 4.5 lidera 9 de las 19 filas.
- El fallo de mezcla linguistica en las cuantizaciones es no nulo: Q4_K_M muestra 1 respuesta con caracteres chinos o japoneses en 200 prompts coreanos, frente a 0 en Q8_0 y BF16.
- Riesgo de alucinacion no cuantificado especificamente; HLE texto de 16.8 sugiere techo bajo en conocimiento factual de dominio experto frente a otros modelos.
- El contexto efectivo en produccion se ve limitado a 256K por la tabla de hardware de la card, muy por debajo del 1M del modelo base.
- La cabecera del repo no detalla idiomas soportados; la card solo evalua coreano e ingles, y no hay informacion sobre calidad en castellano u otras lenguas.
- En Ollama 0.40.25 el valor `reasoning_effort: xhigh` no es aceptado, lo que puede degradar la calidad en tareas de razonamiento profundo en ese cliente.
- El repo pesa 104.7 GB; desplegar Q8_0 exige 60 GB de VRAM solo para pesos mas KV cache y proyector, fuera del alcance de GPUs de consumo.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero la model card no documenta terminos especificos de atribucion o marca.
- El modelo se describe como derivado de Qwen4-35B-A3B; el cumplimiento de la licencia del modelo base no queda detallada en la informacion disponible, conviene verificarla antes de uso comercial.
- No hay datos de latencia, throughput, ni evaluaciones de seguridad, sesgos o robustez en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-GGUF
- Modelo base en HF: https://huggingface.co/Xylolabs/Pine-1
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks BF16 detallados: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Sitio del fabricante: https://xylolabs.com/en/
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/pine-1-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
