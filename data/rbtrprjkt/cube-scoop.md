# rbtrprjkt/cube-scoop

## Resumen

`rbtrprjkt/cube-scoop` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT) y distribuida a través de LeRobot, la librería de aprendizaje automático para robótica del mundo real de Hugging Face. El modelo aprende una tarea concreta de manipulación —recoger cubos de un contenedor transparente y verterlos en un recinto negro— a partir de 100 episodios teleoperados (78 696 fotogramas a 30 FPS) recogidos con un robot `widowxai_follower_robot` y cuatro cámaras RGB (alta, baja y dos muñecas).

A diferencia de un modelo de lenguaje, esta política consume observaciones multimodales (estado del robot de 21 dimensiones más cuatro imágenes de 3×480×640) y produce directamente un vector de acción de 7 dimensiones. Su relevancia radica en que ejemplifica el flujo completo de imitación robótica con LeRobot: dataset versionado en el Hub, entrenamiento reproducible con hiperparámetros documentados y despliegue directo en robot mediante el comando `lerobot-rollout`.

El modelo tiene 51 736 199 parámetros, un tamaño de repositorio de 0,2 GB, licencia Apache 2.0 y no incluye resultados de evaluación publicados en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51 736 199 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación definida por el chunk de acción, no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Entrada: estado | `observation.state`, shape (21,) |
| Entrada: imágenes | 4 cámaras RGB, shape (3, 480, 640): `cam_high`, `cam_low`, `cam_left_wrist`, `cam_right_wrist` |
| Salida | `action`, shape (7,) |
| Robot objetivo | `widowxai_follower_robot` |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, arXiv:2304.13705) es un método de aprendizaje por imitación que predice chunks cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación de precisión. La política combina un codificador visual que procesa las cuatro vistas de cámara con un transformer que fusiona esas representaciones con el estado propioceptivo del robot (21 dimensiones) y genera el vector de acción de 7 dimensiones.

El entrenamiento se realizó sobre el dataset `rbtrprjkt/cube-scoop_100`: 100 episodios, 78 696 fotogramas a 30 FPS, con la tarea "Scoop the cubes from the transparent container and pour in the black enclosure". La configuración documentada es de 100 000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.6.2. No se documenta el número de tokens ni composición de datos (no aplica), ni si hubo fases de RLHF o DPO (no aplica en imitación supervisada).

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 grados de libertad a partir de observaciones visuales y propioceptivas.
- Percepción multimodal: procesa simultáneamente cuatro cámaras RGB (vista alta, vista baja y dos muñecas) a 480×640.
- Aprendizaje por imitación de una tarea específica: recoger cubos de un contenedor transparente y verterlos en un recinto negro.
- Ejecución en bucle cerrado: la política se ejecuta de forma continua en el robot mediante `lerobot-rollout` con una frecuencia de 30 FPS.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y despliegue mediante CLI (`lerobot-train`, `lerobot-rollout`).
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: la política puede ejecutar el ciclo completo de recogida y vertido de cubos sobre un `widowxai_follower_robot` real, usando las cuatro cámaras para localizar los cubos y controlar la pinza.
- Generación de datos de demostración para nuevos entrenamientos: al ejecutarse con `lerobot-rollout` y `--strategy.type=base`, puede grabar episodios adicionales que alimenten datasets más grandes para reentrenar la política.
- Banco de pruebas de infraestructura robótica: sirve como política de referencia para validar cableado, calibración de cámaras y latencia de control en un robot WidowX AI antes de abordar tareas más complejas.
- Investigación en aprendizaje por imitación: permite reproducir el flujo ACT de principio a fin con hiperparámetros documentados (100 000 pasos, batch 32, AdamW, lr 1e-05) y comparar variantes del método.
- Evaluación de robustez ante cambios de escena: al estar entrenada con 100 episodios y 78 696 fotogramas, es un caso de estudio útil para medir cómo afectan cambios de iluminación, posición de objetos o distracciones a una política ACT.
- Prototipado de flujos de despliegue en el Hub: demuestra el ciclo completo de publicar una política en Hugging Face con dataset asociado, model card y comando de ejecución reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni métricas de entrenamiento (pérdida, error de acción) documentadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors de precisión completa, el peso del modelo ocupa aproximadamente 0,2 GB, por lo que la VRAM dominante proviene de las cuatro imágenes de entrada (3×480×640) y de los buffers de inferencia.
- GPU recomendadas: no especificadas por el autor. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que indica soporte CUDA.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido del modelo, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles. La política está pensada para ejecutarse a 30 FPS, la misma frecuencia del dataset de entrenamiento, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rbtrprjkt/cube-scoop` (ACT) | 51,7 M | 4 cámaras RGB 480×640 + estado (21,) | Sin evaluación publicada | apache-2.0 | Hugging Face Hub, LeRobot |
| Políticas ACT de referencia en LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub / LeRobot |
| Políticas Diffusion Policy en LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub / LeRobot |
| Políticas VLA (p. ej. SmolVLA) | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub / LeRobot |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Tarea única y altamente especializada: la política está entrenada exclusivamente para "Scoop the cubes from the transparent container and pour in the black enclosure"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no es posible estimar su fiabilidad en producción.
- Dependencia del hardware: requiere un robot `widowxai_follower_robot` y exactamente las cuatro cámaras con los nombres de observación usados en entrenamiento (`cam_high`, `cam_low`, `cam_left_wrist`, `cam_right_wrist`); cualquier discrepancia en nombres, resolución o calibración invalida la inferencia.
- Dataset pequeño: 100 episodios y 78 696 fotogramas son un volumen reducido, lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y condiciones concretas de la escena de entrenamiento.
- Sin datos de sesgo ni robustez: no se documentan análisis de sensibilidad a cambios de iluminación, distracciones, posiciones de objetos o variaciones entre robots del mismo modelo.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de lenguaje ni como agente conversacional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbtrprjkt/cube-scoop
- Dataset de entrenamiento: https://huggingface.co/datasets/rbtrprjkt/cube-scoop_100
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rbtrprjkt/cube-scoop_100
- Paper ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
