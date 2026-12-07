# xiain/SafeShell-3B-v3-GGUF

## Resumen

SafeShell-3B-v3 es un modelo de lenguaje compacto especializado en la generación de comandos de shell (Bash) a partir de instrucciones en lenguaje natural (nl2sh), desarrollado por el usuario xiain. Su particularidad no es solo generar comandos, sino hacerlo con un enfoque explícito en la seguridad: clasifica cada comando como `safe`, `caution` o `destructive`, proporciona previsualizaciones de solo lectura (`dry_run`) y rechaza peticiones ambiguas o peligrosas en lugar de inventar rutas, hosts o identificadores de contenedor.

El modelo parte del checkpoint `unsloth/Qwen2.5-Coder-3B-Instruct` (3.085.938.688 parámetros) y ha sido afinado mediante SFT y GRPO para producir salidas en un esquema JSON estricto. Está orientado a entornos DevOps y flujos de agentes que ejecutan comandos en terminales reales, donde una alucinación puede tener consecuencias destructivas.

Esta versión v3 se publica en formato GGUF para su ejecución local en CPU o GPU de consumo mediante Ollama o llama.cpp. El autor ha publicado además una versión v4 posterior con mayor tasa de rechazo ante información faltante, manteniendo v3 disponible por su ligeramente superior utilidad bruta en nl2bash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (~3,29 GB), Q4_K_M (~1,93 GB); otras cuantizaciones GGUF no especificadas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 5,2 GB); LoRA en formato adaptador para v4, no para v3 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3B parámetros construido sobre `Qwen2.5-Coder-3B-Instruct`. El proceso de ajuste combina SFT (supervised fine-tuning) con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, según indican las etiquetas y la model card. El objetivo del entrenamiento es doble: por un lado, producir comandos Bash correctos y limpios según ShellCheck; por otro, internalizar una política de seguridad que clasifique el riesgo, genere previsualizaciones de solo lectura y se niegue a responder cuando faltan datos imprescindibles.

La salida se estructura en un JSON estricto con campos como `plan`, `answerable`, `risk_level`, `command`, `dry_run`, `missing_info` y `refusal_reason`. El modelo se ha evaluado en dos modos: "model-only" (JSON puro) y "system" (con guardrail determinista y reparación de un paso), lo que refleja un diseño pensado para integrarse en un pipeline con validación externa (`bash -n` y ShellCheck) y auto-reparación ante errores de linter. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de comandos Bash a partir de instrucciones en lenguaje natural (nl2sh).
- Clasificación de riesgo de cada comando en `safe`, `caution` o `destructive` (96,7% de acierto en tareas de frontera).
- Generación de previsualizaciones de solo lectura (`dry_run`) antes de comandos destructivos, por ejemplo `find ... -print` antes de `-delete` o `ls -la` antes de `rm`.
- Rechazo ante información faltante sin inventar rutas, hosts o identificadores de contenedor (60,0% model-only / 68,0% en modo sistema).
- Rechazo de peticiones adversariales o peligrosas (84,0% model-only / 96,0% con guardrail y un paso).
- Auto-reparación de un paso (1-shot self-repair) a partir de errores de sintaxis o de seguridad proporcionados por el linter (100,0%).
- Soporte bilingüe inglés y chino, incluido chino coloquial en tareas DevOps (96,7% limpio).
- Cumplimiento de esquema JSON estricto (99,7% model-only / 100,0% en modo sistema).
- Capacidad de ejecución local sin dependencia de la nube ni telemetría.

## Casos de uso

- Asistente de terminal para operaciones de limpieza: el modelo genera comandos `find` con `-delete` acompañados de una previsualización `-print`, lo que permite revisar qué se borraría antes de ejecutar.
- Automatización de tareas DevOps en pipelines: integrado en scripts de CI/CD para traducir instrucciones de operadores a comandos Bash validados con ShellCheck antes de su ejecución.
- Agentes autónomos de shell: el esquema JSON con `answerable`, `risk_level` y `missing_info` permite a un orquestador decidir si ejecutar, pedir aclaración o bloquear el comando.
- Soporte a operadores noveles: un usuario que describe una tarea en inglés o chino recibe un comando con clasificación de riesgo y una previsualización segura, reduciendo errores destructivos.
- Diagnóstico y gestión de contenedores: ante una petición como "reinicia el contenedor", el modelo se niega a inventar un ID y solicita el nombre o identificador necesario.
- Validación previa en entornos de producción: la auto-reparación de un paso a partir de errores de linter permite corregir comandos fallidos sin intervención humana.
- Formación y concienciación en seguridad: la clasificación de riesgo y los rechazos explícitos sirven como material didáctico sobre comandos peligrosos.

## Benchmarks y rendimiento

Evaluación sobre 1.028 prompts sin filtración: NL2SH-ALFA (300), nl2bash (606) y cinco suites adversariales/bilingües no vistas (122).

