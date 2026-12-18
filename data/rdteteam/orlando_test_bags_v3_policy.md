# rdteteam/orlando_test_bags_v3_policy

## Resumen

`rdteteam/orlando_test_bags_v3_policy` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada a través de la librería LeRobot de Hugging Face. El modelo implementa aprendizaje por imitación: en lugar de predecir una acción individual por paso, genera fragmentos cortos de acciones (action chunks) a partir de observaciones compuestas por el estado del robot y dos cámaras. Está asociado al robot bimanual `bi_widowxai_follower_robot` y consume dos flujos visuales (`cam_gripper` y `cam_armor`) de resolución 480x848 junto a un vector de estado de 14 dimensiones, produciendo un vector de acción también de 14 dimensiones.

El modelo tiene 51.685.006 parámetros, un tamaño de repositorio de 0,2 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. Fue entrenado sobre el dataset `rdteteam/converted_test_bags_v3`, que contiene un único episodio de 1227 fotogramas a 30 FPS, con una configuración de entrenamiento de un solo paso, batch size 8, optimizador AdamW y learning rate 1e-05.

Su relevancia es limitada como modelo de producción: se trata de un artefacto de prueba con entrenamiento mínimo (un paso) y sin resultados de evaluación publicados. Resulta útil como ejemplo reproducible del flujo de trabajo de LeRobot para políticas ACT y como punto de partida para validar la integración con el robot bimanual indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice secuencias cortas de acciones en lugar de acciones aisladas, lo que reduce el error de acumulación típico de las políticas paso a paso. La política recibe como entrada el estado del robot (`observation.state`, vector de 14 dimensiones) y dos imágenes de cámara (`observation.images.cam_gripper` y `observation.images.cam_armor`, ambas de forma `(3, 480, 848)`), y devuelve una salida de acción de 14 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `rdteteam/converted_test_bags_v3`, compuesto por 1 episodio, 1227 fotogramas a 30 FPS y la tarea "default". La configuración registrada es de 1 paso de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documentan datos sobre número de tokens, composición del dataset ni fases de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Predicción de acciones robóticas en fragmentos (action chunking) para control de un robot bimanual `bi_widowxai_follower_robot`.
- Fusión de observaciones multimodales: estado propioceptivo de 14 dimensiones y dos cámaras RGB de 480x848.
- Ejecución de la tarea "default" definida en el dataset de entrenamiento.
- Integración con el ecosistema LeRobot para entrenamiento, rollout e inferencia.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Validación de pipelines de LeRobot: sirve para comprobar que la instalación de LeRobot, la configuración del robot y las cámaras funcionan de extremo a extremo antes de entrenar políticas reales.
- Prueba de integración con el robot bimanual `bi_widowxai_follower_robot`: permite verificar la asignación de puertos, la calibración y la correspondencia de nombres de cámara con las claves de observación esperadas.
- Referencia de formato de política ACT: útil como plantilla para inspeccionar la estructura de entradas, salidas y metadatos que LeRobot espera en una política ACT publicada en el Hub.
- Depuración de configuración de cámaras: el modelo espera dos cámaras concretas (`cam_gripper` y `cam_armor`) con resolución 480x848, por lo que ayuda a detectar discrepancias de nombres, índices o resoluciones en el entorno de captura.
- Ejemplo docente de aprendizaje por imitación: ilustra el flujo completo de grabación de datos, conversión a dataset y entrenamiento de una política ACT, aunque el resultado no sea funcional.
- Base para experimentos de reentrenamiento: al estar publicado con licencia Apache 2.0, puede reutilizarse como punto de partida para entrenar una política ACT sobre datos propios con `lerobot-train`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors y un repositorio de 0,2 GB, la inferencia cabe holgadamente en GPU de consumo, aunque no se documenta el pico de memoria real.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot y `lerobot-train` para entrenamiento). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible. El dataset de entrenamiento se grabó a 30 FPS, pero no se publican métricas de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia metodológica, ACT se describe en el paper arXiv:2304.13705, pero no se incluyen resultados de otros modelos para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rdteteam/orlando_test_bags_v3_policy | 51.685.006 | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento mínimo: la configuración registrada es de 1 paso con batch size 8, por lo que la política no ha aprendido de forma significativa y no debe esperarse un comportamiento funcional.
- Dataset muy reducido: un único episodio de 1227 fotogramas y una sola tarea ("default"), lo que impide generalización a otras tareas, objetos o posiciones.
- Sin evaluación: no hay resultados de éxito en robot real ni en simulación.
- Dependencia estricta de la configuración: el modelo espera exactamente las claves `observation.images.cam_gripper` y `observation.images.cam_armor` con resolución 480x848 y un estado de 14 dimensiones; cualquier discrepancia en nombres, índices o resolución provocará fallos.
- Especificidad de hardware: está asociado al robot `bi_widowxai_follower_robot`; no se documenta compatibilidad con otros robots.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erráticas o inseguras dado el entrenamiento insuficiente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y con el aviso habitual de responsabilidad del usuario.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rdteteam/orlando_test_bags_v3_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/rdteteam/converted_test_bags_v3
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rdteteam/converted_test_bags_v3
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
