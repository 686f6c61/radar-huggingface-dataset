# pandas-studio/smolvla-pandacell-intro

## Resumen

SmolVLA para el curso introductorio de PandaCell es un modelo de Vision-Language-Action (VLA) desarrollado por pandas-studio a partir del checkpoint base `lerobot/smolvla_base`. Está diseñado como material didáctico para un curso de iniciación sobre modelos VLA: recibe una instrucción en inglés y tres cámaras RGB de 256 x 256, y genera acciones absolutas de la mano y el gripper a 10 Hz para mover uno de dos bloques a una de dos bandejas en una escena MuJoCo concreta.

El modelo tiene 450 millones de parámetros y se distribuye en formato safetensors bajo la librería LeRobot, con licencia Apache-2.0. Su relevancia es acotada: no es un modelo de propósito general, sino un ejemplo reproducible y de bajo coste (entrenado en una única RTX 4090 en menos de cuatro horas) que sirve para estudiar el pipeline completo de un VLA, desde la recogida de datos hasta la evaluación en bucle cerrado en simulación.

Es importante remarcar que el propio autor advierte que solo funciona en esa celda de trabajo simulada y que no debe emplearse en un robot real. Cualquier uso fuera de ese escenario educativo queda fuera de las garantías del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (base de SmolVLM2-500M-Video-Instruct), con codificador de visión congelado y experto de acciones entrenado |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionada por instrucción en inglés y tres cámaras de 256 x 256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Tamaño del repositorio | 0,9 GB |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

El modelo se construye sobre `lerobot/smolvla_base` (LeRobot 0.7.1), que a su vez se apoya en SmolVLM2-500M-Video-Instruct. La entrada combina tres cámaras RGB (`camera1` cenital, `camera2` frontal y `camera3` en la muñeca) de 256 x 256 píxeles, el estado de la mano (x, y, z en metros y apertura normalizada de los dedos) y una instrucción en inglés. La salida es la posición absoluta objetivo de la mano (x, y, z en metros) junto con el comando del gripper (por encima de 0,5 abre), a 10 Hz.

El entrenamiento emplea demostraciones generadas por script, no por humanos, en una escena MuJoCo con dos bloques (un "red carrier" y una "orange battery") y dos bandejas (verde y púrpura). El conjunto final consta de 600 demostraciones, que incluyen las primeras 200. Durante el ajuste fino se congela el codificador de visión y se entrena el experto de acciones con un tamaño de lote de 64, usando una RTX 4090 de 24 GB (aproximadamente 21 GB de memoria GPU) durante algo menos de cuatro horas en total.

Las instrucciones vistas en entrenamiento son cuatro: colocar el red carrier o la orange battery en la bandeja verde o en la púrpura. Cada bloque parte de una posición aleatoria dentro de una zona de 10 cm x 10 cm, con un bloque por lado y asignación aleatoria de lados.

## Capacidades

- Generación de acciones robóticas en bucle cerrado a 10 Hz a partir de instrucciones en inglés y observaciones visuales.
- Comprensión de instrucciones limitada a las cuatro combinaciones objeto-bandeja vistas en entrenamiento.
- Percepción multimodal mediante tres cámaras RGB de 256 x 256 píxeles (cenital, frontal y muñeca).
- Control de gripper binario por umbral (apertura si el valor supera 0,5).
- Replanificación periódica: en la evaluación se replantea cada 10 acciones, con un máximo de 120 pasos por episodio.
- No dispone de tool calling, ni de modo de razonamiento explícito, ni de capacidades de audio, ni de soporte multilingüe más allá del inglés.

## Casos de uso

