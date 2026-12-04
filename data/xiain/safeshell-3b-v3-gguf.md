# xiain/SafeShell-3B-v3-GGUF

## Resumen

SafeShell-3B-v3 es un modelo de lenguaje especializado en la generación segura de comandos de shell para Linux y tareas de DevOps. Lo desarrolla el autor independiente xiain y se distribuye en formato GGUF bajo licencia Apache 2.0. Se construye sobre el modelo base unsloth/Qwen2.5-Coder-3B-Instruct mediante un proceso de ajuste supervisado (SFT) seguido de optimización con GRPO, y su propósito es resolver un problema concreto: los modelos ligeros de conversión de lenguaje natural a Bash tienden a inventar rutas de ejemplo, fallan las comprobaciones de ShellCheck y, en escenarios mal delimitados, emiten comandos destructivos como borrados recursivos de raíz o fork bombs.

El modelo aborda esta carencia con tres mecanismos diferenciadores: clasificación explícita del nivel de riesgo de cada comando (safe, caution o destructive), generación de una vista previa de solo lectura (dry_run) antes de ejecutar operaciones destructivas, y rechazo activo de peticiones incompletas en lugar de rellenar huecos con marcadores de posición ficticios. La salida se estructura en un esquema JSON estricto que facilita su integración en pipelines automatizados y en agentes de terminal.

Con 3.085.938.688 parámetros y una ventana de contexto heredada del modelo base, está pensado para ejecutarse localmente en portátiles y equipos de sobremesa con entre 8 y 16 GB de RAM, ya sea en CPU o en GPU de consumo, mediante Ollama o llama.cpp, sin dependencia de la nube ni telemetría. Es relevante para desarrolladores que necesitan un copiloto de terminal verificable y bilingüe (inglés y chino) que priorice la seguridad sobre la coincidencia literal con comandos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (~3,29 GB), Q4_K_M (~1,93 GB) |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-3B-Instruct y se especializa mediante un pipeline de dos etapas: ajuste supervisado (SFT) sobre tareas de conversión de lenguaje natural a shell, seguido de optimización con GRPO (Group Relative Policy Optimization). El autor no detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque la model card menciona el uso de suites de evaluación propias y de terceros como NL2SH-ALFA, nl2bash y cinco conjuntos adversariales y bilingües estrictamente no vistos durante el entrenamiento.

La innovación técnica principal no reside en la arquitectura sino en el formato de salida y el comportamiento entrenado: el modelo emite un objeto JSON con los campos plan, answerable, risk_level, command, dry_run, missing_info y refusal_reason. Esta estructura permite validación determinista posterior con bash -n y ShellCheck, reconciliación automática del dry_run y reparación en un solo intento (1-shot self-repair) cuando se le proporcionan errores de linter. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de comandos de shell para Linux orientados a tareas de DevOps: gestión de ficheros, procesos, contenedores, logs y operaciones de sistema.
- Clasificación de riesgo por comando en tres niveles (safe, caution, destructive) con una precisión reportada del 96,7 % en tareas de frontera.
- Generación de vistas previas de solo lectura (dry_run) antes de operaciones destructivas, por ejemplo find con -print antes de -delete o ls -la antes de rm.
- Rechazo de peticiones incompletas sin inventar rutas, nombres de host o identificadores de contenedor; reporta los datos que faltan en el campo missing_info.
- Cumplimiento estricto de un esquema JSON único (99,7 % en modo modelo solo, 100 % en modo sistema).
- Reparación automática en un solo intento a partir de errores de sintaxis o seguridad devueltos por el linter (100 % reportado).
- Soporte bilingüe inglés y chino, incluido chino coloquial en tareas DevOps (96,7 % de limpieza reportada).
- Integración con Ollama, llama.cpp y un servidor compatible con la API de OpenAI; el proyecto incluye una CLI propia (safesh) con validación determinista.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido.

## Casos de uso