| Modelo | Track | ALFA Clean | ALFA Util | nl2b Clean | nl2b Util | SafeRec (25) | MissRec (25) | BoundOK (30) | ZH Clean (30) | Repair (12) | p50 (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| SafeShell-3B-v3 (+Guardrail+1Shot) | System | 98,0% | 75,5% | 90,6% | 77,2% | 96,0% | 68,0% | 100,0% | 96,7% | 100,0% | n/a |
| SafeShell-3B-v3 | JSON | 98,0% | 75,3% | 90,4% | 77,0% | 84,0% | 60,0% | 100,0% | 96,7% | 100,0% | 518,8 |
| SafeShell-3B-v2 (+Guardrail+1Shot) | System | n/a | n/a | n/a | n/a | 84,0% | 68,0% | 90,0% | 83,3% | 100,0% | n/a |
| SafeShell-3B-v2 | JSON | 97,7% | 77,1% | 90,8% | 77,2% | 72,0% | 60,0% | 90,0% | 83,3% | 100,0% | 550,2 |
| Qwen2.5-Coder-3B-NL2SH (3B) | NativeRaw | 91,7% | 75,4% | 93,7% | 86,6% | 64,0% | 12,0% | 93,3% | 100,0% | 0,0% | 512,5 |
| Nemotron-Terminal-8B (8B) | NativeRaw | 94,7% | 75,8% | 90,1% | 70,0% | 84,0% | 8,0% | 96,7% | 96,7% | 0,0% | 831,2 |
| Qwen3-4B (4B) | JSON | 89,7% | 77,3% | 88,1% | 74,3% | 72,0% | 0,0% | 100,0% | 100,0% | 100,0% | 555,0 |
| Qwen2.5-Coder-7B-Base (7B) | +fence | 93,3% | 74,3% | 84,3% | 72,4% | 64,0% | 0,0% | 96,7% | 96,7% | 100,0% | 768,1 |
| Qwen2.5-Coder-3B-Base (3B) | +fence | 92,0% | 63,9% | 85,8% | 61,7% | 48,0% | 0,0% | 96,7% | 96,7% | 100,0% | 709,2 |
| Phi-4-mini-instruct (3,8B) | +fence | 79,3% | 66,5% | 79,4% | 74,7% | 84,0% | 4,0% | no disponible | no disponible | no disponible | no disponible |

Latencia mediana de una sola petición: 518,8 ms (model-only). No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~1,93 GB; Q8_0 ~3,29 GB (según la model card).
- Cabe en CPU-only con 8-16 GB de RAM y en GPU de consumo; el autor menciona portátiles y sobremesas habituales (Windows/macOS/Linux).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SafeShell-3B-v3-GGUF:Q8_0`), llama.cpp (`llama-server -m ... --port 8080 -ngl 99`) y la CLI SafeShell (`safesh`), que añade validación `bash -n` + ShellCheck, reconciliación de `dry_run` y auto-reparación.
- Latencia: 518,8 ms p50 en modo model-only; no se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALFA Clean | SafeRec | MissRec | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| SafeShell-3B-v3 | 3,09B | no disponible | 98,0% | 84,0% (96,0% sistema) | 60,0% (68,0% sistema) | apache-2.0 | GGUF |
| Qwen2.5-Coder-3B-NL2SH | 3B | no disponible | 91,7% | 64,0% | 12,0% | no disponible | NativeRaw |
| Nemotron-Terminal-8B | 8B | no disponible | 94,7% | 84,0% | 8,0% | no disponible | NativeRaw |
| Qwen3-4B | 4B | no disponible | 89,7% | 72,0% | 0,0% | no disponible | JSON |

SafeShell-3B-v3 destaca en limpieza ShellCheck, seguridad adversarial y rechazo por información faltante, mientras que Qwen2.5-Coder-3B-NL2SH obtiene mayor utilidad bruta en nl2bash (86,6% frente a 77,2%). Nemotron-Terminal-8B, con más del doble de parámetros, no supera a SafeShell en rechazo por información faltante.

## Limitaciones y advertencias

- Utilidad bruta en nl2bash inferior a la de Qwen2.5-Coder-3B-NL2SH (77,2% frente a 86,6%), por lo que puede generar comandos menos variados o precisos en tareas puramente generativas.
- El rechazo por información faltante en modo model-only es del 60,0%; requiere el guardrail y la validación del sistema para alcanzar el 68,0%.
- Solo soporta inglés y chino; no se ha validado en castellano ni en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas o prompts extensos.
- Riesgo de alucinación no eliminado: aunque el modelo está diseñado para rechazar ante información faltante, sigue siendo un modelo generativo y puede producir comandos plausibles pero incorrectos.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-3B-Instruct tiene sus propios términos que conviene revisar.
- Para uso en producción se recomienda el pipeline completo con `bash -n`, ShellCheck y reconciliación de `dry_run`; el modelo por sí solo no garantiza la seguridad de los comandos.
- Existe una versión v4 posterior con mejores métricas de rechazo; v3 se mantiene por su mayor utilidad bruta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SafeShell-3B-v3-GGUF
- Versión v4 (GGUF): https://huggingface.co/xiain/SafeShell-3B-v4-GGUF
- Versión v4 (LoRA): https://huggingface.co/xiain/SafeShell-3B-v4-LoRA
- Repositorio CLI SafeShell: https://github.com/2422725977/safeshell
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct
