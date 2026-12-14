# Xylolabs/ETA0-preview-27B-1204-GGUF

## Resumen

ETA0-preview-27B-1204-GGUF es la distribución cuantizada en formato GGUF del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B que continuó su entrenamiento durante 1.575 pasos adicionales sobre datos de entrenamiento de tool calling en formato XML, partiendo del checkpoint step6000 de ETA0-preview-27B. La relevancia de esta publicación radica en que ofrece una escalera completa de cuantizaciones (desde IQ1_S de 6,23 GB hasta Q8_0 de 28,60 GB) con métricas de divergencia KL medidas frente a la referencia BF16, lo que permite elegir el compromiso precisión/tamaño con datos objetivos.

Técnicamente, el modelo emplea la arquitectura configurada como `Qwen3_5ForConditionalGeneration`, una arquitectura híbrida que combina Gated DeltaNet con atención completa, según se deduce de los requisitos de runtime indicados por el autor de la cuantización. Con 26.895.998.464 parámetros y una longitud de contexto declarada de 262.144 tokens, se posiciona como un modelo de 27B orientado a tareas conversacionales multimodales (image-text-to-text) y a flujos de agentes con tool calling.

La ficha describe tanto el modelo cuantizado como las características heredadas del modelo base, indicando explícitamente cuándo un dato no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención completa (configurada como `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite configurado) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q2_K, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores multimodales mmproj-BF16, mmproj-F16, mmproj-Q8_0; fichero imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en 18 shards Safetensors BF16) |

## Arquitectura y entrenamiento

El modelo base ETA0-preview-27B-1204 es un derivado fine-tuneado de Qwen3.8-27B a través de ETA0-preview-27B. El entrenamiento continuó durante 1.575 pasos adicionales sobre datos de tool calling en formato XML, partiendo del checkpoint step6000 de ETA0-preview-27B, y el checkpoint publicado es `hf-step-0001575` de esa ejecución de continuación. La arquitectura es híbrida: combina capas Gated DeltaNet con capas de atención completa, lo que exige versiones recientes de llama.cpp con soporte para Qwen3.5/Qwen3.8 hybrid Gated DeltaNet + full-attention. El modelo incorpora proyectores de visión separados para el procesamiento de imágenes.

La cuantización la realiza Xylolabs mediante OBS/GPTQ sobre los pesos BF16 de referencia, con un fichero imatrix específico (`imatrix-ETA0-preview-27B-1204.gguf`) para guiar la asignación de bits. El autor advierte que las puntuaciones de evaluación del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluación separada. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat y procesador propios proporcionados en el repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante los proyectores mmproj en BF16, F16 o Q8_0.
- Tool calling nativo en formato XML, con soporte de `--jinja` en llama.cpp; validado en los tests de "XML tool-call OK" para todas las cuantizaciones.
- Razonamiento multi-paso y flujos de agente, heredado del entrenamiento adicional sobre datos de tool calling.
- Contexto largo de hasta 262.144 tokens configurados, sujeto a memoria y runtime.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes con tool calling en producción: el entrenamiento adicional de 1.575 pasos sobre datos XML y el soporte nativo de `--jinja` en llama.cpp permiten desplegar el modelo como planificador de llamadas a herramientas en pipelines de automatización, con cuantizaciones Q4_K_M o Q5_K_M como equilibrio entre precisión y memoria.
- Asistentes multimodales en local: con el proyector mmproj-Q8_0 y una cuantización Q4_K_M (16,30 GB), el modelo puede procesar capturas de pantalla o documentos escaneados y responder preguntas sobre ellos en hardware de consumo de gama alta.
- Análisis de documentos largos: los 262.144 tokens de contexto configurados permiten ingerir contratos, informes o bases de código extensas en una sola pasada, siempre que la VRAM disponible lo permita.
- Despliegue en entornos con memoria limitada: las variantes IQ2_XXS (7,34 GB) e IQ3_S (12,00 GB) mantienen un top-1 de 77,32% y 90,77% respectivamente frente a BF16, lo que las hace viables en GPUs de 8-16 GB para tareas de baja criticidad.
- Servicio de atención al cliente automatizado: la naturaleza conversacional del modelo y su plantilla de chat permiten gestionar diálogos multi-turno con contexto acumulado, integrándose en backends compatibles con endpoints.
- Extracción estructurada de datos desde imágenes: combinando visión y tool calling, el modelo puede transcribir formularios o tablas de una imagen y emitir la llamada a una función con los campos extraídos.
- Evaluación de calidad de cuantizaciones: el repositorio publica métricas KL y top-1 por cuantización frente a BF16, lo que sirve como caso de uso para equipos que necesitan justificar la elección de una variante concreta en su despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 6,23 GB | 0,608048 | 66,55% | 0,882514 | 70,78% | 0,733624 | 66,25% | 6/7 |
| IQ2_XXS | 7,34 GB | 0,261421 | 77,32% | 0,778636 | 77,01% | 0,403874 | 75,25% | 6/7 |
| Q2_K | 9,68 GB | 0,084556 | 86,60% | 0,469434 | 84,91% | 0,164338 | 85,65% | 7/7 |
| IQ3_S | 12,00 GB | 0,041059 | 90,77% | 0,313068 | 88,80% | 0,074534 | 90,19% | 7/7 |
| Q3_K_M | 12,94 GB | 0,024408 | 93,10% | 0,248587 | 91,53% | 0,052269 | 91,85% | 7/7 |
| IQ4_XS | 14,07 GB | 0,016148 | 94,53% | 0,164535 | 93,27% | 0,032049 | 93,57% | 7/7 |
| Q4_K_S | 15,25 GB | 0,011103 | 95,40% | 0,132933 | 93,92% | 0,026052 | 94,71% | 7/7 |
| Q4_K_M | 16,30 GB | 0,007351 | 96,11% | 0,104730 | 94,85% | 0,016047 | 95,45% | 7/7 |
| Q5_K_M | 19,70 GB | 0,002962 | 97,36% | 0,074789 | 96,51% | 0,005244 | 97,35% | 7/7 |
| Q6_K | 21,77 GB | 0,001792 | 98,03% | 0,063705 | 97,17% | 0,002881 | 98,16% | 7/7 |
| Q8_0 | 28,60 GB | 0,000849 | 98,72% | 0,039970 | 97,75% | 0,000873 | 98,73% | 7/7 |

El autor marca con asterisco las cuantizaciones por debajo de 4,5 bits por peso como destinadas a uso con memoria limitada. No se publican latencias ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~7 GB para IQ1_S/IQ2_XXS hasta ~29 GB para Q8_0, más el proyector de visión seleccionado (mmproj-BF16, mmproj-F16 o mmproj-Q8_0).
- GPU recomendadas: A100 o H100 para Q8_0 y contexto largo; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; GPUs de 8-16 GB para las variantes de 2 y 3 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M (16,30 GB) o Q5_K_M (19,70 GB), y en GPUs de 12-16 GB con IQ3_S o IQ4_XS.
- Opciones de despliegue: llama.cpp reciente con soporte de Qwen3.5/Qwen3.8 hybrid Gated DeltaNet + full-attention, pasando `--jinja` para tool calling nativo y `--mmproj` para visión. El repositorio no documenta otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables (mismo tamaño o misma tarea) que permitan una comparativa rigurosa. Como referencia estructural, el modelo base deriva de Qwen3.8-27B y comparte familia arquitectónica con Qwen3.5, pero no se han publicado métricas comparativas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ETA0-preview-27B-1204-GGUF | ~27B | 262.144 | Apache 2.0 | GGUF en Hugging Face |
| OpenMOSS-Team/ETA0-preview-27B-1204 | ~27B | 262.144 | Apache 2.0 | Safetensors BF16 en Hugging Face |
| OpenMOSS-Team/ETA0-preview-27B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (modelo de origen) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de continuación de entrenamiento: el autor advierte explícitamente que las puntuaciones del step6000 original no deben atribuirse a este modelo sin una evaluación separada.
- El límite de contexto de 262.144 tokens es una configuración, no una validación de comportamiento; la capacidad real depende del runtime, la memoria y los ajustes de despliegue.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_XXS) degradan notablemente la fidelidad: top-1 de 66,55% y 77,32% en WikiText-2 y solo 6/7 en el test de respuesta.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe uniforme.
- Requiere versiones recientes de llama.cpp con soporte de la arquitectura híbrida; runtimes más antiguos no podrán cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del modelo de origen Qwen3.8-27B.
- El repositorio ocupa 166,4 GB en total por incluir todas las cuantizaciones y proyectores; la descarga selectiva es imprescindible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF/blob/main/BENCHMARKS.md
