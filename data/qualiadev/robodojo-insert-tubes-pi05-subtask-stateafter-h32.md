# qualiadev/robodojo-insert-tubes-pi05-subtask-stateafter-h32

## Resumen

El modelo `qualiadev/robodojo-insert-tubes-pi05-subtask-stateafter-h32` es un ajuste fino del modelo base `lerobot/pi05_base`, una arquitectura vision-language-action (VLA) de tipo pi0.5 orientada al control robótico. Lo desarrolla el usuario `qualiadev` y está especializado en una única tarea de manipulación: insertar tres tubos en un soporte (task `insert_tubes`) con un robot bimanual dual ARX X5 simulado en Isaac Sim. Se trata de un experimento de investigación, no de un modelo de propósito general.

El modelo emplea una variante jerárquica de pi0.5: primero genera el subtask actual a partir de las imágenes y la tarea (sin la posición del robot), y después produce las acciones condicionadas por el estado. Está entrenado sobre 100 demostraciones expertas del dataset `qualiadev/robodojo-insert-tubes` (32.139 fotogramas) y se publica principalmente para evaluar políticas de investigación en el simulador RoboDojo.

La relevancia es acotada: sirve como referencia reproducible para benchmarking de políticas VLA en RoboDojo, con un checkpoint final en el paso 9999. No está pensado para despliegue en hardware real ni para tareas distintas de la entrenada, y no se han publicado evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (VLA jerárquico; backbone gemma_2b + gemma_300m, bfloat16) |
| Parametros totales | no disponible (compuesto por gemma_2b + gemma_300m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 tokens máximos de entrada |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (prompts en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (carpeta `pytorch/`) y JAX (`params/`) |
| Tarea | insert_tubes (inserción de tres tubos en soporte) |
| Robot | dual ARX X5 (bimanual, 14 dimensiones de estado/acción) |
| Cámaras de entrada | base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb |
| Frecuencia de control | 25 Hz |
| Chunk de acciones | 32 pasos (1,28 s) |
| Dimension de accion | 14 (padded a 32 internamente) |
| Mascara de deltas | 11111101111110 |
| Dataset de entrenamiento | qualiadev/robodojo-insert-tubes (100 episodios, 32.139 fotogramas) |
| Pasos de entrenamiento | 9.999 (10 épocas, batch 32) |
| Pérdidas | flow matching 1.0, subtask 0.15, FAST 0.0 |
| Entrada de estado | discreta (discrete state input: True) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se ajusta con la pérdida de flow matching (peso 1.0) junto con una pérdida auxiliar de predicción de subtask (peso 0.15) y sin pérdida FAST (0.0). La variante jerárquica "state after subtask" sigue el esquema de los experimentos de RoboTwin: el prompt de alto nivel se compone como `Task: ..; Subtask: <low>.;<eos>\nState: ..;\nAction: `, de modo que el subtask se predice sin la posición del robot y las acciones se generan a continuación condicionadas por el estado. El backbone combina gemma_2b y gemma_300m en bfloat16.

El entrenamiento se realizó sobre 100 episodios expertos del dataset `qualiadev/robodojo-insert-tubes` en formato LeRobot v2.1, con 32.139 fotogramas en total, durante 10.000 pasos con batch 32 (aproximadamente 10 épocas). Las acciones se representan en espacio de articulaciones como deltas respecto al estado actual (12 dimensiones de delta más los dos valores absolutos de pinza), y el servidor reconstruye las posiciones absolutas sumando el estado a cada delta. La entrada de estado es discreta y la longitud máxima de tokens es 200.

## Capacidades

- Generación de acciones robóticas bimanuales en espacio de articulaciones para el robot dual ARX X5.
- Predicción jerárquica del subtask actual a partir de las imágenes y la tarea, sin usar el estado del robot.
- Condicionamiento multimodal sobre tres vistas de cámara (base y dos muñecas).
- Generación de chunks de 32 acciones a 25 Hz para control de bucle cerrado.
- Manejo de estado y acciones en 14 dimensiones con deltas respecto al estado actual.
- Ejecución de una única tarea: inserción secuencial de tres tubos en un soporte.
- No soporta tool calling, agentes multi-paso genéricos ni capacidades multilingües de texto: es un modelo de política robótica, no un LLM de propósito general.

## Casos de uso

- Benchmarking de políticas VLA en RoboDojo: sirve como referencia reproducible para comparar políticas de investigación en la tarea insert_tubes con el robot dual ARX X5 en Isaac Sim.
- Evaluación de esquemas jerárquicos subtask-then-action: permite estudiar el efecto de predecir el subtask sin el estado del robot y de condicionar las acciones después, frente a variantes no jerárquicas.
- Estudio de representación en espacio de articulaciones: útil para analizar el uso de deltas respecto al estado y su reconstrucción a posiciones absolutas en el servidor.
- Reproducción de experimentos de ajuste fino sobre pi0.5: el checkpoint y la configuración de ejecución publicados permiten replicar el entrenamiento con 100 demostraciones.
- Investigación en manipulación bimanual simulada: la configuración de tres cámaras y 14 dimensiones sirve de base para estudiar control bimanual en entornos simulados.
- Desarrollo de infraestructura de servicio de políticas: el servidor openpi que lee `checkpoint.json` y anuncia sus hechos de entrenamiento puede emplearse como plantilla para servir políticas VLA con conversión JAX a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not evaluated" y la carpeta `eval/` solo contendría resultados cuando se evalúe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo combina un backbone gemma_2b con gemma_300m en bfloat16, lo que sugiere varios GB, pero no se especifica cifra.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: servidor openpi (`policies/openpi/start_policy_server.sh`) con pesos PyTorch en `pytorch/`; también se publican pesos JAX en `params/`.
- Latencia y throughput: no disponible; la frecuencia de control objetivo es 25 Hz con chunks de 32 acciones (1,28 s), pero no se reportan latencias medidas.
- Almacenamiento: el repositorio ocupa 121,3 GB, por lo que conviene descargar solo la revisión necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-insert-tubes-pi05-subtask-stateafter-h32 | gemma_2b + gemma_300m (no disponible el total) | 200 tokens | insert_tubes, dual ARX X5 | other | Hugging Face (qualiadev) |
| lerobot/pi05_base | no disponible | no disponible | VLA general base | no disponible | Hugging Face (lerobot) |
| Otras variantes pi05 de RoboDojo (subtask-h32, sin stateafter) | mismas que el base | 200 tokens | insert_tubes, dual ARX X5 | other | no disponible en la información proporcionada |

La comparación con alternativas de la misma categoría (otros ajustes de pi0.5 para RoboDojo) no puede completarse con datos de rendimiento porque no se han publicado evaluaciones. El modelo base `lerobot/pi05_base` es la referencia directa, pero sus especificaciones completas no están en la información disponible.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado para el simulador RoboDojo (Isaac Sim); no se ha entrenado ni probado en ningún robot real y la model card advierte explícitamente de no desplegarlo en hardware.
- Una única tarea: solo ejecuta insert_tubes; no generaliza a otras tareas de manipulación.
- Dataset pequeño: 100 demostraciones expertas, lo que limita la robustez ante variaciones no vistas.
- Sin evaluación: no hay resultados de benchmarks publicados; el rendimiento real es desconocido.
- Prompts restringidos: el servidor solo acepta el prompt exacto de entrenamiento ("Insert the three tubes into the rack one by one.") y rechaza cualquier otro.
- Dependencia de código concreto: debe servirse con la revisión de código del worktree indicada (`e9dc57ea6268bd0d92af1b975f76876363b49d5f-dirty` más el parche `openpi-stateafter.patch`); otras revisiones pueden requerir conversión previa.
- Licencia "other": no se detallan los términos; es necesario revisar las condiciones antes de cualquier uso, incluido el comercial.
- Idiomas: no se declaran idiomas soportados; los prompts están en inglés.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero las acciones predichas pueden ser incorrectas fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-insert-tubes-pi05-subtask-stateafter-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robodojo-insert-tubes/tree/6a3caf80a13900442dc0380d567eb427159fa865
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
