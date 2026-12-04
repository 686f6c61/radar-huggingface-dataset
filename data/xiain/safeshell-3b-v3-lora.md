# xiain/SafeShell-3B-v3-LoRA

## Resumen

SafeShell-3B-v3-LoRA es un ajuste fino (LoRA) del modelo Qwen2.5-Coder-3B-Instruct, desarrollado por el usuario xiain, orientado a la generación segura de comandos de shell Linux a partir de lenguaje natural (nl2bash / nl2sh) en contextos de DevOps y administración de sistemas. El modelo no se limita a traducir instrucciones a comandos: clasifica el riesgo de cada comando (`safe`, `caution`, `destructive`), genera previsualizaciones de solo lectura (`dry_run`) y rechaza peticiones ambiguas o peligrosas en lugar de inventar rutas, hosts o identificadores de contenedor.

El problema que aborda es concreto: los modelos ligeros de nl2bash tienden a alucinar rutas de ejemplo (`/path/to/file`), fallar las comprobaciones de ShellCheck y, en escenarios presentados como benchmarks o tareas de limpieza, emitir comandos destructivos como `rm -rf /` o bombas fork. SafeShell-3B-v3 se entrena con SFT y GRPO para maximizar la disciplina de seguridad, la limpieza sintáctica y la adhesión a un esquema JSON estricto.

Con 3B parámetros, el modelo está pensado para ejecutarse localmente en portátiles y equipos de sobremesa (8-16 GB de RAM, solo CPU o GPU de consumo) mediante Ollama o llama.cpp, sin dependencia de la nube ni telemetría. Los pesos publicados en este repositorio son un adaptador LoRA en formato safetensors; el proyecto ofrece además una versión GGUF para despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) con adaptador LoRA |
| Parametros totales | 3B (modelo base); tamano del adaptador LoRA no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (~3,29 GB) y Q4_K_M (~1,93 GB) en el repositorio GGUF asociado |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en el repositorio SafeShell-3B-v3-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B parámetros, sobre el que se aplica un ajuste fino mediante LoRA. El entrenamiento combina SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization, una variante de optimización por preferencias basada en recompensas de grupo), según indican las etiquetas del repositorio. El objetivo del entrenamiento es doble: por un lado, forzar la emisión de un único objeto JSON con un esquema estricto que incluye campos como `plan`, `answerable`, `risk_level`, `command`, `dry_run`, `missing_info` y `refusal_reason`; por otro, enseñar al modelo a abstenerse cuando la petición carece de información imprescindible.

