# Noir218/act_so101_task2_20k

## Resumen

`Noir218/act_so101_task2_20k` es una política de imitación basada en ACT (Action Chunking with Transformers) para un robot manipulador tipo SO-101 (`so_follower`). El modelo ha sido entrenado con LeRobot, la librería de robótica de Hugging Face, y predice secuencias cortas de acciones a partir de observaciones de estado articular (6 dimensiones) y una única cámara frontal de 480x640 píxeles. El objetivo concreto de la tarea es "Pick up the block and place it in the box".

El modelo tiene 51,6 millones de parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB. Ha sido entrenado durante 20.000 pasos sobre 50 episodios (28.276 frames) a 30 FPS, lo que corresponde a unos 15,7 minutos de demostraciones teleoperadas. Es relevante porque ejemplifica el flujo de trabajo de imitación de extremo a extremo en robótica de bajo coste: grabar demostraciones con un brazo SO-101, entrenar con LeRobot y desplegar la política directamente sobre el hardware.

No es un modelo de lenguaje ni un modelo multimodal generalista: es una política robótica especializada en una única tarea, sin licencia especificada y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación, ventana de observación fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada: estado | `observation.state`, shape (6,) |
| Entrada: visión | `observation.images.front`, shape (3, 480, 640) |
| Salida: acción | `action`, shape (6,) |
| Tipo de robot | `so_follower` |
| Cámaras | `front` |
| Librería | lerobot (versión 0.7.1 durante el entrenamiento) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice "chunks" de acciones de varios pasos en lugar de una única acción por paso. La arquitectura combina un codificador visual (típicamente ResNet) con un transformer que fusiona las características de la imagen y del estado articular para generar una secuencia de acciones futuras. Esta formulación reduce el problema de acumulación de errores típico de las políticas paso a paso y suele mejorar las tasas de éxito en tareas de manipulación.

El entrenamiento se realizó con 20.000 pasos, tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000. Los datos provienen del dataset `Noir218/so101_task2`, con 50 episodios, 28.276 frames a 30 FPS y la tarea "Pick up the block and place it in the box". No se especifica el número de tokens (no aplica), la composición del dataset ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Generación de acciones de manipulación para un brazo SO-101 (`so_follower`) a partir de estado articular de 6 dimensiones y una imagen frontal.
- Predicción de chunks de acción (varias acciones por inferencia), lo que reduce el jitter y la acumulación de error.
- Ejecución de una única tarea entrenada: coger un bloque y colocarlo en una caja.
- Entrada visual a resolución 480x640 con una sola cámara.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.
- No procesa audio ni texto.

## Casos de uso

- Recogida y colocación en línea de montaje de bajo coste: el modelo ejecuta la tarea "Pick up the block and place it in the box" sobre un SO-101; es adecuado porque la política está entrenada específicamente para esa secuencia y el hardware objetivo coincide con el robot declarado.
- Banco de pruebas para aprendizaje por imitación: sirve como referencia reproducible para comparar configuraciones de ACT (número de pasos, tamaño de lote, resolución de cámara) usando el mismo dataset de 50 episodios.
- Prototipado de flujos LeRobot: permite validar el pipeline `lerobot-rollout` y `lerobot-train` con un checkpoint ya entrenado antes de invertir tiempo en grabar datos propios.
- Demostraciones educativas de robótica: el modelo ilustra el ciclo completo teleoperación-grabación-entrenamiento-despliegue con un coste de cómputo reducido (51,6 M de parámetros, 0,2 GB).
- Automatización de tareas de pick-and-place en laboratorio: con la cámara frontal y el estado articular como únicas entradas, puede integrarse en experimentos que requieran una política de imitación de referencia.
- Evaluación de robustez frente a variaciones de iluminación y posición de objetos: al ser una política pequeña y entrenada con 50 episodios, es un caso útil para medir cómo degrada el rendimiento fuera de la distribución de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó con `--policy.device=cuda`, por lo que se asume una GPU NVIDIA, pero no se indica el modelo.
- Cabe en GPU consumer: sí, por tamaño de parámetros (51,6 M), aunque no se detalla el modelo mínimo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Noir218/act_so101_task2_20k`), sobre robot `so_follower` con cámara OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información de la búsqueda.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Entrenada para una única tarea ("Pick up the block and place it in the box") y un único tipo de robot (`so_follower`); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Dataset pequeño (50 episodios, 28.276 frames): alta probabilidad de sobreajuste a las posiciones, iluminación y objetos vistos durante el entrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Depende de una sola cámara frontal a 480x640; cambios en la configuración de cámara o en la resolución pueden degradar el rendimiento.
- Requiere que los nombres de cámara en `lerobot-rollout` coincidan con las claves de observación del entrenamiento (`observation.images.front`).
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni tareas multimodales generales.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento, con posibles daños físicos en el robot o en el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noir218/act_so101_task2_20k
- Dataset de entrenamiento: https://huggingface.co/datasets/Noir218/so101_task2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Noir218/so101_task2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
