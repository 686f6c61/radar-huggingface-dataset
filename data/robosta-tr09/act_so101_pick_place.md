# robosta-tr09/act_so101_pick_place

## Resumen

`act_so101_pick_place` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente por Zhao et al. (2023) y reimplementado en la librería LeRobot de Hugging Face. El modelo ha sido entrenado por el usuario robosta-tr09 para una tarea concreta de manipulación con el robot SO-101 (variante del SO-100): recoger un vial y colocarlo en una gradilla. No se trata de un modelo de lenguaje, sino de un controlador visomotor que mapea observaciones (estado articular de 6 dimensiones y dos cámaras RGB de 480x640) a acciones de 6 dimensiones.

El modelo tiene 51.668.614 parámetros y se distribuye en formato safetensors dentro de un repositorio de 0,2 GB. Su relevancia es práctica: demuestra el flujo completo de LeRobot para entrenar políticas de imitación con muy pocos datos (10 episodios, 5042 fotogramas a 30 FPS) y desplegarlas en hardware de bajo coste. Es un ejemplo típico de política de un solo task, no un modelo generalista.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio. No hay resultados de evaluación publicados, ni licencia declarada, ni información sobre idiomas (no aplica en el sentido habitual, ya que no procesa texto libre).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política, no por tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica como cadena de texto fija) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (secuencias cortas de comandos) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador de visión (procesa las dos cámaras, `front` y `wrist`, a 480x640) con un transformer que atiende conjuntamente a las observaciones visuales, el estado articular (`observation.state`, 6 dimensiones) y las acciones previas, emitiendo un chunk de acciones de 6 dimensiones. El modelo se entrenó con el dataset `robosta-tr09/so101_pick_place`: 10 episodios, 5042 fotogramas a 30 FPS, una única tarea ("Pick up the vial and place it in the rack").

La configuración de entrenamiento documentada es: 2000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000, LeRobot 0.7.0. No se especifica el número de tokens de entrenamiento (no aplica), ni si hubo RLHF/DPO (no es el paradigma de ACT), ni innovaciones adicionales más allá del propio chunking de acciones. El robot objetivo es `so_follower`, con dos cámaras configuradas como `front` y `wrist`.

## Capacidades

- Control visomotor para una tarea de manipulación concreta: recoger un vial y colocarlo en una gradilla.
- Predicción de chunks de acciones de 6 dimensiones a partir de estado articular y dos imágenes RGB.
- Aprendizaje por imitación a partir de datos de teleoperación (no requiere recompensa explícita).
- Ejecución en bucle cerrado mediante `lerobot-rollout` con `--strategy.type=base`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües en el sentido de modelos de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recoger un vial y depositarlo en una gradilla, adecuado para entornos controlados con el robot SO-101 y las dos cámaras especificadas.
- Prototipado rápido de políticas de imitación: sirve como referencia para validar el pipeline de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Docencia e investigación en aprendizaje por imitación: permite reproducir el flujo completo con 10 episodios y 2000 pasos de entrenamiento, útil para comparar variantes de ACT.
- Benchmark interno de hardware de bajo coste: al ser una política pequeña (51,7 M de parámetros), se puede ejecutar en GPUs de consumo para medir latencia y throughput en el robot real.
- Base para fine-tuning en tareas similares: al estar entrenada para una tarea de manipulación con dos cámaras, puede servir de inicialización para variantes con objetos o posiciones distintas.
- Validación de calibración de cámaras y robot: el rollout exige que los nombres de cámara coincidan con las claves de observación (`front`, `wrist`), por lo que es útil para depurar la configuración hardware.
- Demostración de despliegue con `lerobot-rollout`: útil para verificar la integración de la política con el robot `so_follower` y el puerto serie correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (51,7 M de parámetros) es previsible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repositorio (0,2 GB) sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con `--strategy.type=base`; entrenamiento con `lerobot-train`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponibles. La model card no reporta FPS de inferencia ni tiempos de respuesta; solo se conoce la tasa de grabación del dataset (30 FPS).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas de imitación (por ejemplo, Diffusion Policy, VQ-BeT u otras variantes de ACT) ni datos de rendimiento que permitan una comparación rigurosa. Se puede señalar que ACT es el método de referencia implementado en LeRobot, pero no se aportan métricas comparativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 10 episodios de una única tarea, la política está fuertemente sesgada hacia las posiciones, iluminación y objetos vistos en el dataset.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización errónea fuera de la distribución de entrenamiento (nuevas posiciones, objetos o condiciones de luz).
- Limitaciones de contexto o idioma: la tarea se especifica como cadena fija ("Pick up the vial and place it in the rack"); no hay soporte multilingüe ni de instrucciones variables.
- Restricciones de licencia para uso comercial: la licencia no está declarada ("no disponible"), por lo que no se puede garantizar su uso comercial sin consultar al autor.
- Caveats para producción: sin resultados de evaluación publicados, no hay evidencia de tasa de éxito; el modelo depende de la calibración exacta del robot `so_follower` y de dos cámaras con nombres `front` y `wrist`; el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- El comando de rollout requiere reemplazar placeholders (`--robot.port`, índices de cámara) específicos de cada máquina; una configuración incorrecta puede provocar fallos de ejecución.
- Entrenado con solo 2000 pasos y batch size 8; es probable que presente sobreajuste al dataset de 10 episodios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robosta-tr09/act_so101_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/robosta-tr09/so101_pick_place
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=robosta-tr09/so101_pick_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
