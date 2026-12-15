# winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208_smolvla_birdeyes_policy

## Resumen

`orange-stressball-haoyuan2025-20261214_20261214_074208_smolvla_birdeyes_policy` es una política de visión-lenguaje-acción (VLA) para robótica, obtenida mediante ajuste fino de `lerobot/smolvla_base` con el framework LeRobot. El modelo resuelve una tarea concreta de manipulación: colocar una pelota antiestrés naranja dentro de una caja ("place the orange stressball into the box"). Ha sido entrenado por el usuario `winston-junjie-feng` sobre un dataset propio de 50 episodios y 34.362 frames a 30 FPS.

SmolVLA es una arquitectura compacta de VLA que, según la documentación del proyecto, logra rendimiento competitivo con costes computacionales reducidos y puede desplegarse en hardware de consumo. Este checkpoint concreto tiene 450.046.176 parámetros en pesos y un repositorio de 0,9 GB, lo que lo sitúa en un rango manejable para inferencia en GPU de gama media o incluso consumer. Es relevante como ejemplo reproducible de flujo completo de imitación robótica con LeRobot: grabación de datos, entrenamiento y despliegue sobre un robot `so_follower` con tres cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) SmolVLA, política de imitación sobre base `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de acción, no modelo de lenguaje de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrada textual de tarea en inglés: "place the orange stressball into the box") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es una política SmolVLA, un modelo de visión-lenguaje-acción que consume observaciones multimodales (estado del robot y tres cámaras) y produce un vector de acción de 6 dimensiones. Las entradas declaradas son `observation.state` con forma `(6,)` y tres imágenes `observation.images.camera1`, `camera2` y `camera3` de forma `(3, 256, 256)` cada una; la salida es `action` con forma `(6,)`. El robot objetivo es `so_follower` y la configuración de cámaras se denomina `birdeyes`.

El ajuste fino se realizó con LeRobot 0.7.0 sobre el dataset `winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208`, compuesto por 50 episodios, 34.362 frames a 30 FPS y una única tarea. La configuración de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta en la información disponible si hubo RLHF, DPO u otras técnicas de alineación, ni detalles sobre composición del dataset más allá del recuento de episodios y frames.

## Capacidades

- Generación de acciones robóticas de 6 grados de libertad a partir de observaciones visuales y de estado.
- Política de imitación entrenada para una tarea específica: colocar una pelota antiestrés naranja en una caja.
- Consumo de tres cámaras simultáneas (`camera1`, `camera2`, `camera3`) con resolución de entrada 256x256.
- Condicionamiento por instrucción textual de tarea (task prompt en inglés).
- Integración nativa con LeRobot para rollout en robot real (`lerobot-rollout`) y para reentrenamiento (`lerobot-train`).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, visión abierta ni audio; es una política de control, no un asistente conversacional.

## Casos de uso

- Manipulación robótica de un objeto concreto en laboratorio: el modelo ejecuta la tarea "place the orange stressball into the box" sobre un robot `so_follower` equipado con tres cámaras, usando `lerobot-rollout` con `--strategy.type=base` y una duración definida (por ejemplo 60 s). Es adecuado porque el checkpoint está entrenado exactamente para esa tarea y esa configuración de sensores.
- Reproducción de un pipeline de imitación completo: sirve como referencia para validar la cadena LeRobot 0.7.0 (grabación, entrenamiento con 20.000 pasos, batch 16, AdamW, lr 1e-4) antes de escalar a tareas propias.
- Base para ajuste fino adicional: al derivar de `lerobot/smolvla_base`, permite continuar el entrenamiento con `lerobot-train --policy.path=lerobot/smolvla_base` o reutilizar este checkpoint como punto de partida para variantes de la misma tarea con más episodios.
- Evaluación de robustez en condiciones cambiantes: útil para medir éxito con nuevas posiciones del objeto, iluminación o distractores, tal como sugiere la propia plantilla de evaluación de la model card (aunque aún no hay resultados publicados).
- Docencia e investigación en VLA compactos: con 450 M de parámetros y 0,9 GB de repositorio, es viable ejecutarlo en hardware de consumo para estudiar el comportamiento de políticas SmolVLA en tareas de pick-and-place.
- Integración en bancos de pruebas de robótica: el checkpoint puede cargarse en scripts de evaluación propios mediante la librería `lerobot` para comparar tasas de éxito frente a otras políticas entrenadas con el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni métricas de latencia documentadas para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450.046.176 parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, más el coste de procesar tres imágenes de 256x256 por paso.
- GPU recomendadas: no documentadas por el autor. Por tamaño, el modelo es compatible con GPU consumer (RTX 3060/4060 en adelante) y con GPU de datacenter (A100, H100) para entrenamiento o lotes mayores.
- Cabe en GPU consumer: sí, por el tamaño de pesos (0,9 GB de repositorio) y la resolución de entrada moderada (256x256 x 3 cámaras).
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot real) y `lerobot-train` (reentrenamiento) con `--policy.device=cuda`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de acción.
- Latencia y throughput estimados: no disponibles. La tasa de control del dataset es de 30 FPS, pero no se publica la latencia real de inferencia del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`smolvla_birdeyes_policy`) | 450.046.176 | 3 cámaras 256x256 + estado (6,) | Sin evaluación publicada | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | no disponible en la información | no disponible | Modelo base de SmolVLA; rendimiento competitivo según el paper | no disponible en la información | Hugging Face (modelo base referenciado) |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible con los datos disponibles es frente a `lerobot/smolvla_base`, del que este checkpoint es un ajuste fino para una tarea concreta. No se dispone de cifras de parámetros, contexto ni rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado con 50 episodios de una única tarea y un único objeto, el modelo probablemente generaliza mal fuera de esa distribución (posiciones, iluminación, objetos distintos).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es ejecutar acciones incorrectas o inseguras fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: la instrucción de tarea está en inglés y es fija ("place the orange stressball into the box"); no se documenta soporte multilingüe ni de instrucciones variables.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base `lerobot/smolvla_base` y del paper asociado.
- Caveats para producción: no hay evaluación publicada (0 ensayos, 0 tasas de éxito); el repositorio tiene 0 descargas y 0 likes, lo que sugiere un checkpoint experimental sin validación comunitaria; la configuración de cámaras (`birdeyes`) y el robot (`so_follower`) deben coincidir exactamente con los usados en entrenamiento; el número de cámaras en el comando de ejemplo de la model card (dos) no coincide con las tres cámaras declaradas en las entradas, lo que exige verificar la configuración antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208_smolvla_birdeyes_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
