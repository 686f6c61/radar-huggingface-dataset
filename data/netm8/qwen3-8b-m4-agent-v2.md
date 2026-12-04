# netm8/qwen3-8b-m4-agent-v2

## Resumen

`qwen3-8b-m4-agent-v2` es un ajuste fino de `Qwen/Qwen3-8B` desarrollado por el usuario netm8, orientado especificamente a tareas de agente de programacion local: lectura de ficheros, edicion quirurgica de codigo, busqueda en el arbol de directorios y ejecucion de comandos. El problema que aborda es concreto: los modelos de 8B en estado puro fallan con frecuencia al emitir llamadas a herramientas de edicion de ficheros que se apliquen limpiamente, lo que los hace poco fiables como agentes de correccion de bugs. Este modelo eleva la tasa de exito en tareas de bug-fix retenidas del 31,0% al 88,0% y la tasa de ediciones limpias del 46,0% al 97,0% respecto al modelo base.

Arquitectonicamente hereda la estructura transformer densa de Qwen3-8B, con 8.190.735.360 parametros totales y pesos en `bfloat16` (aproximadamente 16,4 GB en el repositorio). El entrenamiento se realizo en tres etapas: SFT multi-turno sobre trayectorias de agente con un esquema unificado de cinco herramientas, destilacion on-policy desde `Qwen3-Coder-30B-A3B-Instruct` y una ronda final de auto-mejora verificada por ejecucion de tests unitarios.

Su relevancia actual radica en que demuestra que un modelo de 8B, ejecutable en un portatil con 16 GB de memoria, puede alcanzar fiabilidad de agente en edicion de codigo sin renunciar a la licencia Apache-2.0 ni al formato de herramientas nativo de Qwen3, lo que permite integrarlo como sustituto directo en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bfloat16; al ser compatible con transformers y TGI, admite cuantizaciones derivadas del ecosistema, sin cifras oficiales) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, ~16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atencion estandar, y conserva su plantilla de chat y su formato JSON de `<tool_call>` con `enable_thinking=False` durante la evaluacion. El entrenamiento se estructuro en tres fases documentadas en la model card. La primera, SFT multi-turno de agente, uso el split `default` del dataset `netm8/m4-coding-agent-v2-dataset` (23.475 ejemplos de entrenamiento y 500 de validacion), con trayectorias de codigo en varios lenguajes remapeadas a un esquema unificado de cinco herramientas: `read_file`, `edit_file`, `grep_search`, `list_files` y `run_command`.

La segunda fase aplico destilacion on-policy con divergencia KL inversa desde `Qwen3-Coder-30B-A3B-Instruct` sobre 4.000 prompts (`opd_prompts`), con el objetivo de recuperar calidad general de codigo sin perder los habitos de uso de herramientas adquiridos en la fase anterior. La tercera fase consistio en auto-mejora verificada por ejecucion: se muestrearon 8 ediciones candidatas por tarea de bug-fix (900 tareas) y 4 soluciones por tarea de programacion stdin/stdout (1.500 tareas), un runner automatizado conservo solo las candidatas que superaban los tests (814/900 y 464/1.500 respectivamente), y se entreno un LoRA de rango 64 sobre 1.732 ejemplos verificados, con 604 pasos, 2 epocas y LR coseno de 1e-4, que despues se fusiono en los pesos finales. En total, el dataset publico suma aproximadamente 30.475 filas repartidas en tres configuraciones.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en edicion de codigo existente.
- Uso de herramientas en formato Qwen3 nativo: `read_file`, `edit_file`, `grep_search`, `list_files` y `run_command`, con emision de JSON estructurado.
- Razonamiento de agente multi-paso: leer un fichero, localizar el fallo y aplicar una edicion dirigida en una sola llamada.
- Correccion de bugs en Python verificada contra tests unitarios ocultos.
- Generacion de soluciones para tareas de programacion stdin/stdout.
- Soporte de conversacion multi-turno con historial de resultados de herramientas.
- Capacidad multilingue de codigo en la fase de SFT (trayectorias remapeadas a un esquema unificado), aunque el idioma declarado del modelo es unicamente ingles.
- Modo thinking de Qwen3 disponible por herencia, aunque la evaluacion oficial se realizo con `enable_thinking=False`.

## Casos de uso

