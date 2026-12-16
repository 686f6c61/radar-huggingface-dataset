# YoyoWu/diffusion_cup_v2_160k

## Resumen

`YoyoWu/diffusion_cup_v2_160k` es una política de control visuomotor basada en Diffusion Policy, publicada en el Hub de Hugging Face por el usuario YoyoWu y entrenada con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un checkpoint de robótica que, a partir de observaciones visuales y del estado del robot, genera trayectorias de acción multimodales y suaves para tareas de manipulación con contacto intenso, en este caso apilado de vasos (dataset `YoyoWu/cup_stacking_v2`).

El modelo emplea el formalismo de Diffusion Policy (paper arXiv:2303.04137), que trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una única acción, muestrea una secuencia de acciones de varios pasos, lo que mejora la robustez ante la multimodalidad de las demostraciones y los contactos físicos. El sufijo `160k` del identificador sugiere 160 000 pasos o iteraciones de entrenamiento, aunque este dato no está confirmado en la información disponible.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot, con licencia Apache 2.0 y pesos en safetensors, útil para desarrolladores que quieran evaluar o replicar pipelines de aprendizaje por imitación en robots tipo SO-100. Con 0 descargas y 0 likes, es un artefacto de investigación personal sin validación comunitaria publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementada en LeRobot |
| Parametros totales | 266.802.560 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones por paso de control) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | YoyoWu/cup_stacking_v2 |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema Diffusion Policy descrito en arXiv:2303.04137: un proceso de difusión condicionado por observaciones (imágenes de cámara y estado del robot) que genera secuencias de acciones de horizonte fijo. Este enfoque sustituye la regresión directa de acciones por un muestreo iterativo, lo que permite representar distribuciones multimodales de comportamiento y produce trayectorias más suaves, algo especialmente relevante en tareas de manipulación con contacto como el apilado de vasos.

El entrenamiento se realizó con LeRobot sobre el dataset `YoyoWu/cup_stacking_v2`, mediante aprendizaje por imitación a partir de demostraciones. No se dispone de información sobre el número exacto de episodios, la composición del dataset, el número de tokens o pasos de entrenamiento, ni sobre el uso de técnicas de refinamiento como RLHF o DPO (no aplicables en este dominio). Tampoco se detalla la configuración de la red de difusión (número de pasos de denoising, backbone visual, horizonte de predicción) ni el robot objetivo, aunque la documentación de LeRobot menciona el robot `so100_follower` en el ejemplo de evaluación.

## Capacidades

- Generación de trayectorias de acción multimodales y suaves para control visuomotor.
- Manipulación robótica con contacto intenso (tarea de apilado de vasos).
- Aprendizaje por imitación a partir de demostraciones (behavior cloning con difusión).
- Inferencia integrada en el ecosistema LeRobot (`lerobot-record`, `--policy.path`).
- Evaluación reproducible mediante episodios registrados con prefijo `eval_`.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es exclusivamente una política de control.

## Casos de uso

- Apilado de vasos en robot SO-100: el modelo se carga con `lerobot-record --robot.type=so100_follower --policy.path=YoyoWu/diffusion_cup_v2_160k` y ejecuta la política sobre el entorno real para evaluar la tarea de apilado.
- Replicación de experimentos de Diffusion Policy: sirve como checkpoint de referencia para comparar curvas de entrenamiento y calidad de trayectorias frente a otras políticas de LeRobot (ACT, etc.).
- Base para fine-tuning en tareas de manipulación similares: al estar en safetensors y con licencia Apache 2.0, puede reentrenarse con `lerobot-train` sobre datasets propios de apilado o ensamblaje.
- Evaluación de pipelines de aprendizaje por imitación: permite validar el flujo completo de LeRobot (dataset, entrenamiento, evaluación) en un caso concreto y reproducible.
- Investigación en control con contacto: la naturaleza generativa del modelo lo hace adecuado para estudiar robustez ante contactos y multimodalidad de demostraciones.
- Integración en bancos de pruebas de robótica: puede incorporarse como política de referencia en entornos simulados o reales para medir tasas de éxito en tareas de pick-and-place.
- Docencia y formación: ejemplo didáctico de cómo se publica y evalúa una política de difusión en el Hub con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 266,8 M de parámetros en safetensors (repo de 1,1 GB), la inferencia en fp32 requeriría del orden de 1-2 GB de VRAM, pero es una estimación no confirmada.
- GPU recomendadas: no disponible; el ejemplo de LeRobot usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Cabe en GPU consumer: previsiblemente sí (cualquier GPU con al menos 4 GB de VRAM), aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v2_160k | Diffusion Policy (LeRobot) | 266,8 M | No aplica | Apache 2.0 | Hub HF |
| Políticas ACT de LeRobot | ACT (behavior cloning) | No disponible | No aplica | Apache 2.0 (segun LeRobot) | Hub HF / libreria |
| Diffusion Policy original (arXiv:2303.04137) | Diffusion Policy | No disponible | No aplica | No disponible | Paper / codigo de referencia |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de robótica, no de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para tareas de texto.
- Entrenado sobre un dataset específico (`cup_stacking_v2`); su generalización a otras tareas, objetos o robots no está documentada.
- Sin descargas ni likes publicados: no hay evidencia comunitaria de funcionamiento en producción.
- Riesgo de sobreajuste al entorno de entrenamiento (iluminación, cámara, robot concretos); no se documentan condiciones de evaluación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se especifican sesgos, límites de contexto ni restricciones idiomáticas porque no aplican a este tipo de modelo.
- El sufijo `160k` no está explicado en la model card; no debe asumirse que corresponda a pasos de entrenamiento sin confirmación.

## Enlaces

- Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v2_160k
- Dataset: https://huggingface.co/datasets/YoyoWu/cup_stacking_v2
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
