# rooty2020/r2s-gap-integration-students

## Resumen

`rooty2020/r2s-gap-integration-students` es un repositorio de politicas estudiantiles (fine-tunes de `nvidia/GR00T-N1.5-3B`) generadas dentro de un bucle real-to-sim-to-real para robotica manipulativa. El autor, `rooty2020`, entrena un estudiante VLA (vision-language-action) sobre demostraciones sinteticas producidas por un programa profesor en un simulador que se va revisando ronda a ronda. El repositorio agrupa todas las rondas finalizadas de dos experimentos (`261127_jh_integration` y `261127_jh_wide`), con un brazo (arm) por tarea.

El modelo base, GR00T N1.5-3B de NVIDIA, es un VLA de 3.000 millones de parametros orientado a control robotico con entrada de camaras y estado, y salida de acciones. Cada estudiante se entrena 30.000 pasos en la ronda 0 y otros 30.000 pasos por ronda posterior (batch 64, learning rate 1e-4), continuando desde la ronda previa del mismo brazo. Las tareas cubiertas son `straw`, `banana_basket`, `chilgyo`, `towel` y `air_fryer`.

La relevancia es metodologica: el repositorio documenta una evaluacion sim2sim en un "proxy world" con 96 escenas retenidas (set D) y muestra como la mejora ronda a ronda reduce la brecha entre simulador y mundo real. No obstante, los resultados son de simulador, no de robot real, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de GR00T N1.5; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3B (segun el modelo base `nvidia/GR00T-N1.5-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a texto) |
| Licencia | `gr00t-n1.5-base-model-terms` (licencia "other" heredada del modelo base) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 204,8 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.5-3B |
| Entradas | camaras y estado, segun `model/groot15_spec.json` de cada estudiante |
| Salidas | acciones de robot |

## Arquitectura y entrenamiento

Cada estudiante es un fine-tune de `nvidia/GR00T-N1.5-3B`, un modelo VLA que consume observaciones visuales (camaras) y estado del robot para emitir acciones. La arquitectura interna del modelo base no se detalla en la informacion proporcionada; el repositorio solo especifica el layout de camaras, estado y accion mediante `model/groot15_spec.json` en cada carpeta de estudiante. En el experimento `261127_jh_wide` se anade una rama de muneca (wrist branch) por agarre y se reajusta la camara de muneca.

El entrenamiento sigue un esquema iterativo real-to-sim-to-real: una demostracion teleoperada se convierte en simulador, un programa profesor genera demostraciones, y el estudiante VLA se entrena con ellas. La ronda 0 parte de `nvidia/GR00T-N1.5-3B` con 30.000 pasos sobre las demostraciones de ronda 0 (`<task>/r0`, compartida por los brazos de la tarea). Cada ronda posterior suma 30.000 pasos desde la ronda anterior del mismo brazo, con batch 64 y learning rate 1e-4. Una ronda cuyo profesor no supera su puerta (gate) no entrena y no genera carpeta. El fichero `student.json` lista los ficheros de datos de cada ronda por nombre.

Los brazos documentados son `ours_gap_deploy_state` (gap harness con ledger de 7 capas, busqueda medida en simulador con puerta de resultado y sondas de despliegue, donde el profesor continua desde el estado en que el estudiante se detuvo), `ours_gap_deploy` (el mismo harness sin esa continuacion) y `ours_gap_deploy_jh` (harness mas el mundo de air fryer construido por los programas `sim_builder` y `grasp_generator` como profesor, sin soldadura de asistencia de agarre).

## Capacidades

- Control robotico de manipulacion a partir de observaciones visuales y estado del robot (pipeline `robotics`).
- Ejecucion de politicas VLA entrenadas por tarea: `straw`, `banana_basket`, `chilgyo`, `towel` y `air_fryer`.
- Aprendizaje iterativo por rondas: cada ronda del brazo parte del estudiante anterior y anade 30.000 pasos.
- Evaluacion sim2sim en un "proxy world" con 96 escenas retenidas (set D) y registro por escena en `eval/set_D_proxy.json`.
- Soporte de ramas de muneca por agarre en el experimento `261127_jh_wide`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue, thinking mode, vision general ni audio.

## Casos de uso

- Investigacion en real-to-sim-to-real: usar el repositorio como referencia reproducible de un bucle en el que una demostracion teleoperada se convierte en simulador y el estudiante se refina ronda a ronda; los ficheros `student.json` y `eval/set_D_proxy.json` permiten auditar cada ronda.
- Manipulacion de objetos deformables y rigidos en simulador: los estudiantes de `straw`, `banana_basket`, `chilgyo` y `towel` sirven para probar politicas de agarre y colocacion en el proxy world antes de transferir a robot real.
- Tareas de cocina simulada: el brazo `ours_gap_deploy_jh` con el mundo de `air_fryer` generado por `sim_builder` y `grasp_generator` permite estudiar la generacion automatica de entornos y profesores.
- Estudio de la brecha sim-real: comparar las puntuaciones de set D entre rondas (por ejemplo, `wide/chilgyo` pasa de 57/96 en r0 a 89/96 en r5) para medir cuanto reduce la brecha cada iteracion del harness.
- Desarrollo de harness de evaluacion: el ledger de 7 capas, la busqueda medida en simulador con puerta de resultado y las sondas de despliegue del brazo `ours_gap_deploy_state` son componentes reutilizables para otros pipelines VLA.
- Fine-tuning de GR00T N1.5 sobre datos sinteticos: el repositorio documenta hiperparametros concretos (30.000 pasos por ronda, batch 64, lr 1e-4) y el layout de camaras/estado/accion en `model/groot15_spec.json`, util como plantilla para nuevos estudiantes.
- Analisis de sensibilidad a la configuracion del simulador: comparar `261127_jh_integration` frente a `261127_jh_wide` (layouts iniciales, rama de muneca, rango de Sim R0 al 0,75) para estudiar el impacto en el rendimiento del estudiante.

## Benchmarks y rendimiento

Los unicos resultados publicados son las puntuaciones de set D en el proxy world (96 escenas retenidas, un seed por brazo; diferencias menores de unas 12 escenas estan dentro del ruido). No son resultados de robot real.

| Experimento | Tarea | Brazo | Ronda | Set D (proxy) |
|---|---|---|---|---|
| `261127_jh_integration` | straw | todos | r0 | 9/96 |
| `261127_jh_integration` | straw | `ours_gap_deploy_state` | r1 | 23/96 |
| `261127_jh_integration` | banana_basket | todos | r0 | 84/96 |
| `261127_jh_integration` | chilgyo | todos | r0 | 4/96 |
| `261127_jh_integration` | towel | todos | r0 | 69/96 |
| `261127_jh_wide` | straw | todos | r0 | 22/96 |
| `261127_jh_wide` | straw | `ours_gap_deploy_state` | r1 | 41/96 |
| `261127_jh_wide` | straw | `ours_gap_deploy_state` | r2 | 46/96 |
| `261127_jh_wide` | straw | `ours_gap_deploy_state` | r3 | 40/96 |
| `261127_jh_wide` | straw | `ours_gap_deploy_state` | r4 | 29/96 |
| `261127_jh_wide` | straw | `ours_gap_deploy_state` | r5 | 37/96 |
| `261127_jh_wide` | banana_basket | todos | r0 | 65/96 |
| `261127_jh_wide` | banana_basket | `ours_gap_deploy_state` | r1 | 84/96 |
| `261127_jh_wide` | banana_basket | `ours_gap_deploy_state` | r2 | 80/96 |
| `261127_jh_wide` | banana_basket | `ours_gap_deploy_state` | r3 | 77/96 |
| `261127_jh_wide` | banana_basket | `ours_gap_deploy_state` | r4 | 77/96 |
| `261127_jh_wide` | banana_basket | `ours_gap_deploy_state` | r5 | 77/96 |
| `261127_jh_wide` | chilgyo | todos | r0 | 57/96 |
| `261127_jh_wide` | chilgyo | `ours_gap_deploy_state` | r1 | 71/96 |
| `261127_jh_wide` | chilgyo | `ours_gap_deploy_state` | r2 | 75/96 |
| `261127_jh_wide` | chilgyo | `ours_gap_deploy_state` | r3 | 77/96 |
| `261127_jh_wide` | chilgyo | `ours_gap_deploy_state` | r4 | 84/96 |
| `261127_jh_wide` | chilgyo | `ours_gap_deploy_state` | r5 | 89/96 |
| `261127_jh_wide` | air_fryer | todos | r0 | 65/96 |
| `261127_jh_wide` | air_fryer | `ours_gap_deploy_jh` | r1 | 75/96 |
| `261127_jh_wide` | air_fryer | `ours_gap_deploy_jh` | r2 | 65/96 |
| `261127_jh_wide` | air_fryer | `ours_gap_deploy_jh` | r3 | 74/96 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 3B parametros; el repositorio pesa 204,8 GB porque contiene todos los estudiantes de todas las rondas y brazos, no un unico checkpoint.
- GPU recomendadas: no disponible. Por tamano del modelo base (3B), cabria esperar ejecucion en GPU de consumo, pero la informacion no confirma requisitos concretos ni drivers.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: no disponibles. El pipeline declarado es `robotics` y los pesos estan en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rooty2020/r2s-gap-integration-students` | 3B (base GR00T N1.5) | no disponible | VLA robotica, fine-tunes por tarea | `gr00t-n1.5-base-model-terms` | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.5-3B` | 3B | no disponible | VLA robotica base | `gr00t-n1.5-base-model-terms` | Hugging Face (modelo base oficial) |
| Otros fine-tunes de GR00T N1.5 | no disponible | no disponible | VLA robotica | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los resultados de set D son de simulador (proxy world, protocolo sim2sim) y no de robot real; el autor lo indica explicitamente.
- Un solo seed por brazo; diferencias inferiores a unas 12 escenas sobre 96 estan dentro del ruido, por lo que las variaciones entre rondas consecutivas deben interpretarse con cautela.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso o validacion por terceros.
- La licencia `gr00t-n1.5-base-model-terms` es "other" y heredada del modelo base; hay que revisar los terminos de `nvidia/GR00T-N1.5-3B` antes de cualquier uso comercial.
- El tamano del repositorio (204,8 GB) es elevado porque agrupa todos los estudiantes de todas las rondas y brazos; descargar el repo completo no es necesario para usar un unico estudiante.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es de texto; no obstante, no hay informacion sobre sesgos de comportamiento robotico.
- La ronda 0 de `261127_jh_integration` se importo de un experimento anterior y la de `261127_jh_wide` se genera en cada raiz; mezclar pesos entre experimentos puede invalidar comparaciones.
- Las rondas cuyo profesor no supera su puerta no generan carpeta ni entrenan; la ausencia de una ronda concreta no implica fallo del estudiante.
- No se proporcionan requisitos de hardware, latencia ni opciones de despliegue, lo que dificulta la puesta en produccion sin trabajo adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rooty2020/r2s-gap-integration-students
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Licencia (enlace declarado en la model card): https://huggingface.co/nvidia/GR00T-N1.5-3B
