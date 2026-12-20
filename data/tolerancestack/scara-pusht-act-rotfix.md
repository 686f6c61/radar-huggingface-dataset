# ToleranceStack/scara-pusht-act-rotfix

## Resumen

`scara-pusht-act-rotfix` es una política de imitación basada en ACT (Action Chunking Transformer) entrenada con LeRobot para la tarea robótica Push-T sobre un brazo SCARA de dos ejes. El modelo lo publica el usuario ToleranceStack y está orientado a control robótico de precisión: recibe imágenes cenitales de una cámara y el estado del efector, y predice secuencias de acciones (chunks) para empujar un objeto en forma de T hasta una posición objetivo.

Se trata de un modelo pequeño (51,66 millones de parámetros, repo de 0,2 GB) especializado en una única tarea y un único robot, no un modelo de lenguaje. Su relevancia es práctica: documenta un montaje de bajo coste con motores NEMA17 y placas step_servo que emulan servos Feetech STS3215, de modo que LeRobot puede controlarlos con su código de bus estándar sin modificaciones.

La versión `rotfix` incorpora una corrección en la rotación del hombro y aumentado de datos de imagen, entrenada durante 60.000 pasos sobre 93 episodios. El propio autor advierte de un defecto conocido: el modelo tiende a quedarse corto respecto al objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.660.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: librería `lerobot`, pipeline `robotics`, tamaño del repo 0,2 GB, creado y actualizado el 19 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT de LeRobot, un transformer que predice chunks de acciones de longitud 100 a partir de observaciones visuales y del estado del robot. La entrada de estado y la salida de acción son la posición x, y del empujador en milímetros en el marco del brazo. La observación visual proviene de una cámara cenital (iPhone con Camo) a 640x360 y 15 fps.

El entrenamiento se realizó con LeRobot sobre 93 episodios de la tarea Push-T, durante 60.000 pasos, con el identificador de ejecución `act_pusht150_rotfix_aug_2026-12-06` y checkpoint 060000. Respecto a versiones previas, esta incluye una corrección de la rotación del hombro y aumentado de datos de imagen. El robot es un SCARA de dos ejes con motores NEMA17 (direct-drive o con engranajes), cada uno con una placa step_servo (RP2040 + TMC2209 + MT6701) que emula un servo serie Feetech STS3215, permitiendo que LeRobot lo controle con su código de bus Feetech sin cambios.

## Capacidades

- Generación de acciones robóticas en chunks de 100 pasos para la tarea Push-T.
- Control de un brazo SCARA de dos ejes a partir de estado (x, y en mm) e imagen cenital.
- Política de imitación entrenada específicamente para empujar un objeto en forma de T hacia un objetivo.
- Integración nativa con LeRobot y con el bus de servos Feetech emulado por las placas step_servo.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Automatización de laboratorio de bajo coste: el modelo permite ejecutar Push-T sobre un SCARA con motores NEMA17 y placas step_servo, evitando servos comerciales caros y manteniendo compatibilidad con LeRobot.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline ACT completo (93 episodios, 60k pasos, aumentado de imagen) para comparar variantes de entrenamiento.
- Validación de correcciones cinemáticas: la variante `rotfix` documenta el efecto de corregir la rotación del hombro, útil para depurar montajes SCARA con errores de calibración.
- Benchmark interno de políticas robóticas: al ser un modelo pequeño (51,66 M de parámetros) y con repo de 0,2 GB, se puede cargar y evaluar rápidamente en una estación de trabajo.
- Prototipado de control por visión cenital: el uso de una cámara iPhone a 640x360 y 15 fps demuestra un montaje de captura económico para tareas de manipulación planar.
- Educación y demos de robótica: el modelo y su descripción permiten reproducir una tarea Push-T completa con hardware accesible y licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica cualitativamente que el modelo "tiende a quedarse corto respecto al objetivo" (tends to stop short of the target), sin métricas de tasa de éxito ni de error de posición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,66 M de parámetros en safetensors, el peso en fp32 ronda los 207 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente, incluidas RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: LeRobot (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la cámara opera a 15 fps y el modelo predice chunks de 100 acciones, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, otras políticas ACT de LeRobot para Push-T comparten arquitectura y tamaño similar, pero no se aportan datos concretos de parámetros, contexto, rendimiento ni licencia de esas alternativas.

## Limitaciones y advertencias

- El autor advierte de que el modelo tiende a quedarse corto respecto al objetivo, lo que puede provocar fallos de precisión en la tarea.
- Está especializado en una única tarea (Push-T) y un único robot (SCARA de dos ejes con NEMA17 y step_servo); no es transferible sin reentrenamiento.
- Depende de la configuración de cámara cenital (iPhone con Camo, 640x360, 15 fps) y del marco del brazo en milímetros; cambios de montaje o calibración pueden degradar el rendimiento.
- Entrenado con solo 93 episodios, lo que limita la generalización frente a variaciones de posición inicial, iluminación o fricción.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbólico ni multilingüismo.
- Sin métricas publicadas de tasa de éxito, no es posible evaluar su fiabilidad en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/ToleranceStack/scara-pusht-act-rotfix
- LeRobot (librería de entrenamiento e inferencia): no se proporciona enlace en la información disponible.
- Paper de ACT: no se proporciona enlace en la información disponible.
- Repositorio o demo adicional: no disponible.
