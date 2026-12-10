# polrolnik2/pi05_roarm_m3_candy_pick_place

## Resumen

pi05_roarm_m3_candy_pick_place es un modelo de visión-lenguaje-acción (VLA) obtenido por ajuste fino del checkpoint base `lerobot/pi05_base` sobre el conjunto de datos `rtrtwrw/roarm_m3_candy_pick_place`. Lo publica el usuario polrolnik2 y está pensado para controlar un brazo robótico RoArm M3 en una tarea concreta de recogida y colocación de caramelos. No es un modelo de propósito general: es una política robótica entrenada de extremo a extremo que mapea observaciones multimodales (tres cámaras RGB y un vector de estado) a un vector de acción de 6 dimensiones.

El modelo se ha entrenado con LeRobot 0.6.2 durante 30 000 pasos, con un tamaño de lote efectivo de 64 (4 por GPU, 4 GPU y 4 pasos de acumulación), precisión bfloat16 y semilla 1000. El repositorio ocupa 9,4 GB y contiene 4 143 404 816 parámetros en formato safetensors. La licencia es Apache 2.0, lo que facilita su reutilización y modificación.

Su relevancia es acotada pero práctica: demuestra el flujo completo de ajuste fino de un VLA base sobre un hardware de bajo coste (RoArm M3) y un dataset pequeño y específico, sirviendo como plantilla reproducible para quien quiera adaptar pi0.5 a su propia celda robotizada. Al estar integrado en la librería LeRobot, la inferencia se resuelve con una única llamada a `from_pretrained`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5, política LeRobot |
| Parámetros totales | 4 143 404 816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos entrenados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada visual | 3 cámaras RGB a 224x224 (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) |
| Entrada de estado | vector de 32 dimensiones (`observation.state`) |
| Salida de acción | vector de 6 dimensiones (`action`) |
| Pasos de entrenamiento | 30 000 |
| Lote efectivo | 64 (4 por GPU x 4 GPU x 4 acumulación) |
| Precisión de política | bfloat16 |
| Semilla | 1000 |
| Checkpoint | `last` |
| Framework | LeRobot 0.6.2 |
| Tamaño del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5, un transformer de visión-lenguaje-acción que combina un codificador visual para las imágenes de cámara con un tronco lingüístico y una cabeza de acción que emite directamente comandos motores. En este ajuste fino se mantiene la estructura del checkpoint base `lerobot/pi05_base` y se especializa la cabeza de acción para un espacio de 6 grados de libertad, correspondiente al brazo RoArm M3. La entrada consta de tres flujos visuales (cámara base y dos cámaras de muñeca) más un vector de estado de 32 componentes; la salida es un vector de acción de 6 componentes.

El entrenamiento se realizó sobre el dataset `rtrtwrw/roarm_m3_candy_pick_place` con 30 000 pasos, lote efectivo de 64 y precisión bfloat16, usando LeRobot 0.6.2. La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; en el contexto de políticas robóticas tipo pi0.5, el ajuste suele ser supervisado sobre demostraciones teleoperadas, pero ese dato no se explicita. Un detalle técnico relevante es el mapa de renombrado de cámaras: el dataset original usa `observation.images.front` y `observation.images.wrist`, que se remapean a `observation.images.base_0_rgb` y `observation.images.left_wrist_0_rgb` respectivamente. Ese mismo mapa debe aplicarse en inferencia, o las observaciones no coincidirán con las que vio el modelo durante el entrenamiento.

## Capacidades

- Control robótico de extremo a extremo para tareas de pick-and-place sobre un brazo RoArm M3.
- Fusión de tres vistas RGB (cámara base y dos cámaras de muñeca) con un vector de estado propioceptivo de 32 dimensiones.
- Generación de acciones continuas de 6 dimensiones a partir de observaciones multimodales.
- Ejecución de la política entrenada específicamente para la tarea de recogida y colocación de caramelos del dataset `roarm_m3_candy_pick_place`.
- Integración nativa con LeRobot mediante `get_policy_class("pi05")`.
- No se documentan capacidades de tool calling, razonamiento multi-paso explícito, diálogo multilingüe ni modos de pensamiento; es una política motora, no un asistente conversacional.

## Casos de uso

