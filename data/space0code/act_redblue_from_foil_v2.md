# Space0code/act_redblue_from_foil_v2

## Resumen

`act_redblue_from_foil_v2` es una política de control robótico basada en ACT (Action Chunking with Transformers) entrenada para el brazo manipulador SO-101 en el contexto del Bilbao Physical AI Hackathon. No es un modelo de lenguaje: es un modelo de imitación (behavior cloning) que mapea observaciones visuales y de estado del robot a secuencias de acciones motoras. Su tarea concreta es extraer una pelota objetivo de rayas de un cuenco lleno de pelotas rojas y azules, desenterrando la pelota si está cubierta por otras.

El modelo parte de los pesos de `molnrb/act_pick_ball_combined` (30.000 pasos sobre 145 episodios de pelotas de papel de aluminio) y se afina con el dataset `molnrb/so101_pick_rb_mixed`, compuesto por 201 episodios y 131.706 fotogramas. El entrenamiento se realizó con LeRobot 0.7.0 en Modal sobre GPU L40S, con 20.000 pasos, batch 32, learning rate 2e-5 y precisión bf16. Con 51,6 millones de parámetros, es un modelo compacto orientado a despliegue en tiempo real sobre hardware robótico de bajo coste.

Su relevancia es doble: por un lado, demuestra el flujo completo de fine-tuning de políticas ACT con LeRobot sobre un brazo SO-101 asequible; por otro, documenta una práctica metodológica importante en robótica de imitación: la pérdida de evaluación no predice el rendimiento real del brazo, por lo que la selección de checkpoints debe hacerse empíricamente sobre el robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por chunk de acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,8 GB, checkpoints por paso en `checkpoints/<step>/`) |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer diseñada para imitación robótica que predice chunks de acciones (secuencias de posiciones articulares) a partir de observaciones visuales y propioceptivas, en lugar de una acción por paso. Esto reduce el error de compounding y permite control a mayor frecuencia efectiva. El modelo consume imágenes de cámara y el estado del brazo SO-101, y emite comandos motores para la tarea de pick.

El entrenamiento se realizó en dos fases: primero un preentrenamiento de 30.000 pasos sobre 145 episodios de recogida de pelotas de papel de aluminio (`molnrb/act_pick_ball_combined`), y después un fine-tuning de 20.000 pasos con `--policy.path` sobre el dataset `molnrb/so101_pick_rb_mixed` (201 episodios, 131.706 fotogramas, 5 % reservado para evaluación con `eval_split=0.05`, semilla 1000). Se aplicó aumento de datos de brillo, contraste, nitidez y transformaciones afines, desactivando hue y saturación para no alterar la señal de color rojo/azul, crítica para distinguir la pelota objetivo. El fine-tuning reutiliza solo los pesos; las estadísticas de normalización se recalculan sobre los datos nuevos. La pérdida de evaluación se mantuvo estable entre 0,3350 y 0,3421 en los checkpoints de 5.000 a 20.000 pasos.

## Capacidades

- Control robótico de pick-and-place sobre el brazo SO-101: genera comandos motores para alcanzar, agarrar y extraer un objeto.
- Discriminación visual por color y patrón: identifica la pelota de rayas frente a las rojas y azules del cuenco.
- Manipulación de objetos enterrados: capacidad de excavar entre otras pelotas para extraer la objetivo.
- Política de imitación por chunks de acción, adecuada para control continuo en tiempo real.
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del pipeline robótico.

## Casos de uso

- Investigación en imitación robótica: servir como punto de partida para experimentos de behavior cloning sobre SO-101, reutilizando los pesos preentrenados y afinando con datasets propios.
- Benchmark de fine-tuning con LeRobot: el repositorio incluye la receta (`scripts/modal_train.py`) y checkpoints intermedios, lo que permite reproducir el pipeline y comparar estrategias de aumento de datos.
- Automatización de tareas de clasificación en entornos controlados: separar objetos por color o patrón en celdas de pick-and-place de laboratorio.
- Docencia y formación en robótica de bajo coste: el SO-101 y una política de 51 M de parámetros son asequibles para prácticas universitarias de aprendizaje por imitación.
- Estudio de selección de checkpoints: el modelo documenta explícitamente que la eval loss no correlaciona con el rendimiento del brazo, útil para diseñar protocolos de evaluación en hardware.
- Prototipado de manipulación con objetos apilados o enterrados: la tarea de excavar entre pelotas es un caso representativo de manipulación no estructurada que se puede trasladar a escenarios de recogida en contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de evaluación sobre episodios reservados:

| Paso | Eval loss (episodios reservados) |
|---|---|
| 5.000 | 0,3374 |
| 10.000 | 0,3421 |
| 15.000 | 0,3381 |
| 20.000 | 0,3350 |

El autor advierte que esta métrica no predice el rendimiento del brazo y que la selección de checkpoint debe hacerse sobre el robot físico.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,6 M de parámetros; en bf16 ocupa aproximadamente 0,1 GB de pesos, por lo que la VRAM vendrá dominada por el procesamiento de imágenes y el runtime, no por el modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en NVIDIA L40S (Modal), pero la inferencia cabe en GPUs de gama media.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en dispositivos embebidos con acelerador si el runtime lo permite.
- Opciones de despliegue: LeRobot 0.7.0 como framework principal; el formato safetensors es compatible con PyTorch. No hay variantes GGUF ni soporte documentado para vLLM, llama.cpp u Ollama, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware del robot, la frecuencia de cámara y el tamaño del chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_redblue_from_foil_v2 | 51,6 M | Pick de pelota de rayas con SO-101 | no aplica | no disponible | Hugging Face (LeRobot) |
| molnrb/act_pick_ball_combined | no disponible | Pick de pelotas de aluminio con SO-101 | no aplica | no disponible | Hugging Face (modelo base) |
| Políticas ACT genéricas de LeRobot | variable | Imitación robótica diversa | no aplica | según repositorio | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una política de imitación, hereda los sesgos de distribución del dataset `molnrb/so101_pick_rb_mixed` (posiciones, iluminación y configuraciones concretas de la mesa).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento, con fallos de agarre o trayectorias erráticas ante objetos o disposiciones no vistas.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Caveat importante para producción: el autor indica explícitamente que la eval loss no predice el rendimiento del brazo; cualquier despliegue requiere validación empírica sobre el hardware y selección de checkpoint en el robot.
- El modelo está especializado en una única tarea y un único brazo (SO-101); no es transferible directamente a otras morfologías sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Space0code/act_redblue_from_foil_v2
- Modelo base: https://huggingface.co/molnrb/act_pick_ball_combined
- Dataset de fine-tuning: https://huggingface.co/datasets/molnrb/so101_pick_rb_mixed
- LeRobot (framework): https://github.com/huggingface/lerobot
