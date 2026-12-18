# RebelDot/so101-vcarb-car-synthetic-v1-gr00t-n1-7

## Resumen

`RebelDot/so101-vcarb-car-synthetic-v1-gr00t-n1-7` es un conjunto de políticas de robotica (Vision-Language-Action, VLA) derivadas de NVIDIA GR00T N1.7-3B mediante ajuste fino supervisado sobre un unico dataset sintetico de colocacion de ruedas de coche con el brazo SO-101 (dataset `RebelDot/so101-vcarb-car-synthetic-v1-lerobot-v3`). Lo desarrolla RebelDot y se publica bajo la libreria `gr00t` con pesos en formato `safetensors`.

El modelo no es un LLM de proposito general, sino un policy checkpoint orientado a control de manipulacion: recibe observaciones (imagenes y estado del robot) y emite acciones para el brazo. El backbone es Cosmos-Reason2-2B, y el ajuste se hizo exclusivamente con datos sinteticos generados en Isaac Lab, con una politica independiente por tarea (`place_left_wheel`, entre otras). El repositorio ocupa 63,1 GB e incluye multiples checkpoints, candidatos evaluados en simulacion y un indice `local_checkpoints.json`.

Su relevancia actual es metodologica: documenta un pipeline completo de entrenamiento sintetico a despliegue en simulacion con seleccion por exito en bucle cerrado, y expone de forma transparente checkpoints incompletos y criterios de seleccion, algo poco habitual en repositorios de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en GR00T N1.7, con backbone Cosmos-Reason2-2B |
| Parametros totales | 3B (segun el modelo base `nvidia/GR00T-N1.7-3B`); el backbone declarado es de 2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos `safetensors`) |
| Idiomas soportados | no disponibles |
| Licencia | other (heredada del modelo base NVIDIA GR00T N1.7; condiciones no detalladas en la model card) |
| Formato de pesos | safetensors |
| Libreria / pipeline | `gr00t` / `robotics` |
| Dataset de entrenamiento | `RebelDot/so101-vcarb-car-synthetic-v1-lerobot-v3` (sintetico, LeRobot v3) |
| Tamano del repositorio | 63,1 GB |
| Estructura de checkpoints | `phase_balanced/<task>/loss_best/step_XXXXXX`, `simulation_candidates/step_005000`, `step_010000`, `selected/<task>/best_checkpoint.json`, `local_checkpoints.json` |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7-3B, un modelo fundacional de robotica de tipo VLA que combina un backbone de razonamiento vision-lenguaje (aqui Cosmos-Reason2-2B) con un modulo de generacion de acciones para control de manipuladores. El ajuste fino se realizo sobre el dataset sintetico `RebelDot/so101-vcarb-car-synthetic-v1-lerobot-v3`, generado en Isaac Lab para la tarea de colocacion de ruedas de coche con el brazo SO-101, en formato LeRobot v3.

El entrenamiento se organiza por tareas (`phase_balanced/<task>/`), con una politica distinta para cada una. Se publican checkpoints seleccionados por perdida de validacion (`loss_best/step_XXXXXX`), candidatos evaluados en bucle cerrado en simulacion (`simulation_candidates/step_005000` y `step_010000`) y un fichero `selected/<task>/best_checkpoint.json` que registra la seleccion por exito nativo en episodios de validacion. La model card indica explicitamente que los directorios `checkpoint-N-best-eval_loss_*.incoming` (solo para `place_left_wheel`) son transferencias intermedias incompletas, sin todos los shards de `safetensors` ni ficheros de procesador, y no son cargables tal cual.

Los ficheros `config.json` y `processor_config.json` apuntan a rutas locales del backbone; las versiones remotas originales se conservan como `*.json.remote`.

## Capacidades

- Generacion de acciones de manipulacion para el brazo SO-101 en la tarea de colocacion de ruedas de coche.
- Politicas independientes por tarea (`place_left_wheel`, entre otras definidas en `phase_balanced/`).
- Procesamiento de observaciones visuales y de estado del robot propias de GR00T N1.7 (entrada multimodal VLA).
- Evaluacion en bucle cerrado en simulacion (Isaac Lab) mediante los checkpoints `simulation_candidates`.
- Seleccion de checkpoint basada en exito nativo en episodios de validacion (`selected/<task>/best_checkpoint.json`).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible (el modelo esta orientado a robotica, no a dialogo).

