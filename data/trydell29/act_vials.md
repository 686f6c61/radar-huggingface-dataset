# trydell29/act_vials

## Resumen

ACT_vials es una política de imitación (policy) para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. No es un modelo de lenguaje: es un modelo de control motor que, a partir de una imagen de muñeca (cámara wrist) y el estado de las articulaciones, predice trozos cortos de acciones (action chunks) en lugar de pasos individuales. Lo desarrolla el usuario trydell29 y se ha publicado a través del ecosistema LeRobot de Hugging Face.

El modelo está especializado en una única tarea: colocar un vial en una gradilla ("Place the vial in the rack"). Se ha entrenado con 25 episodios de teleoperación (12.981 fotogramas a 30 FPS) sobre un robot de tipo `so_follower` con una sola cámara de muñeca a resolución 640x480. Con 51,6 millones de parámetros, es un modelo compacto pensado para inferencia en tiempo real sobre hardware modesto.

Su relevancia es acotada: sirve como ejemplo reproducible de un pipeline completo de imitation learning con LeRobot (grabación de datos, entrenamiento y despliegue) y como punto de partida para quien quiera replicar la tarea o adaptar la receta a su propio robot. No es un modelo generalista ni compite con modelos fundacionales de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa una ventana de observación de un solo paso con historial de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico; la tarea se especifica con una cadena de texto en inglés) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación robótica que predice un chunk de acciones futuras en cada paso de inferencia, lo que reduce el error de acumulación típico de las políticas paso a paso y mejora la suavidad del movimiento. La entrada combina el estado de las articulaciones (`observation.state`, vector de 6 dimensiones) con una imagen de la cámara de muñeca (`observation.images.wrist`, tensor 3x480x640); la salida es un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `trydell29/vials_best25`: 25 episodios, 12.981 fotogramas a 30 FPS, tarea "Place the vial in the rack". Configuración: 10.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; es imitation learning puro supervisado sobre teleoperación. No se especifica el número de tokens ni la composición del dataset más allá de los episodios citados.

## Capacidades

- Control robótico de una tarea específica: colocar un vial en una gradilla.
- Predicción de chunks de acción de 6 dimensiones a partir de estado articular e imagen de muñeca.
- Ejecución en tiempo real a 30 FPS sobre el robot `so_follower`.
- Integración nativa con el CLI de LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de una celda de laboratorio: el modelo ejecuta de forma autónoma la colocación de viales en gradilla sobre un robot SO-100/SO-101, liberando al operario de una tarea repetitiva de precisión.
- Prototipado de pipelines de imitation learning: sirve como referencia reproducible para validar la instalación de LeRobot, la calibración del robot y el flujo de grabación-entrenamiento-despliegue antes de abordar tareas propias.
- Benchmark interno de hardware robótico: al ser un modelo pequeño (51,6 M de parámetros) y una tarea acotada, permite medir latencia y tasa de éxito de distintas configuraciones de cámara, iluminación o GPU sin la variabilidad de tareas más complejas.
- Base para fine-tuning: partiendo de estos pesos, un equipo puede reentrenar con sus propios episodios de teleoperación para adaptar la política a variantes de la tarea (otros viales, otras gradillas, otra posición de cámara).
- Docencia y formación: ejemplo didáctico completo de ACT con dataset, configuración de entrenamiento y comandos de despliegue documentados, adecuado para cursos de robótica o aprendizaje por imitación.
- Investigación en robustez visual: al depender de una sola cámara de muñeca, es un banco de pruebas para estudiar cómo afectan cambios de iluminación, oclusiones o distracciones al rendimiento de políticas ACT.
- Evaluación comparativa de métodos de chunking: permite contrastar ACT frente a otras políticas de LeRobot (Diffusion Policy, VQ-BeT) sobre la misma tarea y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"), por lo que no existe tasa de éxito medida ni comparación cuantitativa con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (51,6 M de parámetros, repo de 0,2 GB); cabe holgadamente en cualquier GPU consumer con 4 GB o más, e incluso es viable en CPU para pruebas.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia en tiempo real; A100/H100 no son necesarias y aportan poco en esta carga.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) sobre PyTorch con CUDA; el modelo se carga desde el Hub con `--policy.path=trydell29/act_vials`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la model card solo fija 30 FPS como frecuencia de los datos de entrenamiento, sin reportar latencia medida en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT_vials (este) | 51,6 M | Estado 6D + imagen 640x480 | Colocar vial en gradilla | no disponible | Hugging Face (LeRobot) |
| Diffusion Policy (LeRobot) | no disponible | Estado + imagen | Políticas de imitación generales | según implementación LeRobot | Hugging Face / LeRobot |
| VQ-BeT (LeRobot) | no disponible | Estado + imagen | Políticas de imitación generales | según implementación LeRobot | Hugging Face / LeRobot |
| ACT original (paper 2304.13705) | ~80 M (según paper) | Estado + imágenes | Tareas de manipulación diversas | código abierto (repo del paper) | GitHub / paper |

No se dispone de datos de rendimiento comparativo entre estas alternativas para la tarea concreta del vial, por lo que la comparación se limita a arquitectura, tamaño y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo sabe ejecutar "Place the vial in the rack"; fuera de esa tarea su comportamiento no está validado.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real, por lo que no se puede garantizar su fiabilidad en producción.
- Dataset pequeño: 25 episodios y 12.981 fotogramas son insuficientes para generalizar a variaciones de posición, iluminación u objetos; se espera sobreajuste al entorno de grabación.
- Dependencia de una sola cámara de muñeca: la oclusión de la cámara o cambios de calibración degradan la política sin mecanismo de recuperación documentado.
- Licencia no especificada: la model card deja la licencia como "More Information Needed", lo que impide confirmar si el uso comercial está permitido; hay que contactar con el autor antes de usarlo en producción.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas o inseguras ante entradas fuera de distribución; se recomienda supervisión humana y paradas de emergencia.
- Reproducibilidad limitada: depende de la versión de LeRobot (0.7.0), del robot `so_follower` y de la configuración exacta de cámaras; cambios en el hardware pueden invalidar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trydell29/act_vials
- Dataset de entrenamiento: https://huggingface.co/datasets/trydell29/vials_best25
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=trydell29/vials_best25
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