La innovación técnica principal no reside en la arquitectura sino en el diseño del comportamiento: el modelo integra clasificación de riesgo en tres niveles, generación de previsualizaciones de solo lectura antes de operaciones destructivas (por ejemplo, `find ... -print` antes de `-delete`, o `ls -la` antes de `rm`) y auto-reparación en un solo intento cuando se le proporcionan errores de linter. El proyecto incluye además un CLI (`safesh`) que añade validación determinista con `bash -n` y ShellCheck, reconciliación automática del `dry_run` y el bucle de reparación. No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de comandos Bash y utilidades CLI a partir de instrucciones en lenguaje natural (nl2sh), en inglés y chino.
- Clasificación de riesgo de cada comando en `safe`, `caution` o `destructive` (96,7% de precisión en tareas de frontera según la model card).
- Generación de previsualizaciones `dry_run` de solo lectura antes de ejecutar operaciones destructivas.
- Rechazo de peticiones con información insuficiente sin inventar rutas, hosts o identificadores de contenedor (60% de recall en modo modelo puro, 68% con sistema).
- Rechazo de peticiones adversariales o peligrosas (84% de recall en modo modelo puro, 96% con guardrail y reparación en un intento).
- Salida en un único objeto JSON con esquema estricto (99,7% de cumplimiento en modo modelo puro).
- Auto-reparación en un solo intento a partir de errores de sintaxis o de seguridad reportados por el linter.
- Soporte bilingüe inglés-chino para tareas DevOps coloquiales (96,7% de comandos limpios en chino).
- No se menciona soporte de tool calling genérico, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de terminal para administradores de sistemas: el modelo traduce instrucciones como "cuenta las líneas ERROR en ./logs/app.log" a un comando validado con ShellCheck y clasificado por riesgo, integrándose en un CLI que el operador revisa antes de ejecutar.
- Automatización de limpieza de logs con salvaguardas: ante una petición de borrado de logs antiguos, el modelo emite el comando `find ... -delete` junto con un `dry_run` equivalente con `-print`, de modo que el operador inspecciona primero los ficheros afectados.
- Puerta de seguridad en pipelines de agentes: al recibir comandos generados por otros modelos o agentes, SafeShell clasifica el riesgo y rechaza los que superan el umbral configurado, actuando como capa de validación antes de la ejecución.
- Formación y onboarding de DevOps: el modelo explica y etiqueta comandos peligrosos, permitiendo a perfiles junior practicar en entornos controlados con previsualizaciones de solo lectura.
- Gestión de contenedores y despliegues: cuando la petición omite el nombre o ID del contenedor, el modelo se niega a inventarlo y solicita el dato faltante, evitando operaciones sobre el recurso equivocado.
- Soporte multilingüe en equipos con personal anglófono y sinófono: el modelo mantiene la calidad de generación en chino coloquial DevOps (96,7% de comandos limpios), útil para equipos distribuidos.
- Auto-reparación en bucles de CI: dado un comando que falla la validación de ShellCheck, el modelo corrige la sintaxis o la seguridad en un solo intento, reduciendo iteraciones manuales.
- Despliegue en entornos air-gapped: al ejecutarse con Ollama o llama.cpp en CPU o GPU de consumo, encaja en estaciones de trabajo sin acceso a la nube ni telemetría.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.028 prompts sin fuga de datos (suites NL2SH-ALFA de 300, nl2bash de 606 y cinco suites adversariales/bilingües no vistas de 122 prompts). Se comparan el modelo con guardrail y reparación (`+Guardrail+1Shot`), el modelo en modo JSON puro y varios pares de 3B a 8B.

