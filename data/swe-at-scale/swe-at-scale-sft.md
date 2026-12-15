# SWE-at-Scale/SWE-at-Scale-SFT

## Resumen

SWE-at-Scale-SFT es un ajuste fino completo (full SFT) del modelo Qwen/Qwen3.5-9B, desarrollado por el equipo SWE-at-Scale, orientado a la reparación automática de errores en repositorios de software reales. El modelo se entrena sobre 2.723 trayectorias de reparación exitosas extraídas del dataset SWE-at-Scale-Trajectories, procedentes de 69 repositorios, con 295 trayectorias de validación de ocho repositorios disjuntos.

Con 9.409.813.744 parámetros y una arquitectura multimodal image-text-to-text basada en Qwen3.5, el modelo está especializado en tareas de agente de código (coding agent) y evaluación en SWE-bench Verified. Su relevancia radica en que mejora el rendimiento del modelo base en SWE-bench Verified de un 43,2% a un 57,0% Pass@1, lo que lo convierte en una opción concreta para pipelines de resolución automática de incidencias en producción.

El modelo se publica en formato safetensors bajo la librería transformers, con la revisión por defecto correspondiente al checkpoint 129 (época 3). El repositorio ocupa 55,9 GB e incluye el codificador visual congelado durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-9B, con codificador visual congelado) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 55,9 GB |
| Librería | transformers |
| Dataset de entrenamiento | SWE-at-Scale/SWE-at-Scale-Trajectories |
| Revisión por defecto | checkpoint-129 (época 3) |
| Revisiones alternativas | checkpoint-86 (época 2, rama `checkpoint-86`), checkpoint-43 (época 1, rama `checkpoint-43`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de 9.409.813.744 parámetros con codificador visual. Durante el ajuste fino se congelaron el codificador visual y el aligner, de modo que el entrenamiento se concentró en el modelo de lenguaje. El entrenamiento se realizó con ms-swift 4.4.2, FSDP2, precisión BF16, atención SDPA y kernels Liger. La plantilla qwen3_5 conserva el modo de razonamiento (etiquetas think) y aplica una función de pérdida default+ignore_empty_think.

El conjunto de entrenamiento contiene 2.723 trayectorias de reparación de software, de las cuales 2.720 únicas contribuyeron al checkpoint 129 tras tres épocas. Las trayectorias provienen de 69 repositorios, con una distribución por dominio que incluye devops_infra (17,02%), devtools_test (15,44%), database_storage (14,74%), security_auth (12,43%) y web_backend (10,99%), entre otros. El 91,40% de las trayectorias están etiquetadas como bug-fix, y el 74,78% de las correcciones etiquetadas corresponden a logic_error. El entrenamiento se ejecutó en ocho GPUs con ocho pasos de acumulación y una trayectoria por GPU, lo que da un batch global de 64. Se usó AdamW con LR máxima de 1e-5, warmup del 5%, decaimiento coseno, betas (0,9, 0,95), weight decay de 0,1 y clipping de gradiente en 1. Tres épocas completan 129 actualizaciones.

## Capacidades

- Generación de texto y razonamiento en el contexto de tareas de ingeniería de software.
- Reparación automática de errores en repositorios reales, con trayectorias de múltiples pasos (multi-step reasoning) orientadas a agentes de código.
- Soporte de modo de razonamiento mediante etiquetas think, preservado por la plantilla qwen3_5.
- Capacidad multimodal image-text-to-text heredada del modelo base Qwen3.5-9B, aunque el codificador visual permaneció congelado durante el SFT.
- Integración con el ecosistema transformers y endpoints compatibles.
- Capacidad de trabajar con trayectorias de reparación etiquetadas por dominio de repositorio y tipo de error (logic_error, type_mismatch, exception_handling, improper_validation, etc.).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reparación automática de incidencias en repositorios de backend web: el modelo puede recibir una descripción de bug junto con el contexto del repositorio y generar un parche, aprovechando que el 56,0% de las instancias de SWE-bench Verified en el dominio web backend se resuelven correctamente.
- Automatización de correcciones de errores lógicos en pipelines de CI/CD: dado que el 74,78% de las trayectorias de bug-fix etiquetadas son logic_error, el modelo está especialmente ajustado para detectar y corregir este tipo de fallos antes de que lleguen a producción.
- Asistente de desarrollo integrado en el IDE: el modelo puede gestionar conversaciones multi-turno sobre un repositorio y proponer parches iterativos, apoyándose en el modo de razonamiento con etiquetas think para descomponer el problema.
- Resolución de tareas de data science y computación científica: con un 57,8% de resolución en el dominio data science/scientific computing de SWE-bench Verified, es adecuado para corregir notebooks y scripts de análisis con dependencias complejas.
- Mantenimiento de documentación y bases de conocimiento técnicas: el modelo alcanza un 61,4% en el dominio documentation/knowledge, por lo que puede emplearse para corregir ejemplos de código y referencias en documentación.
- Corrección de errores en herramientas de desarrollo y testing: con un 48,3% en developer tools/testing, el modelo puede integrarse en flujos de reparación de suites de tests y utilidades de línea de comandos.
- Evaluación comparativa de agentes de código: al publicarse checkpoints intermedios (43, 86 y 129), el modelo sirve como referencia para estudiar el efecto del número de épocas en tareas de reparación.

## Benchmarks y rendimiento

Resultados en SWE-bench Verified (500 instancias):

| Modelo | Resueltas / total | Pass@1 | Diferencia neta vs Base |
|---|---:|---:|---:|
| Qwen3.5-9B Base | 216 / 500 | 43,2% | — |
| SWE-at-Scale SFT (época 2, checkpoint-86) | 270 / 500 | 54,0% | +54 |
| SWE-at-Scale SFT (época 3, checkpoint-129, por defecto) | 285 / 500 | 57,0% | +69 |

Desglose por dominio en SWE-bench Verified:

| Categoría | Instancias | Base | Época 2 (86) | Época 3 (129) | E2 vs Base | E3 vs Base | E3 vs E2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Web backend | 232 | 103 (44,4%) | 115 (49,6%) | 130 (56,0%) | +12 | +27 | +15 |
| Data science / scientific computing | 187 | 83 (44,4%) | 120 (64,2%) | 108 (57,8%) | +37 | +25 | -12 |
| Documentation / knowledge | 44 | 15 (34,1%) | 19 (43,2%) | 27 (61,4%) | +4 | +12 | +8 |
| Developer tools / testing | 29 | 10 (34,5%) | 15 (51,7%) | 14 (48,3%) | +5 | +4 | -1 |
| Language / runtime | 8 | 5 (62,5%) | 1 (12,5%) | 6 (75,0%) | -4 | +1 | +5 |

Pérdidas de validación al final de cada época: época 1 (checkpoint 43) 0,8059572; época 2 (checkpoint 86) 0,79119843; época 3 (checkpoint 129) 0,7963717. El checkpoint 86 presenta la menor pérdida de validación entre los checkpoints de época, aunque el checkpoint 129 obtiene el mejor Pass@1 en SWE-bench Verified.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9.409.813.744 parámetros en BF16, la inferencia requiere aproximadamente 18,8 GB solo para los pesos, más el estado de activaciones y caché KV.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de modelo, cabría esperar GPU de gama alta con al menos 24 GB de VRAM en BF16, o GPUs profesionales tipo A100/H100 para despliegue en producción.
- Cabe en GPU de consumo: no disponible de forma confirmada; con cuantización a 8 bits o 4 bits podría caber en GPUs de consumo con 16-24 GB, pero no se han publicado datos al respecto.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B Base | 9.409.813.744 | No disponible | 43,2% | No disponible | Hugging Face (Qwen/Qwen3.5-9B) |
| SWE-at-Scale-SFT (checkpoint 129) | 9.409.813.744 | No disponible | 57,0% | No disponible | Hugging Face (SWE-at-Scale/SWE-at-Scale-SFT) |
| SWE-at-Scale-SFT (checkpoint 86) | 9.409.813.744 | No disponible | 54,0% | No disponible | Rama `checkpoint-86` del mismo repositorio |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es necesario consultar al autor antes de desplegarlo en producción.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe fuera del inglés.
- Longitud de contexto no disponible: no se puede planificar el uso en repositorios con contextos extensos sin verificar el límite real.
- Sesgos conocidos: el entrenamiento se concentra en un 91,40% de trayectorias bug-fix y en dominios como devops_infra, devtools_test y database_storage; el rendimiento en dominios poco representados (media_graphics 1,36%, cms_ecommerce 1,03%, docs_knowledge 0,88%) puede ser inferior.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar parches plausibles pero incorrectos; se recomienda validación con tests antes de aplicar cambios.
- El checkpoint 129 empeora respecto al 86 en el dominio data science/scientific computing (-12 instancias) y en developer tools/testing (-1 instancia), por lo que la elección de checkpoint debe alinearse con el dominio de uso.
- El codificador visual permaneció congelado durante el SFT, por lo que las capacidades de visión no se han optimizado para tareas de reparación de código.
- El modelo está entrenado específicamente para reparación de bugs; su uso en tareas de generación de código desde cero o refactorización no está validado en la información disponible.
- El repositorio ocupa 55,9 GB, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT
- Dataset SWE-at-Scale: https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale
- Dataset de trayectorias (revisión 33e05543): https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale-Trajectories/tree/33e05543a6956794adb8761f01364913d924cdd9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Logo del proyecto: https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT/resolve/main/assets/SWE-at-Scale_logo.png
