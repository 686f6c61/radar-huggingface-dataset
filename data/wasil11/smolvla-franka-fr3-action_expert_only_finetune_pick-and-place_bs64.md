# wasil11/smolvla-franka-fr3-action_expert_only_finetune_pick-and-place_bs64

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta corresponde a un fine-tuning del modelo base `lerobot/smolvla_base` realizado por el usuario wasil11 para una tarea específica de pick-and-place sobre un robot simulado Franka FR3 en Unity3D.

El modelo consume tres cámaras (dos de 256x256 y una de 480x640) junto con el estado de las articulaciones (vector de 6 dimensiones) y produce un vector de acción de 8 dimensiones que controla el efector del robot. Con aproximadamente 450 millones de parámetros, está pensado para ejecutarse en hardware de consumo, lo que lo sitúa en la categoría de políticas de imitación ligeras frente a alternativas como OpenVLA o π0.

Este checkpoint es un ejemplo de fine-tuning especializado: ha sido entrenado con 306 episodios (45.922 fotogramas a 15 FPS) de una simulación de recogida de una pelota roja y colocación en una plataforma verde. Es relevante como referencia práctica de cómo adaptar SmolVLA a una tarea concreta con un dataset pequeño y un entrenamiento de 10.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA; combina un codificador visual, un modelo de lenguaje compacto y un experto de acciones (action expert) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en ingles en el dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que sigue el paradigma VLA: procesa observaciones multimodales (imágenes de varias cámaras y estado propioceptivo del robot) junto con una instrucción textual de tarea, y genera acciones motoras de forma autorregresiva o por difusión según la variante. La arquitectura se apoya en un backbone de lenguaje-visión compacto y un "action expert" que transforma las representaciones internas en comandos de control de bajo nivel. El modelo base `lerobot/smolvla_base` fue preentrenado por Hugging Face y descrito en el paper arXiv:2506.01844.

Este checkpoint concreto se ha fine-tuneado sobre el dataset `wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place` (306 episodios, 45.922 fotogramas, 15 FPS). La configuración de entrenamiento reportada es: 10.000 pasos, batch size 64, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.1. El nombre del repositorio indica que se ha aplicado un fine-tuning "action expert only", es decir, se congelan las partes de visión-lenguaje y solo se entrena el módulo experto de acciones, lo que reduce coste computacional y preserva las representaciones preentrenadas. No se documentan detalles sobre RLHF, DPO ni composición exacta del corpus de preentrenamiento en la información disponible.

## Capacidades

- Control robótico de manipulación: genera acciones de 8 dimensiones para un robot Franka FR3 a partir de observaciones visuales y estado articular.
- Percepción visual multi-cámara: procesa tres vistas simultáneas (dos cámaras de muñeca/escena a 256x256 y una cámara adicional a 480x640).
- Seguimiento de instrucciones en lenguaje natural: ejecuta la tarea descrita textualmente ("pick up the red ball and place it on the green platform").
- Política de imitación entrenada por comportamiento clonado sobre demostraciones teleoperadas.
- Despliegue en hardware de consumo: el tamaño del modelo (450M parámetros) permite inferencia en GPU de gama media.
- Integración con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train` para evaluación y reentrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso ni razonamiento simbólico; es un modelo puramente reactivo de control motor.

## Casos de uso

- Automatización de pick-and-place en simulación: el modelo ejecuta la tarea de recoger una pelota y colocarla en una plataforma, sirviendo como base para prototipos de manipulación en entornos Unity3D antes de transferir a robots reales.
- Generación de datos sintéticos de manipulación: al ejecutarse en simulación, puede generar trayectorias y episodios adicionales para aumentar datasets de entrenamiento de otras políticas.
- Benchmark de fine-tuning de VLA: al ser un checkpoint especializado con configuración reproducible (10.000 pasos, batch 64), sirve para comparar estrategias de adaptación (full fine-tuning vs. action-expert-only) en tareas concretas.
- Educación e investigación en robótica: permite a estudiantes e investigadores experimentar con políticas VLA sin necesidad de hardware caro, usando el simulador Franka FR3.
- Pruebas de robustez visual: al depender de tres cámaras, permite evaluar cómo afectan cambios de iluminación, oclusión o posición de cámara al éxito de la política.
- Base para transferencia sim-to-real: el checkpoint puede servir como inicialización para fine-tuning sobre datos de un Franka FR3 físico, reduciendo el número de demostraciones reales necesarias.
- Integración en pipelines LeRobot: se puede desplegar con `lerobot-rollout` y monitorizar con las herramientas de visualización de datasets del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M parámetros en fp32 los pesos ocupan aproximadamente 1,8 GB, y en fp16 unos 0,9 GB, a lo que hay que sumar activaciones y buffers de las tres cámaras.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060/4060 con 8 GB o superior debería ser suficiente para inferencia en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch/CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas VLA de este tipo).
- Latencia y throughput: no disponibles. El dataset se grabó a 15 FPS, lo que sugiere que la política debe operar al menos a esa frecuencia para control fluido, pero no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA (este checkpoint) | 450M | no disponible | Pick-and-place Franka FR3 (sim) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista base | Apache 2.0 | Hugging Face |
| OpenVLA | ~7B | no disponible | Manipulacion robotica general | no disponible en la informacion | Hugging Face |
| π0 (pi-zero) | no disponible | no disponible | Control robotico generalista | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a tamaño y licencia.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ha sido entrenado para una tarea concreta ("pick up the red ball and place it on the green platform") en un entorno simulado; no generaliza a otras tareas ni objetos sin reentrenamiento.
- Dominio simulado: entrenado en Unity3D con un Franka FR3 virtual; el rendimiento en un robot físico no está validado y requeriría transferencia sim-to-real.
- Sin evaluación publicada: no hay tasas de éxito ni métricas de robustez, por lo que se desconoce su fiabilidad real incluso en el entorno de entrenamiento.
- Dependencia de configuración de cámaras: espera exactamente tres cámaras con nombres y resoluciones específicas (`image`, `wrist_image`, `empty_camera_0`); un montaje distinto degradará el rendimiento.
- Dataset pequeño: 306 episodios y 45.922 fotogramas es un volumen modesto; puede sufrir sobreajuste a posiciones, iluminación y apariencia concretas de la simulación.
- Idiomas: las instrucciones de tarea están en inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- Riesgo de alucinación motora: como política de imitación, puede generar acciones fuera de distribución ante observaciones novedosas, con riesgo de colisiones o movimientos erráticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasil11/smolvla-franka-fr3-action_expert_only_finetune_pick-and-place_bs64
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place
