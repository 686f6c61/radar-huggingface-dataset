# vincenttseng26/act_sort_d2plus_s1002

## Resumen

`act_sort_d2plus_s1002` es una política robótica basada en ACT (Action Chunking Transformer) entrenada por el usuario vincenttseng26 para la tarea `HCIS-CubeSorting-SingleArm-v0`, que consiste en colocar un cubo sobre la plataforma de su color con un brazo robótico. El modelo se ha entrenado durante 100.000 pasos (batch size 8, semilla 1002) sobre el dataset `vincenttseng26/cubesort_d2plus` y corresponde al último checkpoint de esa ejecución.

Se distribuye en formato safetensors dentro del ecosistema LeRobot, con aproximadamente 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB. Es relevante porque demuestra que una política ACT de tamaño moderado puede alcanzar una tasa de éxito muy alta (176 de 180 episodios en evaluación) en una tarea de manipulación de precisión con un solo brazo, y porque publica el código de evaluación y la definición de la tarea en un repositorio abierto, lo que facilita su reproducción.

No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto conversacional. Su "entrada" son observaciones del entorno robótico (imágenes y estado del robot) y su "salida" son acciones de control del brazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), según tags de LeRobot |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | `vincenttseng26/cubesort_d2plus` |
| Pasos de entrenamiento | 100.000 (batch size 8, semilla 1002) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), una política de imitación que predice bloques de acciones (chunks) a partir de observaciones visuales y del estado del robot, en lugar de predecir una única acción por paso. La model card indica que se entrenó durante 100.000 pasos con batch size 8 y semilla 1002 sobre el dataset `vincenttseng26/cubesort_d2plus`, y que el checkpoint publicado es el último de esa ejecución.

No se detallan en la información disponible el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de las propias de ACT. La tarea objetivo es `HCIS-CubeSorting-SingleArm-v0`: colocar un cubo sobre la plataforma de su color, con 9 combinaciones de color y ranura evaluadas.

## Capacidades

- Control robótico de un brazo para la tarea de clasificación de cubos por color (`HCIS-CubeSorting-SingleArm-v0`).
- Generación de acciones en bloque (action chunking) propias de ACT a partir de observaciones del entorno.
- Evaluación reproducible mediante `eval/cube_sorting_eval.py` (semilla 42, 20 episodios por cada una de las 9 combinaciones de color y ranura, 20 s por episodio).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación automatizada de cubos por color en un entorno de laboratorio: el modelo recibe las observaciones del brazo y predice las acciones para colocar cada cubo en la plataforma correspondiente, con una tasa de éxito del 97,8 % en la evaluación publicada (176/180 episodios).
- Reproducción de experimentos de imitación robótica: al publicarse el checkpoint, el script de evaluación y la definición de la tarea en el repositorio del curso, sirve como referencia para validar pipelines de LeRobot de extremo a extremo.
- Línea base para comparación de políticas: sus resultados (176/180, frente a 170 y 173 de otras dos semillas) permiten medir el efecto de cambios en el dataset, hiperparámetros o arquitectura en la misma tarea.
- Docencia y formación en robótica de manipulación: la tarea es acotada (un cubo, una plataforma, un brazo) y el código está disponible, lo que facilita usarlo como ejemplo práctico en asignaturas de aprendizaje por imitación.
- Integración en bancos de pruebas de simulación o gemelo digital: el modelo puede cargarse en LeRobot para evaluar el comportamiento del brazo antes de desplegarlo en hardware real.
- Estudio de robustez entre semillas: disponer de tres semillas con resultados distintos (176, 170 y 173 sobre 180) permite analizar la variabilidad del entrenamiento en tareas de manipulación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de éxito (semilla 1002, checkpoint publicado) | 176 de 180 episodios |
| Tasa de éxito (otras dos semillas de entrenamiento) | 170 de 180 y 173 de 180 |
| Protocolo de evaluación | `eval/cube_sorting_eval.py`, semilla 42, 20 episodios por cada una de las 9 combinaciones de color y ranura, 20 s por episodio |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros y pesos safetensors, el modelo es pequeño y previsiblemente cabe en GPU de consumo, pero no se especifica el requisito exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño (0,2 GB de repositorio) es plausible, pero no hay dato publicado.
- Opciones de despliegue: librería LeRobot (según `library_name: lerobot`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: el repositorio del curso con la tarea (`physical-ai26-course-project`, rama `cup-stacking`, archivo `cp_tools/CUBE_SORTING.md`) para poder ejecutar la evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_sort_d2plus_s1002 | 51.673.736 | no aplica | 176/180 episodios (semilla 1002) | MIT | Hugging Face, LeRobot |
| Otras semillas del mismo entrenamiento (1002 vs. otras dos) | no disponible | no aplica | 170/180 y 173/180 | MIT | no disponible como checkpoints separados en la información |
| Otros modelos ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la misma tarea `HCIS-CubeSorting-SingleArm-v0`.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`HCIS-CubeSorting-SingleArm-v0`) y un único brazo; no generaliza a otras tareas de manipulación sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües.
- La evaluación se realizó con un protocolo concreto (semilla 42, 20 episodios por combinación, 20 s); el rendimiento fuera de ese protocolo o en hardware distinto no está documentado.
- Existe variabilidad entre semillas de entrenamiento (176, 170 y 173 sobre 180), lo que indica cierta sensibilidad al entrenamiento.
- Requiere el repositorio del curso y la definición de la tarea para poder ejecutarse; no es un modelo autocontenido fuera de ese entorno.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de fallo en la política (4 de 180 episodios fallidos en la evaluación publicada).
- Licencia MIT: permite uso comercial, pero conviene verificar las dependencias del repositorio del curso y de LeRobot.
- No se documentan sesgos, límites de contexto ni restricciones idiomáticas porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vincenttseng26/act_sort_d2plus_s1002
- Dataset de entrenamiento: https://huggingface.co/datasets/vincenttseng26/cubesort_d2plus
- Repositorio del curso y definición de la tarea: https://github.com/vincenttseng26/physical-ai26-course-project/blob/cup-stacking/cp_tools/CUBE_SORTING.md
- Librería LeRobot: no se proporciona enlace en la información disponible.
