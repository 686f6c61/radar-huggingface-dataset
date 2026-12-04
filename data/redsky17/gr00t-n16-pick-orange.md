# redsky17/gr00t-n16-pick-orange

## Resumen

gr00t-n16-pick-orange es un fine-tune del modelo fundacional de robotica GR00T-N1.6-3B de NVIDIA, publicado por el usuario redsky17 en Hugging Face. Se trata de un checkpoint de inferencia especializado en una unica tarea de manipulacion: recoger una naranja y colocarla en un plato, entrenado sobre las demos del entorno simulado LeIsaac SO-101 (escena `LeIsaac-SO101-PickOrange-v0`). El modelo parte de la arquitectura GR00T N1.6, un modelo vision-language-action (VLA) de 3.286 millones de parametros que combina un backbone de vision-lenguaje con un modulo de accion para control robotico.

El checkpoint corresponde al paso 10.000 de entrenamiento por imitacion, con una perdida registrada de 0,029. No incluye estado del optimizador, por lo que solo sirve para inferencia, no para reanudar entrenamiento. El autor lo etiqueta con el embodiment tag `NEW_EMBODIMENT`, lo que indica que el modelo fue adaptado a una morfologia de robot concreta (el brazo SO-101) distinta de las contempladas por defecto en el modelo base.

