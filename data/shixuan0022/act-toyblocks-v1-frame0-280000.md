# Shixuan0022/act-toyblocks-v1-frame0-280000

## Resumen

ACT (Action Chunking Transformer) es una política robótica de imitación entrenada para una tarea concreta: colocar tres bloques (un puente verde, un cilindro azul y un triángulo rojo) dentro de una caja de almacenamiento usando un brazo Franka de un solo brazo en el simulador Isaac Sim. Lo publica el usuario Shixuan0022 como parte de un proyecto de curso (NYCU Physical AI course project) y el repositorio contiene únicamente los ficheros de inferencia, no el pipeline de entrenamiento.

El modelo pesa 51.673.736 parámetros totales (unos 0,2 GB de repositorio) y se distribuye en formato safetensors bajo la librería lerobot. Aunque el autor reporta un 98,7 % de éxito (148 de 150 episodios, intervalo de Wilson del 95,3 al 99,6 %), esa cifra procede de una única ejecución de entrenamiento evaluada exclusivamente en simulación y sobre una sola tarea. Resulta relevante ahora como ejemplo reproducible de ACT aplicado a manipulación con dos cámaras (frontal y de muñeca) y como referencia para quien necesite una política de imitación ya entrenada en Isaac Sim 5.1 sin tener que reproducir el entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT); backbone ResNet-18 preentrenado en ImageNet, width 512, 8 cabezas de atención, 4 capas de encoder, 1 de decoder, latente VAE de 32 |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; ventana de observación de 2 cámaras RGB de 480x640 y estado de 9 dimensiones) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16 mixed precision; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; la instrucción lingüística se ignora) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, sha256 3fcc6302c71e7e16b6078879a971b013d94c08b5a230bdd87032c2aee2a4f784) |

Especificaciones de entrada y salida documentadas por el autor:

| Key | Shape | Significado |
|---|---|---|
| observation.state | (9,) | 7 articulaciones del brazo en radianes + 2 articulaciones de dedos en metros |
| observation.images.front | (3, 480, 640) | cámara frontal fija, RGB |
| observation.images.wrist | (3, 480, 640) | cámara de muñeca, RGB |
| action | (8,) | 7 objetivos absolutos de articulación en radianes; pinza cerrada si el valor es menor que 0 |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación (imitation learning) basada en transformer que predice bloques de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación por horizonte. En esta instancia concreta usa un backbone ResNet-18 preentrenado en ImageNet, width 512, 8 cabezas de atención, 4 capas de encoder, 1 capa de decoder y un latente VAE de tamaño 32. El tamaño de chunk es 100, y el autor indica que el ensamblado temporal (temporal ensembling) está activado con coeficiente 0,01, por lo que `n_action_steps` debe mantenerse en 1.

El entrenamiento se hizo con 100 episodios (241.528 frames) del dataset `lee3636/toyblocks-v1`, seleccionados mediante farthest-point sampling sobre los episodios 0-299, dejando los episodios 300-333 como conjunto reservado. Las características de selección fueron la posición inicial de los bloques en el primer frame, la intensidad y temperatura de color de la luz, la longitud del episodio y la redacción de la instrucción. Optimizador AdamW, learning rate 1e-5, weight decay 1e-4, gradient clipping 10, batch size 8, peso de KL 10, precisión bfloat16 mixta, sin aumento de datos y sin schedule. No se documenta uso de RLHF ni DPO (no aplica en un modelo de imitación).

## Capacidades

- Control robótico de manipulación: política de imitación que genera trayectorias de articulaciones absolutas (8 dimensiones) para un brazo Franka de 7 ejes más pinza.
- Percepción visual con dos cámaras RGB de 480x640: cámara frontal fija y cámara de muñeca.
- Predicción por bloques de acción de 100 pasos con ensamblado temporal activado.
- Ejecución de la tarea de recogida de tres bloques y colocación en una caja de almacenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de LLM.
- No procesa lenguaje natural: ACT no utiliza la instrucción de texto (el autor lo indica explícitamente).
- No tiene modo de pensamiento (thinking), ni visión general más allá de las dos cámaras citadas, ni capacidades de audio.
- No dispone de capacidades multilingües.

## Casos de uso

- Réplica y comparación de experimentos de imitación en Isaac Sim: cargar el checkpoint con la librería lerobot (0.4.4) y el script `eval/toy_blocks_collection_eval.py` del repositorio del curso para reproducir exactamente la evaluación 148/150 con las semillas 42, 43 y 44. Es adecuado porque el autor documenta comandos, versiones y driver exactos.
- Línea base de imitación para nuevas tareas de manipulación: usar esta política como punto de partida (fine-tuning) en tareas de colocación o clasificación de objetos con un brazo Franka en simulación, sustituyendo el dataset `lee3636/toyblocks-v1` por uno específico.
- Validación de pipelines de evaluación de políticas: la configuración de 50 episodios por semilla, 5 entornos paralelos y 60 s por episodio sirve como plantilla para medir tasas de éxito con intervalos de Wilson en tareas propias.
- Experimentos de evaluación multi-entorno con dos cámaras: el modelo está probado con un esquema de observación frontal + muñeca, por lo que es útil para validar integraciones de cámaras y sincronización en entornos de simulación.
- Estudio del efecto de la selección de datos en ACT: comó funciona el farthest-point sampling sobre características físicas (posiciones, iluminación, longitud de episodio) frente a selección aleatoria cuando el presupuesto es de 100 episodios.
- Pruebas de demanda de despliegue en una sola GPU: el modelo cabe sobradamente en una GPU consumer (RTX 5090 según el autor) con Isaac Sim 5.1, por lo que sirve para benchmarking de latencia de inferencia visual en pipelines de robótica simulada.
- Docencia o proyectos académicos de physical AI: el repositorio se vincula al proyecto de curso `physical-ai26-course-project`, lo que lo hace usable como material de referencia en cursos de robótica con aprendizaje por imitación.

