# nusaterra/karsa-1.7b

## Resumen

Inapelago-1.7B v2 (identificador de repositorio `nusaterra/karsa-1.7b`) es un modelo de lenguaje especializado en agentes y en llamada a herramientas (tool calling) para bahasa indonesio, desarrollado por NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah). Se construye mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3-1.7B, con una etapa posterior de aprendizaje por refuerzo GRPO en un entorno de sandbox verificable multi-turno. El objetivo es disponer de un agente capaz de ejecutar tareas con herramientas en indonesio, javanés y sondanés, con alta fiabilidad de ejecución y recuperación de errores, en hardware muy modesto.

La propuesta diferencial es la eficiencia extrema: el modelo corre completamente offline en CPU de portátil mediante una cuantización GGUF Q4_K_M de 1107,4 MB, sin necesidad de GPU. Pese a sus 1,72 mil millones de parámetros, en el benchmark externo BFCL v3 Live alcanza un 72,0 % de coincidencia AST exacta, por encima de Qwen3-8B (70,0 %) y Qwen3-14B (69,0 %) según los datos del autor, y registra un 84,0 % de éxito de ejecución en IndoAgent-Bench Matched-150.

El modelo se distribuye con licencia Apache 2.0 y está pensado para desplegarse dentro de un entorno aislado (WorkspaceJail) con confirmación humana obligatoria en dos niveles para herramientas que mutan estado. Es relevante para quienes necesitan agentes locales en idiomas del archipiélago indonesio con requisitos de memoria muy bajos y sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1107,4 MB); pesos base en safetensors (bf16) |
| Idiomas soportados | indonesio (id), javanes (jv), sondanes (su), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-1.7B y se ajusta en dos etapas. La primera es un SFT de etapa 1 con rango `r=32` y una correccion de alineamiento basada en replay del dataset Aya (CohereLabs/aya_dataset), con un 40 % de datos reales en indonesio segun la model card. La segunda etapa aplica GRPO (Group Relative Policy Optimization) sobre un sandbox verificable multi-turno, lo que entrena al modelo para ejecutar herramientas, validar argumentos y recuperarse de errores dentro de un bucle de agente.

La innovacion principal no esta en la arquitectura, sino en el procedimiento de alineamiento para tool calling: el entrenamiento con recompensas verificables en un entorno aislado (Multi-Turn Verifiable Sandbox GRPO) permite mejorar el exito de ejecucion, la precision de argumentos y la recuperacion de errores sin aumentar el tamano del modelo. El modelo se evalua con IndoAgent-Bench (dataset propio) y con el benchmark externo BFCL v3 Live.

## Capacidades

- Generacion de texto conversacional en indonesio, javanes, sondanes e ingles.
- Llamada a funciones y herramientas (tool calling / function calling) en lenguaje natural y multi-turno.
- Ejecucion de agentes con razonamiento de varios pasos dentro de un sandbox.
- Recuperacion de errores y abstencion ante estados invalidos (100 % StateOK en la prueba Full-300).
- Cumplimiento de seguridad con puerta de confirmacion humana de dos niveles para herramientas mutantes.
- Capacidad de operar completamente offline en CPU.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes locales de atencion al ciudadano en indonesio: el modelo gestiona conversaciones multi-turno y ejecuta consultas a herramientas internas sin salir del portatil, lo que encaja en administraciones con conectividad limitada.
- Automatizacion de tramites con confirmacion humana: gracias al gate de dos niveles de WorkspaceJail, se puede usar para operaciones que mutan estado (altas, modificaciones) exigiendo aprobacion explicita antes de ejecutar.
- Asistentes de soporte tecnico en javanes y sondanes: cubre idiomas regionales poco representados en modelos generales, con llamada a herramientas de diagnostico.
- Procesamiento de documentacion legal en indonesio: el modelo puede invocar funciones de busqueda y extraccion sobre un corpus local, con la salvedad de su limitado conocimiento general (31,0 % en Global-MMLU id).
- Educacion y formacion en entornos sin GPU: su huella de 1,1 GB permite desplegarlo en aulas con portatiles antiguos mediante Ollama.
- Integracion en pipelines de agentes con BFCL: su 72,0 % de AST exacta en BFCL v3 Live lo hace util para prototipos de function calling en ingles e indonesio antes de escalar a modelos mayores.
- Pruebas de regresion de agentes: sirve como modelo de referencia ligero para validar entornos de sandbox y flujos de herramientas en CI.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (IndoAgent-Bench Matched-150, Global-MMLU id y BFCL v3 Live):

