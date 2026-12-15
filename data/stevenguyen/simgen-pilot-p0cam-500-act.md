# SteveNguyen/simgen-pilot-p0cam-500-act

## Resumen

`SteveNguyen/simgen-pilot-p0cam-500-act` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real.

La política está especializada en una única tarea: "put the red cube in the green box", sobre un robot de tipo `grabette` con una cámara (`cam0`). Consume una imagen de observación de 3×486×648 píxeles y un vector de estado de 2 dimensiones, y produce una acción de 8 dimensiones. El entrenamiento se realizó sobre 500 episodios y 146.125 fotogramas a 30 FPS, durante 80.000 pasos con un batch size de 16.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible que ilustra el flujo completo de LeRobot (grabación de datos, entrenamiento y despliegue en robot). La licencia Apache 2.0 facilita su reutilización y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), política de aprendizaje por imitación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual-motor, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso de tiempo, predice un fragmento de acciones futuras. Esto reduce el error de composición acumulado típico de las políticas paso a paso y suele mejorar las tasas de éxito en tareas de manipulación. La política combina un codificador visual con un transformer que modela la secuencia de observaciones y acciones, y se entrena a partir de datos de teleoperación.

En este caso concreto, el entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `SteveNguyen/simgen-pilot-p0cam-500-act`: 500 episodios, 146.125 fotogramas a 30 FPS, tarea única "put the red cube in the green box". La configuración fue de 80.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el número de tokens, la composición del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Control robótico por imitación para la tarea "put the red cube in the green box" sobre robot `grabette`.
- Entrada visual única (`observation.images.cam0`, 3×486×648) más estado proprioceptivo de 2 dimensiones.
- Salida de acciones de 8 dimensiones, predichas en fragmentos (action chunking) en lugar de paso a paso.
- Ejecución en bucle con `lerobot-rollout` a 30 FPS.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades multilingües.
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- **Reproducción de la tarea de manipulación en simulación o robot real**: el modelo ejecuta la política entrenada sobre el robot `grabette` mediante `lerobot-rollout`, reproduciendo la tarea de colocar el cubo rojo en la caja verde a 30 FPS.
- **Punto de partida para reentrenamiento con datos propios**: sirve como referencia de configuración (80.000 pasos, batch 16, lr 1e-05) para entrenar políticas ACT con `lerobot-train` sobre nuevos datasets.
- **Validación del pipeline de LeRobot**: útil para comprobar la instalación, la calibración de hardware y el flujo de grabación de datos antes de abordar tareas más complejas.
- **Estudio académico de action chunking**: permite analizar empíricamente el efecto de predecir fragmentos de acciones frente a pasos individuales en una tarea controlada.
- **Benchmark interno de infraestructura de inferencia robótica**: al ser un modelo pequeño y de una sola tarea, sirve para medir latencia y throughput del despliegue en GPU consumer antes de escalar a políticas mayores.
- **Base para experimentos de aumento de datos**: con 500 episodios y 146.125 fotogramas etiquetados, es un dataset manejable para probar técnicas de aumento o de destilación sobre políticas ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El tamaño del repositorio es de 5,0 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- **GPU recomendadas**: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica soporte CUDA, pero no se especifican modelos de GPU concretos.
- **Cabe en GPU consumer**: no disponible.
- **Opciones de despliegue**: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- **Latencia y throughput estimados**: no disponible. La frecuencia de los datos de entrenamiento es de 30 FPS, pero no se reporta la latencia de inferencia en hardware concreto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de la misma categoría (ACT u otras políticas de imitación de LeRobot) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- **Tarea única**: la política está entrenada exclusivamente para "put the red cube in the green box"; no generaliza a otras tareas sin reentrenamiento.
- **Hardware específico**: depende del robot `grabette` y de una cámara `cam0` con resolución 3×486×648; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- **Sin evaluación publicada**: no hay tasas de éxito reportadas, por lo que no se puede garantizar su rendimiento en producción.
- **Riesgo de alucinación motora**: como toda política de imitación, puede producir acciones fuera de distribución ante posiciones de objetos, iluminación o distractores no vistos en entrenamiento.
- **Sesgos**: no documentados; el dataset proviene de teleoperación de un único operador y un único entorno, lo que limita la diversidad.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero sin garantías ni soporte del autor.
- **Sin capacidades lingüísticas ni de razonamiento**: no debe emplearse fuera del ámbito de control robótico.
- **Recuento de parámetros sin verificar**: no se deben inferir requisitos de memoria a partir del tamaño del repositorio (5,0 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-p0cam-500-act
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-p0cam-500-act
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-p0cam-500-act