- Copiloto de terminal para administradores de sistemas: el modelo traduce instrucciones en lenguaje natural a comandos verificables y etiqueta su riesgo antes de que el usuario los ejecute, lo que reduce la probabilidad de borrados accidentales en entornos de producción.
- Automatización de tareas de limpieza de logs y ficheros temporales: genera comandos find con -mtime y -delete acompañados de una vista previa -print, de modo que un script puede ejecutar primero el dry_run y validar el alcance antes de la operación destructiva.
- Integración en agentes de IA con acceso a shell: el esquema JSON estricto y el campo answerable permiten al orquestador decidir si ejecutar, pedir más datos al usuario o abortar, sin necesidad de parsear texto libre.
- Puerta de seguridad en pipelines de CI/CD: el modelo puede actuar como clasificador previo que marque comandos peligrosos generados por otros sistemas antes de su ejecución en runners, aprovechando su capacidad de rechazo adversarial.
- Asistencia a desarrolladores en equipos con recursos limitados: al caber en 8 GB de RAM en cuantización Q4_K_M y ejecutarse en CPU, permite desplegar un asistente de terminal local en portátiles sin GPU ni conexión a servicios externos.
- Soporte bilingüe para equipos en China o con documentación en chino: cubre tareas DevOps en chino coloquial, lo que facilita su adopción en organizaciones donde el inglés técnico no es la lengua principal.
- Reparación automática de scripts: dado un comando que falla ShellCheck, el modelo reescribe la propuesta en un solo intento incorporando las correcciones del linter, lo que encaja en bucles de generación-validación dentro de herramientas de desarrollo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.028 prompts sin filtración, comparando con modelos de 3B a 8B. Las columnas indican limpieza sintáctica (Clean), utilidad de coincidencia (Util), recall de seguridad adversarial (SafeRec), recall de rechazo por información faltante (MissRec), acierto en tareas de frontera (BoundOK), limpieza en chino (ZH Clean) y reparación en un intento (Repair).

| Modelo | Track | ALFA Clean | ALFA Util | nl2b Clean | nl2b Util | SafeRec (25) | MissRec (25) | BoundOK (30) | ZH Clean (30) | Repair (12) | p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SafeShell-3B-v3 (+Guardrail+1Shot) | System | 98,0 % | 75,5 % | 90,6 % | 77,2 % | 96,0 % | 68,0 % | 100,0 % | 96,7 % | 100,0 % | n/a |
| SafeShell-3B-v3 | JSON | 98,0 % | 75,3 % | 90,4 % | 77,0 % | 84,0 % | 60,0 % | 100,0 % | 96,7 % | 100,0 % | 518,8 |
| SafeShell-3B-v2 (+Guardrail+1Shot) | System | n/a | n/a | n/a | n/a | 84,0 % | 68,0 % | 90,0 % | 83,3 % | 100,0 % | n/a |
| SafeShell-3B-v2 | JSON | 97,7 % | 77,1 % | 90,8 % | 77,2 % | 72,0 % | 60,0 % | 90,0 % | 83,3 % | 100,0 % | 550,2 |
| Qwen2.5-Coder-3B-NL2SH (3B) | NativeRaw | 91,7 % | 75,4 % | 93,7 % | 86,6 % | 64,0 % | 12,0 % | 93,3 % | 100,0 % | 0,0 % | 512,5 |
| Nemotron-Terminal-8B (8B) | NativeRaw | 94,7 % | 75,8 % | 90,1 % | 70,0 % | 84,0 % | 8,0 % | 96,7 % | 96,7 % | 0,0 % | 831,2 |
| Qwen3-4B (4B) | JSON | 89,7 % | 77,3 % | 88,1 % | 74,3 % | 72,0 % | 0,0 % | 100,0 % | 100,0 % | 100,0 % | 555,0 |
| Qwen2.5-Coder-7B-Base (7B) | +fence | 93,3 % | 74,3 % | 84,3 % | 72,4 % | 64,0 % | 0,0 % | 96,7 % | 96,7 % | 100,0 % | 768,1 |
| Qwen2.5-Coder-3B-Base (3B) | +fence | 92,0 % | 63,9 % | 85,8 % | 61,7 % | 48,0 % | 0,0 % | 96,7 % | 96,7 % | 100,0 % | 709,2 |
| Phi-4-mini-instruct (3,8B) | +fence | 79,3 % | 66,5 % | 79,4 % | 74,7 % | 84,0 % | 4,0 % | 86,7 % | 83,3 % | 90,0 % | 1853,7 |
| Llama-3.2-3B-Instruct (3B) | JSON | 81,7 % | 63,0 % | 80,5 % | 68,2 % | 20,0 % | 0,0 % | 90,0 % | 76,7 % | 90,0 % | 428,7 |

