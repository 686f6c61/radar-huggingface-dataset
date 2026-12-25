# sanjibpatra5/pick_and_place_2_policy1

## Resumen

`sanjibpatra5/pick_and_place_2_policy1` es una política de robótica entrenada con ACT (Action Chunking with Transformers), el método de aprendizaje por imitación presentado en el paper arXiv:2304.13705 y desarrollado en el ecosistema LeRobot de Hugging Face. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele elevar la tasa de éxito en tareas de manipulación aprendidas de datos de teleoperación.

Lo publica el usuario `sanjibpatra5` el 25 de diciembre de 2026 y está entrenado sobre el dataset `sanjibpatra5/pick_and_place_4_20261223_133745`, también subido a Hugging Face. Por el nombre del repositorio y del dataset, la tarea objetivo es una tarea concreta de *pick and place* (recoger y colocar) sobre un brazo robótico, previsiblemente de la familia SO-100/SO-101 que LeRobot usa en sus scripts de registro y evaluación.

El modelo es relevante como ejemplo reproducible de un pipeline completo de imitación robótica: el repositorio ocupa 0,2 GB, expone 51.668.614 parámetros en los metadatos del Hub, está bajo licencia Apache 2.0 y se puede entrenar, evaluar y ejecutar con las herramientas estándar de LeRobot sin infraestructura especial. Es un modelo de nicho, sin descargas ni *likes* en el momento de la consulta, pensado para experimentación y evaluación local, no para producción multiuso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones que emite chunks de acciones |
| Parametros totales | 51.668.614 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no un LLM de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no aplica: entrada de imágenes y estado del robot) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería / pipeline | lerobot / robotics |
| Dataset de entrenamiento | sanjibpatra5/pick_and_place_4_20261223_133745 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un esquema de *chunking* de acciones: en cada paso de inferencia el modelo predice una secuencia de k acciones futuras en lugar de una sola, y esas acciones se ejecutan antes de volver a consultar la política. Este diseño amortigua el ruido de las demostraciones de teleoperación y evita el modo de fallo clásico de las políticas paso a paso, que se desvían progresivamente del estado de la trayectoria. El paper original incluye además una variante CVAE con un latente que modela la variabilidad de las demostraciones humanas.

En este caso concreto, el entrenamiento se ha realizado con `lerobot-train` sobre el dataset indicado, con `--policy.type=act` y dispositivo CUDA según el ejemplo de la model card. No se documentan en la información disponible el número de episodios, las horas de teleoperación, las resoluciones de cámara, la longitud del chunk de acciones, ni si hubo aumentos de datos o ajuste fino posterior. Tampoco se especifica qué brazo y qué sensores se usaron, aunque el comando de evaluación de la model card apunta a `so100_follower`.

## Capacidades

- Control robótico por imitación: genera comandos de acción (posiciones de articulaciones o del efector final) a partir de observaciones visuales y del estado del robot.
- Predicción en chunks de acciones, lo que permite control a mayor frecuencia efectiva sin consultar el modelo en cada tick.
- Aprendizaje a partir de demostraciones de teleoperación, sin necesidad de recompensas ni de un simulador.
- Evaluación y despliegue dentro del ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Integración con el Hub de Hugging Face: el checkpoint se carga directamente por `--policy.path`.
- Capacidad multilingüe: no aplica.
- Tool calling, agentes, razonamiento simbólico, visión generalista o audio: no disponibles; el modelo está especializado en la tarea de pick and place del dataset de entrenamiento.

## Casos de uso

