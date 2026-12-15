# thuva4/qwen3-4b-session-memory-4bit-mlx

## Resumen

`thuva4/qwen3-4b-session-memory-4bit-mlx` es un ajuste fino (SFT mediante QLoRA) de `Qwen/Qwen3-4B` orientado a una tarea muy concreta: mantener y actualizar un fichero de memoria de sesion en Markdown acotado (300 palabras) a partir de transcripciones de agentes de programacion. El modelo lo publica el usuario `thuva4` y se distribuye en cuantizacion 4-bit MLX (4,501 bits por peso, 2,1 GiB en disco) para ejecucion en Apple Silicon. Su proposito es actualizar la memoria "out of band", sin compactar el chat activo ni invalidar las caches de prefijo del prompt, lo que evita reenviar contexto completo en cada turno.

El modelo se apoya en una arquitectura transformer densa heredada de Qwen3-4B, con el contrato de prompt especifico de la tarea y el modo `/no_think` desactivado por defecto. La relevancia practica esta en su perfil de recursos: 2,4 GB residentes en memoria, latencia mediana de 11,6 s en un Apple M5 Pro y 83/83 de cumplimiento de esquema en la evaluacion del autor, con 10 alucinaciones frente a 47 de un modelo mucho mayor (`Qwen4-35B-A3B-4bit`). Es un ejemplo de ajuste fino de nicho sobre un modelo pequeno para una tarea de ingenieria de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | 4-bit MLX (4,501 bits/peso, NF4); el autor menciona ademas una variante Q4_K_M GGUF usada en evaluacion con Ollama |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 2,1 GiB en disco |
| Libreria / runtime | mlx, mlx-lm, oMLX |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de ajuste | QLoRA 4-bit NF4 (r=32, lora_alpha=64), SFT con 691 ejemplos |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer denso de 4.000 millones de parametros. Sobre el se aplico un ajuste fino supervisado (SFT) mediante QLoRA en 4-bit NF4 con rango 32 y `lora_alpha=64`. El conjunto de entrenamiento consta de 691 ejemplos SFT: 580 sintetizados por modelos frontera y 111 trayectorias privadas saneadas. La perdida se aplica solo sobre la completacion del asistente (assistant-only completion loss masking), de modo que el modelo aprende a emitir exclusivamente el Markdown de memoria actualizada.

El checkpoint publicado corresponde a `run2_qlora_e2`, `checkpoint-88`, y se distribuye cuantizado a 4-bit en MLX. La innovacion tecnica no esta en la arquitectura, sino en el diseno de la tarea: el modelo recibe una memoria previa y un fragmento de transcripcion (`session_chunk`) y devuelve un `# Session Memory` con cuatro secciones fijas (`## Decisions`, `## Repo Facts & Commands`, `## Pitfalls & Gotchas`, `## Open Threads`). Las reglas del contrato exigen que toda ruta, comando, flag o simbolo entre comillas invertidas aparezca literalmente en la entrada, que se conserven los hechos duraderos y se elimine el ruido transitorio, y que la salida no supere las 300 palabras. El prompt recomienda `/no_think` y `temperature=0`.

## Capacidades

- Generacion de texto en ingles con salida estructurada en Markdown y esquema fijo de cuatro encabezados.
- Actualizacion incremental de memoria de sesion: fusiona hechos duraderos, sustituye decisiones obsoletas y cierra hilos abiertos.
- Cumplimiento estricto de esquema: 83/83 en la evaluacion del autor bajo configuracion `minimal` con `/no_think`.
- Grounding de identificadores: restringe rutas, comandos y simbolos a los presentes en la entrada, con 10 alucinaciones registradas frente a 47 de un modelo mayor.
- Control de presupuesto de longitud: objetivo de 300 palabras, con 80/83 chunks dentro del limite (3/83 lo exceden ligeramente).
- Modo sin razonamiento (`/no_think`) y soporte del modo con etiquetas think heredado de Qwen3 (evaluado en el modelo base, no en el ajustado).
- Integracion con agentes de programacion como actualizador de memoria fuera de banda, sin tocar el hilo activo.
- No se documentan capacidades de tool calling, vision, audio ni agentes multi-paso generales.