## Benchmarks y rendimiento

Única tabla publicada por el autor, correspondiente a la tarea de evaluación de Isaac Sim:

| Semilla | Éxito |
|---|---|
| 42 | 49/50 |
| 43 | 50/50 |
| 44 | 49/50 |
| Total | 148/150 (98,7 %, intervalo de Wilson al 95 %: 95,3-99,6) |

Condiciones de la evaluación: 50 episodios por semilla, 5 entornos paralelos, 60 s por episodio, éxito definido como los tres bloques dentro de la caja. Ejecutada en una RTX 5090 con Isaac Sim 5.1, LeRobot 0.4.4 y driver NVIDIA 580.178.04. El checkpoint se eligió entre 15 guardados mediante una comprobación de 10 episodios en la semilla 42; las semillas 43 y 44 no se usaron en esa elección (99/100).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LIBERO, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra exacta. Con 51,7 millones de parámetros en bfloat16, el peso ocupa aproximadamente 0,1 GB; la mayor parte del consumo proviene del renderizado de Isaac Sim y los dos flujos de cámara a 480x640.
- GPU recomendadas: el autor reporta ejecución funcional en una RTX 5090 con Isaac Sim 5.1, LeRobot 0.4.4 y driver 580.178.04. No se documentan pruebas en A100, H100 ni otras GPU.
- Cab en GPU consumer: sí, en al menos RTX 5090; no hay datos para RTX 4090, RTX 3090 ni tarjetas inferiores.
- Opciones de despliegue: `lerobot` (versión 0.4.4) con `scripts/rollout.py` del repositorio del curso, sobre Isaac Sim 5.1. No se documentan exportaciones a ONNX, TensorRT, GGUF ni despliegues con vLLM, llama.cpp, Ollama o TGI (no aplican a una política robótica de este tipo).
- Latencia y throughput estimados: no disponibles. Solo se indica que la evaluación corrió con 5 entornos paralelos y 60 s por episodio, sin desglosar los tiempos de inferencia.
- La descarga se hace con `hf download Shixuan0022/act-toyblocks-v1-frame0-280000 --local-dir checkpoints/act-toyblocks-v1-frame0-280000`, y la inferencia con `python -u scripts/rollout.py --task=eval/toy_blocks_collection_eval.py --policy_type=lerobot-act --policy_checkpoint_path=checkpoints/act-toyblocks-v1-frame0-280000 --device=cuda --enable_cameras --headless --eval_rounds=50 --num_envs=5 --seed=42`.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada (dataset, autor y búsqueda web consultada). Se indica a continuación lo que se conoce de la arquitectura genérica ACT frente a sí misma:

| Modelo | Parámetros totales | Contexto / observación | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shixuan0022/act-toyblocks-v1-frame0-280000 | 51.673.736 | 2 cámaras RGB 480x640 + estado de 9 dim. | 148/150 (98,7 %) en 1 tarea de Isaac Sim | no disponible | Hugging Face (0 descargas, 0 likes) |
| ACT genérico (referencia arquitectónica) | no disponible | no disponible | no disponible | no disponible | implementación en LeRobot |
| Otras políticas de imitación (LIBERO, Diffusion Policy, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible en esta ficha |

No disponible una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado y validado en una única tarea (colocación de tres bloques concretos: puente verde, cilindro azul y triángulo rojo) y en una única ejecución de entrenamiento; los resultados no son extrapolables a otras tareas, objetos o configuraciones de cámara.
- Evaluación exclusivamente en simulación (Isaac Sim 5.1); el autor indica explícitamente que no está probado en entorno real ni en otras tareas.
- La licencia no está disponible en la model card ni en los metadatos del Hub; antes de usarlo en producción o de redistribuirlo hay que confirmar los términos con el autor.
- La instrucción lingüística se ignora: ACT no condiciona su comportamiento al texto, por lo que no se puede reutilizar para tareas que requieran seguir comandos en lenguaje natural.
- Riesgo de sobreajuste a las 100 muestras seleccionadas y a la distribución de iluminación y color de las mismas (el autor incluyó intensidad y temperatura de color como características de selección), lo que puede degradar el rendimiento ante cambios de iluminación.
- El ensamblado temporal está activado con coeficiente 0,01, por lo que `n_action_steps` debe ser 1; valores distintos pueden romper el comportamiento previsto.
- La compatibilidad está ligada a versiones concretas: Isaac Sim 5.1, LeRobot 0.4.4 y driver NVIDIA 580.178.04; el autor advierte de que el repositorio solo contiene ficheros de inferencia.
- Tamaño de muestra limitado en la evaluación: 150 episodios en tres semillas, con un intervalo de confianza del 95,3 al 99,6 %, que deja margen para errores no observados.
- Cero descargas y cero likes en el Hub en el momento de la consulta: no existe comunidad ni validación independiente documentada.
- Sesgos conocidos: no disponibles; al no usar lenguaje ni datos textuales, no aplican sesgos lingüísticos, pero sí los sesgos de la distribución de demostraciones del dataset `lee3636/toyblocks-v1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shixuan0022/act-toyblocks-v1-frame0-280000
- Dataset de entrenamiento: https://huggingface.co/datasets/lee3636/toyblocks-v1
- Repositorio del proyecto del curso (NYCU Physical AI): https://github.com/HCIS-lab/physical-ai26-course-project
