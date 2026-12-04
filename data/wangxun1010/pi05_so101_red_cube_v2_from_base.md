# wangxun1010/pi05_so101_red_cube_v2_from_base

## Resumen

pi05_so101_red_cube_v2_from_base es un ajuste fino (fine-tuning) de π₀.₅ (Pi05), un modelo Vision-Language-Action (VLA) desarrollado por Physical Intelligence y adaptado a la librería LeRobot de Hugging Face. El modelo original está diseñado para la generalización en entornos abiertos, evolucionando π₀ para operar en situaciones y entornos no vistos durante el entrenamiento. Este checkpoint concreto ha sido entrenado por el usuario wangxun1010 para una tarea robótica específica: coger un cubo rojo y colocarlo en una zona negra.

El modelo parte de `lerobot/pi05_base` y se ha ajustado sobre un dataset propio de 50 episodios y 19.627 fotogramas a 30 FPS, capturados con un robot de tipo `so_follower` equipado con dos cámaras (muñeca y cenital). La tarea es de imitación pura: el modelo consume el estado del robot (6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones.

Con 4.143.404.816 parámetros totales (aproximadamente 4,14 mil millones) y un tamaño de repositorio de 9,4 GB, se trata de un modelo de tamaño medio dentro de la categoría VLA, empaquetado en formato safetensors y distribuido bajo licencia Gemma. Su relevancia radica en ser un ejemplo práctico y reproducible de cómo adaptar un modelo VLA de propósito general a una tarea concreta de manipulación robótica usando el ecosistema LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), adaptación LeRobot del repositorio OpenPI de Physical Intelligence |
| Parametros totales | 4.143.404.816 (aproximadamente 4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a percepción visual y control motor, no a texto) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,4 GB |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | so_follower |
| Camaras | wrist, top |
| Entradas | observation.state (6,), observation.images.wrist (3, 480, 640), observation.images.top (3, 480, 640) |
| Salidas | action (6,) |
| Dataset de entrenamiento | wangxun1010/so101-red-cube_trimmed_v2 (50 episodios, 19.627 fotogramas, 30 FPS) |
| Tarea | "Pick the red cube and place it to the black area" |
| Pasos de entrenamiento | 6000 |
| Batch size | 8 |
| Optimizador | adamw |
| Learning rate | 2.5e-05 |
| Seed | 1000 |
| Version de LeRobot | 0.7.1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es π₀.₅ (Pi05), un modelo Vision-Language-Action de Physical Intelligence que combina un codificador visual y un modelo de lenguaje para generar acciones motoras directamente. La adaptación a LeRobot proviene del repositorio OpenPI de la compañía. El modelo procesa dos flujos de imagen (cámara de muñeca y cámara cenital) junto con el estado propioceptivo del robot, y emite un vector de acción de 6 dimensiones que controla el efector final del robot `so_follower`.