## Casos de uso

- Memoria persistente de agentes de programacion: el modelo se invoca tras cada bloque de transcripcion para reescribir `memory.md` con decisiones, comandos y trampas del repositorio, manteniendo el contexto del chat intacto y preservando las caches de prefijo del prompt.
- Orquestacion de sesiones largas sin compactacion: al no requerir reescritura del historial activo, permite continuar conversaciones de muchas horas con un fichero de memoria de 300 palabras en lugar de truncar o resumir el dialogo completo.
- Pipelines de CI/CD para documentacion de repositorio: a partir de logs de ejecucion y transcripciones de agentes, genera un resumen estructurado de comandos y hechos del proyecto que puede versionarse en el propio repositorio.
- Asistentes locales en Apple Silicon: con 2,4 GB residentes y 11,6 s de mediana por actualizacion en un M5 Pro, es viable ejecutarlo en portatiles con memoria unificada sin GPU dedicada.
- Extraccion de conocimiento operativo de incidencias: procesa transcripciones de depuracion y conserva solo las trampas y decisiones relevantes, descartando ruido transitorio, para alimentar runbooks internos.
- Evaluacion y benchmarking de tecnicas de memoria: el repositorio `thuva4/session-memory-llm` incluye un harness con 17 sesiones y 83 chunks y 132 aserciones exactas, util como banco de pruebas para comparar estrategias de memoria entre modelos.
- Prototipado de flujos con requisitos de esquema estricto: su 83/83 de cumplimiento de esquema lo hace adecuado para validar integraciones donde la salida debe parsearse sin reintentos.

## Benchmarks y rendimiento

Evaluacion del autor sobre un Apple M5 Pro (64 GB de memoria unificada) con oMLX, temperatura 0,0 y modo think desactivado salvo indicacion. La columna `Kept` mide aserciones `must_retain` superadas sobre 132 exactas. `Final (untouched)` indica sesiones finales correctas sobre sesiones no tocadas durante el sondeo de Epoch-2.

| Configuracion | Final (untouched) | Chunks | Schema | Kept (de 132) | Alucinaciones | Mediana · RAM |
|---|---:|---:|---:|---:|---:|---|
| Base Qwen3-4B (`minimal`, `/no_think`) | 0/17 (0/12) | 3/83 | 61/83 | 32 (24%) | 62 | 4,6 s · 2,4 GB |
| Base Qwen3-4B (`1-shot`, `/no_think`) | 0/17 (0/12) | 7/83 | 83/83 | 46 (35%) | 5 | 4,1 s · 2,4 GB |
| Base Qwen3-4B (`1-shot`, `/think`) | 1/17 (1/12) | 10/83 | 81/83 | 44 (33%) | 42 | 11,3 s · 2,4 GB |
| FT 4B (`Colab bf16`, `minimal`, `/no_think`) | n/a | 17/83 | 79/83 | 72 (55%) | 16 | 23,2 s · 7,5 GiB |
| FT 4B (`4-bit MLX`, `minimal`, `/no_think`) | 3/17 (2/12) | 14/83 | 83/83 | 74 (56%) | 10 | 11,6 s · 2,4 GB |
| FT 4B (`4-bit MLX`, `1-shot`, `/no_think`) | 1/17 (1/12) | 13/83 | 83/83 | 60 (45%) | 17 | 6,0 s · 2,4 GB |
| FT 4B (`Q4_K_M GGUF`, Ollama `minimal`) | 1/17 (0/12) | 11/83 | 64/83 | 45 (34%) | 18 | 6,4 s · 3,9 GB |
| Qwen4-35B-A3B-4bit (`1-shot`, `/no_think`) | 4/17 (4/12) | 30/83 | 81/83 | 107 (81%) | 47 | 6,4 s · 30,4 GB |

Notas del autor: en las 12 sesiones no tocadas durante el sondeo de 5 sesiones de Epoch-2 (59 chunks), el FT 4B en 4-bit MLX con `minimal` supero 6/59 chunks (empatando con Base 4B 1-shot), 2/12 turnos finales (frente a 0/12) y 50/94 (53%) de hechos tempranos (frente a 40/94, 43%). El modelo `Qwen4-35B-A3B-4bit` sigue siendo superior en retencion global (83% en no tocadas, mediana 6,4 s, p95 8,5 s), mientras que el FT 4B gana en huella de memoria, cumplimiento de esquema no solicitado (83/83) y menor numero de nombres de codigo inventados (10 frente a 47).

## Requisitos de hardware

- VRAM/memoria unificada: 2,4 GB residentes en oMLX para la cuantizacion 4-bit MLX; 2,1 GiB en disco. La variante bf16 evaluada en Colab requirio 7,5 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada (evaluado en Apple M5 Pro de 64 GB); el runtime MLX esta orientado a chips de Apple. No hay datos publicados para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama media y alta; no hay datos de ejecucion en RTX 4090 u otras GPU de consumo con MLX.
- Opciones de despliegue: `mlx_lm.server`, oMLX y la libreria `mlx-lm` en Python. El autor menciona una variante Q4_K_M GGUF ejecutable con Ollama (3,9 GB residentes en la evaluacion).
- Latencia y throughput: mediana de 11,6 s por actualizacion en la configuracion `minimal` y 6,0 s con `1-shot` sobre Apple M5 Pro; no se publica throughput en tokens por segundo.
- Alternativa de cuantizacion: el autor reporta que la version Q4_K_M GGUF en Ollama rinde peor en esquema (64/83 frente a 83/83) y retencion (45 frente a 74) que la 4-bit MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Kept (de 132) | Schema | Alucinaciones | Licencia | Runtime |
|---|---|---|---|---|---|---|---|
| FT 4B 4-bit MLX (este) | 4B | no disponible | 74 (56%) | 83/83 | 10 | Apache-2.0 | MLX / Apple Silicon |
| Base Qwen3-4B 1-shot `/no_think` | 4B | no disponible | 46 (35%) | 83/83 | 5 | Apache-2.0 | MLX / Apple Silicon |
| FT 4B Q4_K_M GGUF (Ollama) | 4B | no disponible | 45 (34%) | 64/83 | 18 | Apache-2.0 | Ollama |
| Qwen4-35B-A3B-4bit 1-shot `/no_think` | 35B (A3B) | no disponible | 107 (81%) | 81/83 | 47 | no disponible | oMLX |

La comparativa se limita a las configuraciones evaluadas por el autor en la misma suite. No se dispone de datos de otros modelos de memoria de sesion o de ajustes equivalentes para establecer una comparacion externa.

## Limitaciones y advertencias

- Techo en tareas multi-chunk: incluso tras el ajuste, el pase de turno final en sesiones no tocadas es de 2/12 (3/17 en total) y el pase por chunk empata con el modelo base en modo 1-shot (6/59).
- Presupuesto de palabras: 3/83 chunks (80/83 conformes) superan ligeramente el limite de 300 palabras en configuracion `minimal` con `/no_think`.
- Alucinacion de identificadores: aunque reducida (10 casos frente a 47 del modelo mayor), existe riesgo de inventar rutas, comandos o simbolos no presentes en la entrada.
- Idioma: entrenado y evaluado solo en ingles; el soporte multilingue no esta documentado.
- Uso especializado: el ajuste esta orientado a la tarea de actualizacion de memoria con un contrato de prompt concreto; el rendimiento fuera de ese contrato no esta medido.
- Dependencia de runtime: los pesos estan en formato MLX, por lo que el despliegue fuera de Apple Silicon requiere conversion o el uso de la variante GGUF, que rinde peor en la evaluacion del autor.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el autor no documenta garantias ni soporte y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- Caveat de evaluacion: el script de evaluacion en Colab registro la tasa estricta de todos los chunks superados (0/17) en lugar de la tasa de turno final, por lo que las cifras entre configuraciones no son directamente homogeneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thuva4/qwen3-4b-session-memory-4bit-mlx
- Codigo del experimento y harness de evaluacion: https://github.com/thuva4/session-memory-llm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
