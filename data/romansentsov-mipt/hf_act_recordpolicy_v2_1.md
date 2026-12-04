# RomanSentsov-MIPT/hf_act_recordpolicy_v2_1

## Resumen

`hf_act_recordpolicy_v2_1` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. La desarrolla RomanSentsov-MIPT y se distribuye a través de Hugging Face Hub con el formato y la librería de LeRobot. No es un modelo de lenguaje: es un controlador visuomotor que, a partir de observaciones del robot (estado articular de 29 dimensiones y tres cámaras RGB de 480×640), predice directamente las acciones articulares del robot en lugar de generar texto.

El modelo resuelve el problema de control robótico por imitación: aprende de datos teleoperados y predice "chunks" de acciones cortas, lo que reduce el error de acumulación y mejora la estabilidad frente a políticas paso a paso. Está entrenado específicamente para el robot Unitree G1 de 29 grados de libertad con manos Inspire y tres cámaras (cabeza, muñeca derecha y muñeca izquierda), sobre un dataset de 56 episodios y 67.106 fotogramas a 30 FPS.

Es relevante por su carácter de ejemplo reproducible de extremo a extremo con LeRobot 0.7.1: incluye configuración de entrenamiento completa (100.000 pasos, batch 8, AdamW, lr 1e-5) y comandos de despliegue. Su tamaño es reducido (51,7 millones de parámetros, 0,2 GB), lo que permite inferencia en tiempo real en hardware modesto, aunque su aplicabilidad está limitada al robot y a la tarea concretos con los que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual |
| Parámetros totales | 51.715.741 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de observaciones por fotograma) |
| Tipos de cuantización | no disponible (pesos en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no aplica; modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | Unitree_G1_29DoF_Inspire_Waist_3Cams |
| Cámaras | cam_head, cam_right_wrist, cam_left_wrist (3×480×640 RGB) |
| Entrada de estado | observation.state, shape (29,) |
| Salida de acción | action, shape (29,) |
| Dataset de entrenamiento | RomanSentsov-MIPT/2_sku_box_25ep_v2_1 (56 episodios, 67.106 fotogramas, 30 FPS) |
| Librería | lerobot 0.7.1 |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las tres imágenes de 480×640) con un transformer que predice secuencias de acciones (chunks) en lugar de una sola acción por paso. Esta predicción por chunks, junto con el mecanismo de temporal ensembling descrito en el paper, mitiga el error de compounding y suaviza el control. La política mapea el estado articular de 29 dimensiones y las tres vistas de cámara a un vector de acción de 29 dimensiones a 30 Hz.

El entrenamiento se realizó con LeRobot 0.7.1 durante 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `2_sku_box_25ep_v2_1` con 56 episodios y 67.106 fotogramas teleoperados para la tarea "record demonstration". No se documenta composición del dataset más allá de esas cifras, ni si hubo aumento de datos, RLHF/DPO (no aplica en imitación) u otras innovaciones adicionales a las del método ACT original.

## Capacidades

- Control visuomotor por imitación: predice acciones articulares de 29 dimensiones a partir de estado y tres cámaras.
- Predicción por chunks de acciones, con suavizado temporal del control.
- Fusión multimodal de tres vistas (cabeza y dos muñecas) con el estado propioceptivo.
- Ejecución en bucle cerrado a 30 FPS sobre el robot Unitree G1 configurado.
- Entrenamiento y despliegue integrados en el ecosistema LeRobot (CLI `lerobot-train` y `lerobot-rollout`).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No tiene capacidades de visión general (captioning, VQA); las cámaras son solo entrada de control.

## Casos de uso

- Manipulación de cajas SKU en almacén: la política está entrenada para la tarea "record demonstration" sobre el dataset de cajas de 2 SKU; se usaría para reproducir la secuencia de recogida y colocación en el robot Unitree G1 con las tres cámaras configuradas.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, ajustar hiperparámetros o evaluar el efecto del número de episodios (56 en este caso).
- Prototipado rápido de políticas con LeRobot: el repo incluye comandos `lerobot-rollout` y `lerobot-train` listos para ejecutar, lo que acelera la puesta en marcha de un pipeline de imitación de extremo a extremo.
- Reentrenamiento con datos propios: al ser un checkpoint ACT estándar, puede usarse como inicialización o punto de partida para fine-tuning con nuevos datasets teleoperados del mismo robot.
- Docencia y demostraciones de robótica: su tamaño reducido (51,7 M de parámetros, 0,2 GB) permite desplegarlo en laboratorios con GPUs de gama media para clases prácticas de control por imitación.
- Validación de hardware y calibración: útil para verificar la integración de las tres cámaras y del estado de 29 DoF antes de entrenar políticas más complejas.
- Benchmark interno de latencia: al ejecutarse a 30 FPS, permite medir el coste de inferencia de ACT en el robot objetivo y comparar con alternativas como Diffusion Policy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 51,7 M de parámetros y las tres imágenes de 480×640; en la práctica el cuello de botella es el preprocesado visual y el ancho de banda de las cámaras.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para entrenamiento con batch 8 y 100.000 pasos se recomienda una RTX 4090, A100 o H100 para reducir tiempos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con CUDA.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=RomanSentsov-MIPT/hf_act_recordpolicy_v2_1`), PyTorch nativo; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput: el modelo está pensado para control a 30 FPS; no se publican cifras medidas de latencia ni throughput. La ejecución requiere conexión al robot vía puerto serie/USB y tres cámaras OpenCV a 640×480 y 30 FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf_act_recordpolicy_v2_1 (este) | ACT (LeRobot) | 51,7 M | Estado 29D + 3 cámaras | no disponible | Hugging Face Hub |
| ACT original (paper 2304.13705) | ACT | no disponible | Estado + cámaras | código de referencia | Repo del paper |
| Diffusion Policy | Política por difusión | no disponible | Estado + cámaras | no disponible en la información | Repos públicos |
| VQ-BeT | Política discreta | no disponible | Estado + cámaras | no disponible en la información | Repos públicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a categoría, modalidad de entrada y disponibilidad.

## Limitaciones y advertencias

- Evaluación inexistente: la model card no reporta resultados en robot real, por lo que no hay evidencia pública de tasa de éxito.
- Especialización estrecha: entrenada solo para el robot Unitree G1 de 29 DoF con manos Inspire y tres cámaras concretas; no transferirá a otro hardware sin reentrenamiento.
- Tarea única: el dataset corresponde a "record demonstration" sobre cajas de 2 SKU; el comportamiento fuera de esa distribución (nuevos objetos, posiciones o iluminación) es incierto.
- Dataset pequeño: 56 episodios y 67.106 fotogramas pueden ser insuficientes para generalizar; riesgo de sobreajuste a las trayectorias teleoperadas.
- Sin licencia declarada: no se especifica licencia, lo que impide conocer las condiciones de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin información de sesgos ni de robustez: no se documentan análisis de fallos, seguridad física ni protocolos de parada de emergencia.
- Dependencia de LeRobot 0.7.1: cambios de versión en la librería pueden romper la compatibilidad de carga o de las claves de observación.
- No apto para tareas de lenguaje, visión general o agentes conversacionales; cualquier uso en esos dominios está fuera de su diseño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RomanSentsov-MIPT/hf_act_recordpolicy_v2_1
- Dataset de entrenamiento: https://huggingface.co/datasets/RomanSentsov-MIPT/2_sku_box_25ep_v2_1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=RomanSentsov-MIPT/2_sku_box_25ep_v2_1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