- Automatización de una celda de pick-and-place de laboratorio: el modelo recibe las tres vistas de cámara y el estado del brazo y emite las 6 acciones articulares para recoger un caramelo y depositarlo en la posición objetivo, sustituyendo la programación manual de trayectorias.
- Reproducción de experimentos de investigación en VLA: sirve como referencia de ajuste fino de pi0.5 sobre un robot de bajo coste, permitiendo comparar hiperparámetros (30 000 pasos, lote efectivo 64, bfloat16) con otras variantes.
- Base para transferencia a nuevas tareas: al estar bajo Apache 2.0 y en formato LeRobot, se puede reajustar con un dataset propio del mismo robot y un mapa de cámaras equivalente.
- Validación de pipelines de datos robóticos: útil para comprobar que el remapeo de claves de cámara (`front` a `base_0_rgb`, `wrist` a `left_wrist_0_rgb`) y las formas de entrada (3x224x224, estado 32, acción 6) se respetan en la inferencia.
- Docencia y demostraciones: el reducido número de descargas y la naturaleza acotada de la tarea lo hacen adecuado para prácticas de robótica con hardware asequible, mostrando el ciclo completo dataset-entrenamiento-despliegue.
- Evaluación comparativa de políticas VLA: permite medir la tasa de éxito en una tarea concreta frente a políticas entrenadas desde cero o frente a otros ajustes de pi0.5 sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas sobre el dataset `roarm_m3_candy_pick_place`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4 143 404 816 parámetros en bfloat16, los pesos ocupan aproximadamente 8,3 GB; el repositorio completo son 9,4 GB, por lo que se necesita margen adicional para activaciones y buffers de las tres cámaras a 224x224.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación por lotes; para inferencia en tiempo real de un único brazo, una RTX 4090 (24 GB) o RTX A6000 ofrecen holgura suficiente.
- GPU de consumo: una RTX 3090 o RTX 4090 con 24 GB puede alojar los pesos en bfloat16; en tarjetas de 16 GB sería necesario recurrir a cuantización, que no está documentada para este checkpoint.
- Opciones de despliegue: la vía prevista es LeRobot con `get_policy_class("pi05").from_pretrained(...)`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas de acción.
- Latencia y throughput: no disponibles. Al tratarse de control robótico, la latencia de inferencia condiciona la frecuencia de control del brazo y debe medirse en el hardware final.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_roarm_m3_candy_pick_place | 4 143 404 816 | no disponible | Pick-and-place RoArm M3 | Apache 2.0 | Hugging Face, 10 descargas |
| `lerobot/pi05_base` | no disponible en la información proporcionada | no disponible | VLA base, propósito general | no disponible en la información proporcionada | Hugging Face (checkpoint base citado) |
| Otras políticas LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | Manipulación robótica | no disponible | Librería LeRobot |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: no se han publicado métricas de rendimiento para este checkpoint ni se dispone de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea de recogida y colocación de caramelos con un RoArm M3; no generaliza a otros objetos, posiciones o robots sin reajuste.
- Dependencia del mapa de renombrado de cámaras: si en inferencia no se aplica el mapa `front` a `base_0_rgb` y `wrist` a `left_wrist_0_rgb`, las entradas no coincidirán con las del entrenamiento y el comportamiento será incorrecto.
- Riesgo de sobreajuste al dataset: con un solo dataset y 30 000 pasos sobre un modelo de más de 4 000 millones de parámetros, es probable que el rendimiento caiga fuera de la distribución de posiciones, iluminación y fondos vistos en entrenamiento.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de evaluación, por lo que no se puede estimar la fiabilidad en producción sin una validación propia.
- Idiomas y contexto: no disponibles; al ser una política motora, no debe evaluarse como modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene conservar los avisos de atribución y verificar las licencias del dataset y del checkpoint base.
- Huella de memoria elevada: 9,4 GB de repositorio y pesos en bfloat16 limitan el despliegue en hardware de gama baja y complican la ejecución en el propio robot si este no dispone de GPU dedicada.
- Adopción muy baja: 10 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polrolnik2/pi05_roarm_m3_candy_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/rtrtwrw/roarm_m3_candy_pick_place
- Checkpoint base: https://huggingface.co/lerobot/pi05_base
- Librería LeRobot: https://github.com/huggingface/lerobot
