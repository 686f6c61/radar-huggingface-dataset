# SFAgen/openarm_pick_marker_box_lerobot_real_v00_smolvla_b32

## Resumen
`openarm_pick_marker_box_lerobot_real_v00_smolvla_b32` es un policy de robotica de tipo vision-language-action (VLA) obtenido mediante fine-tuning de `lerobot/smolvla_base` por parte del usuario SFAgen. Aunque hereda el nombre de la arquitectura SmolVLA, no se trata de un modelo generalista sino de un checkpoint especializado en una unica tarea: "Put the marker in the box." sobre un robot `openarm_umeow` con tres camaras (`body_cam`, `wrist_cam` y `right_wrist_cam`).

El modelo consume el estado de las articulaciones (`observation.state`, vector de 6 dimensiones) junto con tres imagenes RGB de 256x256 y predice un vector de accion de 16 dimensiones a 30 FPS. El entrenamiento se realizo con LeRobot 0.6.2 durante 20.000 pasos sobre un dataset muy pequeno (10 episodios, 2.283 frames) recogido en un entorno real.

Su relevancia es limitada: es un artefacto de investigacion reproduciendo el flujo de trabajo de imitacion end-to-end de SmolVLA, con 0 descargas y 0 likes en el momento de la consulta y sin resultados de evaluacion publicados. Interesa como ejemplo practico del pipeline de LeRobot y de SmolVLA, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA, transformer multimodal con politica de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (policy por frames; ventana de observacion de un paso a 30 FPS) |
| Tipos de cuantizacion | no disponibles (pesos en safetensors sin cuantizacion documentada) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento
El modelo parte de `lerobot/smolvla_base`, un VLA compacto de la familia SmolVLA (paper arXiv 2506.01844) pensado para ejecutarse en hardware de consumo. La entrada multimodal combina un vector de estado de 6 dimensiones con tres imagenes de 256x256 provenientes de `body_cam`, `wrist_cam` y `right_wrist_cam`, y la salida es una secuencia de acciones de 16 dimensiones. El checkpoint no se ha entrenado desde cero: es un fine-tuning del base preentrenado.

El fine-tuning se ejecuto con LeRobot 0.6.2, 20.000 pasos de entrenamiento, batch size 32, optimizador AdamW con learning rate 0,0001 y semilla 1000. El dataset de entrenamiento (`SFAgen/openarm_pick_marker_box_lerobot_real_v00`) contiene 10 episodios y 2.283 frames grabados a 30 FPS en el robot real, todos etiquetados con la tarea "Put the marker in the box.". No hay informacion sobre regularizacion, aumentos de datos o evaluaciones intermedias.

## Capacidades
- Generacion de acciones de manipulacion robotica a partir de observaciones visuales y de estado articular.
- Policy de imitacion especializada: ejecuta una unica tarea ("Put the marker in the box.") sobre el robot `openarm_umeow`.
- Fusion multimodal de tres camaras RGB (256x256) y un estado de 6 dimensiones en cada paso de control a 30 FPS.
- Integracion nativa con el ecosistema LeRobot: `lerobot-rollout` para ejecucion y `lerobot-train` para reentrenamiento.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades multilingues ni modo thinking.

## Casos de uso
- Reproduccion de experimentos de SmolVLA: sirve para verificar la ejecucion del pipeline de LeRobot (`lerobot-rollout` con `--policy.path`) en el robot `openarm_umeow`.
- Tarea de pick-and-place de laboratorio: el policy ejecuta la colocacion de un rotulador en una caja en un entorno real, limitado a observaciones con las tres camaras y el estado de 6 dimensiones esperados.
- Base para fine-tuning adicional: al honrar la interfaz `ACTION (16,)` y `STATE (6,)` de `openarm_umeow`, es un punto de partida reutilizable para nuevas tareas si se graban episodios con los mismos cameras.
- Material docente de imitacion end-to-end: permite ilustrar, con un dataset de 10 episodios, el ciclo completo grabar dataset, entrenar y desplegar con LeRobot 0.6.2.
- Validacion de frameworks: puede usarse para comprobar compatibilidad de librerias (LeRobot, safetensors) con checkpoints de ~450 M de parametros en entornos de desarrollo.
- Experimentos de escalado de datos: repetir el entrenamiento con el mismo recipe (20.000 pasos, batch 32, lr 0,0001) y comparar con datasets mas grandes para estudiar el efecto del numero de episodios.
- No se recomienda para tareas distintas a la entrenada, para produccion sin evaluar tasa de exito ni para robots con configuracion de camaras o estado distinta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente: "No evaluation results have been provided for this policy yet." No hay tasa de exito ni numero de trials.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: ~1,8 GB solo de pesos (450 M de parametros); con activaciones y buffers de imagen, previsiblemente entre 2 y 4 GB.
- GPU recomendadas: no hay datos especificos del autor. El paper de SmolVLA describe despliegue en hardware de consumo; en la practica, cualquier GPU con >=4 GB de memoria deberia alojar el policy en precision completa.
- Cabe en GPU de consumo: si, segun el tamano (450 M de parametros) y los requisitos del framework LeRobot; no se detalla el umbral minimo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con entorno Python y `policy.device=cuda` o `cpu` en entrenamiento.
- Latencia y throughput estimados: no disponibles; la unica referencia es que los datos se grabaron a 30 FPS y que la accion es una secuencia de 16 dimensiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SFAgen/openarm_pick_marker_box_lerobot_real_v00_smolvla_b32 (este) | 450.046.176 | 3 imagenes 256x256 + state (6,) -> action (16,) | apache-2.0 | Hugging Face, lib lerobot |
| lerobot/smolvla_base | no disponible en la informacion | base VLA multimodal de SmolVLA | no disponible en la informacion | Hugging Face |
| Otros policies LeRobot para openarm | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados de rendimiento de ninguno de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenado solo para la tarea "Put the marker in the box." en el robot `openarm_umeow`; cualquier otra tarea o robot requiere reentrenamiento.
- Dataset muy pequeno (10 episodios, 2.283 frames): alto riesgo de sobreajuste y baja generalizacion ante cambios de posicion, iluminacion o distractores.
- Sin evaluacion publicada: la tasa de exito en robot real es desconocida, por lo que no es apto para produccion sin validacion propia.
- La entrada espera exactamente `observation.state` de 6 dimensiones y tres camaras 256x256 con los nombres `body_cam`, `wrist_cam`, `right_wrist_cam`; un desajuste de dimensiones o nombres producira fallos.
- Riesgo de alucinacion en el sentido de generar acciones plausibles pero incorrectas cuando las observaciones se salen de la distribucion de entrenamiento.
- Licencia apache-2.0: permite uso comercial del artefacto, pero la base (`lerobot/smolvla_base`) y las dependencias de LeRobot deben verificarse por separado.
- Artifacto recien publicado (creado y actualizado el 2026-12-29), con 0 descargas y 0 likes; sin mantenimiento ni soporte conocido.

## Enlaces
- Hugging Face: https://huggingface.co/SFAgen/openarm_pick_marker_box_lerobot_real_v00_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/openarm_pick_marker_box_lerobot_real_v00
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/openarm_pick_marker_box_lerobot_real_v00
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Recordar datos y entrenar policy: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