El ajuste fino se realizó sobre el dataset `so101-red-cube_trimmed_v2`, compuesto por 50 episodios y 19.627 fotogramas grabados a 30 FPS, todos correspondientes a la tarea de coger el cubo rojo y depositarlo en la zona negra. El entrenamiento se ejecutó durante 6000 pasos con un batch size de 8, optimizador AdamW y una tasa de aprendizaje de 2,5e-05, usando la versión 0.7.1 de LeRobot. No se especifica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición del dataset más allá de la tarea y las métricas indicadas.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Percepción visual multimodal: procesa simultáneamente dos cámaras RGB (muñeca y cenital) a resolución 480x640.
- Ejecución de tareas de pick-and-place: especializado en la tarea "Pick the red cube and place it to the black area".
- Aprendizaje por imitación: entrenado sobre demostraciones reales de 50 episodios.
- Integración con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train` del ecosistema de Hugging Face.
- Despliegue en robot real: pensado para ejecución en hardware físico mediante el comando `lerobot-rollout`.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo puede ejecutar la tarea de coger un cubo y colocarlo en una zona designada de forma autónoma, adecuado para demostrar flujos de manipulación repetitivos en entornos controlados con iluminación y posiciones similares a las del entrenamiento.
- Prototipado rápido de políticas robóticas: sirve como punto de partida para que desarrolladores prueben el pipeline completo de LeRobot (grabación, entrenamiento y despliegue) antes de invertir en datasets mayores.
- Investigación en aprendizaje por imitación: útil como referencia reproducible de un fine-tuning de π₀.₅ con un dataset pequeño (50 episodios), para estudiar el efecto del número de demostraciones en el rendimiento.
- Docencia y formación en robótica: ejemplo didáctico de cómo adaptar un modelo VLA de propósito general a una tarea concreta usando hardware asequible de tipo SO-101.
- Benchmark interno de infraestructura: permite medir latencia y throughput de inferencia de un VLA de 4,14 mil millones de parámetros en el hardware disponible antes de escalar a tareas más complejas.
- Base para ajustes posteriores: al derivar de `lerobot/pi05_base`, puede reutilizarse como inicialización para tareas relacionadas de manipulación con el mismo robot y configuración de cámaras.
- Validación de pipelines de datos: el dataset asociado (`so101-red-cube_trimmed_v2`) y el checkpoint permiten verificar la cadena de conversión, visualización y entrenamiento de LeRobot de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que la tabla de evaluación real-robot está pendiente de rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4,14 mil millones de parámetros en precisión de 16 bits requiere del orden de 8-9 GB solo para los pesos, a lo que hay que sumar el estado del optimizador si se entrena; para inferencia pura en fp16 se puede estimar un mínimo de 10-12 GB, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo, una GPU con al menos 16 GB de VRAM (por ejemplo, RTX 4090, A100 o H100) sería el punto de partida razonable para inferencia, pero el autor no especifica requisitos.
- Compatibilidad con GPU de consumo: no confirmada. Un modelo de 4,14 mil millones de parámetros podría caber en GPUs de consumo con 16 GB o más en fp16, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` (estrategia `base`) y `lerobot-train` para reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_so101_red_cube_v2_from_base | 4.143.404.816 | no disponible | Pick-and-place de cubo rojo | gemma | Hugging Face (wangxun1010) |
| lerobot/pi05_base | no disponible | no disponible | VLA de propósito general | no disponible en la informacion | Hugging Face (lerobot) |
| π₀ (Pi0) original | no disponible | no disponible | VLA de propósito general | no disponible en la informacion | OpenPI (Physical Intelligence) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a la relación de derivación (este checkpoint es un fine-tuning de `lerobot/pi05_base`, que a su vez adapta π₀.₅ de Physical Intelligence).

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea "Pick the red cube and place it to the black area" con un robot `so_follower` y una configuración concreta de dos cámaras; no generalizará a otras tareas, objetos o robots sin reentrenamiento.
- Dataset muy reducido: 50 episodios y 19.627 fotogramas son una base limitada; es probable que el rendimiento se degrade ante variaciones de iluminación, posición de objetos o distractores no presentes en el entrenamiento.
- Sin evaluación publicada: no hay resultados de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia de hardware específico: requiere un robot SO-101 (`so_follower`) con cámaras `wrist` y `top` en las posiciones e índices exactos usados durante el entrenamiento; los nombres de cámara deben coincidir con las claves de observación.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones y obligaciones específicas; debe revisarse antes de cualquier despliegue comercial.
- Riesgo de alucinación motora: como todo modelo de imitación, puede generar acciones fuera de distribución ante entradas anómalas, con riesgo de colisiones o daños físicos; se recomienda supervisión y límites de seguridad en el robot.
- Idiomas: no aplica soporte multilingüe en el sentido de texto; la información disponible no detalla capacidades lingüísticas.
- Sin datos de cuantización: no se ofrecen versiones GGUF ni cuantizadas, lo que limita el despliegue en hardware de bajos recursos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangxun1010/pi05_so101_red_cube_v2_from_base
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wangxun1010/so101-red-cube_trimmed_v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wangxun1010/so101-red-cube_trimmed_v2
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