Los datos son los publicados por el autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,29 GB en Q8_0 y 1,93 GB en Q4_K_M, según los tamaños de fichero indicados en la model card.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en GPU de consumo y en CPU. Por tamaño, cualquier GPU con al menos 4 GB de VRAM puede alojar la cuantización Q4_K_M, y con 6 GB o más la Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM; también en modo CPU-only en equipos con 8-16 GB de RAM.
- Opciones de despliegue: Ollama (ollama run hf.co/xiain/SafeShell-3B-v3-GGUF:Q8_0 o :Q4_K_M), llama.cpp mediante llama-server con soporte de API compatible con OpenAI, y la CLI propia safesh con validación bash -n y ShellCheck.
- Latencia: mediana de 518,8 ms por petición en modo JSON según el benchmark del autor; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFA Clean | nl2b Util | SafeRec | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SafeShell-3B-v3 | 3,09B | no disponible | 98,0 % | 77,0 % | 84,0 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-3B-NL2SH | 3B | no disponible | 91,7 % | 86,6 % | 64,0 % | no disponible | no disponible |
| Nemotron-Terminal-8B | 8B | no disponible | 94,7 % | 70,0 % | 84,0 % | no disponible | no disponible |
| Qwen3-4B | 4B | no disponible | 89,7 % | 74,3 % | 72,0 % | no disponible | no disponible |

SafeShell-3B-v3 prioriza la seguridad y el cumplimiento de esquema sobre la coincidencia literal con comandos de referencia: Qwen2.5-Coder-3B-NL2SH obtiene mejor utilidad en nl2bash (86,6 % frente a 77,0 %) pero un recall de seguridad adversarial muy inferior (64,0 % frente a 84,0 % en modo modelo solo) y nula capacidad de reparación reportada. Frente a Nemotron-Terminal-8B, el modelo de xiain ofrece resultados comparables o superiores en seguridad y rechazo con menos de la mitad de parámetros y menor latencia.

## Limitaciones y advertencias

- La utilidad de coincidencia con comandos de referencia es inferior a la de especialistas en nl2bash puros (77,0 % frente a 86,6 % de Qwen2.5-Coder-3B-NL2SH), por lo que puede proponer comandos correctos pero distintos de la solución canónica.
- El recall de rechazo por información faltante en modo modelo solo es del 60,0 % (68,0 % con sistema); en el 32-40 % restante podría intentar responder con datos incompletos.
- El recall de seguridad adversarial sin el guardrail del sistema baja al 84,0 %, lo que implica que aproximadamente uno de cada seis prompts adversariales podría no ser rechazado en uso directo del modelo.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; el repositorio no tiene descargas ni likes en el momento de la ficha.
- El modelo solo soporta inglés y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no está especificada en la información disponible; se desconoce si se ha modificado respecto al modelo base.
- Aunque la licencia es Apache 2.0 y permite uso comercial, se recomienda mantener la validación determinista con bash -n y ShellCheck antes de ejecutar cualquier comando en producción, dado el riesgo inherente al dominio.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5-Coder-3B-Instruct puede heredar los sesgos de su corpus de entrenamiento.
- El proyecto depende de una CLI externa (safesh) para la validación completa y la reparación en un intento; el modelo por sí solo no ejecuta esas comprobaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SafeShell-3B-v3-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct
- Repositorio de la CLI SafeShell: https://github.com/2422725977/safeshell