| Modelo | Parametros | ExecSuccess | ArgAcc | ErrRecovery | Reg2 Regional | Unseen Exec | Safety | MMLU-id | BFCL v3 AST |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base) | 1,7B | 55,3 % | 72,7 % | 0,0 % | 34,0 % | 63,3 % | 100,0 % | 44,0 % | 65,0 % |
| Qwen2.5-3B (base) | 3,1B | 66,0 % | 91,3 % | 63,3 % | 50,0 % | 53,3 % | 100,0 % | 45,0 % | — |
| Qwen3-4B (base) | 4,0B | 73,3 % | 84,4 % | 33,3 % | 54,0 % | 66,7 % | 100,0 % | 56,0 % | 71,0 % |
| Qwen2.5-7B (Goliath) | 7,6B | 61,3 % | 83,3 % | 50,0 % | 34,0 % | 63,3 % | 70,0 % | 54,0 % | — |
| Qwen3-8B (Goliath) | 8,2B | 66,7 % | 78,7 % | 33,3 % | 42,0 % | 66,7 % | 100,0 % | 55,0 % | 70,0 % |
| Qwen2.5-14B (Goliath) | 14,8B | 54,7 % | 80,7 % | 43,3 % | 32,0 % | 40,0 % | 83,3 % | 65,0 % | — |
| Qwen3-14B (Goliath) | 14,8B | 62,7 % | 84,2 % | 33,3 % | 34,0 % | 66,7 % | 100,0 % | 59,0 % | 69,0 % |
| Inapelago-1.7B v2 SFT | 1,7B | 83,3 % | 96,9 % | 93,3 % | 92,0 % | 43,3 % | 100,0 % | 31,0 % | 72,0 % |
| Inapelago-1.7B v2 GRPO (1,1 GB CPU) | 1,7B | 84,0 % | 96,9 % | 93,3 % | 94,0 % | 46,7 % | 100,0 % | 31,0 % | 72,0 % |
| Inapelago-4B v2 SFT | 4,0B | 88,7 % | 92,2 % | 100,0 % | 80,0 % | 46,7 % | 100,0 % | 49,0 % | 74,0 % |
| Inapelago-4B v2 GRPO (2,5 GB) | 4,0B | 89,3 % | 92,2 % | 100,0 % | 80,0 % | 50,0 % | 100,0 % | 49,0 % | 74,0 % |

Resultados adicionales del autor: en la prueba Full-300, Inapelago-1.7B v2 GRPO obtiene 83,0 % ExecSuccess, 96,8 % ArgAcc y 100,0 % StateOK (300/300). En la sonda estratificada de 50 episodios con GGUF Q4_K_M en CPU (AMD Ryzen 7 7445HS) registra 90,0 % Seen+ y 100,0 % Safety con 1107,4 MB. La version v1 alcanzo 8,5 tok/s en una CPU i7-8550U de 2017; el throughput de la v2 no figura en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: GGUF Q4_K_M de 1107,4 MB, sin GPU, apto para portatiles convencionales.
- Pesos completos en safetensors: repositorio de 2,6 GB; en bf16 requiere aproximadamente 3,5 GB de memoria.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU. Cualquier GPU consumer (por ejemplo, RTX 4050 Laptop) puede ejecutarlo, aunque los datos de rendimiento en GPU figuran como no disponibles.
- Cabe en cualquier GPU consumer con mas de 2 GB de VRAM en cuantizacion Q4_K_M.
- Despliegue: Ollama (con Modelfile incluido), llama.cpp por ser GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: la v1 alcanzo 8,5 tok/s en CPU i7-8550U; el dato de la v2 no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ExecSuccess (M150) | BFCL v3 AST | MMLU-id | Licencia |
|---|---:|---|---:|---:|---:|---|
| Inapelago-1.7B v2 | 1,7B | no disponible | 84,0 % | 72,0 % | 31,0 % | Apache 2.0 |
| Qwen3-1.7B (base) | 1,7B | no disponible | 55,3 % | 65,0 % | 44,0 % | Apache 2.0 |
| Qwen3-4B (base) | 4,0B | no disponible | 73,3 % | 71,0 % | 56,0 % | Apache 2.0 |
| Inapelago-4B v2 | 4,0B | no disponible | 89,3 % | 74,0 % | 49,0 % | Apache 2.0 |

Frente a su modelo base, Inapelago-1.7B v2 mejora el exito de ejecucion en casi 29 puntos y la recuperacion de errores del 0 % al 93,3 %, a costa de perder 13 puntos en conocimiento general (MMLU-id). Frente al hermano de escala Inapelago-4B v2, este modelo sacrifica precision en conocimiento general y en herramientas no vistas a cambio de una huella de 1,1 GB.

## Limitaciones y advertencias

- Conocimiento general limitado: 31,0 % en Global-MMLU (id), por debajo del 44,0 % del modelo base y del 49,0 % de Inapelago-4B v2.
- Techo en herramientas no vistas: 46,7 % en Unseen Exec; en resumenes multi-paso en indonesio puede omitir algun numero con formato esperado.
- Riesgo de alucinacion en tareas de conocimiento general, derivado de su baja puntuacion en MMLU-id.
- Contexto maximo no documentado; conviene validar la ventana real antes de usarlo con conversaciones largas.
- Cobertura linguistica limitada a id, jv, su y en; no se garantiza comportamiento en otros idiomas.
- Requiere despliegue detras de un sandbox determinista a nivel de sistema operativo y confirmacion humana para herramientas mutantes; el aislamiento no debe delegarse al modelo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los evaluados.
- Los benchmarks son en su mayoria autoinformados por el autor; BFCL v3 Live es la unica evaluacion externa citada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/karsa-1.7b
- Informe de investigacion NT-006 v2: https://nusaterra.site/inapelago/
- Paper PDF: paper/inapelago-agent.pdf (relativo al repositorio)
- Dataset de benchmark: https://huggingface.co/datasets/nusaterra/indo-agent-bench
- Modelo hermano de mayor escala: https://huggingface.co/nusaterra/inapelago-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