La relevancia de esta ficha es acotada: no es un modelo de proposito general sino una demostracion de fine-tuning de un VLA sobre un simulador especifico, util para quienes trabajen con Isaac Lab, LeIsaac o el stack de evaluacion de NVIDIA GR00T y quieran replicar el flujo de adaptacion a una tarea de picking. Su licencia es "other" (heredada del modelo base de NVIDIA), no se declaran idiomas soportados y no dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) GR00T N1.6, fine-tune del modelo base nvidia/GR00T-N1.6-3B |
| Parametros totales | 3.286.608.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de accion robotica; no se declara ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento estan en ingles) |
| Licencia | other (heredada de nvidia/GR00T-N1.6-3B) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` para carga fragmentada) |

Datos adicionales relevantes del checkpoint: tamano del repositorio de 9,8 GB; camaras de entrada `front` y `wrist`; estado y accion de tipo `single_arm` (5 dimensiones) mas `gripper` (1 dimension); chunk de accion de 16 pasos con brazo relativo y pinza absoluta; instruccion de entrenamiento `Grab orange and place into plate`; embodiment tag `NEW_EMBODIMENT`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GR00T N1.6 de NVIDIA, un sistema VLA disenado para control de robots manipuladores. La informacion disponible no detalla la composicion interna del backbone (capas, atencion, modulo de difusion de acciones), por lo que esos extremos quedan como no disponibles. Lo que si se conoce es la interfaz de entrenamiento: el modelo consume observaciones visuales de dos camaras (`front` y `wrist`), un vector de estado del brazo y la pinza, y una instruccion en lenguaje natural, y emite chunks de 16 acciones con brazo en espacio relativo y pinza en espacio absoluto.

El entrenamiento se realizo por imitacion (imitation learning) sobre las demos de LeIsaac SO-101 para la tarea pick-orange, partiendo del checkpoint preentrenado nvidia/GR00T-N1.6-3B. El autor reporta una perdida de 0,029 en el paso 10.000. No se especifican el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO; en un modelo de accion robotica estos datos no aplican del mismo modo que en un LLM. La innovacion tecnica destacable es el uso del embodiment tag `NEW_EMBODIMENT` para mapear la morfologia del SO-101 (5 grados de libertad de brazo mas pinza) sobre el modelo base, junto con un wrapper de politica para simulacion (`--use_sim_policy_wrapper`) que adapta claves de observacion planas al formato esperado por el servidor GR00T.

## Capacidades

- Control robotico de manipulacion: genera trayectorias de accion de 16 pasos para un brazo SO-101 con pinza, a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa simultaneamente las vistas `front` y `wrist`.
- Seguimiento de instrucciones en lenguaje natural: entrenado con la instruccion `Grab orange and place into plate`.
- Ejecucion de tareas de picking y placing en simulacion (LeIsaac / Isaac Lab).
- Integracion con el servidor de politica GR00T (`run_gr00t_server.py`) mediante el protocolo LeRobot.
- Adaptacion a morfologias no nativas mediante el embodiment tag `NEW_EMBODIMENT`.
- No se declaran capacidades de generacion de texto general, codigo, matematicas, tool calling, agentes multi-paso ni audio; el modelo esta especializado exclusivamente en accion robotica.

## Casos de uso

- Evaluacion de fine-tuning de VLAs en simulacion: sirve como referencia para comprobar como se adapta GR00T-N1.6-3B a una tarea concreta con pocas demos y un embodiment nuevo, midiendo la perdida y el exito en el simulador.
- Replicacion de pipelines de Isaac Lab y LeIsaac: el repositorio incluye `eval_groot_lab.py` y las instrucciones para lanzar servidor y cliente, de modo que un equipo puede reproducir el ciclo completo de evaluacion en su propia maquina.
- Prueba de integracion del servidor GR00T: util para validar que `run_gr00t_server.py` con `--use_sim_policy_wrapper` carga correctamente checkpoints con claves de observacion planas.
- Base para fine-tuning de tareas de picking similares: al ser un checkpoint de inferencia limpio (sin estado del optimizador), puede servir como punto de partida para otras tareas de recogida y colocacion en el mismo entorno.
- Docencia y demostraciones de robotica con IA: la tarea acotada (naranja a plato) y el entorno simulado facilitan demostraciones controladas de manipulacion con modelos fundacionales.
- Validacion de morfologias SO-101: permite comprobar el comportamiento de un VLA sobre un brazo de 5 DoF mas pinza antes de trasladar el flujo a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de entrenamiento de 0,029 en el paso 10.000, que no constituye una metrica de evaluacion de tareas (tasa de exito, recompensa media, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.286 millones de parametros en safetensors de precision completa, el checkpoint ronda los 9,8 GB en disco, por lo que la inferencia en FP16 requeriria aproximadamente 7 GB solo para pesos, mas memoria para activaciones y buffers del servidor GR00T.
- GPU recomendadas: no declaradas por el autor; por tamano, una GPU con 16 GB o mas de VRAM (RTX 4090, A100, H100) es un punto de partida razonable, aunque no confirmado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 16 GB o mas, sujeto a la memoria del servidor de politica; no verificado.
- Opciones de despliegue: servidor GR00T (`gr00t/eval/run_gr00t_server.py`) con `--use_sim_policy_wrapper` y puerto 5555; cliente de evaluacion `eval_groot_lab.py` con el Python de Isaac Lab. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redsky17/gr00t-n16-pick-orange | 3.286 M | no disponible | Pick-orange en LeIsaac SO-101 | other | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.6-3B | 3.000 M (aprox., segun nombre) | no disponible | VLA fundacional generalista | no disponible en esta ficha | Modelo base en Hugging Face |
| Otros fine-tunes de GR00T N1.6 | no disponible | no disponible | Tareas diversas | variable | no disponible |

La comparativa se limita al modelo base y a la categoria de fine-tunes de GR00T N1.6, ya que la informacion proporcionada no incluye datos de otros VLAs comparables (por ejemplo, de familias como OpenVLA o pi0) ni sus especificaciones verificables.

## Limitaciones y advertencias

- Especializacion extrema: solo se ha entrenado para la instruccion `Grab orange and place into plate` en la escena `LeIsaac-SO101-PickOrange-v0`; fuera de ese contexto no cabe esperar un comportamiento fiable.
- Solo inferencia: el repositorio no incluye estado del optimizador, por lo que no se puede reanudar el entrenamiento desde este checkpoint.
- Dependencia del simulador: la evaluacion requiere Isaac Lab, LeIsaac y el stack GR00T N1.6; el cliente `start_policy_server.py` de LeRobot no carga este checkpoint.
- Requiere `--use_sim_policy_wrapper`: sin ese flag el servidor no interpreta las claves de observacion planas que envia el cliente de evaluacion.
- Licencia "other": heredada de nvidia/GR00T-N1.6-3B; es necesario revisar los terminos del modelo base antes de cualquier uso comercial, que no se detallan en la informacion disponible.
- Idiomas no declarados: la unica instruccion conocida esta en ingles; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion y sesgos: no se han publicado analisis; en un VLA el riesgo se traduce en acciones fisicas incorrectas o inseguras si se traslada a hardware real sin validacion.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa del checkpoint.
- Fecha de creacion futura (2026-12-04) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redsky17/gr00t-n16-pick-orange
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Repositorio Isaac-GR00T (referenciado en la model card): no disponible como URL en la informacion proporcionada
- LeIsaac (entorno de simulacion referenciado): no disponible como URL en la informacion proporcionada
- Isaac Lab (framework referenciado): no disponible como URL en la informacion proporcionada