## Casos de uso

- Validacion de pipelines sinteticos de robotica: usar los checkpoints `simulation_candidates/step_005000` y `step_010000` para comparar el exito en bucle cerrado frente a los `loss_best` y decidir si la perdida de validacion correlaciona con el rendimiento real en Isaac Lab.
- Investigacion en sim-to-real para manipulacion SO-101: emplear las politicas entrenadas solo con datos sinteticos como linea base antes de introducir datos reales en el ajuste.
- Reproduccion de experimentos de GR00T N1.7: cargar el modelo con la libreria `gr00t` y el backbone Cosmos-Reason2-2B para replicar el ajuste por tarea sobre el dataset LeRobot v3 publicado.
- Automatizacion de tareas de ensamblaje en simulacion: ejecutar la politica `place_left_wheel` en episodios de validacion para medir tasas de exito (la model card cita 2/10 en el paso 10000).
- Estudio de seleccion de checkpoints: analizar `local_checkpoints.json` y `best_checkpoint.json` para evaluar criterios de seleccion basados en exito frente a perdida.
- Benchmarking de politicas VLA en tareas de colocacion: comparar el rendimiento de estas politicas con otras derivadas de GR00T N1.7 o de modelos VLA similares sobre el mismo entorno sintetico.
- Auditoria de artefactos de entrenamiento: usar la distincion entre checkpoints completos y `.incoming` incompletos como ejemplo de trazabilidad en repositorios de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica citada en la model card es el exito en bucle cerrado de validacion para `place_left_wheel` en el paso 10000: 2/10 episodios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un backbone de 2B y un modelo base de 3B, la inferencia en `safetensors` en precision completa requiere del orden de 6-12 GB de VRAM, pero no hay datos confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del modelo base (3B), cabria esperar GPU de gama alta de consumo o profesional (RTX 4090, A100, H100), pero no se especifica.
- Cabe en consumer GPU: no confirmado; el tamano del backbone (2B) sugiere que si en GPU con 16 GB o mas, sin datos oficiales.
- Opciones de despliegue: libreria `gr00t` (unica soportada segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo VLA de robotica.
- Latencia y throughput: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 63,1 GB, por lo que conviene descargar solo los checkpoints necesarios (`loss_best` o `simulation_candidates`) y evitar los `.incoming` incompletos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RebelDot/so101-vcarb-car-synthetic-v1-gr00t-n1-7 | 3B (backbone 2B) | no disponible | exito 2/10 en `place_left_wheel` step 10000 | other | Hugging Face, libreria `gr00t` |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Otras politicas VLA para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas mas alla del modelo base declarado.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: no hay evidencia en la informacion disponible de transferencia a robot real (sim-to-real).
- Una politica por tarea: no es un modelo generalista; cada checkpoint cubre una tarea concreta (`place_left_wheel`, etc.).
- Checkpoints incompletos: los directorios `checkpoint-N-best-eval_loss_*.incoming` (solo `place_left_wheel`) carecen de shards de `safetensors` y ficheros de procesador, y no son cargables.
- Configuracion con rutas locales: `config.json` y `processor_config.json` referencian rutas locales del backbone; las versiones remotas estan en `*.json.remote` y hay que ajustarlas al cargar.
- Licencia `other` heredada del modelo base: las condiciones de uso comercial no estan detalladas en la model card y deben consultarse en la licencia de NVIDIA GR00T N1.7-3B.
- Exito en validacion bajo (2/10 en el ejemplo citado): el rendimiento en bucle cerrado es limitado y debe validarse antes de cualquier uso en produccion.
- Sin datos de sesgos, alucinacion, idiomas ni contexto: no disponibles.
- Repositorio de 63,1 GB: requiere planificacion de almacenamiento y descarga selectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RebelDot/so101-vcarb-car-synthetic-v1-gr00t-n1-7
- Dataset de entrenamiento: https://huggingface.co/datasets/RebelDot/so101-vcarb-car-synthetic-v1-lerobot-v3
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
