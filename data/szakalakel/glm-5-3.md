# Szakalakel/GLM-5.3

## Resumen

GLM-5.3 es un modelo de lenguaje de gran escala desarrollado por Z.ai (zai-org), sucesor de GLM-5.2 y construido sobre la misma base que este. La totalidad de la mejora respecto a la version anterior proviene del post-entrenamiento, no de cambios en el modelo base. Esta orientado a tareas de codificacion compleja y razonamiento de horizonte largo, ambitos en los que el autor declara estado del arte entre los modelos de pesos abiertos. El repositorio analizado corresponde a una publicacion de terceros (usuario Szakalakel) bajo la arquitectura `glm_moe_dsa`, con 753.329.940.480 parametros totales y un tamano de repositorio de 755,7 GB.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con atencion dispersa, segun el identificador de arquitectura `glm_moe_dsa` y el tag `fp8` de los pesos. La model card cita el articulo arXiv:2602.15763 como referencia tecnica. Los idiomas declarados son ingles y chino. La licencia es propia (`glm-5.3`, etiquetada como `other`), por lo que las condiciones de uso comercial deben consultarse en el texto de la licencia original.

Su relevancia actual radica en dos frentes: por un lado, el salto en tareas de agentes y terminal (Terminal Bench 3.0 pasa de 4,6 a 28,3 respecto a GLM-5.2); por otro, la aparicion de capacidad emergente en ciberseguridad ofensiva, con resultados lideres en CyberGym y un incremento superior al doble en benchmarks de explotacion. Este ultimo punto es relevante tanto tecnicamente como por sus implicaciones de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion dispersa (`glm_moe_dsa`) |
| Parametros totales | 753.329.940.480 (753,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado hasta 1M tokens en NL2Repo y 300.000 en HLE w/ tools) |
| Tipos de cuantizacion | pesos en FP8; otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | `glm-5.3` (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con atencion dispersa, identificada en el repositorio como `glm_moe_dsa`. El dato de parametros totales (753,3 B) procede de los tensores en safetensors; el numero de parametros activos por token no figura en la informacion disponible. Los pesos se distribuyen en FP8, lo que explica en parte el elevado tamano del repositorio (755,7 GB) y condiciona los requisitos de hardware.

El entrenamiento descrito en la model card se centra en el post-entrenamiento: GLM-5.3 reutiliza la base de GLM-5.2 y obtiene todas sus mejoras de esa fase. No se detalla el volumen de tokens, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La model card si documenta un mecanismo de control del presupuesto de razonamiento mediante el parametro `reasoning_effort`, con tres niveles (`low`, `high`, `max`), y un parametro `clear_thinking` en la plantilla de chat que por defecto vale `false`. Para reproduccion de benchmarks se recomienda el nivel `max`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Codificacion compleja: el autor la presenta como la capacidad mas reforzada, con una mejora del 50% sobre GLM-5.2 en su benchmark interno Z.ai Code Bench.
- Razonamiento de horizonte largo y tareas de agentes en terminal (Terminal Bench 3.0, Agents' Last Exam).
- Uso de herramientas (tool calling) y automatizacion de flujos multi-paso, con resultados en Toolathlon Verified y AutomationBench.
- Razonamiento asistido por herramientas en tareas de conocimiento de alta dificultad (HLE w/ tools).
- Capacidad emergente en ciberseguridad: descubrimiento de vulnerabilidades (CyberGym) y tareas de explotacion (ExploitGym, ExploitBench).
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (`low`, `high`, `max`).
- Modo de pensamiento configurable mediante plantilla de chat (etiquetas think y parametro `clear_thinking`).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de codificacion en terminal: el modelo esta optimizado para tareas de linea de comandos de varios pasos (Terminal Bench 3.0 con 28,3 frente a 4,6 de GLM-5.2), por lo que encaja en entornos donde un agente debe inspeccionar repositorios, ejecutar comandos y corregir errores de forma autonoma.
- Migracion y refactorizacion de repositorios completos: con contexto evaluado hasta 1M tokens en NL2Repo, puede abordar la traduccion de especificaciones a codigo y la reescritura de bases de codigo extensas en una sola sesion.
- Automatizacion de pipelines de CI/CD: su soporte de tool calling y sus resultados en AutomationBench (48,2) lo hacen adecuado para orquestar tareas de build, test y despliegue mediante llamadas a herramientas.
- Revision de seguridad y analisis de vulnerabilidades: los resultados en CyberGym (84,5) permiten emplearlo en triaje de fallos y analisis estatico asistido, siempre con supervision humana dada la naturaleza del dominio.
- Asistentes de ingenieria de software de horizonte largo: tareas que requieren decenas de pasos y mantenimiento de estado, como la resolucion de incidencias complejas o la ejecucion de maratones de pruebas (SWE-Marathon).
- Razonamiento documental asistido por herramientas: con HLE w/ tools en 62,5 y gestion de contexto de hasta 300.000 tokens, sirve para investigacion que combine busqueda, calculo y sintesis.
- Atencion al cliente tecnica en ingles y chino: conversaciones multi-turno con contexto amplio, aunque limitado a esos dos idiomas.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Benchmark | GLM-5.3 | GLM-5.2 | Kimi K3 | DeepSeek-V4 Pro-0813 | Qwen3.8-Max | Opus 4.8 | Fable 5 (w/ fallback) | GPT-5.6 Sol |
|---|---|---|---|---|---|---|---|---|
| Terminal Bench 2.1 | 88,2 | 81,0 | 88,3 | 87,9 | 86,6 | 85,0 | 88,0 | **88,8** |
| Terminal Bench 3.0 | 28,3 | 4,6 | 17,4 | – | – | 21,1 | 33,7 | **34,6** |
| DeepSWE (v1.1) | 66,9 | 46,2 | 67,5 | 62,7 | 56,6 | 58,0 | 69,7 | **72,7** |
| NL2Repo | 58,0 | 48,9 | 58,0 | 61,1 | 55,9 | **69,7** | – | – |
| ProgramBench (Almost Solved) | 19,0 | 9,5 | 17,5 | – | 10,5 | 15,5 | **33,0** | 23,0 |
| FrontierSWE | 78,1 | 67,5 | – | – | – | 66,5 | **88,2** | – |
| SWE-Marathon (v1.1) | 42,5 | 19,4 | 48,1 | – | – | **48,8** | 33,1 | 42,5 |
| PostTrainBench | 39,8 | 31,7 | 32,0 | – | – | 32,9 | **41,8** | 36,2 |
| CyberGym | **84,5** | 77,2 | 80,0 | 83,3 | 78,5 | 78,1 | 83,8 | 83,6 |
| ExploitGym (2h / 6h) | 105 / 130 | 29 / 39 | 36 / 70 | – | 14 / 26 | 80 / 120 | 181 / 247 | **216 / 293** |
| ExploitBench | 54,4 | 24,4 | 32,2 | – | 28,8 | 40,0 | **78,0** | 76,5 |
| Toolathlon Verified | 73,0 | 59,9 | **76,5** | 74,1 | 72,5 | 76,2 | 74,7 | 74,9 |
| AutomationBench (v1.0.6) | **48,2** | 26,2 | 46,7 | 43,2 | 39,8 | 41,0 | 46,2 | 45,8 |
| Agents' Last Exam (ALE-CLI) | 28,5 | 23,8 | 27,6 | 25,7 | 27,0 | 25,7 | 23,8 | **28,6** |
| HLE w/ Tools | 62,5 | 54,7 | 59,8 | 60,0 | 56,2 | 57,9 | 63,9 | **64,5** |
| GDPval-AA v2 | **1769** | 1508 | 1682 | 1590 | 1739 | 1588 | 1743 | 1730 |

Notas de evaluacion recogidas en la model card: HLE w/ tools se mide con `temperature=1.0`, `top_p=0.95`, longitud maxima de generacion de 163.840 tokens, contexto maximo de 300.000 tokens con gestion de contexto y GPT-5.6-luna (medium) como juez. NL2Repo se evalua con `temperature=1.0`, `top_p=1.0` y `max_new_tokens=64k` bajo contexto de 1M. Estos resultados proceden del propio autor y no han sido verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 753,3 B parametros en FP8, el peso de los tensores ronda los 750 GB, por lo que la inferencia requiere agregacion de memoria en multiples GPU.
- GPU recomendadas: no disponible en la model card. Por volumen de pesos, el despliegue realista exige nodos multi-GPU de clase H100/H200 o equivalentes; no cabe en GPU de consumo.
- GPU de consumo: no cabe en ninguna configuracion de una sola GPU consumer.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed, Transformers, KTransformers y Unsloth; en plataforma Ascend NPU mediante vLLM-Ascend, xLLM y SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal Bench 3.0 | CyberGym | Licencia |
|---|---|---|---|---|---|
| GLM-5.3 | 753,3 B | no disponible | 28,3 | 84,5 | `glm-5.3` (other) |
| GLM-5.2 | no disponible | no disponible | 4,6 | 77,2 | no disponible |
| Kimi K3 | no disponible | no disponible | 17,4 | 80,0 | no disponible |
| DeepSeek-V4 Pro-0813 | no disponible | no disponible | – | 83,3 | no disponible |
| Qwen3.8-Max | no disponible | no disponible | – | 78,5 | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no figuran en la informacion proporcionada. En los benchmarks publicados, GLM-5.3 lidera CyberGym, AutomationBench y GDPval-AA v2, mientras que GPT-5.6 Sol y Fable 5 (w/ fallback) quedan por delante en Terminal Bench 3.0, DeepSWE y tareas de explotacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo generativo, requiere verificacion en contextos de alta exigencia factual.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta evaluado.
- Capacidad dual en ciberseguridad: el autor reconoce capacidad emergente en descubrimiento de vulnerabilidades y explotacion, con resultados que duplican a GLM-5.2 en benchmarks de explotacion; conviene aplicar controles de uso y supervision humana.
- Licencia: es propia (`glm-5.3`, etiqueta `other`); las condiciones de uso comercial deben verificarse en el texto de la licencia antes de desplegar en produccion.
- Contexto: la longitud oficial de ventana no se declara; las evaluaciones usan contexto gestionado de hasta 300.000 tokens y 1M en NL2Repo, lo que no equivale a una ventana nativa confirmada.
- Repositorio de terceros: la publicacion analizada pertenece al usuario Szakalakel, no a la organizacion zai-org; conviene contrastar integridad y procedencia de los pesos antes de usarlos.
- Despliegue: el volumen de pesos en FP8 (755,7 GB de repositorio) hace inviable la inferencia en hardware de consumo y exige infraestructura multi-GPU.
- Benchmarks autoevaluados: todos los resultados proceden del autor; no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Szakalakel/GLM-5.3
- Articulo de referencia: arXiv:2602.15763
- Repositorio del autor: https://github.com/zai-org/GLM-5
- Cookbook de SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3
- Recetas de vLLM: https://recipes.vllm.ai/zai-org/GLM-5.3
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-3
- Documentacion de Transformers (glm_moe_dsa): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md
- Tutorial de KTransformers: https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md
- Guia de Unsloth: https://unsloth.ai/docs/models/GLM-5.3
- Despliegue en Ascend NPU: https://github.com/zai-org/GLM-5/blob/main/example/ascend.md
