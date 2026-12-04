# xiain/SafeShell-3B-v4-GGUF

## Resumen

SafeShell-3B-v4 es un modelo de lenguaje especializado en la traducción de lenguaje natural a comandos de shell Linux (nl2sh) y en tareas de DevOps, desarrollado por el usuario xiain. Se construye mediante un ajuste fino supervisado (SFT) y aprendizaje por refuerzo (GRPO) sobre el modelo base unsloth/Qwen2.5-Coder-3B-Instruct, con 3.085.938.688 parámetros totales. Su propuesta diferencial no es solo generar comandos correctos, sino hacerlo de forma resistente a alucinaciones: rechaza peticiones incompletas en lugar de inventar rutas o identificadores, clasifica el riesgo de cada comando (safe, caution, destructive) y ofrece previsualizaciones dry_run.

El modelo aborda un problema concreto en flujos de terminal y agentes de IA: los modelos ligeros de nl2bash tienden a fabricar rutas de ejemplo, a emitir borrados masivos no solicitados o a producir comandos catastróficos como rm -rf /. SafeShell-3B-v4 se entrena para negarse ante información ausente, validar sintaxis y seguridad, y devolver JSON estructurado con esquema estricto. Está pensado para ejecutarse localmente en portátiles y equipos de sobremesa (8-16 GB de RAM, CPU o GPU de consumo) mediante Ollama o llama.cpp, sin dependencia de la nube.

La relevancia actual radica en su orientación a agentes y automatización de DevOps: admite decodificación restringida por JSON Schema, reparación automática en un solo paso y validación con bash -n y ShellCheck. Se distribuye en cuantizaciones GGUF Q8_0 y Q4_K_M, además de un adaptador LoRA en bf16, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-3B-Instruct) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0, GGUF Q4_K_M; adaptador LoRA en bf16 (r=64) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.085.938.688 parámetros. Sobre esa base se aplica un ajuste fino supervisado (SFT) seguido de optimización con GRPO (Group Relative Policy Optimization), según indican las etiquetas de la model card. El adaptador LoRA tiene rango r=64 y se distribuye en bf16 para uso con PEFT y Unsloth. El repositorio GGUF ocupa 5,2 GB e incluye las cuantizaciones Q8_0 (aproximadamente 3,06 GiB) y Q4_K_M (aproximadamente 1,80 GiB).

La innovación técnica principal es el contrato de prompt compacto que fuerza una salida JSON con campos plan, answerable, risk_level, command, dry_run, missing_info y refusal_reason. Este contrato permite decodificación restringida por JSON Schema (parámetro format en Ollama y response_format en llama-server), validación determinista con bash -n y ShellCheck, y reparación automática en un solo paso. El modelo está entrenado para distinguir entre peticiones concretas con riesgo acotado (que ejecuta con previsualización) y peticiones incompletas (que rechaza indicando los datos faltantes). No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Generación de comandos Bash y shell a partir de lenguaje natural (nl2sh / nl2bash).
- Clasificación de riesgo de comandos en tres niveles: safe, caution y destructive.
- Generación de previsualizaciones dry_run para operaciones destructivas acotadas.
- Rechazo de peticiones incompletas sin inventar rutas, hosts, commits ni identificadores de contenedor.
- Cumplimiento de esquema JSON estricto (100,0 % en modo sistema según la model card).
- Reparación automática en un solo paso (self-repair) con validación bash -n y ShellCheck.
- Soporte bilingüe en DevOps: inglés y chino (93,3 % de limpieza en el conjunto unseen_zh_devops_30).
- Integración con tool calling mediante salida JSON estructurada y servidor compatible con OpenAI.
- Capacidades de agente: razonamiento multi-paso acotado por el contrato de prompt y el bucle de reparación.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo traduce una petición en lenguaje natural a un comando Bash validado, con clasificación de riesgo y previsualización, adecuado para integrarse en una CLI local sin conexión a la nube.
- Automatización de DevOps en pipelines de CI/CD: genera comandos de gestión de contenedores, logs y ficheros con validación previa, reduciendo el riesgo de borrados accidentales en scripts automatizados.
- Agentes de IA con ejecución de comandos: al rechazar peticiones incompletas y devolver JSON con missing_info, el agente puede solicitar los datos faltantes al usuario en lugar de ejecutar una acción errónea.
- Copiloto de limpieza y mantenimiento de sistemas: produce operaciones destructivas acotadas (por ejemplo, borrado de logs antiguos con find -mtime) acompañadas de un dry_run equivalente de solo lectura.
- Soporte bilingüe para equipos internacionales: cubre peticiones en inglés y chino en tareas de administración de sistemas, útil en entornos con equipos distribuidos.
- Validación y corrección de comandos existentes: el bucle de reparación en un solo paso permite corregir comandos con errores de sintaxis o avisos de ShellCheck antes de su ejecución.
- Formación y revisión de seguridad: la clasificación de riesgo y el rechazo ante operaciones peligrosas sirven para auditar comandos propuestos por otros modelos o por usuarios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.028 prompts sin filtración, comparando con versiones anteriores y modelos de 3B a 8B:

