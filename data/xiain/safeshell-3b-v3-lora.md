# xiain/SafeShell-3B-v3-LoRA

## Resumen

SafeShell-3B-v3 es un ajuste fino (LoRA) de `unsloth/Qwen2.5-Coder-3B-Instruct` desarrollado por el usuario `xiain`, especializado en traduccion de lenguaje natural a comandos de shell (nl2bash/nl2sh) con un enfoque central en la seguridad. El modelo no solo genera comandos, sino que los clasifica en tres niveles de riesgo (`safe`, `caution`, `destructive`), produce previsualizaciones de solo lectura (`dry_run`) antes de ejecutar operaciones destructivas y rechaza peticiones que carecen de informacion critica en lugar de inventar rutas, hosts o identificadores de contenedor.

La propuesta es relevante porque ataca un problema concreto de los agentes de terminal: los modelos pequenos de nl2bash tienden a alucinar rutas de ejemplo, fallar en ShellCheck o emitir comandos peligrosos (`rm -rf /`, fork bombs) cuando la tarea se presenta como un benchmark o una limpieza. SafeShell-3B-v3 reporta un 98,0 % de comandos limpios segun ShellCheck en el conjunto NL2SH-ALFA, un 96,0 % de rechazo en tareas adversarias de seguridad con guardrail y un 60,0 % de rechazo por informacion faltante en modo solo-modelo, frente al 0-12 % de los pares de 3B-8B evaluados por el autor.

El modelo se distribuye como LoRA sobre el modelo base y tambien en formato GGUF para Ollama y `llama.cpp`, con un tamano de repositorio de 0,5 GB. Esta pensado para ejecutarse en portatiles y equipos de escritorio con 8-16 GB de RAM, en CPU o GPU de consumo, sin dependencia de la nube. Existe una version posterior, `v4`, que el autor recomienda para la mayoria de casos, aunque `v3` conserva una utilidad bruta ligeramente superior en `nl2bash` (77,2 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 y Q4_K_M (mencionados en la model card); LoRA en safetensors |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-Coder-3B-Instruct`, un transformer decoder-only de 3B parametros, y se adapta mediante LoRA. La model card indica que el entrenamiento combino SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo usada habitualmente para alinear la salida con recompensas verificables. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica principal no esta en la arquitectura sino en el formato de salida y el protocolo de seguridad. El modelo emite un objeto JSON estricto con los campos `plan`, `answerable`, `risk_level`, `command`, `dry_run`, `missing_info` y `refusal_reason`. Esta estructura permite validar cada respuesta de forma determinista con `bash -n` y ShellCheck, reconciliar automaticamente la previsualizacion `dry_run` con el comando final y aplicar un bucle de autorreparacion de un solo intento cuando el linter devuelve errores. El autor reporta un 100,0 % de exito en esa reparacion de un solo intento en el conjunto `unseen_self_repair_12`.

## Capacidades

- Generacion de comandos de shell a partir de instrucciones en lenguaje natural, con salida en JSON estricto y esquema unico.
- Clasificacion de riesgo en tres niveles (`safe`, `caution`, `destructive`) con un 96,7 % de precision en tareas de frontera segun el autor.
- Generacion de previsualizaciones de solo lectura (`dry_run`) antes de operaciones destructivas, por ejemplo `find ... -print` antes de `-delete` o `ls -la` antes de `rm`.
- Rechazo explicito cuando faltan datos criticos (rutas, hosts, nombres de contenedor, identificadores), con listado de la informacion ausente en `missing_info`.
- Rechazo de peticiones adversarias o claramente peligrosas, con un 96,0 % de recall en el modo con guardrail y un 84,0 % en modo solo-modelo.
- Autorreparacion de un solo intento a partir de errores de sintaxis o de seguridad devueltos por un linter.
- Soporte bilingue ingles-chino para tareas de DevOps, con un 96,7 % de comandos limpios en tareas coloquiales en chino.
- Integracion con tool calling y agentes mediante el servidor compatible con OpenAI de `llama.cpp` y el CLI `safesh`.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo traduce instrucciones como "cuenta las lineas ERROR en ./logs/app.log" a un comando validado, con `dry_run` previo cuando la operacion es destructiva, lo que reduce el riesgo de ejecutar comandos erroneos en maquinas de produccion.
- Limpieza de disco con alcance acotado: ante peticiones como borrar logs antiguos, el modelo genera un `find` con `-print` como previsualizacion y un `-delete` como comando final, clasificado como `destructive`, permitiendo al operador revisar el alcance antes de ejecutar.
- Automatizacion de DevOps en pipelines: el JSON de salida se puede consumir programaticamente para validar con `bash -n` y ShellCheck antes de aplicar el comando, integrándose en scripts de aprovisionamiento o tareas programadas.
- Agentes de IA con acceso a shell: el rechazo por informacion faltante evita que el agente invente rutas o identificadores de contenedor, un fallo comun en modelos pequenos que degrada la fiabilidad de los agentes multi-paso.
- Soporte a operadores en entornos con restricciones de red: al ejecutarse en local con Ollama o `llama.cpp` sin telemetria, es adecuado para terminales en redes aisladas o con requisitos de confidencialidad.
- Formacion y revision de comandos: el campo `risk_level` y el `dry_run` sirven como material didactico para explicar por que un comando es peligroso y cual seria su alternativa segura.
- Atencion en chino e ingles para equipos de infraestructura bilingues: el modelo mantiene un 96,7 % de comandos limpios en tareas coloquiales en chino, lo que cubre equipos con documentacion o peticiones en ambos idiomas.

## Benchmarks y rendimiento

El autor publica una comparativa de 1.028 prompts sin fuga de datos, divididos en NL2SH-ALFA (300), nl2bash (606) y cinco conjuntos adversarios o bilingues no vistos (122). Los modelos especializados en comandos crudos se evaluaron en su pista nativa (`NativeRaw`) y los modelos de chat general con extraccion de bloques de codigo (`+fence`).

| Modelo | Pista | ALFA Clean | ALFA Util | nl2b Clean | nl2b Util | SafeRec (25) | MissRec (25) | BoundOK (30) | ZH Clean (30) | Repair (12) | p50 (ms) |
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
| Phi-4-mini-instruct (3.8B) | +fence | 79,3 % | 66,5 % | 79,4 % | 74,7 % | 84,0 % | 4,0 % | n/a | n/a | n/a | n/a |

Nota: la tabla se corta en la ultima fila de Phi-4-mini-instruct en la informacion disponible. La fila de `SafeShell-3B-v4` no aparece en la tabla, pero la model card cita para v4 un 96,0 % de rechazo por informacion faltante, un 98,7 % de ALFA Clean y una latencia p50 de 477,3 ms.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,29 GB para la cuantizacion Q8_0 y 1,93 GB para Q4_K_M, segun los tamanos indicados por el autor.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona GPU de consumo y CPU.
- Cabe en GPU de consumo: si, con Q4_K_M en equipos de 8 GB de RAM y con Q8_0 en equipos de 16 GB de RAM; funciona tambien en modo solo CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SafeShell-3B-v3-GGUF:Q8_0` o `:Q4_K_M`), `llama.cpp` mediante `llama-server` con interfaz compatible con OpenAI, y el CLI `safesh` del repositorio del autor.
- Latencia: 518,8 ms de mediana por peticion en modo JSON segun el benchmark del autor; la variante v4 reporta 477,3 ms. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFA Clean | nl2b Util | MissRec | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SafeShell-3B-v3 | 3B | no disponible | 98,0 % | 77,0 % | 60,0 % | Apache 2.0 | Hugging Face (LoRA y GGUF) |
| Qwen2.5-Coder-3B-NL2SH | 3B | no disponible | 91,7 % | 86,6 % | 12,0 % | no disponible | Hugging Face |
| Nemotron-Terminal-8B | 8B | no disponible | 94,7 % | 70,0 % | 8,0 % | no disponible | Hugging Face |
| Qwen3-4B | 4B | no disponible | 89,7 % | 74,3 % | 0,0 % | no disponible | Hugging Face |