- Agente de correccion de bugs en CI: dado un fallo de test, el agente lee el fichero afectado con `read_file`, localiza el fragmento y aplica un `edit_file` que se valida contra la suite; la tasa de ediciones limpias del 97,0% reduce los reintentos en pipelines automatizados.
- Asistente de refactorizacion local y privada: al caber en un portatil de 16 GB, permite editar codigo propietario sin enviar el codigo a servicios externos, algo critico en entornos con requisitos de confidencialidad.
- Automatizacion de tareas de mantenimiento de repositorios: combinando `grep_search` y `list_files` con `edit_file`, el modelo puede localizar patrones obsoletos y sustituirlos de forma dirigida en varios ficheros.
- Generacion de parches en respuesta a issues: el modelo transforma la descripcion de un issue y el contenido del fichero en una edicion concreta con `old_string`/`new_string`, formato que encaja con flujos de revision por pull request.
- Ejecucion y depuracion guiada por comandos: con `run_command` puede lanzar tests, leer la salida y proponer una correccion en el siguiente turno, cerrando el bucle de verificacion dentro de la propia sesion de agente.
- Sustitucion directa en infraestructura existente basada en Qwen3: al mantener la plantilla de chat y el formato de tool calling, se puede desplegar como reemplazo del modelo base en frameworks de agentes ya configurados, sin reescribir el esquema de herramientas.
- Generacion de soluciones para problemas de programacion competitiva o scripts stdin/stdout: la fase de auto-mejora verificada entreno explicitamente este formato con 1.500 tareas.

## Benchmarks y rendimiento

Evaluacion en `bfloat16`, mismo harness para las 790 tareas, `pass@1`, `temperature=0` y `enable_thinking=False`.

| Modelo | Bug-fix retenido (100) | Edicion limpia | HumanEval+ (164) | MBPP+ (378) | BigCodeBench-Hard (148) | Compuesto |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-8B` (base) | 31,0% | 46,0% | 80,5% | 72,5% | 20,9% | 43,19 |
| `qwen3-8b-m4-agent-v2` | 88,0% | 97,0% | 81,1% | 72,2% | 17,6% | 59,16 |

El compuesto se calcula como `0,35 * BigCodeBench-Hard + 0,30 * Bug-Fix + 0,20 * MBPP+ + 0,15 * HumanEval+`. En MBPP original el modelo sube del 82,0% al 84,7%. La tarea de bug-fix solo se considera superada si `old_string` coincide exactamente una vez en el fichero, el fichero resultante parsea sin errores de sintaxis y los tests unitarios ocultos pasan.

## Requisitos de hardware

- Pesos completos en `bfloat16`: ~16,4 GB, por lo que la inferencia sin cuantizar requiere al menos 16 GB de VRAM o memoria unificada, con margen adicional para el contexto KV.
- Cabe en portatiles con 16 GB de memoria unificada segun el autor, y con holgura en GPUs consumer de 24 GB (RTX 3090, RTX 4090) en bfloat16.
- Para GPUs de 8-12 GB seria necesaria cuantizacion (no se publican cifras oficiales de cuantizacion en la model card).
- GPUs de datacenter recomendadas para mayor throughput: A100, H100.
- Despliegue soportado por `transformers` y `text-generation-inference` (tags del repositorio), con endpoints compatibles; al ser un modelo Qwen3 estandar, es convertible a GGUF para llama.cpp u Ollama mediante las herramientas habituales, aunque el autor no publica esos artefactos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bug-fix retenido | Edicion limpia | HumanEval+ | BigCodeBench-Hard | Licencia |
|---|---|---|---|---|---|---|---|
| `qwen3-8b-m4-agent-v2` | 8,19B | no disponible | 88,0% | 97,0% | 81,1% | 17,6% | Apache-2.0 |
| `Qwen/Qwen3-8B` (base) | 8,19B | no disponible | 31,0% | 46,0% | 80,5% | 20,9% | Apache-2.0 |
| `Qwen/Qwen3-Coder-30B-A3B-Instruct` | 30B (MoE, ~3B activos) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base es la mas informativa: el ajuste multiplica por 2,8 el exito en bug-fix y por 2,1 la tasa de ediciones limpias, con un coste de 3,3 puntos en BigCodeBench-Hard y una perdida marginal en MBPP+ (0,3 puntos). `Qwen3-Coder-30B-A3B-Instruct` se cita como profesor de la destilacion, pero no se publican sus resultados en el mismo harness.

## Limitaciones y advertencias

- El benchmark de bug-fix retenido procede del mismo generador de tareas que los datos de entrenamiento, no de un leaderboard publico externo; los resultados pueden no generalizar a bugs reales de repositorios externos.
- El modelo esta especializado en edicion de codigo existente: en HumanEval+ y MBPP+ queda practicamente al nivel del base, y en BigCodeBench-Hard empeora (17,6% frente a 20,9%), por lo que no es la mejor opcion para scripts largos dependientes de librerias.
- Idioma declarado unicamente ingles, lo que limita su uso en conversacion o documentacion en castellano.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente al inventar rutas, nombres de funciones o fragmentos de codigo que no aparecen en el fichero leido.
- Sesgos no documentados en la model card; no se han publicado evaluaciones de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos del de entrenamiento.
- El modelo se evaluo con `enable_thinking=False`; no hay datos sobre el comportamiento con el modo thinking activado.
- La longitud de contexto no se especifica en la informacion disponible, por lo que conviene verificar el limite efectivo antes de desplegarlo con trayectorias de agente largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netm8/qwen3-8b-m4-agent-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/netm8/m4-coding-agent-v2-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo profesor de la destilacion: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Resultados crudos de evaluacion: `eval_official_790.json` en el repositorio del modelo
