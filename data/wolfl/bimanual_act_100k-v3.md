# wolfL/bimanual_act_100k-v3

## Resumen

`wolfL/bimanual_act_100k-v3` es una política de imitación para robótica basada en Action Chunking with Transformers (ACT), publicada por el usuario wolfL en Hugging Face Hub mediante la librería LeRobot. El modelo aprende una tarea concreta de manipulación bimanual —colocar un bloque y apilar otro encima— a partir de 122 episodios teleoperados (56.045 fotogramas a 30 FPS) del dataset `wolfL/bimanual_block_stacking_v5`, grabados con un robot `bi_so_follower` y tres cámaras (`left_wrist`, `top`, `right_wrist`).

ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de imitación de horizonte largo. El modelo tiene 51.680.908 parámetros, se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB y se ha entrenado durante 100.000 pasos con batch de 8, optimizador AdamW y tasa de aprendizaje 1e-5.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento de una política ACT bimanual con LeRobot 0.7.0, útil como referencia para quien quiera replicar el pipeline o disponer de una política base para la tarea de apilado de bloques. No es un modelo de lenguaje ni de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.680.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | `bi_so_follower` |
| Camaras | `left_wrist`, `top`, `right_wrist` |
| Entrada `observation.state` | STATE, shape `(12,)` |
| Entrada visual `observation.images.left_wrist` | VISUAL, shape `(3, 640, 480)` |
| Entrada visual `observation.images.top` | VISUAL, shape `(3, 480, 640)` |
| Entrada visual `observation.images.right_wrist` | VISUAL, shape `(3, 640, 480)` |
| Salida `action` | ACTION, shape `(12,)` |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, paper arXiv:2304.13705) es un método de aprendizaje por imitación que predice un chunk de acciones futuras en lugar de una sola acción por paso. La arquitectura combina un backbone de visión con un transformer encoder-decoder que fusiona las observaciones visuales de las tres cámaras con el estado propioceptivo de 12 dimensiones y genera una secuencia de acciones de 12 dimensiones por paso. El chunking reduce el horizonte efectivo de la política y mitiga el error de composición típico de los métodos de imitación paso a paso.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `wolfL/bimanual_block_stacking_v5`: 122 episodios, 56.045 fotogramas a 30 FPS, con la instrucción "Place a block in front, then stack another block on top of it". La configuración registrada es de 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la información disponible si hubo aumento de datos, regularización temporal ni técnicas adicionales de estabilización.

## Capacidades

- Generación de acciones de control para un robot bimanual `bi_so_follower` a partir de observaciones visuales y de estado.
- Predicción de chunks de acción (no pasos individuales), lo que permite ejecutar trayectorias más coherentes.
- Fusión de tres vistas de cámara (`left_wrist`, `top`, `right_wrist`) con estado propioceptivo de 12 dimensiones.
- Ejecución de una única tarea entrenada: colocar un bloque y apilar otro encima.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Replicación de la tarea de apilado de bloques: ejecutar la política con `lerobot-rollout` sobre un robot `bi_so_follower` equipado con las tres cámaras en las posiciones y resoluciones esperadas, usando la instrucción de la tarea como prompt textual.
- Punto de partida para fine-tuning: usar los pesos como inicialización y reentrenar con `lerobot-train` sobre un dataset propio de manipulación bimanual, aprovechando que el pipeline y la configuración están documentados.
- Banco de pruebas de hardware: validar la calibración de cámaras, la latencia del bucle de control y el rendimiento del robot antes de entrenar políticas más complejas.
- Referencia metodológica: comparar el comportamiento de ACT frente a otras políticas de LeRobot (por ejemplo, difusión) en la misma tarea y dataset.
- Docencia y formación: ilustrar el flujo completo de aprendizaje por imitación en robótica (grabación de datos, entrenamiento, rollout) con un caso reproducible y de tamaño manejable.
- Evaluación de robustez: someter la política a variaciones de iluminación, posiciones iniciales de los bloques o distracciones para medir su degradación, dado que la model card no reporta tasas de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y tres entradas visuales de 640×480, el modelo es muy ligero y cabe holgadamente en cualquier GPU con unos pocos GB de VRAM.
- GPU recomendadas: no hay recomendación oficial; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia. Para entrenamiento con batch 8 y tres cámaras a 30 FPS se recomienda una GPU con al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de dispositivo CUDA mediante `--policy.device=cuda` en entrenamiento. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La política está pensada para ejecutarse a 30 FPS, la tasa de los datos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wolfL/bimanual_act_100k-v3` | 51.680.908 | no aplica | sin evaluación publicada | no disponible | Hugging Face Hub |
| Políticas ACT de LeRobot (referencia) | variable | no aplica | dependiente del dataset | según repositorio | Hugging Face Hub / LeRobot |
| Políticas de difusión de LeRobot | variable | no aplica | dependiente del dataset | según repositorio | Hugging Face Hub / LeRobot |

No se dispone de comparativas cuantitativas publicadas en la información proporcionada. La comparación relevante sería frente a otras políticas de imitación entrenadas sobre el mismo dataset o tareas equivalentes, pero no hay datos de éxito para establecerla.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al entrenarse con 122 episodios de un único operador y una única tarea, es esperable una fuerte dependencia de las condiciones de grabación (posiciones, iluminación, fondo), aunque no está cuantificado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje más allá de la instrucción de tarea.
- Restricciones de licencia: la licencia no está declarada ("More Information Needed"), por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: no hay evaluación en robot real publicada; el modelo está entrenado para una tarea y un robot concretos (`bi_so_follower`) con tres cámaras en resoluciones específicas; cualquier cambio de configuración de cámaras o de robot invalida su uso directo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wolfL/bimanual_act_100k-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v5
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
