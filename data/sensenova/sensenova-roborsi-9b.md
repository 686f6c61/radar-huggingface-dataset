# sensenova/SenseNova-RoboRSI-9B

## Resumen

SenseNova-RoboRSI-9B es un modelo de vision-lenguaje orientado a la manipulacion robotica, desarrollado por SenseNova (OpenSenseNova). Su proposito es actuar como capa cognitiva de un agente robotico: interpreta observaciones de camara y estado del robot, y decide la siguiente accion combinando dos modos de ejecucion, Code as Policy (generacion de codigo que calcula y ejecuta poses objetivo del gripper) y peticiones a una politica vision-lenguaje-accion (VLA) preexistente.

El modelo se construye sobre la arquitectura Qwen3.5 (tag `qwen3_5`) con capacidades de vision, y cuenta con 9.409.813.744 parametros totales en formato safetensors (repo de 18,9 GB). Su innovacion central es el bucle de "recursive self-improvement" (RSI): las trayectorias de interaccion y el feedback de ejecucion se reutilizan para refinar tanto el harness del agente como el propio modelo en rondas sucesivas.

Es relevante porque aborda un cuello de botella practico en robotica: la precision a escala milimetrica en la colocacion del efector final. Segun la model card, la supervision VLA2Agent eleva la precision dentro de 50 mm del 12,50 % al 40,37 % y reduce el error mediano XYZ de 155,8 mm a 68,1 mm. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basada en Qwen3.5 (transformer con torre de vision) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun `--max-model-len` del ejemplo de despliegue) |
| Tipos de cuantizacion | no disponible (el ejemplo usa bfloat16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye tokenizer, procesador visual y chat template) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 con capacidad de vision, adaptada a tareas de manipulacion robotica. Opera como un agente que, tras cada accion, recibe nuevas observaciones de camara y el estado del robot para decidir el siguiente paso. Combina dos modos: Code as Policy, que traduce razonamiento espacial en codigo que calcula y ejecuta una pose objetivo del gripper, y peticiones a una politica VLA que aporta progreso cuando los objetivos son inciertos o la ejecucion se atasca.

El entrenamiento incorpora el metodo VLA2Agent: a partir de demostraciones VLA abiertas se extraen poses objetivo del efector final, y el modelo aprende a predecir la pose final del gripper para cada brazo que ejecuta la accion, dada la observacion inicial y una instruccion corta. Sobre esta base se aplica un bucle de mejora recursiva (RSI) en varias rondas: las acciones fallidas o ineficientes guian la actualizacion del harness, se recogen trayectorias del modelo profesor con el harness revisado y se ajusta finamente el modelo de 9B sobre las trayectorias seleccionadas para la siguiente ronda. El despliegue de referencia usa vLLM 0.21.0 con `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder` y `--mamba-cache-mode align`, lo que sugiere componentes de atencion hibrida en la base.

## Capacidades

- Razonamiento visoespacial sobre observaciones de camara multiples y estado del robot.
- Generacion de codigo ejecutable como politica (Code as Policy) para calcular poses objetivo del gripper.
- Peticion y revision de trayectorias propuestas por una politica VLA externa.
- Planificacion multi-paso con realimentacion: reevalua tras cada accion con nuevas observaciones.
- Tool calling / function calling (parser `qwen3_coder` en vLLM).
- Modo de razonamiento explicito mediante etiquetas think (parser `qwen3`).
- Prediccion de poses del efector final para uno o dos brazos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica de precision: el modelo genera codigo que calcula la pose objetivo del gripper y ejecuta el ajuste final a escala milimetrica, adecuado para tareas como insertar una moneda en una ranura.
- Deposito y transferencia de objetos entre grippers: alterna VLA para la alineacion gruesa y Code as Policy para el ajuste fino, segun el estado de ejecucion.
- Revision de trayectorias VLA: valida o corrige trayectorias propuestas por una politica VLA antes de ejecutarlas, reduciendo acciones fallidas.
- Automatizacion de tareas de pick-and-place en simulacion (RoboDojo): usa el harness generalista para resolver tareas sin habilidades especificas por tarea.
- Investigacion en aprendizaje por refuerzo con feedback: el bucle RSI permite reutilizar trayectorias de interaccion para refinar el agente y el modelo de forma iterativa.
- Prediccion de poses del efector final a partir de demostraciones: util para inicializar controladores de bajo nivel con supervision derivada de datos VLA abiertos.
- Integracion como capa cognitiva en pipelines de robotica que ya dispongan de una politica VLA y necesiten razonamiento espacial de alto nivel.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado |
|---|---|
| RoboDojo (media) | 27,97 |
| RoboDojo, SenseNova-RoboRSI-27B (referencia) | 34,7 |
| RoboDojo, GPT-6 Astra (leaderboard del equipo RoboDojo) | 27,6 |

