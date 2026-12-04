# redsky17/gr00t-n16-pick-orange-step2000

## Resumen

Gr00t-n16-pick-orange-step2000 es un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA GR00T-N1.6-3B, publicado por el usuario redsky17. El modelo ha sido entrenado sobre las demostraciones de la tarea LeIsaac SO-101 pick-orange, en la que un brazo robotico SO-101 debe coger una naranja y colocarla en un plato. Se trata, por tanto, de un checkpoint de politica (policy) orientado a imitacion, no de un modelo de lenguaje de proposito general.

El modelo parte de la arquitectura GR00T N1.6 de NVIDIA, un modelo vision-language-action (VLA) de aproximadamente 3.286 millones de parametros que combina percepcion visual con generacion de acciones motoras. En este ajuste se emplean dos camaras (`front` y `wrist`), un estado y accion de brazo unico de 5 dimensiones mas un gripper de 1 dimension, y un chunk de accion de 16 pasos.

Este repositorio contiene unicamente el checkpoint de inferencia (sin estado del optimizador) y esta pensado para evaluacion en simulacion mediante el servidor GR00T y el cliente LeIsaac. Su relevancia es acotada: sirve como ejemplo de ajuste de un VLA fundacional a una tarea concreta de manipulacion robotica y como referencia para reproducir el pipeline de evaluacion en Isaac Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.6 (vision-language-action, base NVIDIA GR00T-N1.6-3B) |
| Parametros totales | 3.286.608.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint NVIDIA GR00T-N1.6-3B, un modelo fundacional de robotica de tipo vision-language-action. La arquitectura subyacente corresponde a GR00T N1.6, que integra un codificador visual, un componente de lenguaje y un cabezal de generacion de acciones, aunque la informacion disponible no detalla la composicion interna exacta ni el numero de tokens de entrenamiento.

El ajuste se realizo sobre las demostraciones de la tarea LeIsaac SO-101 pick-orange, con la instruccion "Grab orange and place into plate" y la escena `LeIsaac-SO101-PickOrange-v0`. El autor reporta una perdida (loss) registrada de 0,064 en el paso 2000. Se utiliza la etiqueta de embodiment `NEW_EMBODIMENT`. El modelo emplea dos camaras (`front` y `wrist`), un espacio de estado y accion de brazo unico de 5 dimensiones mas gripper de 1 dimension, y un chunk de accion de 16 pasos, donde el brazo es relativo y el gripper absoluto. No se especifica si hubo RLHF, DPO ni la composicion del dataset mas alla de las demostraciones mencionadas.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica de un brazo SO-101 (5 dimensiones de brazo mas 1 de gripper).
- Percepcion visual multimodal a partir de dos camaras (`front` y `wrist`).
- Ejecucion de la tarea especifica de coger una naranja y colocarla en un plato, guiada por la instruccion "Grab orange and place into plate".
- Generacion de chunks de accion de 16 pasos con brazo relativo y gripper absoluto.
- Integracion con el servidor GR00T (`run_gr00t_server.py`) y el cliente de evaluacion LeIsaac (`eval_groot_lab.py`).
- Soporte del protocolo de evaluacion en simulacion mediante `--use_sim_policy_wrapper`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingueismo ni modos de razonamiento extendido.

## Casos de uso

- Evaluacion en simulacion de la tarea pick-orange: el modelo se ejecuta contra la escena `LeIsaac-SO101-PickOrange-v0` mediante el servidor GR00T y el cliente LeIsaac, permitiendo medir el exito de la politica en episodios controlados (`GROOT_EVAL_EPISODES`, por defecto 3).
- Reproduccion de experimentos de imitacion: sirve como checkpoint de referencia para comparar ajustes finos del mismo modelo base sobre la misma tarea y distintas semillas o pasos de entrenamiento.
- Punto de partida para ajustes finos adicionales: al ser un fine-tune de GR00T-N1.6-3B sobre una tarea concreta, puede reutilizarse como inicializacion para tareas de manipulacion similares con el mismo embodiment `NEW_EMBODIMENT`.
- Validacion de pipelines de robotica en Isaac Lab: el modelo y su cliente de evaluacion permiten comprobar que las dependencias (`isaaclab`, `leisaac`, `gr00t`) se importan y funcionan correctamente antes de desplegar politicas mas complejas.
- Generacion de datos sinteticos y videos de evaluacion: los frames y videos generados en `./groot_eval_out` (o `$GROOT_EVAL_DIR`) pueden usarse para inspeccion cualitativa del comportamiento de la politica.
- Docencia y demostraciones de VLA: por su tamano moderado (3,28 mil millones de parametros) y su tarea acotada, es adecuado para ilustrar el flujo completo de un modelo vision-language-action en robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida de entrenamiento de 0,064 en el paso 2000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.286 millones de parametros en safetensors de precision completa, el peso ronda los 6,5 GB en FP16/BF16, a lo que hay que sumar el estado del servidor GR00T y el simulador Isaac Lab.
- GPU recomendadas: no disponible en la informacion proporcionada; el pipeline requiere Isaac Lab y el servidor GR00T, por lo que se recomienda una GPU con soporte CUDA y suficiente memoria para el simulador y el modelo.
- Compatibilidad con GPU de consumo: no confirmada; el modelo en si cabe en GPUs de consumo con suficiente VRAM, pero el requisito del simulador Isaac Lab condiciona el despliegue.
- Opciones de despliegue: servidor GR00T (`gr00t/eval/run_gr00t_server.py`) con `--use_sim_policy_wrapper`, y cliente LeIsaac (`eval_groot_lab.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redsky17/gr00t-n16-pick-orange-step2000 | 3.286.608.832 | no disponible | Pick-orange SO-101 (fine-tune) | other | Hugging Face |
| nvidia/GR00T-N1.6-3B | no disponible | no disponible | Modelo fundacional VLA | no disponible | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T N1.6 | no disponible | no disponible | Tareas de manipulacion diversas | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base NVIDIA GR00T-N1.6-3B del que deriva este checkpoint.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para la tarea "Grab orange and place into plate" en la escena `LeIsaac-SO101-PickOrange-v0`; no generaliza a otras tareas sin nuevo ajuste.
- Checkpoint de inferencia unicamente: no incluye estado del optimizador, por lo que no es directamente reanudable para continuar el entrenamiento sin pasos adicionales.
- Dependencia estricta del entorno: requiere el servidor GR00T con `--use_sim_policy_wrapper` y el cliente LeIsaac; `start_policy_server.py` no carga este checkpoint.
- Requiere las dependencias `isaaclab`, `leisaac` y `gr00t` correctamente instaladas para la evaluacion.
- Licencia "other": no se detallan los terminos exactos, por lo que el uso comercial no esta garantizado y debe verificarse con el autor o con la licencia del modelo base.
- Idiomas soportados no disponibles; el modelo no es un modelo de lenguaje de proposito general.
- Riesgo de sobreajuste a la escena y a las condiciones de las demostraciones de entrenamiento; el comportamiento fuera de la simulacion no esta documentado.
- No se han publicado benchmarks ni evaluaciones cuantitativas de exito, solo la perdida de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/redsky17/gr00t-n16-pick-orange-step2000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