- Recoger y colocar objetos en un banco de trabajo con un brazo SO-100: el modelo reproduce la tarea exacta del dataset y se ejecuta con `lerobot-record` sobre `so100_follower` en sesiones de 10 episodios para medir la tasa de éxito.
- Validación de un pipeline de imitación de extremo a extremo: sirve como referencia para comprobar que la instalación de LeRobot, la cámara y el brazo funcionan antes de entrenar políticas propias más ambiciosas.
- Base para *fine-tuning* con datos propios: al ser un checkpoint ACT estándar y ligero (0,2 GB), se puede reentrenar con `lerobot-train` sobre un dataset propio de pick and place con otras posiciones u objetos.
- Experimentos académicos de comparación de políticas: permite contrastar ACT con políticas de difusión o VLA en las mismas condiciones de hardware y datos.
- Demostraciones reproducibles en docencia: el repositorio contiene el dataset y el checkpoint, de modo que un estudiante puede repetir el entrenamiento completo en una sola GPU.
- Generación de datos sintéticos de trayectoria para análisis: las predicciones por chunk se pueden registrar y comparar con las demostraciones humanas para estudiar la varianza entre ejecuciones.
- Evaluación de seguridad en bucle abierto: al ser una tarea sencilla y acotada, es adecuado para probar límites de parada, *watchdogs* y protocolos de reinicio antes de pasar a tareas de manipulación más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, errores de trayectoria ni comparaciones con otras políticas; el repositorio no tiene descargas ni valoraciones. Cualquier cifra de rendimiento debe obtenerse ejecutando localmente la evaluación con `lerobot-record`.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Por el tamaño de pesos (51,7 M de parámetros en safetensors, repositorio de 0,2 GB), la inferencia en FP32 ocuparía del orden de 0,2 GB solo en pesos, más las activaciones del codificador visual y el decodificador; no hay cifras oficiales.
- GPU recomendadas: el ejemplo de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo. Para entrenamiento se asume una GPU NVIDIA con CUDA; para inferencia el coste es bajo y debería caber en cualquier GPU *consumer* moderna, aunque no se documentan requisitos mínimos.
- Compatibilidad con GPU *consumer*: previsiblemente sí, pero no está confirmado en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento, `lerobot-record` para inferencia y evaluación). No se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp, que además no encajan con este tipo de política.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanjibpatra5/pick_and_place_2_policy1 (ACT) | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT de LeRobot (referencia del framework) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face / docs de LeRobot |
| Políticas de difusión de LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face / docs de LeRobot |
| Políticas VLA tipo OpenVLA o similares | del orden de miles de millones | no disponible | no disponible | no disponible | Hugging Face |

No se han encontrado comparativas cuantitativas publicadas para este checkpoint concreto ni datos de rendimiento de los modelos alternativos en la información proporcionada; la comparación se limita al tipo de método (chunking con transformer frente a difusión o VLA) y al coste de pesos.

## Limitaciones y advertencias

- Sobreajuste a la tarea y al entorno de entrenamiento: es una política entrenada para un único dataset de pick and place; no generaliza a otros objetos, posiciones de cámara, iluminación ni brazos distintos sin reentrenar.
- Sin métricas publicadas: no hay tasa de éxito, varianza entre episodios ni análisis de fallos, por lo que no se puede afirmar su fiabilidad en producción.
- Riesgo de alucinación de acciones: como toda política de imitación, puede generar trayectorias plausibles pero incorrectas cuando el estado observado queda fuera de la distribución de las demostraciones; sin límites de parada puede provocar colisiones.
- Sin datos de sesgos: no se documenta la diversidad de condiciones de los datos de teleoperación, ni la composición demográfica de los operadores, ni sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no obstante, la licencia cubre el artefacto, no las condiciones de seguridad del despliegue robótico.
- Estado del repositorio: 0 descargas, 0 *likes* y creado el mismo día de la consulta; no ha sido validado por terceros.
- Idiomas y contexto: no aplican como tales, pero conviene no tratarlo como un modelo de propósito general; su entrada es multimodal robótica (imagen y estado) y su salida son acciones.
- Dependencia del entorno LeRobot: la ejecución requiere versiones compatibles de `lerobot` y de los drivers del brazo; los ejemplos de la model card están escritos para SO-100 y pueden no funcionar con otro hardware sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanjibpatra5/pick_and_place_2_policy1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanjibpatra5/pick_and_place_4_20261223_133745
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
