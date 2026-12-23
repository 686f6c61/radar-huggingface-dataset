# RebelDot/fr3-pick-place-cube-pi0

## Resumen

RebelDot/fr3-pick-place-cube-pi0 es un ajuste fino completo (full fine-tune) del modelo base lerobot/pi0_base, un modelo vision-language-action (VLA) de la familia π0, especializado en una tarea concreta de robótica manipulativa: recoger un cubo rojo y depositarlo en un cuenco. El modelo ha sido entrenado por RebelDot exclusivamente sobre demostraciones generadas por script en el simulador Isaac Lab, con un brazo Franka Research 3 (FR3) y una mano Franka Hand, e incorpora dos cámaras (escena y muñeca) como entrada junto con el estado del robot (TCP, orientación, apertura de pinza y articulaciones).

El modelo resuelve el problema de mapear observaciones visuales y propioceptivas a acciones de control continuas de 8 dimensiones (pose absoluta del TCP más apertura de pinza) en el marco de la librería LeRobot, lo que permite integrarlo en pipelines de robótica estándar. Es relevante como ejemplo reproducible de fine-tuning de un VLA sobre datos sintéticos, y como referencia de hasta qué punto un modelo entrenado solo en simulación puede generalizar dentro del propio simulador antes de dar el salto a hardware real, que el autor declara explícitamente no haber probado.

El repositorio ocupa 49,8 GB e incluye el checkpoint recomendado (step 10.000) en la raíz, el estado de entrenamiento y checkpoints intermedios en los pasos 2.500, 5.000 y 7.500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de la familia π0 (PaliGemma como backbone vision-lenguaje más cabeza de acciones), según el modelo base lerobot/pi0_base |
| Parametros totales | ~4B (full fine-tune de todos los parámetros, según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo está orientado a robótica; la instrucción de la tarea es en inglés) |
| Licencia | Gemma (heredada de lerobot/pi0_base, derivado de π0 / PaliGemma) |
| Formato de pesos | safetensors (directorio `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo se basa en lerobot/pi0_base, un VLA de la familia π0 que combina un backbone vision-lenguaje (PaliGemma) con una cabeza de predicción de acciones. En este caso se ha realizado un full fine-tune de todos los parámetros (~4B), con AdamW a learning rate 2,5e-5, betas (0,9, 0,95), weight decay 0,01, grad clip 1,0, batch 32, precisión bf16 con gradient checkpointing, semilla 1000 y una única GPU de 48 GB. Se planificaron 20.000 pasos y el entrenamiento se detuvo en 10.000.

Los datos provienen del dataset RebelDot/fr3-pick-place-cube-lerobot-v3 (LeRobot v3.0, 25 fps), convertido desde las demostraciones HDF5 de RebelDot/fr3-pick-place-cube-hdf5. Las demostraciones son generadas por script en Isaac Lab con un brazo FR3 y una mano Franka: la tarea consiste en recoger el cubo rojo y colocarlo en el cuenco, con 0, 1 o 2 cubos distractores (naranja o negro) sobre la mesa; la disposición, el yaw del cubo y la posición del cuenco se aleatorizan en cada reset. Las entradas son dos imágenes de 3×480×640 (cámara de escena y cámara de muñeca), un estado de 15 dimensiones (TCP xyz, cuaternión wxyz, apertura de pinza en metros y articulaciones 1–7 en el marco base fr3_link0) y una salida de 8 dimensiones (pose absoluta del TCP xyz + cuaternión wxyz + apertura de pinza). Los cuaterniones se mantienen en el hemisferio qx ≥ 0 y debe aplicarse la misma convención en inferencia.

## Capacidades

- Control robótico de pick-and-place: genera acciones continuas de 8 dimensiones (pose absoluta del TCP y apertura de pinza) a partir de observaciones visuales y propioceptivas.
- Política de chunks de acciones: devuelve bloques de 50 acciones; el robot ejecuta 25 acciones (1 s) antes de pedir un nuevo chunk.
- Percepción visual dual: procesa simultáneamente cámara de escena y cámara de muñeca a 480×640.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica con la instrucción "pick up the red cube and place it in the bowl".
- Generalización dentro del simulador a disposiciones aleatorizadas (layout, yaw del cubo y posición del cuenco) y a la presencia de 0, 1 o 2 cubos distractores.
- Integración con LeRobot: compatible con `PI0Policy.from_pretrained` y con los pre/post-procesadores de normalización incluidos en el checkpoint.
- No dispone de capacidades de generación de texto libre, tool calling, agentes ni razonamiento multi-paso: es un modelo de política robótica, no un asistente conversacional.

## Casos de uso

- Investigación en manipulación robótica simulada: el modelo sirve como política de referencia para tareas de pick-and-place en Isaac Lab con FR3, permitiendo reproducir el pipeline completo (dataset LeRobot v3.0, fine-tune de π0_base, evaluación con semillas nuevas).
- Benchmark de generalización sim-to-sim: al evaluarse con el seed de entorno 100000 (no usado en las demos), permite medir la capacidad de generalización del VLA a layouts no vistos y comparar checkpoints (2.500, 5.000, 7.500 y 10.000).
- Estudio de estrategias de replanificación: el autor documenta que ejecutar 25 acciones por chunk mantiene la tasa de éxito en el 60 %, mientras que replanificar cada 10 acciones la reduce del 60 % al 7 %, lo que convierte al modelo en un caso de estudio sobre frecuencia de replanificación en políticas de chunking.
- Base para fine-tuning posterior: al incluir el estado de entrenamiento (optimizador, scheduler y RNG) y checkpoints intermedios, el repositorio permite reanudar el entrenamiento desde el paso 10.000 con `--resume` de LeRobot y adaptar el modelo a nuevas tareas o a hardware real.
- Generación de datos sintéticos y evaluación de robustez: útil para analizar modos de fallo (el autor reporta que 136 de 146 fallos en la evaluación de 300 episodios fueron fallos de agarre, sin ningún caso de selección del cubo equivocado).
- Prototipado de integración LeRobot: sirve como ejemplo funcional de carga de un `pretrained_model` con normalización de entradas y desnormalización de acciones, replicable en otros brazos o tareas.

## Benchmarks y rendimiento

Evaluación en Isaac Lab (simulación), con layouts nuevos (env seed 100000), episodios limitados a 35 s, chunks de 50 acciones y ejecución de 25 acciones por chunk:

| Checkpoint | Episodios | Éxito | Colocado | Agarrado |
|---|---|---|---|---|
| step 5.000 | 30 | 57% | 67% | 67% |
| step 10.000 | 30 | 60% | 60% | 67% |
| step 10.000 | 300 | 51% (IC 95%: 46–57%) | 52% | 54% |

El éxito se define como: el cubo rojo descansa en el cuenco, la pinza está abierta y el TCP ha vuelto a la posición inicial. En la evaluación de 300 episodios, 136 de los 146 fallos fueron fallos de agarre; no hubo ningún caso de selección del cubo equivocado. Replanificar cada 10 acciones en lugar de ejecutar 25 por chunk reduce el éxito del checkpoint de 10.000 pasos del 60 % al 7 %.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una única GPU de 48 GB con bf16 y gradient checkpointing, por lo que la inferencia en bf16 requiere previsiblemente bastante menos memoria, pero no se publica una cifra.
- GPU recomendadas: no disponible; el autor solo documenta una GPU de 48 GB para el entrenamiento (perfil compatible con A6000, L40S o A40).
- ¿Cabe en GPU de consumo? no disponible; el tamaño del repositorio (49,8 GB, incluyendo checkpoints intermedios y estado de entrenamiento) no permite inferir el tamaño de un único checkpoint.
- Opciones de despliegue: LeRobot (`PI0Policy.from_pretrained`), con carga desde disco de checkpoints intermedios mediante `snapshot_download` y `allow_patterns`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la política devuelve chunks de 50 acciones y el robot ejecuta 25 acciones (1 s) por chunk, lo que implica al menos una inferencia por segundo en el bucle de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RebelDot/fr3-pick-place-cube-pi0 | ~4B (full fine-tune) | no disponible | 51% éxito en 300 episodios (sim, Isaac Lab) | Gemma | Hugging Face (31 descargas, 0 likes) |
| lerobot/pi0_base | no disponible en la información | no disponible | no disponible | Gemma | Hugging Face (modelo base) |
| Otros VLA de la misma categoría (p. ej. π0 de Physical Intelligence) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado; no se dispone de datos de otros VLA en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación (Isaac Lab): el autor declara explícitamente que no se ha probado en un robot real, por lo que el rendimiento sim-to-real es desconocido.
- Tarea muy restringida: solo pick-and-place de un cubo rojo en un cuenco con 0, 1 o 2 cubos distractores; no se ha demostrado generalización a otras instrucciones, objetos o entornos.
- Tasa de éxito moderada: 51 % en la evaluación de 300 episodios (IC 95 %: 46–57 %), con el agarre como principal modo de fallo (136 de 146 fallos).
- Sensibilidad a la frecuencia de replanificación: replanificar cada 10 acciones hunde el éxito del 60 % al 7 %; es imprescindible ejecutar 25 acciones por chunk.
- Convención de cuaterniones: deben mantenerse en el hemisferio qx ≥ 0 tanto en el estado de entrada como en las acciones; ignorarlo puede degradar el control.
- Normalización obligatoria: hay que cargar los pre y post-procesadores del mismo directorio del checkpoint para normalizar entradas y desnormalizar acciones como en entrenamiento.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, heredada de lerobot/pi0_base (derivado de π0 / PaliGemma).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo equivalente es la generación de trayectorias inválidas o fallos de agarre, documentados en la evaluación.
- Idiomas: no disponible; la instrucción de la tarea está en inglés y no se documenta soporte multilingüe.
- Repositorio grande (49,8 GB) por incluir checkpoints intermedios y estado de entrenamiento; conviene descargar solo los patrones necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RebelDot/fr3-pick-place-cube-pi0
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento (LeRobot v3.0): https://huggingface.co/datasets/RebelDot/fr3-pick-place-cube-lerobot-v3
- Dataset original en HDF5: https://huggingface.co/datasets/RebelDot/fr3-pick-place-cube-hdf5
- Licencia Gemma: https://ai.google.dev/gemma/terms
