# Shixuan0022/act-toyblocks-v1-240000

## Resumen

ACT-toyblocks-v1-240000 es un checkpoint de política de imitación basada en ACT (Action Chunking Transformer) desarrollado por el usuario Shixuan0022 para la tarea LeIsaac "Toy Blocks Collection". El modelo controla un brazo robótico Franka/Panda de una sola mano para recoger tres bloques de mesa (puente verde, cilindro azul y triángulo rojo) y depositarlos en una caja de almacenamiento. Es el paso de entrenamiento 240000 de la ejecución `act_v1_100_te5h`.

Técnicamente es una policy robótica multimodal que consume el estado articular (9 dimensiones) y dos cámaras RGB de 640×480 (frontal y de muñeca), y produce objetivos absolutos de posición articular más la apertura/cierre del gripper (8 dimensiones). El backbone visual es una ResNet-18 preentrenada en ImageNet-1K V1, con un VAE auxiliar de dimensión latente 32 y un chunk de acciones de 100 pasos con ensamblado temporal. El checkpoint ocupa aproximadamente 0,2 GB y contiene 51.673.736 parámetros.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de imitación visual para manipulación de precisión con un brazo Franka en simulación Isaac Sim/Isaac Lab, y el autor documenta un protocolo de evaluación formal completo (semillas, número de episodios, criterios de éxito). No está destinado a uso general ni a conversación: es un artefacto de investigación en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 (ImageNet-1K V1) y VAE auxiliar |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; horizonte de chunk de acciones de 100 pasos, n_obs_steps = 1 |
| Tipos de cuantizacion | no disponible; pesos en precisión de entrenamiento (safetensors) |
| Idiomas soportados | no disponibles; la cadena de tarea en lenguaje natural se ignora en inferencia |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, más safetensors auxiliares de normalización) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT: un codificador visual ResNet-18 (preentrenada en ImageNet-1K V1) procesa las imágenes frontal y de muñeca de 640×480, un codificador de estado procesa las 9 posiciones articulares (`panda_joint1..7` en radianes y dos dedos del gripper en metros), y un transformer decodifica un chunk de 100 acciones simultáneas. La salida en inferencia es un vector de 8 dimensiones por paso: 7 objetivos absolutos de posición articular en radianes y un valor de gripper donde `< 0` cierra y `>= 0` abre.

El modelo incorpora un VAE con `latent_dim` 32 y `kl_weight` 10.0 para modelar la variabilidad de las trayectorias demostradas, junto con normalización mean/std para visión, estado y acciones. En despliegue usa `n_obs_steps = 1`, `n_action_steps = 1` y `temporal_ensemble_coeff = 0.01`, es decir, ensamblado temporal de los chunks solapados. El entrenamiento se realizó por aprendizaje por imitación sobre un subconjunto del dataset público `lee3636/toyblocks-v1`; no se reporta número de tokens ni composición detallada del dataset, ni uso de RLHF/DPO (no aplica a una política robótica).

## Capacidades

- Generación de acciones de control robótico continuo para manipulación de una sola mano Franka/Panda.
- Percepción visual multimodal a partir de dos cámaras RGB de 640×480 (frontal fija y de muñeca).
- Condicionamiento por estado propioceptivo de 9 dimensiones (7 articulaciones del brazo y 2 dedos del gripper).
- Planificación de trayectorias en chunks de 100 acciones con ensamblado temporal.
- Ejecución de una tarea específica de recogida y depósito de tres bloques en una caja.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural; la instrucción textual se ignora.
- No tiene capacidades multilingües ni de generación de texto: no es un modelo de lenguaje.
- No dispone de visión genérica para tareas fuera del dominio Toy Blocks.

## Casos de uso