Precision de prediccion de pose del efector final (374 acciones locales de todas las tareas de RoboDojo; 179 de un brazo, 195 de dos brazos):

| Configuracion de entrenamiento | Dentro de 5 mm | Dentro de 20 mm | Dentro de 50 mm | Error mediano XYZ |
|---|---:|---:|---:|---:|
| Sin VLA2Agent | 2,14 % | 5,08 % | 12,50 % | 155,8 mm |
| Con VLA2Agent | 13,10 % | 20,86 % | 40,37 % | 68,1 mm |

Las evaluaciones propias se realizaron en semilla 0 y layout 0. La puntuacion de GPT-6 Astra procede del leaderboard publico del equipo RoboDojo, no de una evaluacion propia.

## Requisitos de hardware

- Inferencia en bfloat16: el ejemplo oficial usa dos GPU NVIDIA con soporte BF16 en x86-64 Linux con tensor parallelism de 2 (`--tensor-parallel-size 2`).
- VRAM estimada: no disponible de forma explicita; con 9,4B parametros en BF16 los pesos ocupan aproximadamente 18,9 GB, por lo que se necesita al menos esa capacidad mas overhead de cache KV y activaciones.
- GPU recomendadas: el ejemplo apunta a dos GPU NVIDIA con BF16; modelos como A100 o H100 encajan, pero no se especifican modelos concretos.
- Consumer GPU: no confirmado; una unica GPU de 24 GB podria no bastar en BF16 con contexto largo, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: vLLM 0.21.0 (build CUDA 12.9) con `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder`, prefix caching y `--mamba-cache-mode align`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RoboDojo (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-RoboRSI-9B | 9,41B | 262.144 | 27,97 | Apache 2.0 | Hugging Face |
| SenseNova-RoboRSI-27B | no disponible | no disponible | 34,7 | no disponible | no disponible |
| GPT-6 Astra | no disponible | no disponible | 27,6 (leaderboard) | propietaria | API |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks de RoboDojo se reportan en semilla 0 y layout 0; la variabilidad entre semillas y layouts no se documenta.
- La precision del efector final es limitada: incluso con VLA2Agent, solo el 40,37 % de las predicciones cae dentro de 50 mm y el error mediano es de 68,1 mm, insuficiente para tareas que exijan tolerancias subcentimetricas sin correccion adicional.
- El modelo depende de una politica VLA externa para progresar cuando los objetivos son inciertos; no es autonomo de extremo a extremo.
- No se documentan sesgos conocidos, idiomas soportados ni tasas de alucinacion; al generar codigo ejecutable sobre hardware fisico, un error de codigo puede provocar movimientos no deseados.
- El despliegue de referencia requiere dos GPU y una version concreta de vLLM (0.21.0, CUDA 12.9), lo que limita entornos con otras configuraciones.
- Aunque la licencia es Apache 2.0, conviene verificar las obligaciones de atribucion y las licencias de los datos de demostracion VLA utilizados.
- El modelo es muy reciente (publicado en noviembre de 2026) y cuenta con muy pocas descargas, por lo que la validacion independiente es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/sensenova/SenseNova-RoboRSI-9B
- Archivos del modelo: https://huggingface.co/sensenova/SenseNova-RoboRSI-9B/tree/main
- GitHub: https://github.com/OpenSenseNova/SenseNova-RoboRSI
- Guia del benchmark RoboDojo: https://github.com/OpenSenseNova/SenseNova-RoboRSI/blob/main/benchmarks/robodojo/README.md
- Blog del release 27B (metodo VLA2Agent): https://huggingface.co/blog/sensenova/roborsi
- Leaderboard de RoboDojo: https://robodojo-benchmark.com/leaderboard#agent
- Guia de instalacion de vLLM: https://docs.vllm.ai/en/v0.21.0/getting_started/installation/gpu/
- README en chino: https://huggingface.co/sensenova/SenseNova-RoboRSI-9B/blob/main/README_zh.md
