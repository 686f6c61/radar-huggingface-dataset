# Wan0play/Muse-Glimmer-1.5-Helix-30B

## Resumen

Muse Glimmer 1.5 Helix (30B) es un paquete de inferencia local publicado por Wan0play (canal de YouTube UnbiasedByDefault) que combina los pesos densos de Meta Muse Glimmer 1.5 30B en cuantizacion Q4_K con un motor propio de llama.cpp (`llama_muse_omega`, build b13494) sobre Vulkan Xe2, un orquestador nativo de un solo PID (`muse-chimera-server.exe`) y Argus 0.7.0, un entorno de escritorio para Windows escrito en Rust, Tauri y Leptos. No es un modelo entrenado desde cero, sino un stack de despliegue orientado a agentes de escritorio con razonamiento local y multimodal (image-text-to-text).

El objetivo declarado es ofrecer el mayor nivel de razonamiento local posible en GPU de 24 GB, con soporte de contexto largo (768K en modo Ortho-Council de 5 slots con `--kv-unified`, 896K en modo solo, 48K en Snappy Cruise y 2M en Lossless Shadow Vault), decodificacion especulativa dflash2 y arranque en frio desde NVMe en 30,16 s. El autor reporta 22/24 (91,67 %) en su suite propia v3_24hard y 39/44 (88,64 %) en v2_44tasks, con 45,3-47,5 tok/s de media y 67,2 tok/s de pico.

Su relevancia es acotada pero clara: documenta una receta reproducible de cuantizacion, motor Vulkan y evaluacion determinista sin juez LLM para hardware consumer de gama alta (Intel Arc Pro B60 24 GiB + RTX 3070 8 GiB + 32 GiB DDR4). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son suites propias del autor, no leaderboards publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Meta Muse Glimmer 1.5 30B); stack de inferencia llama.cpp Vulkan Xe2 + orquestador Chimera + Argus 0.7.0 |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; etiquetado comercialmente como 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 768K en Ortho-Council de 5 slots con `--kv-unified`; 896K en modo solo; 48K en Snappy Cruise; 2M en Lossless Shadow Vault |
| Tipos de cuantizacion | Q4_K (pesos base); el repo incluye formato GGUF |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | other (el autor indica que hay que respetar los terminos de licencia upstream de Meta Muse Glimmer 1.5 para redistribuir pesos base o cuantizados) |
| Formato de pesos | GGUF (tag `gguf`); repo de 20,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Meta, Muse Glimmer 1.5 30B, con 27,85 mil millones de parametros segun los metadatos del Hub. Sobre ese base, el autor ha construido un stack de ejecucion: motor `llama_muse_omega` derivado de llama.cpp build b13494 con backend Vulkan Xe2 para Intel Arc, decodificacion especulativa dflash2, y un orquestador `muse-chimera-server.exe` de PID unico que gestiona el modo Ortho-Council (5 slots KV unificados) y los distintos niveles de contexto (Snappy Cruise, Lossless Shadow Vault).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de los datos ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla la arquitectura interna (tipo de atencion, normalizacion, activaciones) ni si el base incorpora componentes multimodales nativos o si la capacidad image-text-to-text proviene de un adaptador. El pipeline declarado en el Hub es `image-text-to-text`.

Las innovaciones tecnicas documentadas son de despliegue, no de entrenamiento: decodificacion especulativa dflash2, gestion de contexto en multiples niveles con KV unificado, verificacion sombra (`ShadowVerifyPython`, desactivada en las mediciones reportadas) y un entorno de agente de escritorio nativo (Argus) que expone control del sistema operativo y ejecucion de codigo.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento multi-paso: deduccion logica, constraint satisfaction, sistemas de reescritura, trazas de automatas y VM.
- Programacion: generacion de codigo ejecutable verificado con tests ocultos (Python y Rust), reparacion de bugs y correccion de errores del borrow checker de Rust.
- Matematicas de competicion: fracciones de Markov absorbentes, teorema chino del resto con 4 modulos, conteo de collares de Burnside, recurrencias lineales modulares.
- Memoria de contexto largo: recall sobre registros de transacciones de 45.287 tokens, seguimiento de estado con multiples sobrescrituras y cadenas de alias de entidades.
- Capacidad multimodal image-text-to-text (pipeline declarado en el Hub; sin detalles de resolucion, numero de imagenes ni adaptador).
- Razonamiento visual tipo ARC-AGI: induccion de reglas sobre rejillas 2D (gravedad y recoloreado, solapamiento XOR con espejo, componentes conexas).
- Interaccion multi-turno para depuracion y descubrimiento de reglas en caja negra.
- Resistencia a bucles de razonamiento y trampas de formato estricto (listas, JSON, CSV).
- Anti-alucinacion: rechazo de APIs inexistentes (Rust `std`, `itertools`) y de hechos privados no respondibles.
- Agente de escritorio autonomo via Argus 0.7.0 (Rust/Tauri/Leptos) sobre Windows.
- Etiquetas think para modo de razonamiento (mencionadas en la model card como parte del comportamiento del modelo).
- Soporte de tool calling y function calling: no disponible como dato explicito, aunque las suites evaluan esquemas de UI y herramientas.

## Casos de uso

- Agente de escritorio autonomo en Windows: el stack Argus 0.7.0 + orquestador Chimera permite ejecutar tareas multi-paso sobre el sistema operativo local (control de ventanas, ejecucion de scripts, edicion de ficheros) con el modelo como planificador, aprovechando el contexto de 768K para mantener el estado de la sesion.
- Asistente de programacion local con verificacion: el modelo genera codigo Python y Rust que se valida contra tests unitarios ocultos (LRU+TTL, orden topologico de DAG, evaluador de expresiones, correccion de borrow checker), lo que lo hace adecuado para pipelines de CI/CD en maquinas sin acceso a la nube.
- Analisis de registros y auditoria de transacciones: con recall verificado sobre un ledger de 45.287 tokens y seguimiento de multiples sobrescrituras, puede responder consultas sobre historiales largos de operaciones sin perder entradas revocadas.
- Depuracion interactiva multi-turno: las suites de interaccion (correccion de protocolo en 2 turnos, descubrimiento de reglas en caja negra en 3 turnos, reparacion de bugs en 2 turnos) respaldan su uso como copiloto de depuracion conversacional.
- Razonamiento visual sobre rejillas y diagramas: la capacidad image-text-to-text y las tareas ARC-AGI (gravedad y recoloreado, XOR con espejo, componentes conexas) permiten usarlo en tareas de induccion de reglas sobre imagenes sinteticas o capturas de pantalla.
- Automatizacion de tareas matematicas exactas: calculo de probabilidades en cadenas de Markov, resolucion de sistemas por teorema chino del resto y conteo combinatorio con resultados verificables programaticamente.
- Despliegue en estaciones de trabajo con GPU Intel Arc: el backend Vulkan Xe2 y la cuantizacion Q4_K permiten ejecutar un modelo de ~28B en 24 GiB de VRAM con throughput de 45-47 tok/s, util para entornos con hardware Intel en lugar de NVIDIA.
- Filtrado anti-alucinacion en dominios tecnicos: su comportamiento de rechazo ante APIs inexistentes lo hace apto para asistentes de documentacion que deben abstenerse cuando la informacion no esta en el contexto.

## Benchmarks y rendimiento

Los datos provienen de suites propias del autor (`argus_hard_iq_v3.py` y `argus_eval_suite.py`), deterministas y sin juez LLM, ejecutadas en modo solo con `ShadowVerifyPython` desactivado sobre Intel Arc Pro B60 24 GiB (Vulkan1), NVIDIA RTX 3070 8 GiB (Vulkan0) y 32 GiB DDR4.

| Suite | Resultado | Detalle |
|---|---|---|
| v3_24hard (24 tareas, 6 dominios, max_tokens=8192) | 22/24 (91,67 %) | 0 truncamientos |
| v2_44tasks (44 tareas, 8 dominios, max_tokens=4096) | 39/44 (88,64 %) | 6/6 en codigo |
| Throughput medio | 45,3-47,5 tok/s | Pico de 67,2 tok/s |
| Arranque en frio desde NVMe | 30,16 s | — |

Desglose de dominios evaluados en v3_24hard: ARC Spatial (4), Hard Coding (4), Unseen Deduct (4), Deep Mem (4), Hard Math (4), Interact Disc (4). En v2_44tasks: Coding (6), Memory (5), Reasoning (6), Looping (5), Halluc (5) y el resto hasta 44 tareas en dominios no detallados en la informacion disponible.

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores no son comparables con leaderboards publicos porque las suites son de diseno propio y no se han validado de forma independiente.

## Requisitos de hardware

