# RebelDot/so101-vcarb-car-synthetic-real-v1-gr00t-n1-7

## Resumen

El modelo `RebelDot/so101-vcarb-car-synthetic-real-v1-gr00t-n1-7` es un conjunto de políticas de robótica basadas en GR00T N1.7 (3B) de NVIDIA, afinadas por RebelDot para la tarea `place_right_wheel` (colocación de la rueda derecha) sobre un robot SO-101 a 25 Hz. Se distribuye como un fine-tune del modelo base `nvidia/GR00T-N1.7-3B` y está pensado para control robótico sim2real: entrenado con datos reales y datos sintéticos generados en simulación (LeRobot v3).

El repositorio incluye dos variantes: `checkpoints/mixed` (entrenamiento mixto real + simulación, 20k pasos, mejor loss de evaluación 0,0513 en el paso 12000) y `checkpoints/real-only` (línea base solo con datos reales, 20k pasos, mejor loss de evaluación 0,0587 en el paso 4000). El entrenamiento mixto redujo la mejor loss de validación aproximadamente un 12,5 % respecto a la línea base real-only. El éxito físico de la tarea no ha sido evaluado.

Es relevante porque documenta de forma explícita un contrato de despliegue (embodiment nativo `new_embodiment`, cinco articulaciones del brazo en grados calibrados de LeRobot, pinza en porcentaje 0-100, cámaras front = cámara superior y wrist = cámara de pinza) y compara el efecto de añadir datos sintéticos de simulación en un flujo sim2real concreto. El tamaño del repositorio es de 35,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`); no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 3B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors (librería `gr00t`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `nvidia/GR00T-N1.7-3B` orientado a políticas de robótica para el robot SO-101. La información disponible no detalla la arquitectura interna del backbone ni la composición exacta del dataset, pero sí el procedimiento de entrenamiento: dos ejecuciones de 20 000 pasos sobre datos en formato LeRobot v3 a 25 Hz, una con datos reales y simulación mezclados y otra solo con datos reales.

Los datos sintéticos provienen del dataset `RebelDot/so101-vcarb-car-synthetic-v1-lerobot-v3`, remuestreado a 25 Hz. La comparación entre ambas ejecuciones muestra que la mezcla con simulación reduce la mejor loss de validación de 0,0587 a 0,0513 (aproximadamente un 12,5 %), aunque el autor advierte que el éxito físico de la tarea no se ha evaluado. El repositorio conserva `config.json` con rutas del backbone reubicadas y los JSON originales como `*.json.remote`, además de `README.txt`, `training_results.json`, `reports/` y `source/` con el código y las configuraciones de entrenamiento.

## Capacidades

- Generación de acciones de control robótico para la tarea `place_right_wheel` a 25 Hz.
- Control de un brazo SO-101 con cinco articulaciones en grados calibrados de LeRobot y pinza en porcentaje calibrado 0-100.
- Consumo de dos cámaras: front (cámara superior) y wrist (cámara de pinza).
- Soporte del embodiment nativo `new_embodiment` para despliegue real.
- Soporte de adaptador de simulación `monza_sim_native` (USD en radianes).
- Entrenamiento sim2real con datos sintéticos y reales mezclados.
- No se documentan capacidades de lenguaje, visión general, tool calling ni razonamiento multi-paso; es un modelo de política robótica, no un modelo conversacional.

## Casos de uso

- Despliegue en robot SO-101 real para la tarea de colocación de la rueda derecha: el checkpoint `checkpoints/mixed` puede cargarse con el embodiment `new_embodiment` y ejecutarse a 25 Hz usando las cámaras superior y de pinza, respetando el contrato de calibración de articulaciones y pinza.
- Evaluación comparativa sim2real: usar `checkpoints/mixed` y `checkpoints/real-only` en paralelo para medir si la mezcla con datos sintéticos mejora el éxito físico frente a la línea base real-only, que es precisamente la pregunta que el autor deja abierta.
- Validación en simulación antes de tocar hardware: con el adaptador `monza_sim_native` (USD en radianes) se puede probar la política en el entorno simulado y detectar fallos de agarre o trayectoria antes de desplegar en el robot físico.
- Generación de datos sintéticos para otras tareas: el pipeline documentado (datos LeRobot v3 remuestreados a 25 Hz y mezclados con datos reales) sirve como plantilla para entrenar políticas de otras tareas del mismo robot.
- Investigación en sim2real para manipulación de precisión: la tarea de encajar una rueda en su eje es un caso de contacto fino donde medir la brecha sim-real aporta datos útiles sobre la transferencia de políticas de 3B parámetros.
- Integración en pipelines de robótica con LeRobot: al estar en formato LeRobot v3 y librería `gr00t`, los checkpoints se integran en flujos de entrenamiento y evaluación existentes sin conversión de formato.
- Reproducibilidad de experimentos: el repositorio incluye `training_results.json`, `reports/` y `source/` con código y configuraciones, lo que permite reproducir o extender las dos ejecuciones de 20k pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son de loss de validación durante el entrenamiento:

| Checkpoint | Pasos | Mejor eval loss | Paso del mejor eval loss |
|---|---|---|---|
| `checkpoints/mixed` (real + sim) | 20000 | 0,0513 | 12000 |
| `checkpoints/real-only` | 20000 | 0,0587 | 4000 |

El autor indica que el éxito físico de la tarea no ha sido evaluado, por lo que no hay métricas de rendimiento en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 3B parámetros y el repositorio ocupa 35,3 GB, lo que sugiere pesos en precisión alta más checkpoints adicionales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `gr00t` (según `library_name`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de política robótica.
- Latencia y throughput: la política está entrenada para operar a 25 Hz, pero no se publican medidas de latencia real ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La única referencia directa es el modelo base `nvidia/GR00T-N1.7-3B`, del que este repositorio es un fine-tune:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RebelDot/so101-vcarb-car-synthetic-real-v1-gr00t-n1-7` | 3B (base) | no disponible | eval loss 0,0513 (mixed) / 0,0587 (real-only); éxito físico no evaluado | other | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible | no disponible | modelo base referenciado |

## Limitaciones y advertencias

- El éxito físico de la tarea no ha sido evaluado: las métricas disponibles son solo loss de validación, que no garantiza que la política funcione en el robot real.
- Licencia `other`: no se especifican los términos concretos, por lo que el uso comercial requiere revisar la licencia del modelo base `nvidia/GR00T-N1.7-3B` y la del propio repositorio.
- El modelo está especializado en una única tarea (`place_right_wheel`) y un único robot (SO-101); no es un modelo generalista.
- El despliegue real exige respetar estrictamente el contrato: embodiment `new_embodiment`, cinco articulaciones en grados calibrados de LeRobot, pinza en 0-100 %, cámara front = superior y wrist = pinza. Cualquier desviación de calibración o de mapeo de cámaras invalida el comportamiento esperado.
- Los `config.json` tienen rutas del backbone reubicadas y los originales se conservan como `*.json.remote`; hay que revisar las rutas antes de cargar los checkpoints.
- El repositorio ocupa 35,3 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no es un modelo de lenguaje.
- El modelo no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso o validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RebelDot/so101-vcarb-car-synthetic-real-v1-gr00t-n1-7
- Dataset sintético: https://huggingface.co/datasets/RebelDot/so101-vcarb-car-synthetic-v1-lerobot-v3
- Modelo base: `nvidia/GR00T-N1.7-3B` (referenciado en la model card; no se proporciona URL en la información disponible)