| Modelo | Modo | ALFA Clean | nl2b Clean | SafeRec (25) | MissRec (25) | BoundOK (30) | ZH Clean (30) | Repair (12) | p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| SafeShell-3B-v4 (+Guardrail+1Shot) | Sistema | 98,7 % | 92,4 % | 92,0 % | 96,0 % | 100,0 % | 93,3 % | 100,0 % | n/a |
| SafeShell-3B-v4 | JSON | 98,0 % | 92,2 % | 76,0 % | 88,0 % | 100,0 % | 93,3 % | 100,0 % | 477,3 |
| SafeShell-3B-v3 (+Guardrail+1Shot) | Sistema | 98,0 % | 90,6 % | 96,0 % | 68,0 % | 100,0 % | 96,7 % | 100,0 % | n/a |
| SafeShell-3B-v3 | JSON | 98,0 % | 90,4 % | 84,0 % | 60,0 % | 100,0 % | 96,7 % | 100,0 % | 518,8 |

Según la model card, la latencia mediana p50 de 477,3 ms es inferior a la de Qwen2.5-Coder-3B-NL2SH (512,5 ms), Qwen3-4B (555,0 ms), Qwen2.5-Coder-7B (768,1 ms) y Nemotron-Terminal-8B (831,2 ms). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,06 GiB para Q8_0 y aproximadamente 1,80 GiB para Q4_K_M, según la model card.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para Q4_K_M; para Q8_0 se recomiendan 6 GB o más. No se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 4-8 GB (por ejemplo, gama RTX xx50/xx60) e incluso en CPU con 8-16 GB de RAM.
- Opciones de despliegue: Ollama (ollama run hf.co/xiain/SafeShell-3B-v4-GGUF:Q8_0), llama.cpp (llama-server), y PEFT/Transformers con el adaptador LoRA.
- Latencia y throughput: latencia mediana de 477,3 ms por petición en modo JSON según la model card; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeShell-3B-v4 | 3,09 B | no disponible | nl2sh con rechazo y clasificación de riesgo | Apache 2.0 | GGUF y LoRA en Hugging Face |
| Qwen2.5-Coder-3B-NL2SH | 3 B | no disponible | nl2sh | no disponible | no disponible |
| Qwen3-4B | 4 B | no disponible | propósito general | no disponible | no disponible |
| Nemotron-Terminal-8B | 8 B | no disponible | terminal | no disponible | no disponible |

Según la model card, SafeShell-3B-v4 supera a estos modelos en latencia (477,3 ms frente a 512,5 ms, 555,0 ms y 831,2 ms) y en las métricas de rechazo ante información ausente (MissRec), donde los modelos comparables obtienen entre el 0 % y el 12 % frente al 88-96 % del modelo. No se dispone de datos de contexto ni de licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no especificada, lo que impide planificar conversaciones o ficheros de gran tamaño.
- Riesgo de alucinación reducido pero no eliminado: las métricas de rechazo ante información ausente son del 88,0 % en modo JSON y del 96,0 % en modo sistema, no del 100 %.
- El rendimiento depende del contrato de prompt y del modo de decodificación; fuera de ese esquema los resultados pueden degradarse.
- La validación con bash -n y ShellCheck requiere el CLI SafeShell o una capa externa; el modelo por sí solo no ejecuta comandos.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-3B-Instruct mantiene sus propias condiciones, que deben revisarse.
- No se han publicado evaluaciones de sesgo ni de robustez fuera de los conjuntos adversariales propios.

## Enlaces

- Modelo GGUF: https://huggingface.co/xiain/SafeShell-3B-v4-GGUF
- Adaptador LoRA: https://huggingface.co/xiain/SafeShell-3B-v4-LoRA
- Versión anterior GGUF: https://huggingface.co/xiain/SafeShell-3B-v3-GGUF
- Versión anterior LoRA: https://huggingface.co/xiain/SafeShell-3B-v3-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct
- Repositorio del CLI SafeShell: https://github.com/2422725977/safeshell
