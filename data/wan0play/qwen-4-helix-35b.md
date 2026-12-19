# Wan0play/Qwen-4-Helix-35B

## Resumen

Qwen 4 Helix 35B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de Qwen4-35B-A3B, publicado por el usuario Wan0play en Hugging Face. El modelo combina una cuantización personalizada del base MoE (aproximadamente 3,8 B de parámetros activos) con un stack de inferencia propio denominado Helix-Omega v10, orientado a GPUs Intel Arc mediante SYCL/Level-Zero, y con Argus 0.7.0, un entorno de escritorio nativo para Windows construido en Rust, Tauri y Leptos que convierte al modelo en un operador autónomo de estación de trabajo.

El modelo está diseñado para razonamiento local de alto rendimiento y automatización de escritorio en GPUs de consumo o prosumer de 24 GB. El autor documenta dos variantes verificadas: Chimera (192 expertos, CSQ556, 18,24 GiB de VRAM en Intel Arc Pro B60) y Baseline (256 expertos, CSQ445+, 19,89 GiB). La ficha se basa exclusivamente en la información publicada en la model card; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) derivada de Qwen4-35B-A3B, con stack de inferencia Helix-Omega v10 |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | ~3,8B |
| Longitud de contexto | 2M (contexto elastico, segun la model card) |
| Tipos de cuantizacion | CSQ556 (variante Chimera, 192 expertos) y CSQ445+ (variante Baseline, 256 expertos); cuantizacion personalizada del autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo ocupa 14,7 GB; no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con aproximadamente 3,8 B de parámetros activos sobre un total de 35 B. Sobre esa base, el autor aplica una cuantizacion propia (CSQ556 o CSQ445+ segun la variante) y la integra con Helix-Omega v10, un motor de inferencia con soporte de decodificacion especulativa y batching continuo de 4 slots en GPU, ejecutado sobre SYCL/Level-Zero para Intel Arc. La model card menciona ademas un contexto elastico de hasta 2M tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento; las innovaciones documentadas son de inferencia y despliegue (decodificacion especulativa, batching continuo, integracion con el stack Argus para control de escritorio, visión de pantalla en vivo y memoria persistente).

## Capacidades

- Generacion de texto y razonamiento multi-paso, evaluado en tareas de deduccion logica, paradojas y resistencia a bucles de razonamiento.
- Generacion y correccion de codigo, con tareas verificadas mediante tests unitarios ocultos (Python y Rust).
- Matematicas simbolicas y aplicadas: algebra, probabilidad bayesiana, exponenciacion modular, determinantes.
- Memoria de contexto largo: seguimiento de hechos a traves de historiales extensos y multiples sobrescrituras (hasta 6K tokens en las pruebas documentadas).
- Anti-alucinacion: capacidad de rechazar la invencion de APIs o hechos no verificables.
- Tool calling y esquemas JSON estrictos para automatizacion de herramientas.
- Automatizacion de interfaz de Windows mediante UI Automation, con desambiguacion de ventanas y planes seguros multi-paso.
- Vision de pantalla en vivo y memoria persistente dentro del stack Argus.
- Capacidad de aprendizaje de reglas nuevas en el prompt (operadores no vistos, correcciones multi-turno).
- Modo de razonamiento con etiquetas think (mencionado en la model card).
- Control de video y DaVinci Resolve en configuracion de doble PC (segun la model card).
- Multilingue: solo ingles declarado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana elastica de hasta 2M tokens, manteniendo el hilo de la conversacion y recuperando hechos de historiales extensos.
- Generacion de codigo en produccion: soporta tool calling y esquemas JSON estrictos, y ha sido evaluado con tests unitarios en Python y Rust, lo que permite integrarlo en pipelines de CI/CD para generacion y correccion de codigo.
- Automatizacion de escritorio Windows: mediante Argus 0.7.0 y UI Automation, el modelo puede operar ventanas, desambiguar ventanas gemelas de Windows 11 y ejecutar planes multi-paso seguros.
- Asistente de razonamiento local sin conexion: con 18,24 GiB de VRAM en una Intel Arc Pro B60, el modelo cabe en GPUs de consumo de 24 GB y permite razonamiento local de alto rendimiento sin depender de la nube.
- Analisis de documentos largos y recuperacion de informacion: el contexto de 2M tokens y las pruebas de memoria con sobrescrituras lo hacen adecuado para extraer datos de historiales extensos o documentos con informacion revocada.
- Control de video y edicion en DaVinci Resolve: el stack Argus documenta control de video en configuracion de doble PC, util para automatizar tareas de edicion.
- Agentes autonomos con vision de pantalla: la vision en vivo y la memoria persistente permiten agentes que observan la pantalla y actuan en consecuencia.
- Evaluacion anti-alucinacion en entornos sensibles: su capacidad documentada para rechazar APIs o hechos inventados lo hace util en tareas donde la abstención es preferible a la invencion.

