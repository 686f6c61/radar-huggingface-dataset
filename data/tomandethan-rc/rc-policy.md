# tomandethan-rc/rc-policy

## Resumen

rc-policy es un conjunto de pesos de politica robotica (policy weights) publicado por el equipo de tomandethan-rc para el hackathon Reality Check. Se trata de un ajuste fino completo (full fine-tune) del modelo base lerobot/pi05_base, que a su vez es una implementacion en LeRobot del modelo pi0.5 de Physical Intelligence, orientado a control robotico de proposito general mediante vision-lenguaje-accion (VLA).

El modelo resuelve una tarea concreta de manipulacion: recogida y colocacion (pick-and-place) de fijaciones (fasteners) con un brazo UR12e equipado con pinza Robotiq 2F-140. No es un modelo de lenguaje general, sino una politica que recibe tres flujos de camara, el estado articular y una instruccion en lenguaje natural, y emite acciones articulares relativas con la apertura de pinza en absoluto.

Es relevante como ejemplo de adaptacion de un VLA de proposito general a una celda robotica especifica mediante ajuste fino supervisado sobre un dataset propio (w3joe/reality-check-dataset, con licencia MIT). Su publicacion responde a un contexto de evaluacion reproducible: el repositorio se monta en modo solo lectura en /weights durante las ejecuciones juzgadas, por lo que la estabilidad del layout y del commit es parte del contrato de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (clase Pi05Policy de LeRobot), con backbone PaliGemma y tokenizer PaliGemma |
| Parametros totales | 49 (segun metadatos de safetensors; el dato no es coherente con el tamano del repo y debe tratarse como no fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (las instrucciones se procesan con el tokenizer PaliGemma) |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy); dataset de ajuste fino MIT |
| Formato de pesos | safetensors (model.safetensors en fp32) mas config.json, pre/post-procesadores y tokenizer |

## Arquitectura y entrenamiento

La politica se construye sobre pi0.5 en su implementacion LeRobot (PI05Policy), un modelo vision-lenguaje-accion que combina un backbone PaliGemma con un cabezal de acciones. La entrada consiste en tres camaras (left mapeada a base_0_rgb, wrist a left_wrist_0_rgb y right a right_wrist_0_rgb), el estado articular incluyendo la apertura de pinza, y la instruccion en lenguaje natural. La salida son acciones articulares relativas con la pinza en valores absolutos, con estadisticas de accion recalculadas especificamente para acciones relativas.

El entrenamiento consistio en un ajuste fino completo de lerobot/pi05_base con LeRobot 0.7.0, ejecutado dentro de la imagen de runtime evaluada (rc-policy v13). Se usaron pesos maestros en fp32 con autocast en bf16, chunk de accion de 50 y batch de 32. El dataset de ajuste es w3joe/reality-check-dataset (MIT). No se documentan en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO; en el caso de politicas roboticas supervisadas, el paradigma habitual es imitacion, pero no se confirma explicitamente.

## Capacidades

- Control robotico de manipulacion: genera secuencias de acciones articulares para un UR12e con pinza Robotiq 2F-140 en tareas de pick-and-place de fijaciones.
- Percepcion multimodal: procesa tres flujos de camara simultaneos (vista base, muneca izquierda y muneca derecha).
- Condicionamiento por instruccion en lenguaje natural, tokenizada con PaliGemma.
- Fusión de estado propioceptivo: incorpora el estado articular y la apertura de pinza como entrada.
- Prediccion por chunks de accion de longitud 50, lo que permite ejecutar politicas de horizonte corto de forma fluida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Recogida y colocacion de fijaciones en linea de montaje: es el caso para el que fue entrenado; recibe las tres camaras y la instruccion y emite acciones articulares para un UR12e con pinza Robotiq 2F-140.
- Evaluacion reproducible en hackathon: el layout del repositorio esta pensado para montarse en /weights en modo solo lectura, lo que permite comparar ejecuciones sobre un commit fijo.
- Base para ajuste fino en nuevas celdas roboticas: al derivar de lerobot/pi05_base, sirve como punto de partida para reentrenar con un dataset propio de otra tarea de manipulacion.
- Prototipado de pipelines VLA en LeRobot: util para validar la integracion de PI05Policy con camaras, estado articular y tokenizer PaliGemma en un entorno LeRobot 0.7.0.
- Investigacion en imitacion con acciones relativas: el recalculado de estadisticas de accion para acciones relativas y pinza absoluta es un patron reutilizable en otros brazos.
- Docencia y demos de robotica: permite mostrar de extremo a extremo como un VLA de proposito general se especializa en una tarea concreta con un ajuste fino supervisado.
- No se recomienda su uso en tareas distintas de la entrenada sin reentrenamiento, dado que es una politica especializada y no un modelo general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 33,2 GB y los pesos se publican en fp32, lo que sugiere un modelo de varios miles de millones de parametros (coherente con un backbone PaliGemma de aproximadamente 3B), pero no se confirma el tamano exacto.
- GPU recomendadas: no disponibles. Por el tamano del repo y el uso de fp32, se requiere una GPU de datacenter (A100, H100) o equivalente para cargar los pesos sin cuantizar.
- Encaje en GPU de consumo: no confirmado; probablemente no en fp32, y no se documentan pesos cuantizados.
- Opciones de despliegue: LeRobot 0.7.0 con la clase Pi05Policy del repositorio de politicas del equipo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica robotica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy | no disponible (repo 33,2 GB, fp32) | no disponible | Pick-and-place UR12e + Robotiq 2F-140 | Gemma Terms of Use | Hugging Face, publico y sin gate |
| lerobot/pi05_base | no disponible | no disponible | VLA de proposito general | no disponible en la informacion | Hugging Face (modelo base) |
| Otros VLA de proposito general (p. ej. familias pi0/pi0.5 de Physical Intelligence) | no disponible | no disponible | Manipulacion general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una politica especializada: solo se ha entrenado para pick-and-place de fijaciones con un UR12e y pinza Robotiq 2F-140; su uso en otras tareas, robots o pinzas no esta validado.
- El dato de parametros totales (49) procede de los metadatos de safetensors y es incoherente con el tamano del repositorio (33,2 GB); no debe usarse para planificar hardware.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez; al ser un modelo de accion, los fallos se manifiestan como movimientos incorrectos o inseguros, no como texto erroneo.
- La licencia es Gemma Terms of Use con Gemma Prohibited Use Policy: hay restricciones de uso comercial y de uso prohibido que deben revisarse antes de cualquier despliegue en produccion, aunque el dataset de ajuste sea MIT.
- El repositorio debe permanecer publico, sin gate, y sin reescritura de historia (sin borrado, force-push ni squash) mientras las evaluaciones no sean definitivas; el layout de rutas es parte del contrato de ejecucion.
- No se documentan idiomas soportados ni comportamiento multilingue de las instrucciones.
- No hay garantias de seguridad fisica: cualquier uso con hardware real requiere limites de par, paradas de emergencia y validacion en entorno controlado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomandethan-rc/rc-policy
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de ajuste fino: https://huggingface.co/datasets/w3joe/reality-check-dataset
- Tokenizer PaliGemma de referencia: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