- Docencia en cursos de iniciación a modelos VLA: el modelo permite mostrar de principio a fin el flujo de trabajo con LeRobot (carga de datos, ajuste fino, evaluación en bucle cerrado) sin requerir hardware robótico real.
- Reproducción de experimentos de ajuste fino: con 450 millones de parámetros y un entrenamiento de menos de cuatro horas en una RTX 4090, sirve como banco de pruebas para comparar hiperparámetros, número de demostraciones y pasos de entrenamiento (el autor reporta 40/80 con 200 demos y 8.000 pasos, 58/80 con 600 demos y 4.000 pasos adicionales, y 69/80 con 8.000 pasos más).
- Evaluación de pipelines de simulación en MuJoCo: útil para validar la integración entre observaciones, acciones absolutas y métricas de éxito en una celda de trabajo pequeña y controlada.
- Estudio de estrategias de generación de datos sintéticos: las demostraciones scriptadas frente a humanas permiten analizar el impacto de la calidad y cantidad de datos en la tasa de éxito.
- Prototipado de interfaces de control por lenguaje: sirve para experimentar con la formulación de instrucciones y su efecto en la selección de objeto y bandeja en un entorno restringido.
- Referencia para desarrolladores que quieran construir su propio VLA sobre SmolVLA: el repositorio documenta configuración de cámaras, formato de estado y acción, y criterios de éxito, lo que facilita adaptar el pipeline a otras tareas simuladas.

## Benchmarks y rendimiento

El autor publica resultados de evaluación en bucle cerrado en simulación, con posiciones de bloque no vistas en entrenamiento, una ejecución por instrucción, máximo de 120 pasos y replanificación cada 10 acciones. El éxito exige que solo el bloque solicitado repose sobre la bandeja solicitada y haya sido liberado.

| Conjunto | Escenas | Tasa de éxito |
|---|---|---|
| Set A (usado también para seleccionar el checkpoint) | 20 | 69/80 (86 %) |
| Set B (escenas nuevas) | 20 | 79/80 (99 %) |
| Ambos | 40 | 148/160 (93 %) |

Progresión del checkpoint sobre el Set A según datos y pasos: 200 demos y 8.000 pasos → 40/80; 600 demos y 4.000 pasos adicionales → 58/80; 8.000 pasos adicionales → 69/80. En ninguna de las 160 ejecuciones se levantó o colocó otro bloque distinto del solicitado. El autor señala que la diferencia entre Set A y Set B es grande, por lo que la tasa depende de las posiciones de los bloques.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió aproximadamente 21 GB en una RTX 4090 de 24 GB con lote de 64. La inferencia con 450 millones de parámetros y tres cámaras de 256 x 256 debería requerir bastante menos, pero no hay cifra publicada.
- GPU recomendadas: el autor solo documenta una RTX 4090 para el ajuste fino. Para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: el entrenamiento cabe en una RTX 4090; no se indica si cabría en GPU de menor VRAM.
- Opciones de despliegue: la librería indicada es LeRobot 0.7.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La acción se emite a 10 Hz por diseño del entorno, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pandas-studio/smolvla-pandacell-intro | 450 M | no disponible | 148/160 (93 %) en la celda MuJoCo del curso | Apache-2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible en la información proporcionada | no disponible | no disponible | Apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | 500 M (según nombre del checkpoint) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación con `smolvla_base` y `SmolVLM2-500M-Video-Instruct` es estructural: el primero es el checkpoint base sobre el que se ajusta y el segundo es el modelo de visión-lenguaje subyacente. No se dispone de datos de benchmarks de esos dos modelos en la información proporcionada, por lo que no es posible comparar tasas de éxito directamente.

## Limitaciones y advertencias

- El propio autor advierte que el modelo solo funciona en esa celda de trabajo simulada y que no debe usarse en un robot real.
- Solo se han probado las cuatro instrucciones de entrenamiento; otras formulaciones, idiomas, objetos, vistas de cámara y posiciones iniciales no se han evaluado.
- Pequeñas diferencias en el renderizado o la iluminación pueden reducir la tasa de éxito.
- La tasa de éxito varía notablemente entre conjuntos de escenas (86 % en Set A frente a 99 % en Set B), lo que indica sensibilidad a las posiciones de los bloques.
- El modelo solo entiende inglés y no tiene capacidades multilingües.
- No se han publicado datos sobre sesgos, riesgo de alucinación en el sentido textual ni comportamiento fuera de la tarea simulada.
- La licencia Apache-2.0 permite uso comercial, pero el alcance funcional del modelo está restringido a la tarea descrita; cualquier uso en producción fuera de ese escenario carece de validación.
- No se dispone de información sobre cuantizaciones ni sobre despliegue fuera de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandas-studio/smolvla-pandacell-intro
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Modelo de visión-lenguaje subyacente: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