## Benchmarks y rendimiento

Los benchmarks publicados son suites propias del autor, deterministas y sin juez LLM, ejecutadas en Intel Arc Pro B60 de 24 GiB (456 GB/s GDDR6) con una NVIDIA RTX 3070 de 8 GiB y 32 GiB de DDR4.

| Variante | Suite | Resultado | Throughput medio | Throughput pico | VRAM B60 |
|---|---|---|---|---|---|
| Chimera (C2, 192 expertos, CSQ556) | v2_44tasks | 43/44 (97,73%) | 126,07 tok/s | 188,7 tok/s | 18,24 GiB |
| Chimera (C2) | v3_24hard | 20/24 (83,33%) | — | — | — |
| Baseline (C1, 256 expertos, CSQ445+) | v2_44tasks | 41/44 (93,18%) en bruto; 43/44 con verificadores ampliados | 113,19 tok/s | — | 19,89 GiB |
| Baseline (C1) | v3_24hard | 18/24 (75,00%) | — | — | — |

Las suites cubren codigo, memoria, razonamiento, bucles, alucinacion, matematicas, uso de computadora y adaptacion. No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,24 GiB para la variante Chimera y 19,89 GiB para la variante Baseline en Intel Arc Pro B60 de 24 GiB.
- GPU recomendadas: Intel Arc Pro B60 (24 GiB) como plataforma principal documentada; NVIDIA RTX 3070 (8 GiB) usada como GPU auxiliar CUDA0 en las pruebas.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (por ejemplo, Intel Arc Pro B60). El autor lo presenta como stack para GPUs de consumo o prosumer de 24 GB.
- Opciones de despliegue: Helix-Omega v10 (helix-engine.exe y chx_4h_b60_v8_omega.dll) sobre SYCL/Level-Zero para Intel Arc; el stack Argus 0.7.0 sobre Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 126,07 tok/s de media y 188,7 tok/s de pico en Chimera; 113,19 tok/s de media en Baseline. La model card incluye una columna de TTFT, pero no se proporcionan valores concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 4 Helix 35B (Chimera) | 35B totales, ~3,8B activos | 2M | 43/44 v2_44tasks; 20/24 v3_24hard | Apache 2.0 | Hugging Face (Wan0play) |
| Qwen 4 Helix 35B (Baseline) | 35B totales, ~3,8B activos | 2M | 41/44 v2_44tasks; 18/24 v3_24hard | Apache 2.0 | Hugging Face (Wan0play) |
| Wan0play/Muse-Glimmer-1.5-Helix-30B | 30B (denso, segun el nombre) | No disponible | 22/24 v3_24hard; 6/6 en codigo | No disponible | Hugging Face (Wan0play) |

No se dispone de datos de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son suites propias del autor, no estandarizadas ni revisadas por terceros; los resultados no son directamente comparables con MMLU, HumanEval u otros benchmarks publicos.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La model card advierte de verificar los terminos de licencia del modelo base Qwen 4 antes de redistribuir pesos base o derivados.
- El stack de despliegue (Helix-Omega, Argus) es especifico de Windows e Intel Arc con SYCL; no se documentan alternativas para otras plataformas.
- Riesgo de alucinacion: aunque el modelo se evalua en tareas anti-alucinacion, no hay datos independientes sobre su tasa de alucinacion en produccion.
- La cuantizacion personalizada (CSQ556, CSQ445+) no esta documentada en detalle, lo que dificulta reproducir el proceso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Wan0play/Qwen-4-Helix-35B
- Repo companion: https://huggingface.co/Wan0play/Muse-Glimmer-1.5-Helix-30B
- Canal del creador: https://www.youtube.com/@UnbiasedByDefault
- Guia visual PDF: ./docs/Qwen_4_Helix_35B_Visual_Guide.pdf (relativa al repo)
- Referencia tecnica completa: ./argus/ARGUS_TECHNICAL_REFERENCE.md (relativa al repo)
