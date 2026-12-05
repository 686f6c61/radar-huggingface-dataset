# qualiadev/robodojo-plug-in-charger-pi05-subtask-stateafter-h32

## Resumen

El modelo `qualiadev/robodojo-plug-in-charger-pi05-subtask-stateafter-h32` es un fine-tune experimental de pi0.5 (pi05), un modelo vision-language-action (VLA) desarrollado originalmente por Physical Intelligence y publicado como base en `lerobot/pi05_base`. Lo mantiene el usuario `qualiadev` y está pensado exclusivamente para la evaluación de políticas de robótica en el simulador RoboDojo, en la tarea concreta de enchufar un cargador en una regleta (`plug_in_charger`) con un robot bimanual dual ARX X5 en Isaac Sim.

La variante concreta es jerárquica: primero genera el subtask actual a partir de las imágenes y la instrucción de tarea, sin usar el estado del robot, y después predice las acciones incorporando el estado. El sufijo `stateafter` indica que el estado se coloca después del subtask en el prompt jerárquico, siguiendo el esquema de los experimentos `*-subtask-stateafter-h32` de RoboTwin. Se ha entrenado sobre 100 demostraciones expertas (23.115 frames) durante 10.000 pasos con batch 32, aproximadamente 13,8 épocas.

Arquitectura pi05 compuesta por gemma_2b y gemma_300m en bfloat16, con acciones en espacio articular como deltas respecto al estado actual, chunk de 32 acciones y control a 25 Hz. Es un checkpoint final (step 9999) con pesos en JAX y en PyTorch (safetensors), orientado a investigación y benchmarking, no a despliegue en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action), compuesta por gemma_2b + gemma_300m, bfloat16 |
| Parametros totales | no disponible (la model card no indica el recuento; la base es gemma_2b + gemma_300m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max token length 200 (configuracion de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (prompts en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (carpeta `pytorch/`) y JAX (`params/`) |
| Modelo base | lerobot/pi05_base |
| Tipo de tarea | robotics, vision-language-action |
| Espacio de acciones | articular (joint-space), 14 dimensiones, deltas + grippers absolutos |
| Chunk de acciones | 32 acciones (1,28 s a 25 Hz) |
| Entradas visuales | 3 camaras: base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb |
| Robot | dual ARX X5 (bimanual) |
| Entorno | Isaac Sim / RoboDojo (solo simulacion) |
| Tamano del repo | 122,7 GB |
| Paso de entrenamiento | 9999 (checkpoint final) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de pi05, una arquitectura VLA que combina un backbone de lenguaje gemma_2b con un modulo gemma_300m, en bfloat16. La variante es jerarquica: en una primera fase genera el subtask actual a partir de las imagenes y la instruccion de tarea, sin condicionar por el estado del robot; en una segunda fase predice las acciones incorporando el estado. El esquema del prompt coloca el estado despues del subtask (`Task: ..; Subtask: <low>.;<eos>\nState: ..;\nAction: `), de ahi el sufijo `stateafter`.

El entrenamiento parte de `lerobot/pi05_base` y se realiza sobre el dataset `qualiadev/robodojo-plug-in-charger` (LeRobot v2.1, revision `5a4436c6`), con 100 episodios expertos y 23.115 frames. Se ejecutan 10.000 pasos con batch 32, lo que equivale a unas 13,8 epocas. Las perdidas configuradas son flow matching 1.0, subtask 0.15 y FAST 0.0, con estado discreto como entrada y longitud maxima de 200 tokens. El estado del robot se representa en espacio articular absoluto (14 dimensiones: 6 articulaciones + gripper por cada brazo) y las acciones se emiten como deltas respecto al estado en el frame consultado para las 12 dimensiones de articulaciones, mientras que los dos grippers se predicen como objetivos absolutos (mascara de delta `11111101111110`). El servidor recompone los objetivos absolutos sumando de nuevo el estado.

La innovacion tecnica destacable es el esquema jerarquico subtask-then-action con el estado colocado despues del subtask, inspirado en los experimentos de RoboTwin, y el uso de flow matching para las acciones junto con una perdida auxiliar de subtask. El checkpoint final se distribuye en formato JAX y convertido a PyTorch mediante el conversor JAX→PyTorch de openpi.

## Capacidades

- Generacion de acciones roboticas en espacio articular para un robot bimanual dual ARX X5.
- Razonamiento visual-lenguaje a partir de tres camaras (base y dos munecas) y una instruccion de tarea en lenguaje natural.
- Prediccion jerarquica de subtask: primero infiere el subtask actual y despues las acciones.
- Generacion de chunks de 32 acciones (1,28 s) a 25 Hz con deltas articulares y grippers absolutos.
- Condicionamiento por estado articular discreto (14 dimensiones).
- Soporte de un unico prompt de tarea: "Plug the charger into the power strip." (el servidor rechaza cualquier otro).
- No soporta tool calling, function calling ni agentes multi-step en el sentido de LLM; su "agentica" se limita al bucle de control del simulador.
- Capacidades multilingues: no disponible; los prompts estan en ingles.
- Capacidades especiales: modo jerarquico subtask + accion, integracion con el servidor de openpi.

## Casos de uso

- Benchmarking de politicas de robotica en RoboDojo: el modelo sirve como referencia para comparar politicas q-research en la tarea `plug_in_charger` con el robot dual ARX X5, aprovechando que el checkpoint esta entrenado especificamente para ese entorno y esa tarea.
- Evaluacion de esquemas jerarquicos subtask-then-action: permite comparar la variante `stateafter` frente a otras colocaciones del estado en el prompt, midiendo el impacto en la tasa de exito de la tarea.
- Investigacion en representacion de acciones en espacio articular: util para estudiar el uso de deltas articulares con grippers absolutos y chunks de 32 acciones en tareas de manipulacion bimanual.
- Estudio de condicionamiento por multiples camaras: con vistas base y de muneca, sirve para analizar como afecta la informacion visual al razonamiento del subtask y a la prediccion de acciones.
- Reproduccion de experimentos de RoboTwin en Isaac Sim: el esquema `stateafter` replica el de RoboTwin, por lo que es util para trasladar conclusiones entre simuladores.
- Validacion de pipelines de servicio openpi: el servidor lee `checkpoint.json` y anuncia los hechos de entrenamiento (nombres de estado, camaras, crops, fps, prompts), lo que permite probar la infraestructura de despliegue de politicas VLA.
- Docencia y formacion en VLA: como ejemplo completo de fine-tune de pi05 con dataset LeRobot v2.1, pesos JAX y PyTorch, y servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not evaluated." y la carpeta `eval/` solo contiene resultados cuando el modelo ha sido evaluado, lo cual no es el caso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo compuesto por gemma_2b + gemma_300m en bfloat16, se requiere una GPU con al menos ~5-6 GB solo para pesos, mas memoria para activaciones y las tres camaras; en la practica se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: A100 o H100 para servir el checkpoint completo en bfloat16 con margen; RTX 4090 (24 GB) como opcion consumer probablemente suficiente para inferencia, aunque no confirmado por el autor.
- Cabe en GPU consumer: probablemente si en RTX 4090 / RTX 3090 (24 GB); no confirmado.
- Opciones de despliegue: servidor de openpi (`policies/openpi/start_policy_server.sh`) con pesos PyTorch convertidos; el autor indica servir solo con el worktree de codigo concreto (`e9dc57ea6` + parche `openpi-stateafter.patch`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un VLA de este tipo).
- Latencia y throughput: no disponibles; el control opera a 25 Hz con chunks de 32 acciones (1,28 s), pero no se publican cifras de latencia del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualiadev/robodojo-plug-in-charger-pi05-subtask-stateafter-h32 | pi05 (gemma_2b + gemma_300m) | 200 tokens | VLA, plug_in_charger, dual ARX X5 | other | Hugging Face (repo 122,7 GB) |
| lerobot/pi05_base | pi05 (gemma_2b + gemma_300m) | no disponible | VLA base, proposito general | no disponible | Hugging Face |
| Otras variantes RoboDojo pi05 del mismo autor (p. ej. `robodojo-subtask-h32`) | pi05 | 200 tokens | VLA, misma tarea, esquema no stateafter | other | Hugging Face (referenciadas en la config) |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes; la comparacion se limita a arquitectura, esquema de prompt y licencia.

## Limitaciones y advertencias

- Solo simulacion: entrenado y pensado para Isaac Sim / RoboDojo; el autor advierte explicitamente de no desplegarlo en hardware real.
- Tarea unica: solo `plug_in_charger`; el servidor rechaza cualquier prompt distinto de "Plug the charger into the power strip.".
- Dataset pequeno: 100 demostraciones expertas y 23.115 frames, lo que limita la generalizacion.
- No evaluado: la model card indica "Not evaluated.", por lo que no hay evidencia publicada de tasa de exito.
- Licencia "other": no se especifican terminos de uso comercial; hay que consultar al autor antes de cualquier uso productivo.
- Dependencia de codigo concreto: el autor indica servir solo con el worktree `e9dc57ea6` mas el parche `openpi-stateafter.patch`; otras revisiones sin `pytorch/` requieren conversion previa.
- Riesgo de alucinacion: como VLA generativo, puede producir subtasks o acciones inconsistentes fuera de la distribucion de entrenamiento.
- Sesgos: no documentados; al entrenarse en simulacion, puede presentar sesgos propios del simulador y del setup de camaras.
- Limitaciones de idioma: prompts en ingles; no se documenta soporte multilingue.
- Contexto limitado a 200 tokens, suficiente para la tarea pero restrictivo para instrucciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-plug-in-charger-pi05-subtask-stateafter-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robodojo-plug-in-charger/tree/5a4436c68111a864fb1916f46e0f3997b52e9c58
- Repositorio de codigo openpi (referenciado en la model card, sin URL explicita): no disponible
- Paper de pi0.5 / pi05: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