- VRAM estimada: el repo pesa 20,5 GB en Q4_K; la ejecucion verificada ocupa hasta 22,920 GiB en la GPU principal (Intel Arc Pro B60 de 24 GiB).
- GPU recomendadas: Intel Arc Pro B60 24 GiB como GPU principal (Vulkan1) y NVIDIA RTX 3070 8 GiB como secundaria (Vulkan0) en la configuracion medida. El backend es Vulkan Xe2, orientado a Intel Arc.
- Cabe en GPU consumer: si, en GPU de 24 GiB (Arc Pro B60, RTX 4090, RTX 3090) con la cuantizacion Q4_K. No cabe integro en 8 GiB; la RTX 3070 se usa como GPU auxiliar en la configuracion reportada.
- RAM del sistema: 32 GiB DDR4 en la configuracion de referencia.
- Opciones de despliegue: motor propio `llama_muse_omega` (llama.cpp b13494 con Vulkan Xe2), orquestador `muse-chimera-server.exe` y aplicacion Argus 0.7.0 para Windows. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp upstream sin el parche del autor.
- Latencia y throughput: 45,3-47,5 tok/s de media y 67,2 tok/s de pico en generacion; 30,16 s de arranque en frio desde NVMe. Los tiempos de TTFT se reportan en las suites pero no se incluyen cifras concretas en la informacion disponible.
- Almacenamiento: repo de 20,5 GB; se menciona almacenamiento NVMe para el arranque en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 Helix 30B (este) | 27,85B densos | 768K-2M segun modo | 22/24 v3_24hard; 39/44 v2_44tasks; 45-47 tok/s | other (terminos upstream Meta) | Hugging Face, 0 descargas |
| Wan0play/Qwen-4-Helix-35B (companion MoE) | no disponible | no disponible | 43/44 v2_44tasks; 126,1 tok/s | no disponible | Hugging Face (mismo autor) |
| Meta Muse Glimmer 1.5 30B (base upstream) | 30B densos | no disponible | no disponible | terminos Meta Muse Glimmer 1.5 | no disponible en la informacion |

La comparativa con modelos de terceros de la misma categoria (por ejemplo, otros densos de ~30B con capacidad multimodal) no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el repo companion del mismo autor, Qwen-4-Helix-35B, que reporta 2,7 veces mas velocidad bruta (126,1 tok/s) y 43/44 en v2_44tasks, a costa de ser un MoE de 35B.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (tag `en`); no hay datos de rendimiento multilingue.
- Los benchmarks son suites propias del autor, deterministas pero no auditadas de forma independiente; no hay resultados en MMLU, HumanEval, GSM8K ni otros leaderboards publicos, por lo que las cifras no son comparables con modelos de terceros.
- Las mediciones se hicieron con `ShadowVerifyPython` desactivado; con la verificacion sombra activada el rendimiento y la tasa de acierto pueden variar.
- La licencia es `other` y el autor remite explicitamente a los terminos de licencia upstream de Meta Muse Glimmer 1.5: es obligatorio revisarlos antes de cualquier uso comercial o redistribucion de pesos base o cuantizados.
- El stack de ejecucion es especifico de Windows y Vulkan Xe2 (Intel Arc); no se documenta soporte para Linux, CUDA ni motores estandar como vLLM, TGI u Ollama.
- La cuantizacion Q4_K implica perdida de precision frente a pesos en BF16/FP16; no se reportan evaluaciones comparativas entre cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (19 de diciembre de 2026): no hay validacion de la comunidad ni historial de mantenimiento.
- El modelo base es de Meta y el stack (motor, orquestador, Argus) es de un autor individual; la cadena de confianza en produccion depende de auditar el codigo del motor parcheado y del orquestador.
- Riesgo de alucinacion: la suite Halluc (5 tareas) evalua rechazo de APIs y hechos falsos, pero no se detalla la tasa de fallo por tarea; en dominios fuera de los evaluados el riesgo no esta cuantificado.
- Los modos de contexto de 768K-2M dependen de configuraciones especificas (Ortho-Council de 5 slots, Lossless Shadow Vault) y de hardware con VRAM suficiente; el comportamiento en contextos intermedios no esta documentado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wan0play/Muse-Glimmer-1.5-Helix-30B
- Repo companion MoE: https://huggingface.co/Wan0play/Qwen-4-Helix-35B
- Canal del creador: https://www.youtube.com/@UnbiasedByDefault
- Guia visual PDF: ./docs/Muse_Glimmer_1.5_Helix_30B_Visual_Guide.pdf (relativa al repo)
- Referencia tecnica completa: ./argus/ARGUS_TECHNICAL_REFERENCE.md (relativa al repo)
- Suites de evaluacion: benchmarks/ (`argus_hard_iq_v3.py`, `argus_eval_suite.py`, relativas al repo)
