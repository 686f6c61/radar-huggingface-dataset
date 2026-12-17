# siyeon2010/act_pickandplace

## Resumen

`siyeon2010/act_pickandplace` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario `siyeon2010` en el Hub de Hugging Face y está empaquetado con la librería LeRobot de Hugging Face, que facilita el entrenamiento, la evaluación y el despliegue sobre robots reales.

La política está especializada en la tarea "pickandplace" (recoger y colocar objetos) sobre un robot de tipo `lekiwi_client` equipado con dos cámaras (`front` y `wrist`) a 640x480 y 30 FPS. Consume el estado proprioceptivo del robot (vector de 9 dimensiones) y las dos imágenes, y produce un vector de acción de 9 dimensiones. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.674.761 parámetros, lo que refleja una red de tamaño moderado apta para inferencia en tiempo real en hardware consumer.

Su relevancia radica en que ejemplifica el flujo actual de robótica de código abierto: un dataset pequeño (40 episodios, 20.716 frames), un entrenamiento reproducible con hiperparámetros documentados y un artefacto listo para ejecutarse con `lerobot-rollout`. Es una referencia útil para quien quiera replicar un pipeline de imitación end-to-end sin infraestructura propietaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.674.761 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje; ventana definida por el horizonte de chunking de ACT) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de robótica; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformer que predice "chunks" de acciones (secuencias cortas de comandos) en lugar de un único paso por inferencia. La arquitectura combina un codificador visual (procesa las dos cámaras `front` y `wrist` a 640x480) con un transformer que fusiona las observaciones visuales y el estado proprioceptivo (`observation.state`, vector de 9 dimensiones) para emitir un chunk de acciones de 9 dimensiones. El chunking reduce el error de acumulación típico de las políticas paso a paso y suaviza la ejecución en el robot.

El entrenamiento se realizó sobre el dataset `park/pickandplace`: 40 episodios, 20.716 frames a 30 FPS, tarea única "pickandplace". La configuración documentada es de 50.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, con LeRobot 0.6.0. No se documenta el número total de tokens (no aplica) ni si hubo etapas de RLHF o DPO; en ACT el aprendizaje es puramente supervisado por imitación a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación: predice comandos de acción de 9 dimensiones para el robot `lekiwi_client`.
- Percepción visual multimodal: procesa simultáneamente dos cámaras RGB (`front` y `wrist`) a 640x480.
- Fusión de estado proprioceptivo: integra un vector de estado de 9 dimensiones junto con las imágenes.
- Aprendizaje por imitación: reproduce comportamientos demostrados en teleoperación.
- Predicción por chunks de acción: emite secuencias cortas de acciones, lo que mejora la estabilidad de la ejecución.
- Ejecución en tiempo real: pensado para bucle de control a 30 FPS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Automatización de pick-and-place en laboratorio: ejecutar la política con `lerobot-rollout` sobre un `lekiwi_client` para recoger y colocar objetos en una mesa de trabajo. Es adecuado porque el modelo fue entrenado exactamente para esa tarea y ese robot.
- Replicación de experimentos de imitación: usar el repositorio como referencia reproducible (hiperparámetros, dataset y versión de LeRobot documentados) para validar pipelines propios de ACT.
- Punto de partida para fine-tuning: reentrenar con `lerobot-train` sobre un dataset propio de pick-and-place para adaptar la política a nuevos objetos o posiciones.
- Prototipado de robots de bajo coste: al tener 51,7 M de parámetros y 0,2 GB de pesos, cabe en GPUs consumer y permite desplegar manipulación aprendida sin clúster.
- Evaluación de técnicas de chunking: comparar el rendimiento de ACT frente a políticas paso a paso en la misma tarea y robot.
- Docencia y formación en robótica de código abierto: ilustra el ciclo completo grabar datos, entrenar, publicar y desplegar con LeRobot.
- Integración en bancos de pruebas de manipulación: servir como baseline en experimentos que midan tasas de éxito de políticas de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; se documenta `--policy.device=cuda` para entrenamiento. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,2 GB de repositorio); no se detalla una lista de GPUs validadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible; el bucle de control del dataset está a 30 FPS, pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de esta política ni de comparativas publicadas en la información proporcionada. Como alternativas de la misma categoría (políticas de imitación en LeRobot) pueden citarse ACT y Diffusion Policy, pero no hay métricas comparativas disponibles en la ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siyeon2010/act_pickandplace | 51.674.761 | no disponible | sin evaluación publicada | Apache 2.0 | Hub de Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no disponible | no disponible | variable | Hub de Hugging Face |
| Diffusion Policy (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 40 episodios de un único operador y entorno, la política puede sobreajustarse a esas condiciones.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (nuevas posiciones, iluminación o distractores).
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni instrucciones en lenguaje natural más allá del campo `task="pickandplace"`.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- Caveats para producción: no hay evaluación en robot real publicada, por lo que la tasa de éxito es desconocida; el despliegue exige que los nombres e índices de cámara coincidan con las claves de observación (`front`, `wrist`) y que el robot sea compatible con `lekiwi_client`.
- El modelo está vinculado a una versión concreta de LeRobot (0.6.0); cambios de API pueden requerir adaptaciones.
- No se documentan cuantizaciones ni optimizaciones de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siyeon2010/act_pickandplace
- Dataset de entrenamiento: https://huggingface.co/datasets/park/pickandplace
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=park/pickandplace
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
