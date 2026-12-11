# robosta-tr08/act_so101_pick_place

## Resumen

El modelo `act_so101_pick_place`, publicado por el usuario robosta-tr08 en Hugging Face, es una política de robótica entrenada mediante aprendizaje por imitación con el método Action Chunking with Transformers (ACT). No se trata de un modelo de lenguaje, sino de un controlador visomotor que recibe el estado articular de un robot SO-101 (6 dimensiones) y dos flujos de imagen de 480x640 píxeles (cámara frontal y cámara de muñeca), y produce una acción de 6 dimensiones. El modelo tiene 51.668.614 parámetros y se distribuye en formato safetensors bajo la librería LeRobot.

El problema que resuelve es concreto: ejecutar la tarea "coger el vial y colocarlo en el soporte" sobre un brazo robótico de bajo coste SO-101. ACT predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo se entrenó con solo 10 episodios de teleoperación (9085 fotogramas a 30 FPS), lo que lo convierte en un ejemplo de aprendizaje por imitación con datos muy limitados.

Su relevancia es principalmente didáctica y de referencia: demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento y despliegue) sobre hardware asequible. No hay resultados de evaluación publicados ni licencia declarada, por lo que su uso en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación definida por el chunk de acciones, no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower (SO-101) |
| Entradas | observation.state (6,), observation.images.front (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salidas | action (6,) |
| Frecuencia de datos | 30 FPS |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las dos cámaras de 480x640) con un transformer que predice secuencias de acciones (chunks) en lugar de una sola acción por paso. Esta predicción por trozos mitiga el problema de compounding error típico de las políticas paso a paso y permite un control más suave. El modelo consume el estado articular de 6 dimensiones junto con las imágenes y emite una acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `robosta-tr08/so101_pick_place`: 10 episodios, 9085 fotogramas a 30 FPS, una única tarea ("Pick up the vial and place it in the rack"). La configuración fue de 2000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se declara el número de tokens ni composición del dataset más allá de los episodios indicados, ni si hubo RLHF/DPO (no aplica en este paradigma). La innovación principal es el propio action chunking de ACT, no una técnica adicional específica de este checkpoint.

## Capacidades

- Control visomotor de un brazo SO-101 para una tarea de pick-and-place concreta.
- Fusión de dos cámaras (frontal y de muñeca) con el estado articular de 6 dimensiones.
- Predicción de trozos de acción para movimientos más estables.
- Ejecución autónoma de la política mediante `lerobot-rollout`.
- Entrenamiento reproducible con `lerobot-train` sobre el dataset asociado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política robótica, no un modelo generativo de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la manipulación entrenada.

## Casos de uso

- Demostración educativa de aprendizaje por imitación: sirve para ilustrar el ciclo completo de LeRobot (grabar datos, entrenar con ACT y desplegar) sobre un robot de bajo coste, usando el comando `lerobot-rollout` documentado en la model card.
- Prueba de concepto de pick-and-place en laboratorio: el modelo ejecuta la tarea "coger el vial y colocarlo en el soporte" con 10 episodios de entrenamiento, útil para validar hardware y calibración antes de escalar datos.
- Base para fine-tuning con más episodios: al estar en formato LeRobot y safetensors, se puede reentrenar con `lerobot-train` añadiendo demostraciones para mejorar la robustez.
- Benchmark interno de políticas ACT: sirve como referencia de línea base para comparar con otras políticas (p. ej. Diffusion Policy) sobre el mismo robot SO-101.
- Automatización de tareas repetitivas de laboratorio en entornos controlados: manipulación de viales en un soporte fijo, siempre que las condiciones de iluminación y posiciones sean similares a las del entrenamiento.
- Investigación en robótica de bajo coste: permite estudiar la relación entre número de episodios y tasa de éxito en tareas de manipulación con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, MMLU, HumanEval ni métricas equivalentes (no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 51,7 M de parámetros en safetensors; en fp32 ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el cuello de botella real es el procesamiento de dos cámaras a 30 FPS, no el modelo.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía oficial; al ser safetensors, también se puede cargar con PyTorch directamente.
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y el hardware de cómputo. Los datos se grabaron a 30 FPS, lo que sugiere que la política debe ejecutarse al menos a esa frecuencia para un control fluido.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_pick_place (este) | 51,7 M | ACT, imitación | no aplica | no disponible | Hugging Face |
| Otras políticas ACT en LeRobot Hub | variable | ACT | no aplica | variable | Hugging Face |
| Diffusion Policy (referencia) | variable | imitación por difusión | no aplica | variable | repos públicos |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado.
- Sin resultados de evaluación: no hay tasa de éxito publicada, por lo que la fiabilidad real es desconocida.
- Entrenado con solo 10 episodios y una única tarea: generalización muy limitada a nuevas posiciones, objetos, iluminación o robots distintos.
- Dependencia de la configuración exacta de cámaras (`front`, `wrist`) y del robot `so_follower`; cambios en la calibración o en los índices de cámara invalidan la política.
- Riesgo de sobreajuste al dataset de entrenamiento y de fallo ante distracciones visuales.
- No es un modelo de lenguaje: no aplican sesgos lingüísticos, alucinación textual ni capacidades multilingües; el riesgo equivalente es el fallo silencioso en la manipulación.
- Para producción se requiere validación propia con múltiples ensayos y condiciones, además de mecanismos de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robosta-tr08/act_so101_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/robosta-tr08/so101_pick_place
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=robosta-tr08/so101_pick_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