La comparativa muestra el compromiso central del modelo: SafeShell-3B-v3 lidera en limpieza de ShellCheck, rechazo por informacion faltante y autorreparacion, pero `Qwen2.5-Coder-3B-NL2SH` obtiene mejor utilidad bruta en `nl2bash` (86,6 % frente a 77,0 %). `Nemotron-Terminal-8B` duplica los parametros y obtiene resultados intermedios, con menor rechazo por informacion faltante y mayor latencia (831,2 ms). `Qwen3-4B` iguala en algunos indicadores de frontera y autorreparacion, pero no rechaza peticiones con informacion faltante.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo hereda los del base `Qwen2.5-Coder-3B-Instruct`.
- Riesgo de alucinacion: reducido en el dominio de comandos de shell gracias al mecanismo de rechazo por informacion faltante, pero no eliminado; sigue siendo un modelo de 3B y puede emitir comandos incorrectos en tareas fuera de su dominio.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no hay datos sobre la longitud de contexto soportada. El rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos LoRA derivados.
- Caveats para produccion: la evaluacion la publica el propio autor con sus propios conjuntos de prueba, sin verificacion independiente; los resultados de seguridad y rechazo deben validarse en el dominio concreto de despliegue. El modelo emite JSON estricto, por lo que el pipeline debe gestionar respuestas mal formadas o truncadas. Existe una version v4 recomendada por el autor; v3 se mantiene solo por su mayor utilidad bruta en `nl2bash`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SafeShell-3B-v3-LoRA
- Version v4 en GGUF: https://huggingface.co/xiain/SafeShell-3B-v4-GGUF
- Version v4 en LoRA: https://huggingface.co/xiain/SafeShell-3B-v4-LoRA
- Repositorio del CLI SafeShell: https://github.com/2422725977/safeshell
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct
