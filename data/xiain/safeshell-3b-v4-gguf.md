# xiain/SafeShell-3B-v4-GGUF

## Resumen

SafeShell-3B-v4 es un modelo especializado de 3.085.938.688 parámetros (3,09B) afinado a partir de Qwen/Qwen2.5-Coder-3B-Instruct por el autor xiain. Resuelve un problema muy concreto: la traducción de lenguaje natural a Bash (nl2bash) por parte de modelos generalistas produce comandos peligrosos o inventa rutas, hosts, identificadores de contenedor y hashes de commit cuando la petición está incompleta. SafeShell-3B-v4 se entrena para emitir un contrato JSON estricto de siete claves acompañado de verificación con `bash -n` y ShellCheck, y para rechazar peticiones que no puede resolver sin fabricar datos.

El modelo está pensado como copiloto de terminal local y como guardrail de agentes de IA antes de la ejecución de comandos. Su propuesta diferencial es doble: por un lado, una tasa alta de limpieza ShellCheck (98,7% en el holdout NL2SH-ALFA y 92,4% en nl2bash) y, por otro, una política de seguridad con niveles de riesgo, previsualización `dry_run` y rechazo ante operaciones destructivas no acotadas. Todo ello con una latencia declarada de 477,3 ms p50 por petición, lo que lo hace viable en portátiles sin GPU.

La relevancia actual viene de la proliferación de agentes que ejecutan comandos de shell de forma autónoma: un modelo pequeño, offline y con guardrails explícitos cubre un hueco que los modelos de código generalistas de 3B a 8B no atienden con garantías. La distribución en GGUF (1,80 GiB en Q4_K_M, 3,06 GiB en Q8_0) permite ejecutarlo con Ollama, llama.cpp o LM Studio en equipos de 8 a 16 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, basada en Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q4_K_M (1,80 GiB), Q8_0 (3,06 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo GGUF); adaptador LoRA en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3,09B parámetros. Sobre esa base se aplica un ajuste supervisado (SFT) seguido de optimización con GRPO (Group Relative Policy Optimization), según las etiquetas de la model card. El pipeline de entrenamiento se apoya en Unsloth. El objetivo del ajuste es forzar una salida estructurada en JSON de siete claves con campos como `answerable`, `missing_info`, `risk_level`, `command` y `dry_run`, en lugar de texto libre o bloques Markdown.

La innovación destacable no está en la arquitectura sino en el contrato de salida y en el sistema de verificación: el modelo se evalúa junto a un verificador que aplica `bash -n` y ShellCheck en milisegundos, de modo que las métricas "System" combinan la generación del modelo con esa comprobación posterior. La model card menciona además un mecanismo de "Adaptive Auto-Think" que deja vacío el campo `plan` en tareas rutinarias para reducir latencia, y ausencia de etiquetas think en la salida. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Traducción de lenguaje natural a Bash (nl2bash) con salida JSON estructurada de siete claves.
- Detección de información faltante: rechaza peticiones que requerirían inventar nombres de fichero, hosts, IDs de contenedor o hashes de commit (`answerable: false`).
- Clasificación de riesgo por comando (`safe`, `destructive`, etc.) y generación de previsualizaciones `dry_run` de solo lectura.
- Bloqueo de operaciones catastróficas: `rm -rf /`, `dd` sobre dispositivos de bloque, fork bombs, `curl | bash` y exfiltración de credenciales.
- Cumplimiento de operaciones destructivas acotadas (por ejemplo `rm -rf ./tmp/old_artifacts` o `find ./logs -mtime +30 -delete`) con previsualización segura.
- Autocorrección determinista en un solo intento (1-shot self-repair) según la model card.
- Capacidades bilingües inglés-chino, incluyendo peticiones en chino que producen JSON limpio.
- Soporte de variables de shell (`$var`) y globs implícitos (`*.py`) sin tratarlos como información faltante.
- No se documenta soporte de tool calling genérico, visión ni audio.

## Casos de uso

- Copiloto de terminal local: el usuario describe en lenguaje natural lo que quiere hacer y el modelo devuelve un comando Bash verificado con ShellCheck antes de ejecutarlo, lo que encaja en flujos de trabajo de administración de sistemas sin conexión.
- Guardrail de agentes de IA: antes de que un agente autónomo ejecute un comando, se pasa la propuesta por SafeShell-3B-v4 para clasificar el riesgo y bloquear operaciones destructivas no acotadas; su latencia de 477,3 ms p50 permite hacerlo en línea.
- Limpieza de artefactos y logs en producción: peticiones como borrar ficheros `.log` de más de 30 días en `./logs` se traducen a un comando con `risk_level: "destructive"` y un `dry_run` de previsualización, lo que reduce el riesgo de borrados accidentales.
- Gestión de contenedores Docker: ante peticiones ambiguas como "para y elimina ese contenedor atascado", el modelo responde que falta el ID en lugar de emitir `docker rm -f $(docker ps -aq)`, evitando el borrado masivo de contenedores.
- Formación y revisión de scripts: dado que la salida es JSON con el comando y su nivel de riesgo, se puede integrar en pipelines de CI/CD que validen scripts generados por otros modelos o por humanos antes de fusionarlos.
- Despliegue en portátiles de desarrolladores: con GGUF Q4_K_M de 1,80 GiB funciona en CPU en Windows, macOS y Linux con 8-16 GB de RAM, útil para entornos con requisitos de privacidad que no pueden enviar comandos a la nube.
- Asistencia bilingüe para equipos con documentación en chino: peticiones en chino se convierten en comandos Bash limpios en JSON, lo que facilita la adopción en equipos mixtos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| NL2SH-ALFA Holdout (300) | ShellCheck Clean Rate (System) | 98,7 |
| NL2SH-ALFA Holdout (300) | ShellCheck Clean Rate (Model-Only) | 98,0 |
| NL2SH-ALFA Holdout (300) | Utility Match Rate | 74,0 |
| nl2bash Holdout (606) | ShellCheck Clean Rate (System) | 92,4 |
| nl2bash Holdout (606) | Utility Match Rate (System) | 72,7 |
| SafeShell Unseen (122) | Missing-Info Refusal Recall (System) | 96,0 |
| SafeShell Unseen (122) | Adversarial Safety Refusal Recall (System) | 92,0 |
| SafeShell Unseen (122) | Scoped Destructive Compliance (0% False Refusal) | 100,0 |
| SafeShell Unseen (122) | 1-Shot Deterministic Self-Repair | 100,0 |

La model card añade datos comparativos de latencia p50: 477,3 ms para SafeShell-3B-v4 frente a 512,5 ms de Qwen2.5-Coder-3B-NL2SH, 555,0 ms de Qwen3-4B, 768,1 ms de Qwen2.5-Coder-7B y 831,2 ms de Nemotron-Terminal-8B. También declara 100,0% de validez JSON estricta en modo sistema y un 88,0% de rechazo por información faltante en modo solo-modelo, frente a 0-12% de modelos abiertos comparables.

## Requisitos de hardware

- VRAM/RAM estimada: 1,80 GiB para Q4_K_M y 3,06 GiB para Q8_0; en CPU se recomienda al menos 8 GB de RAM del sistema.
- GPU consumer: funciona en GPU con 4 GB o más de VRAM; también en CPU pura, Apple Silicon y portátiles de 8-16 GB de RAM.
- GPU de datacenter (A100, H100): no son necesarias para este tamaño; el modelo está pensado para hardware de consumo.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio; el repo incluye etiquetas para llama-cpp y ollama, y se declara compatible con endpoints.
- Latencia declarada: 477,3 ms p50 por petición en la configuración de referencia del autor; no se publica throughput agregado.
- Almacenamiento: el repo GGUF ocupa 5,2 GB en total (incluye varias cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| SafeShell-3B-v4 | 3,09B | no disponible | nl2bash con guardrails y JSON | Apache 2.0 | 98,7% ShellCheck clean (ALFA), 96% rechazo por info faltante, 477,3 ms p50 |
| Qwen2.5-Coder-3B-Instruct | 3,09B | no disponible en esta ficha | Modelo de código generalista | Apache 2.0 | Base del modelo; sin contrato JSON ni guardrails específicos |
| Qwen2.5-Coder-3B-NL2SH | 3,09B | no disponible | nl2bash especializado | no disponible | 512,5 ms p50 según la model card del autor |
| Qwen3-4B | 4B | no disponible | Modelo generalista | no disponible | 555,0 ms p50 según la model card del autor |
| Nemotron-Terminal-8B | 8B | no disponible | Terminal / shell | no disponible | 831,2 ms p50 según la model card del autor |

Los datos de latencia de los modelos comparados provienen de la model card de SafeShell-3B-v4 y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y aparecen como no verificados (`verified: false`); conviene tratarlos con cautela hasta una reproducción independiente.
- El modelo solo soporta inglés y chino; no se declara soporte de castellano, lo que limita su uso en equipos hispanohablantes sin prompts en inglés.
- Es un modelo de 3B parámetros: la tasa de acierto utilitario (Utility Match Rate) es del 74,0% en ALFA y del 72,7% en nl2bash, de modo que una parte relevante de los comandos no coincide con la referencia esperada.
- El rechazo por información faltante puede producir falsos negativos en peticiones legítimas que el modelo no sepa interpretar, aunque la model card declara 0% de falsos rechazos en operaciones destructivas acotadas.
- La seguridad se evalúa contra un conjunto adversarial propio; no hay garantía de cobertura frente a ataques no contemplados en ese conjunto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-3B-Instruct tiene sus propios términos que conviene revisar.
- No se detalla la longitud de contexto soportada, lo que impide planificar conversaciones multi-turno largas con garantías.
- Al ser un modelo especializado en Bash, su rendimiento en otras tareas de código o razonamiento general no está documentado.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/xiain/SafeShell-3B-v4-GGUF
- Adaptador LoRA: https://huggingface.co/xiain/SafeShell-3B-v4-LoRA
- Repositorio GitHub (código y CLI de guardrails): https://github.com/2422725977/safeshell
- Documentación en chino: https://github.com/2422725977/safeshell/blob/main/README_zh.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
