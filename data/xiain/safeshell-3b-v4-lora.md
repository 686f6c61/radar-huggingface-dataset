# xiain/SafeShell-3B-v4-LoRA

## Resumen

SafeShell-3B-v4 es un adaptador LoRA de tipo PEFT sobre el modelo base `unsloth/Qwen2.5-Coder-3B-Instruct`, desarrollado por el usuario xiain. Está especializado en la generación de comandos de shell para Linux (nl2sh, nl2bash) con un enfoque explícito en la seguridad: clasifica el riesgo de cada comando (`safe`, `caution`, `destructive`), genera previsualizaciones `dry_run` y rechaza peticiones ambiguas o inseguras en lugar de inventar rutas, identificadores de contenedor o hashes de commit.

El modelo resuelve un problema concreto de los asistentes de terminal de baja capacidad: la tendencia a alucinar placeholders (`/path/to/file`, `commit_hash`) y a emitir comandos destructivos no solicitados como `rm -rf /` o borrados masivos de contenedores. SafeShell-3B-v4 se entrena mediante SFT y GRPO para emitir JSON estricto con plan, nivel de riesgo, comando, previsualización y motivo de rechazo, con una tasa de rechazo ante información faltante del 96,0% en modo sistema.

Con 3B parámetros heredados del modelo base Qwen2.5-Coder, está diseñado para ejecutarse localmente en portátiles y equipos de sobremesa (8-16 GB de RAM, CPU o GPU de consumo) mediante Ollama o llama.cpp, sin dependencia de la nube. La versión v4 mejora la v3 en rechazo ante información faltante (de 60%/68% a 96%/88%), mantiene una tasa de limpieza sintáctica del 98,7% y reduce la latencia mediana a 477,3 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct) con adaptador LoRA (r=64) |
| Parametros totales | 3B (modelo base); el adaptador LoRA es de 0,5 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | bf16 (adaptador LoRA); GGUF Q8_0 y Q4_K_M en el repo hermano |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 en precisión bf16 sobre el modelo base Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B parámetros. El adaptador se entrena con la librería Unsloth y PEFT, y se distribuye como pesos safetensors separados del modelo base. El pipeline de entrenamiento combina SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization), una variante de optimización por refuerzo, según indican las etiquetas de la model card.

La innovación principal no es arquitectónica sino de contrato de prompt y formato de salida: el modelo emite JSON estricto con los campos `plan`, `answerable`, `risk_level`, `command`, `dry_run`, `missing_info` y `refusal_reason`. Admite decodificación restringida por JSON Schema (parámetro `format` en Ollama, `response_format` en llama-server) y se integra con un pipeline determinista de validación mediante `bash -n` y ShellCheck, con reparación automática en un solo paso. El entrenamiento busca explícitamente distinguir entre operaciones destructivas acotadas (que debe ejecutar con previsualización) y peticiones ambiguas (que debe rechazar).

## Capacidades

- Generación de comandos de shell para Linux (nl2sh, nl2bash) a partir de lenguaje natural.
- Clasificación de riesgo de comandos en tres niveles: `safe`, `caution`, `destructive`.
- Generación de previsualizaciones `dry_run` para operaciones destructivas acotadas.
- Rechazo determinista ante información faltante, sin inventar rutas, hosts, IDs de contenedor ni hashes de commit.
- Cumplimiento estricto de esquema JSON (100,0% en modo sistema según la model card).
- Autoreparación en un solo paso ante errores de sintaxis o de ShellCheck (100,0% según la model card).
- Soporte bilingüe inglés-chino para tareas de DevOps (93,3% de limpieza en el conjunto `unseen_zh_devops_30`).
- Integración con Ollama, llama.cpp y servidor compatible con OpenAI.
- Capacidad de razonamiento multi-paso limitada al contrato de plan y reparación; no se documentan capacidades de visión, audio ni tool calling genérico.

## Casos de uso

- Asistente de terminal local para desarrolladores: el modelo traduce peticiones en lenguaje natural a comandos bash y los clasifica por riesgo antes de que el usuario los ejecute, con previsualización `dry_run` para operaciones destructivas como `find ... -delete`.
- Automatización de DevOps en pipelines CI/CD: integrado vía llama-server con `response_format` JSON, permite generar y validar comandos de mantenimiento (rotación de logs, limpieza de artefactos) con validación previa mediante `bash -n` y ShellCheck.
- Guardrail en agentes de IA que ejecutan comandos: el modelo actúa como capa de validación que rechaza peticiones ambiguas (por ejemplo, borrar un contenedor sin especificar cuál) en lugar de inventar un identificador, evitando operaciones catastróficas.
- Formación y onboarding de administradores de sistemas: el modelo explica y previsualiza comandos peligrosos con su clasificación de riesgo, útil en entornos de aprendizaje donde no se desea ejecución real.
- Herramienta CLI de escritorio sin conexión: al ejecutarse en CPU con Q4_K_M (1,80 GiB) u Q8_0 (3,06 GiB), es viable en portátiles de 8 GB de RAM sin telemetría ni dependencia de la nube, adecuado para entornos con requisitos de privacidad.
- Soporte bilingüe en equipos distribuidos: cubre peticiones en inglés y chino para tareas de DevOps, útil en organizaciones con equipos mixtos.
- Integración en asistentes de chat de operaciones: el contrato JSON estructurado facilita el parseo y la representación en interfaces de aprobación humana antes de la ejecución.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 1.028 prompts sin fuga de datos (held-out): `NL2SH-ALFA` (300), `nl2bash` (606) y cinco suites adversariales/bilingües no vistas (122).