- Reproducción de referencia en robótica simulada: sirve para validar pipelines de LeRobot 0.4.4 e Isaac Sim/Isaac Lab con una tarea de manipulación de precisión ya documentada y un criterio de éxito objetivo (`toys_in_box` en el marco de la caja).
- Evaluación comparativa de políticas ACT: al fijar semillas 42, 43 y 44 con 50 episodios por semilla y 5 entornos paralelos, permite comparar otras políticas de imitación contra un baseline con protocolo reproducible.
- Estudio de aprendizaje por imitación en entornos con aleatorización de iluminación y posiciones de objetos, útil para analizar robustez visual de ResNet-18 en manipulación.
- Prototipado de control articular absoluto: el modelo emite directamente objetivos de posición en radianes, lo que simplifica la integración con controladores de posición del brazo sin capas adicionales de IK.
- Investigación sobre ensamblado temporal de chunks de acciones (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`), comparando el efecto del horizonte de acción en la estabilidad de la tarea.
- Docencia y cursos de robótica: el autor indica que es el checkpoint usado por el evaluador del curso, con un `scripts/rollout.py` que lee los mismos archivos desde `--policy_checkpoint_path`.
- Experimentos de normalización de observaciones y acciones: el repositorio incluye los procesadores de normalización y desnormalización, lo que permite estudiar el efecto de las estadísticas de normalización en el rendimiento final.

## Benchmarks y rendimiento

El autor describe un protocolo de evaluación formal (50 episodios por semilla, 5 entornos paralelos, 60 s por episodio, semillas 42, 43 y 44, en una RTX 4090 en modo headless con cámaras activas, sin sobrescritura del horizonte de acción), pero en la información disponible no se incluyen los porcentajes de éxito obtenidos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51.673.736 parámetros (aproximadamente 0,2 GB en pesos de precisión de entrenamiento) y dos flujos de imagen de 640×480 a través de ResNet-18, el consumo debería ser moderado, pero no se ha publicado una medición.
- GPU recomendadas: el autor reporta la evaluación formal en una RTX 4090 bajo CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el único dato es el uso de una RTX 4090.
- Opciones de despliegue: LeRobot 0.4.4 como biblioteca de carga (`ACTPolicy.from_pretrained` y `make_pre_post_processors`), más `scripts/rollout.py` para el despliegue en el entorno de evaluación; el repositorio no documenta vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponibles; el protocolo usa 5 entornos paralelos a 60 Hz de paso de control/física, pero no se reportan cifras de latencia ni de acciones por segundo.
- Software de referencia de las ejecuciones formales: Python 3.11.11 e Isaac Sim 5.1.0.0 (la versión de Isaac Lab se trunca en la información disponible).

## Comparativa con modelos similares

No se dispone de información sobre otras políticas ACT o de imitación comparables en la búsqueda realizada. La tabla recoge únicamente lo que se conoce de este checkpoint.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shixuan0022/act-toyblocks-v1-240000 | 51.673.736 | Chunk de 100 acciones, 1 paso de observación | Protocolo definido, cifras no publicadas en la información disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: la política está entrenada exclusivamente para la tarea Toy Blocks Collection con un brazo Franka/Panda; no generaliza a otras escenas, objetos o robots sin reentrenamiento.
- Ignora la cadena de tarea en lenguaje natural, por lo que no puede condicionarse por instrucciones verbales; el evaluador aleatoriza la instrucción entre formas por nombre o por color, pero no afecta al comportamiento.
- El éxito depende del fichero de evaluación `eval/toy_blocks_collection_eval.py`, no de la configuración de grabación; usar la configuración incorrecta invalida los resultados.
- Criterio de éxito estricto: los tres bloques deben quedar dentro de los rangos `x_range` (-0.1425, 0.1332), `y_range` (-0.0959, 0.0932) y `z_range` (0.0, 0.11) en el marco de la caja; un bloque sostenido, caído o sobre la mesa cuenta como fallo.
- Riesgo de fallo por alucinación de trayectorias: al ser un modelo de imitación sin verificación explícita, puede producir acciones fuera de la distribución observada ante configuraciones de cámara, iluminación o poses no vistas.
- Dependencia fuerte de la configuración de cámaras: cámara frontal a 640×480, 30 Hz, focal 55 tras la sobrescritura de evaluación; cámara de muñeca a 640×480, 30 Hz, montada en `panda_hand`, focal 24. Cambiar estas condiciones degrada el rendimiento.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El repositorio contiene solo los archivos de inferencia: no incluye `train_config.json`, el estado del optimizador ni el dataset, lo que impide reproducir el entrenamiento solo con este repositorio.
- Artefacto con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre su fiabilidad.
- Requiere LeRobot 0.4.4 y un entorno Isaac Sim/Isaac Lab para la evaluación formal; no es un modelo desplegable en infraestructura de inferencia de texto estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Shixuan0022/act-toyblocks-v1-240000
- Dataset de entrenamiento: https://huggingface.co/datasets/lee3636/toyblocks-v1
- Repositorio de LeRobot (biblioteca de carga): no disponible en la información proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la información proporcionada
- Documentación de la tarea de curso (`docs/rollout.md`): no disponible en la información proporcionada
