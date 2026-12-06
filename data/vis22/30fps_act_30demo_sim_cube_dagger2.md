# vis22/30fps_act_30demo_sim_cube_dagger2

## Resumen

El modelo `30fps_act_30demo_sim_cube_dagger2`, publicado por el usuario vis22, es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador robótico que aprende a partir de datos de teleoperación y predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación.

La política está especializada en una única tarea simulada: "pick the cube and place it in the bin" sobre un robot de tipo `piper_mujoco`. Consume el estado articular de 7 dimensiones y dos cámaras RGB de 480x640 (global y de pinza), y produce un vector de acción de 7 dimensiones a 30 FPS. El entrenamiento se realizó sobre 100 episodios y 31.366 fotogramas del dataset `vis22/daggeract2_30fps_30demo_sim_cube_act`, con 20.000 pasos y un tamaño de lote de 8.

Su relevancia es acotada: se trata de un artefacto de experimentación (cero descargas y cero likes en el momento de redactar esta ficha), útil como referencia de un pipeline completo de LeRobot con ACT y como punto de partida para reproducir entrenamientos de imitación sobre el simulador Piper. No debe confundirse con un modelo fundacional de robótica de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo robótico, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las imágenes de `cam_global` y `cam_gripper` a 480x640) con un transformer que predice chunks de acciones de longitud fija, en lugar de una única acción por paso. Esta formulación, descrita en el paper arXiv:2304.13705, mitiga el problema de la acumulación de errores en políticas de imitación y permite un control más suave. La entrada de estado es un vector de 7 dimensiones y la salida de acción también es de 7 dimensiones, coherente con un robot de 6 grados de libertad más pinza.

El entrenamiento se realizó con LeRobot 0.6.1 durante 20.000 pasos, con batch de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. El dataset contiene 100 episodios y 31.366 fotogramas a 30 FPS, recolectados mediante teleoperación (el nombre "dagger2" sugiere una segunda iteración de recolección tipo DAgger, aunque la model card no lo confirma explícitamente). No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; es aprendizaje supervisado puro sobre demostraciones.

## Capacidades

- Control robótico de manipulación: predice acciones de 7 dimensiones (posición/orientación y pinza) a partir de estado y dos vistas de cámara.
- Ejecución de una tarea concreta: "pick the cube and place it in the bin" en el simulador `piper_mujoco`.
- Percepción visual multimodal: procesa simultáneamente una cámara global y una cámara de pinza a 480x640 y 30 FPS.
- Generación de chunks de acción: emite secuencias cortas de acciones, lo que aporta suavidad y robustez frente a errores acumulados.
- Integración con el ecosistema LeRobot: compatible con los comandos `lerobot-rollout`, `lerobot-train` y el resto de utilidades del framework.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, generación de texto ni capacidades multilingües.

## Casos de uso

- Reproducción de un pipeline de imitación en simulación: sirve como referencia completa (dataset, configuración de entrenamiento y pesos) para validar que un entorno LeRobot con robot `piper_mujoco` funciona de extremo a extremo antes de escalar a tareas propias.
- Punto de partida para fine-tuning: al ser una política ACT ya entrenada sobre la tarea del cubo, se puede reutilizar como inicialización y ajustar con un dataset reducido para variantes de la misma tarea (posiciones distintas del cubo o del contenedor).
- Docencia y formación en robótica de imitación: permite a estudiantes ejecutar `lerobot-rollout` y observar en tiempo real cómo una política ACT traduce observaciones visuales en acciones, sin necesidad de entrenar desde cero.
- Benchmark interno de infraestructura: con 51,7 millones de parámetros y un repo de 0,2 GB, es un candidato ligero para medir latencia de inferencia, throughput de cámaras y estabilidad del bucle de control en distintas GPUs.
- Pruebas de integración de hardware simulado: útil para verificar la configuración de cámaras (índices, resolución, FPS) y del puerto del robot antes de desplegar políticas más costosas.
- Generación de datos sintéticos complementarios: ejecutando la política en el simulador se pueden recolectar trayectorias adicionales que alimenten un nuevo ciclo de entrenamiento tipo DAgger.
- Comparación de métodos de imitación: sirve como línea base ACT frente a otras políticas (diffusion policy, VLA) sobre la misma tarea y el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de éxito vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 51,7 millones de parámetros en safetensors (aproximadamente 200 MB en FP32), la política cabe holgadamente en cualquier GPU consumer; se estima un uso inferior a 2 GB incluyendo buffers de las dos cámaras a 480x640.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite ejecutar el bucle de control a 30 FPS sin problemas. Para entrenamiento, una RTX 4090 o A100 acelera los 20.000 pasos, aunque el modelo es lo bastante pequeño para entrenar en GPUs consumer.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y CUDA; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño apunta a control a 30 FPS, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube_dagger2 | 51,7 M | Estado 7D + 2 cámaras 480x640 | Pick and place en simulador Piper | apache-2.0 | Hugging Face (0 descargas) |
| Políticas ACT genéricas de LeRobot | variable (típicamente 50-80 M) | Estado + cámaras según robot | Manipulación diversa | apache-2.0 | Hugging Face Hub |
| Diffusion Policy (referencia del mismo ecosistema) | variable | Estado + cámaras | Manipulación diversa | según implementación | Repos de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, entradas y licencia.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea "pick the cube and place it in the bin" en el robot `piper_mujoco`; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real, por lo que se desconoce su robustez fuera del dataset de entrenamiento.
- Riesgo de sobreajuste al dataset: con 100 episodios y 31.366 fotogramas, la diversidad de posiciones, iluminación y distractores es limitada; es probable que falle ante variaciones no vistas.
- Dependencia del simulador: el robot `piper_mujoco` indica entrenamiento en simulación; el gap sim-to-real no está caracterizado.
- Sin capacidades de lenguaje: no procesa texto ni instrucciones en lenguaje natural; la tarea está fijada en el prompt de entrenamiento.
- Sesgos: no aplica en el sentido de sesgos lingüísticos, pero sí puede heredar sesgos de las demostraciones del teleoperador (estilos de agarre, trayectorias concretas).
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene citar el paper de ACT y LeRobot según indica la model card.
- Madurez: cero descargas y cero likes en el momento de la ficha; es un artefacto de experimentación, no un modelo validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube_dagger2
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/daggeract2_30fps_30demo_sim_cube_act
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/daggeract2_30fps_30demo_sim_cube_act
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