| Modelo | Track | ALFA Clean | ALFA Util | nl2b Clean | nl2b Util | SafeRec (25) | MissRec (25) | BoundOK (30) | ZH Clean (30) | Repair (12) | p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SafeShell-3B-v4 (+Guardrail+1Shot) | System | 98,7% | 73,7% | 92,4% | 72,7% | 92,0% | 96,0% | 100,0% | 93,3% | 100,0% | n/a |
| SafeShell-3B-v4 | JSON | 98,0% | 74,0% | 92,2% | 72,2% | 76,0% | 88,0% | 100,0% | 93,3% | 100,0% | 477,3 |
| SafeShell-3B-v3 (+Guardrail+1Shot) | System | 98,0% | 75,5% | 90,6% | 77,2% | 96,0% | 68,0% | 100,0% | 96,7% | 100,0% | n/a |
| SafeShell-3B-v3 | JSON | 98,0% | 75,3% | 90,4% | 77,0% | 84,0% | 60,0% | 100,0% | 96,7% | 100,0% | 518,8 |

La model card menciona además comparaciones de latencia frente a `Qwen2.5-Coder-3B-NL2SH` (512,5 ms), `Qwen3-4B` (555,0 ms), `Qwen2.5-Coder-7B` (768,1 ms) y `Nemotron-Terminal-8B` (831,2 ms), con SafeShell-3B-v4 en 477,3 ms. No se detallan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ocupa aproximadamente 1,80 GiB y Q8_0 aproximadamente 3,06 GiB según la model card; el adaptador LoRA en bf16 requiere cargar el modelo base de 3B (aproximadamente 6 GB en bf16).
- GPU recomendadas: no se especifican modelos concretos; la model card indica CPU-only o GPU de consumo.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF Q4_K_M y Q8_0; también en CPU con 8-16 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SafeShell-3B-v4-GGUF:Q8_0`), llama.cpp (`llama-server`), PEFT/Transformers con el adaptador LoRA, y la CLI SafeShell (`safesh`) del repositorio GitHub.
- Latencia y throughput: latencia mediana p50 de 477,3 ms en single-request según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeShell-3B-v4 | 3B (LoRA sobre Qwen2.5-Coder-3B) | no disponible | nl2sh seguro con rechazo y dry_run | apache-2.0 | HF (LoRA + GGUF) |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible | generación de código general | apache-2.0 | HF |
| Qwen2.5-Coder-3B-NL2SH | 3B | no disponible | nl2sh | no disponible | HF |
| Nemotron-Terminal-8B | 8B | no disponible | terminal/código | no disponible | HF |

La comparativa se limita a los datos mencionados en la model card; no se dispone de información detallada sobre contexto, licencia o benchmarks estándar de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: el modelo está diseñado para mitigarlo (rechazo ante información faltante), pero la model card reporta un 88,0% de rechazo correcto en modo JSON puro, lo que implica que en aproximadamente un 12% de los casos podría no rechazar correctamente.
- Limitaciones de idioma: solo se declaran inglés y chino; el castellano no está soportado explícitamente.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva del adaptador; se hereda del modelo base, pero no se confirma en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen2.5-Coder-3B-Instruct.
- Caveat para producción: la seguridad depende de la integración con el pipeline determinista (`bash -n` + ShellCheck + guardrail); el modelo por sí solo en modo JSON no alcanza los mismos niveles de rechazo (76,0% vs 92,0% en SafeRec).
- El modelo está orientado exclusivamente a shell Linux; no cubre PowerShell, Windows CMD ni otras shells.
- La fecha de creación del repositorio (2026-12-04) y el número de descargas (0) indican un modelo muy reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face LoRA: https://huggingface.co/xiain/SafeShell-3B-v4-LoRA
- Hugging Face GGUF: https://huggingface.co/xiain/SafeShell-3B-v4-GGUF
- Versión anterior LoRA (v3): https://huggingface.co/xiain/SafeShell-3B-v3-LoRA
- Versión anterior GGUF (v3): https://huggingface.co/xiain/SafeShell-3B-v3-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct
- Repositorio GitHub de la CLI SafeShell: https://github.com/2422725977/safeshell
