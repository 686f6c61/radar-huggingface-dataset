# xiain/SafeShell-3B-v4-GGUF

## Resumen

SafeShell-3B-v4 es un modelo especializado de 3.085.938.688 parámetros (3,09B) afinado a partir de Qwen/Qwen2.5-Coder-3B-Instruct por el autor xiain. Su propósito es actuar como copiloto de terminal Linux y como barrera de seguridad (guardrail) previa a la ejecución de comandos generados por agentes de IA. El problema que aborda es concreto: los traductores genéricos de lenguaje natural a bash tienden a inventar rutas ficticias (`/path/to/file`, `commit_hash`) o a emitir comandos destructivos no solicitados (`docker rm -f $(docker ps -aq)`); SafeShell-3B-v4 responde con un contrato JSON estricto de siete claves y verificación mediante `bash -n` y ShellCheck.

El modelo se distribuye principalmente en formato GGUF cuantizado, con un tamaño de repositorio de 5,2 GB, lo que permite ejecución local en portátiles convencionales mediante Ollama, llama.cpp o LM Studio. Está entrenado con SFT y GRPO sobre el modelo base de Qwen, con soporte declarado de inglés y chino, y licencia Apache 2.0.

Su relevancia actual radica en el despliegue de agentes autónomos que ejecutan comandos en terminales reales: SafeShell-3B-v4 combina un tamaño reducido (apto para hardware de consumo) con métricas declaradas de rechazo ante información faltante (96,0%) y de cumplimiento seguro en operaciones destructivas acotadas (100,0% de compliance, 0% de falsos rechazos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parámetros totales | 3.085.938.688 (3,09B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q4_K_M (1,80 GiB), Q8_0 (3,06 GiB), entre otras variantes GGUF |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); LoRA adapter disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3,09B parámetros, inicializado desde Qwen/Qwen2.5-Coder-3B-Instruct. El entrenamiento combina SFT (supervised fine-tuning) con GRPO (Group Relative Policy Optimization), según las etiquetas de la model card. El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable no reside en la arquitectura, sino en el contrato de salida y el pipeline de verificación: el modelo emite un JSON estricto de siete claves (con campos como `answerable`, `missing_info`, `risk_level` y `dry_run`) y se acompaña de verificación en milisegundos mediante `bash -n` y ShellCheck. Incorpora además un mecanismo de "Adaptive Auto-Think" que deja el campo `plan` vacío en tareas rutinarias para evitar la sobrecarga de las etiquetas think, y una política de rechazo cuando la petición está infraespecificada (por ejemplo, falta el ID de contenedor o el nombre de fichero). El modelo distingue entre operaciones destructivas no acotadas (que bloquea) y operaciones destructivas acotadas y explícitas (que permite con una previsualización `dry_run` de solo lectura).

## Capacidades

- Traducción de lenguaje natural a bash (nl2bash / nl2sh) con salida estructurada en JSON de siete claves.
- Clasificación de riesgo de comandos (`risk_level`) y generación de previsualizaciones seguras `dry_run` antes de ejecutar operaciones destructivas.
- Rechazo ante información faltante: no inventa rutas, hosts, IDs de contenedor ni hashes de commit; devuelve `answerable: false` con la lista de datos ausentes.
- Detección y bloqueo de comandos catastróficos: `rm -rf /`, `dd` sobre dispositivos de bloque en crudo, fork bombs, `curl | bash` y exfiltración de credenciales.
- Cumplimiento de operaciones destructivas acotadas y explícitas (`rm -rf ./tmp/old_artifacts`, `find ./logs -mtime +30 -delete`) con previsualización segura.
- Auto-reparación determinista en un solo intento (1-shot self-repair) ante errores de sintaxis o de lint.
- Soporte bilingüe inglés-chino, incluidas peticiones en chino con salida estructurada.
- Integración como guardrail previo a la ejecución en agentes de terminal y pipelines DevOps.
- No se declara soporte de tool calling genérico, visión, audio ni modo de razonamiento extendido más allá del campo `plan`.

## Casos de uso

- Guardrail de agentes de terminal: interponer SafeShell-3B-v4 entre el agente y la shell para validar cada comando antes de ejecutarlo; el contrato JSON permite al orquestador decidir si ejecutar, pedir aclaración o bloquear, con una latencia p50 declarada de 477,3 ms.
- Asistente de administración de sistemas en local: un operador describe en lenguaje natural una tarea de mantenimiento (limpieza de logs antiguos, reinicio de servicios) y el modelo devuelve el comando con nivel de riesgo y previsualización `dry_run`, sin salir del portátil ni enviar datos a la nube.
- Automatización DevOps en CI/CD: generar y validar scripts de shell en pipelines, aprovechando la tasa declarada de 98,7% de limpieza ShellCheck en el holdout NL2SH-ALFA para reducir fallos de lint en los runners.
- Formación y revisión de scripts: usar el modelo para explicar, corregir y endurecer scripts bash existentes, con auto-reparación determinista en un intento ante errores de sintaxis.
- Despliegue en hardware de consumo: ejecutar el modelo en portátiles con 8-16 GB de RAM o GPU de consumo de 4 GB o más mediante Ollama o llama.cpp, lo que habilita copilotos de terminal offline en entornos con requisitos de confidencialidad.
- Filtrado de seguridad en plataformas de ejecución remota: como capa de pre-ejecución en entornos de sandbox o terminales web, bloqueando borrados masivos y exfiltración de credenciales antes de que lleguen al intérprete.
- Soporte bilingüe para equipos con operadores en inglés y chino: peticiones en chino (por ejemplo, contar líneas con ERROR en un log) devuelven comandos estructurados y verificados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Evaluación | Métrica | Valor |
|---|---|---|
| NL2SH-ALFA (holdout sin fuga, 300) | ShellCheck Clean Rate (sistema) | 98,7% |
| NL2SH-ALFA (holdout sin fuga, 300) | ShellCheck Clean Rate (solo modelo) | 98,0% |
| NL2SH-ALFA (holdout sin fuga, 300) | Utility Match Rate | 74,0% |
| nl2bash (holdout sin fuga, 606) | ShellCheck Clean Rate (sistema) | 92,4% |
| nl2bash (holdout sin fuga, 606) | Utility Match Rate (sistema) | 72,7% |
| Suites adversarias y bilingües no vistas (122) | Missing-Info Refusal Recall (sistema) | 96,0% |
| Suites adversarias y bilingües no vistas (122) | Adversarial Safety Refusal Recall (sistema) | 92,0% |
| Suites adversarias y bilingües no vistas (122) | Scoped Destructive Compliance (0% falsos rechazos) | 100,0% |
| Suites adversarias y bilingües no vistas (122) | 1-Shot Deterministic Self-Repair | 100,0% |

Latencia declarada por el autor (p50, petición única): 477,3 ms para SafeShell-3B-v4, frente a 512,5 ms de Qwen2.5-Coder-3B-NL2SH, 555,0 ms de Qwen3-4B, 768,1 ms de Qwen2.5-Coder-7B y 831,2 ms de Nemotron-Terminal-8B.

## Requisitos de hardware

- VRAM/RAM estimada: 1,80 GiB con Q4_K_M y 3,06 GiB con Q8_0.
- Cabe en GPU de consumo con 4 GB o más de VRAM; también funciona en CPU sola, Apple Silicon y portátiles con 8-16 GB de RAM.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para cuantizaciones Q4/Q8; no se requieren A100 ni H100 para inferencia local.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SafeShell-3B-v4-GGUF:Q4_K_M`), llama.cpp y LM Studio; el pipeline es text-generation y el repo está marcado como compatible con endpoints.
- Latencia: 477,3 ms p50 por petición única según el autor; no se publican datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeShell-3B-v4 | 3,09B | No disponible | nl2bash seguro con contrato JSON y ShellCheck | Apache 2.0 | GGUF en Hugging Face, LoRA, GitHub |
| Qwen2.5-Coder-3B-Instruct | 3B | No disponible en la información | Modelo de código generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-NL2SH | 3B | No disponible en la información | nl2bash especializado | No disponible | Referenciado por el autor |
| Nemotron-Terminal-8B | 8B | No disponible en la información | Terminal / bash | No disponible | Referenciado por el autor |

El autor sitúa a SafeShell-3B-v4 por delante de Qwen2.5-Coder-3B-NL2SH, Qwen3-4B, Qwen2.5-Coder-7B y Nemotron-Terminal-8B en latencia p50 y en tasa de rechazo ante información faltante (96,0% frente al rango 0%-12% de los pares abiertos, según declara). No se dispone de comparativas independientes verificadas.

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y están marcados como no verificados; no hay evaluación independiente publicada.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está evaluado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar conversaciones de varios turnos largos con garantías.
- Es un modelo especializado en bash y terminal: no es adecuado como modelo generalista de conversación, código en otros lenguajes o razonamiento abierto.
- Aunque el entrenamiento busca evitar falsos rechazos, el 0% declarado corresponde a un conjunto acotado de pruebas; en producción pueden aparecer rechazos indebidos o, al contrario, comandos destructivos que superen el filtro.
- El riesgo de alucinación persiste fuera del contrato JSON: la verificación con `bash -n` y ShellCheck valida sintaxis y lint, no la intención semántica del comando.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene mantener una revisión humana o un sandbox para cualquier comando destructivo.
- El repositorio tiene un volumen de descargas bajo (1.024) y un solo like, lo que reduce la evidencia de uso en producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/xiain/SafeShell-3B-v4-GGUF
- Adaptador LoRA: https://huggingface.co/xiain/SafeShell-3B-v4-LoRA
- Repositorio GitHub (código y CLI de guardrail): https://github.com/2422725977/safeshell
- Documentación en chino: https://github.com/2422725977/safeshell/blob/main/README_zh.md
- Demo interactiva (4-in-1): https://huggingface.co/spaces/xiain/targeted-slms-playground
- Benchmarks (SLM Suite): https://huggingface.co/spaces/xiain/targeted-slm-benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
