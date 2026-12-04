# redsky17/gr00t-n16-pick-orange-step6000

## Resumen

`redsky17/gr00t-n16-pick-orange-step6000` es un fine-tune de robótica del modelo fundacional `nvidia/GR00T-N1.6-3B`, publicado por el usuario redsky17 en Hugging Face. Se trata de un checkpoint de inferencia entrenado mediante imitación (imitation learning) sobre las demos de la tarea "pick-orange" del simulador LeIsaac con el brazo SO-101. El modelo aprende a ejecutar una instrucción concreta en lenguaje natural ("Grab orange and place into plate") a partir de observaciones de dos cámaras (`front` y `wrist`) y del estado del brazo.

Con 3.286.608.832 parámetros (aproximadamente 3,29 mil millones) y un repositorio de 9,8 GB, el modelo se distribuye en formato safetensors junto con los ficheros de configuración necesarios para el servidor de inferencia de GR00T. Es relevante como ejemplo de adaptación de un modelo fundacional de robótica a una tarea específica de manipulación, mostrando el flujo completo de fine-tuning con la etiqueta de embodiment `NEW_EMBODIMENT` y un pipeline de evaluación en Isaac Lab.

No se dispone de información sobre arquitectura interna detallada, longitud de contexto, idiomas soportados ni datos de entrenamiento más allá de los indicados en la model card. El modelo está pensado exclusivamente para evaluación en simulación con el servidor GR00T, no para despliegue genérico de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de robótica GR00T N1.6; detalles internos no publicados en la model card) |
| Parámetros totales | 3.286.608.832 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (instrucción de entrenamiento en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `nvidia/GR00T-N1.6-3B`, un modelo fundacional de robótica de NVIDIA. La model card no detalla la arquitectura interna del modelo base (transformer, mezcla de expertos, etc.), por lo que este dato figura como no disponible. El fine-tune se realizó mediante imitation learning sobre las demos de la tarea `LeIsaac-SO101-PickOrange-v0`, con la etiqueta de embodiment `NEW_EMBODIMENT`.

La configuración de entrenamiento documentada incluye dos cámaras (`front` y `wrist`), estado y acción de tipo `single_arm` (5 dimensiones) más `gripper` (1 dimensión), y un chunk de acción de 16 pasos con brazo relativo y pinza absoluta. La instrucción de entrenamiento fue "Grab orange and place into plate". La pérdida registrada en el paso 6000 es de 0,062. El repositorio contiene únicamente el checkpoint de inferencia, sin estado del optimizador. No se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales (cámaras `front` y `wrist`) y del estado del brazo.
- Ejecución de la instrucción en lenguaje natural "Grab orange and place into plate" en el entorno LeIsaac SO-101.
- Predicción de chunks de acción de 16 pasos con brazo relativo y pinza absoluta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de política robótica, no de razonamiento textual).
- Capacidades multilingües: no disponible; la instrucción de entrenamiento está en inglés.
- Capacidades especiales: integración con el servidor GR00T (`run_gr00t_server.py`) y el cliente de evaluación LeIsaac (`eval_groot_lab.py`).

## Casos de uso

- Evaluación de políticas de manipulación en simulación: el modelo se usa con el servidor GR00T y el cliente LeIsaac para ejecutar episodios en `LeIsaac-SO101-PickOrange-v0`, recogiendo frames y vídeos en `./groot_eval_out` (o en `$GROOT_EVAL_DIR`).
- Investigación en imitation learning: sirve como referencia de fine-tuning de un modelo fundacional de robótica sobre un dataset reducido de demos, con pérdida de 0,062 en el paso 6000.
- Prototipado de tareas pick-and-place: permite validar el pipeline completo (observación multimodal, instrucción en lenguaje natural, chunk de acción) antes de escalar a otras tareas.
- Desarrollo de envoltorios de política: el flag `--use_sim_policy_wrapper` es necesario porque el cliente de evaluación envía claves de observación planas; el modelo sirve para probar dicha integración.
- Reproducción de experimentos de embodiment: con la etiqueta `NEW_EMBODIMENT` y el mapa de modalidad (`modality.json`, `so101_config.py`), se puede estudiar cómo se adapta el modelo base a un embodiment nuevo.
- Base para nuevos fine-tunes: el checkpoint puede servir como punto de partida para otras tareas del mismo brazo SO-101 en LeIsaac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la pérdida de entrenamiento de 0,062 en el paso 6000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,29 mil millones de parámetros en safetensors (aproximadamente 6,6 GB en fp16), se requiere una GPU con al menos 8-12 GB de VRAM para cargar los pesos, más el overhead del servidor GR00T y del simulador.
- GPU recomendadas: no disponible en la model card; por tamaño, una RTX 4090 (24 GB) o una A100/H100 serían adecuadas, pero no se confirma.
- ¿Cabe en consumer GPU? Probablemente sí en GPUs con 12 GB o más, aunque no está confirmado.
- Opciones de despliegue: servidor GR00T (`gr00t/eval/run_gr00t_server.py`) con `--use_sim_policy_wrapper` y etiqueta `NEW_EMBODIMENT`; cliente de evaluación `eval_groot_lab.py` con el Python de Isaac Lab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redsky17/gr00t-n16-pick-orange-step6000 | 3,29 B | no disponible | Manipulación robótica (pick-orange) | other | Hugging Face |
| nvidia/GR00T-N1.6-3B (base) | ~3 B | no disponible | Modelo fundacional de robótica | no disponible | Hugging Face |
| Otros fine-tunes de GR00T N1.6 | no disponible | no disponible | Tareas específicas de manipulación | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea ("Grab orange and place into plate") y un único entorno (`LeIsaac-SO101-PickOrange-v0`); no generaliza a otras instrucciones ni escenas sin nuevo fine-tuning.
- Solo se ha validado en simulación con el servidor GR00T; no hay evidencia de transferencia a robot real.
- La licencia es "other": es necesario revisar los términos del modelo base `nvidia/GR00T-N1.6-3B` antes de cualquier uso comercial.
- El repositorio contiene solo el checkpoint de inferencia, sin estado del optimizador, lo que impide reanudar el entrenamiento desde este punto.
- `start_policy_server.py` (protocolo LeRobot) no carga este checkpoint; es obligatorio usar el servidor GR00T con `--use_sim_policy_wrapper`.
- El cliente de evaluación envía claves de observación planas; sin el wrapper de simulación la inferencia falla.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas más allá de la instrucción en inglés.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/redsky17/gr00t-n16-pick-orange-step6000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Repositorio Isaac-GR00T (referenciado en la model card): no disponible como URL explícita en la información proporcionada
- LeIsaac (entorno de simulación): no disponible como URL explícita en la información proporcionada