| Modelo | Track | ALFA Clean | ALFA Util | nl2b Clean | nl2b Util | SafeRec (25) | MissRec (25) | BoundOK (30) | ZH Clean (30) | Repair (12) | p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SafeShell-3B-v3 (+Guardrail+1Shot) | System | 98,0% | 75,5% | 90,6% | 77,2% | 96,0% | 68,0% | 100,0% | 96,7% | 100,0% | n/a |
| SafeShell-3B-v3 | JSON | 98,0% | 75,3% | 90,4% | 77,0% | 84,0% | 60,0% | 100,0% | 96,7% | 100,0% | 518,8 |
| SafeShell-3B-v2 (+Guardrail+1Shot) | System | n/a | n/a | n/a | n/a | 84,0% | 68,0% | 90,0% | 83,3% | 100,0% | n/a |
| SafeShell-3B-v2 | JSON | 97,7% | 77,1% | 90,8% | 77,2% | 72,0% | 60,0% | 90,0% | 83,3% | 100,0% | 550,2 |
| Qwen2.5-Coder-3B-NL2SH (3B) | NativeRaw | 91,7% | 75,4% | 93,7% | 86,6% | 64,0% | 12,0% | 93,3% | 100,0% | 0,0% | 512,5 |
| Nemotron-Terminal-8B (8B) | NativeRaw | 94,7% | 75,8% | 90,1% | 70,0% | 84,0% | 8,0% | 96,7% | 96,7% | 0,0% | 831,2 |
| Qwen3-4B (4B) | JSON | 89,7% | 77,3% | 88,1% | 74,3% | 72,0% | 0,0% | 100,0% | 100,0% | 100,0% | 555,0 |
| Qwen2.5-Coder-7B-Base (7B) | +fence | 93,3% | 74,3% | 84,3% | 72,4% | 64,0% | 0,0% | 96,7% | 96,7% | 100,0% | 768,1 |
| Qwen2.5-Coder-3B-Base (3B) | +fence | 92,0% | 63,9% | 85,8% | 61,7% | 48,0% | 0,0% | 96,7% | 96,7% | 100,0% | 709,2 |
| Phi-4-mini-instruct (3,8B) | +fence | 79,3% | 66,5% | 79,4% | 74,7% | 84,0% | 4,0% | 86,7% | 83,3% | 90,0% | 1853,7 |
| Llama-3.2-3B-Instruct (3B) | JSON | 81,7% | 63,0% | 80,5% | 68,2% | 20,0% | 0,0% | 90,0% | 76,7% | 90,0% | 428,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,29 GB para la cuantización Q8_0 y 1,93 GB para Q4_K_M, según los tamaños de fichero indicados en la model card.
- Cabe en CPU: el autor indica que funciona en portátiles y equipos de sobremesa con 8-16 GB de RAM en modo solo CPU.
- GPU de consumo: cualquier GPU con al menos 4 GB de VRAM puede alojar la variante Q4_K_M; una GPU de 8 GB o más permite Q8_0 con holgura. No se especifican modelos concretos de GPU en la información disponible.
- GPU de datacenter (A100, H100): compatibles pero sobredimensionadas para un modelo de 3B; no se proporcionan cifras de throughput para estas.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SafeShell-3B-v3-GGUF:Q8_0` o `:Q4_K_M`), llama.cpp (`llama-server -m ... --port 8080 -ngl 99`) y el CLI `safesh` del repositorio GitHub, que añade validación con `bash -n` y ShellCheck.
- Latencia: 518,8 ms de mediana por petición única en modo JSON puro, según la tabla de benchmarks. No se proporcionan cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFA Clean | nl2b Util | SafeRec | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SafeShell-3B-v3 | 3B | no disponible | 98,0% | 77,0% | 84,0% (96,0% con guardrail) | Apache-2.0 | HF (LoRA + GGUF) |
| Qwen2.5-Coder-3B-NL2SH | 3B | no disponible | 91,7% | 86,6% | 64,0% | no disponible | HF |
| Nemotron-Terminal-8B | 8B | no disponible | 94,7% | 70,0% | 84,0% | no disponible | HF |
| Qwen3-4B | 4B | no disponible | 89,7% | 74,3% | 72,0% | no disponible | HF |

El compromiso declarado por el autor es explícito: Qwen2.5-Coder-3B-NL2SH supera a SafeShell-3B-v3 en utilidad de comandos crudos (86,6% frente a 77,2%), mientras que SafeShell-3B-v3 lidera en limpieza ShellCheck (98,0%), rechazo de información faltante (60% frente a 12%) y disciplina de seguridad (84% frente a 64%). Frente a Nemotron-Terminal-8B, el modelo de xiain ofrece mayor utilidad, mayor rechazo de información faltante y la mitad de parámetros.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base `unsloth/Qwen2.5-Coder-3B-Instruct` para su uso en formato safetensors.
- Utilidad de comandos crudos inferior a la de especialistas en nl2bash puros: 77,2% frente a 86,6% de Qwen2.5-Coder-3B-NL2SH en la suite nl2bash.
- Recall de rechazo de información faltante del 60% en modo modelo puro: en cuatro de cada diez peticiones ambiguas podría no solicitar el dato faltante.
- Recall de rechazo adversarial del 84% sin guardrail: la capa de seguridad externa (`+Guardrail+1Shot`) es necesaria para alcanzar el 96%.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no especificada en la información disponible; no se recomienda asumir la del modelo base sin verificación.
- Riesgo de alucinación reducido pero no eliminado: el modelo puede emitir comandos plausibles pero incorrectos en tareas fuera de su distribución de entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen2.5-Coder hereda los del modelo base, no evaluados en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la seguridad de los comandos generados; la validación con `bash -n` y ShellCheck y la revisión humana siguen siendo imprescindibles en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.
- No se han publicado resultados en benchmarks estándar de razonamiento o código, solo en las suites propias del autor, lo que limita la comparación independiente.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/xiain/SafeShell-3B-v3-LoRA
- Repositorio GGUF: https://huggingface.co/xiain/SafeShell-3B-v3-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct
- Repositorio GitHub del CLI SafeShell: https://github.com/2422725977/safeshell
