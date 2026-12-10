# SilentMrE/microduck-universal-reactor

## Resumen

Microduck Universal ReActor es una política de control robótico entrenada mediante aprendizaje por refuerzo que se distribuye como un único fichero ONNX de 5,01 MiB. La desarrolla SilentMrE (usuario de Hugging Face) y está pensada para el robot bípedo Microduck de Pollen Robotics, ejecutándose bajo la física de torque de MuJoCo con el actuador BAM M6 a 50 Hz. El modelo resuelve el problema de la generación de movimiento humanoide: convierte observaciones de 120 dimensiones en 14 dimensiones de acción para reproducir movimientos de captura de movimiento (mocap) sobre el robot.

La relevancia del modelo está en su capacidad de generalización zero-shot: además de las 4.859 secuencias de movimiento con las que fue entrenado, reproduce ficheros `.bvh` arbitrarios no vistos e incluso vídeos humanos en bruto previamente convertidos a pose 3D, sin reentrenamiento. La versión `v3_5k` reporta una tasa de finalización del 98,82% sobre 85 clips de tres conjuntos de datos distintos no vistos durante el entrenamiento.

Se trata de un modelo muy compacto (arquitectura MLP de tres capas, 1024→768→512) orientado a inferencia en tiempo real, no a generación de lenguaje. No dispone de parámetros lingüísticos, contexto textual ni capacidades multimodales en el sentido habitual: su entrada es un vector de observación proprioceptiva y su salida es un vector de acciones de articulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) de 3 capas: 1024→768→512 |
| Parametros totales | no disponible (pesos empaquetados en 5,01 MiB ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |
| Dimension de entrada | 120-D (observaciones) |
| Dimension de salida | 14-D (acciones de articulación) |
| Frecuencia de control | 50 Hz |
| Entorno físico | MuJoCo con actuador BAM M6 (torque real) |
| Tamano del fichero | 5,01 MiB |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo con una red MLP de tres capas ocultas (1024, 768 y 512 unidades) que mapea un vector de observación de 120 dimensiones a un vector de acción de 14 dimensiones. Se ejecuta sobre el simulador MuJoCo con el modelo físico del Microduck y el actuador BAM M6, a una frecuencia de control de 50 Hz. La política se exporta a ONNX para inferencia con onnxruntime, lo que permite desplegarla en un daemon C++20 en tiempo real según indica el repositorio del autor.

El entrenamiento se realizó sobre un banco de 4.859 clips de mocap con una duración total de 500,2 minutos. El autor reporta evaluación sobre tres conjuntos de datos no vistos con solapamiento de fichero fuente del 0%: Bandai-Namco Motion Dataset 1 y 2, `exptech/g1-moves` y Ubisoft LAFAN1. No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de pasos de RL, el algoritmo concreto (PPO u otro) ni si hubo fases de ajuste fino adicionales. La innovación destacable es la generalización zero-shot a movimientos no vistos y a secuencias derivadas de vídeo humano mediante un pipeline de estimación de pose 3D.

## Capacidades

- Seguimiento de movimiento (motion tracking) de alta fidelidad sobre el robot Microduck: reproduce 5.102 movimientos de mocap humanos.
- Generalización zero-shot a ficheros `.bvh` arbitrarios no vistos durante el entrenamiento.
- Conversión vídeo-a-robot: reproduce movimientos extraídos de vídeos humanos en bruto (por ejemplo, danza o tenis) tras estimación de pose 3D.
- Control de equilibrio y locomoción bajo física de torque real (BAM M6) a 50 Hz.
- Ejecución de coreografías compuestas planificadas a partir de un prompt de texto (función `plan_choreography_from_prompt` en el códigobase del autor).
- Inferencia en tiempo real mediante ONNX Runtime y un daemon C++20.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión directa ni tool calling en el sentido de los modelos de lenguaje.

## Casos de uso

- Investigación en control de humanoides: servir como política de referencia para comparar algoritmos de RL en tareas de motion tracking sobre MuJoCo con el modelo del Microduck.
- Reproducción de animaciones mocap en robot real: cargar un fichero `.bvh` de una biblioteca de animación y ejecutarlo zero-shot sobre el robot sin reentrenamiento, gracias a la ventana de observación de 120-D y la generalización reportada.
- Demostraciones de danza y coreografía: usar el planificador de prompts para encadenar secuencias (por ejemplo, "bow politely, dance salsa, perform spin karate") y ejecutarlas en el robot.
- Teleoperación diferida desde vídeo: procesar un vídeo humano con un estimador de pose 3D y alimentar la política para que el robot imite el movimiento, útil en captura de movimiento de bajo coste sin traje.
- Benchmarking de simulación a realidad: validar la robustez de la política bajo física de torque antes de transferirla al hardware, usando el daemon C++20 para despliegue en tiempo real.
- Educación y divulgación en robótica: el tamaño reducido (5,01 MiB) y el formato ONNX permiten ejecutar la política en equipos modestos para prácticas de RL y control.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, bajo física MuJoCo BAM M6 a 50 Hz:

| Modelo | Obs → Act | Capacidad | Clips de entrenamiento | 40 clips retenidos | 85 clips no vistos (3 datasets) |
|---|---|---|---|---|---|
| `universal_reactor_v1.onnx` (2,31 MiB) | 98-D → 14-D | 512→512→256 | 438 | 40/40 (100,0%), 5,01° RMSE | — |
| `universal_reactor_r2_polish.onnx` (2,31 MiB) | 98-D → 14-D | 512→512→256 | 438 | 39/40 (97,5%), 4,57° RMSE | — |
| `universal_reactor_v3_5k.onnx` (5,01 MiB) | 120-D → 14-D | 1024→768→512 | 4.859 (500,2 min) | 40/40 (100,0%), 3,96° RMSE | 84/85 (98,82%), 4,57° RMSE |

Desglose zero-shot por conjunto de datos no visto (`v3_5k`, 0% de solapamiento de fichero fuente):

| Conjunto de datos | Resultado | RMSE |
|---|---|---|
| Bandai-Namco Motion Dataset 1 y 2 | 36/36 (100,0%) | 3,49° |
| `exptech/g1-moves` (danza y spin karate) | 17/17 (100,0%) | 4,45° |
| Ubisoft LAFAN1 (mocap de estudio AAA) | 31/32 (96,88%) | 5,84° |

Vídeo-a-robot (vídeos humanos en bruto → pose 3D → Microduck zero-shot):

| Secuencia | Finalización | Caídas | RMSE |
|---|---|---|---|
| Danza solo (`musepose_dance.mp4`) | 100,0% | 0 | 8,27° |
| Tenis Roger Federer (`gvhmr_tennis.mp4`) | 100,0% | 0 | 6,52° |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 5,01 MiB y la red es un MLP de tres capas, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobredimensionada. La inferencia a 50 Hz es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual; también en placas embebidas con onnxruntime.
- Opciones de despliegue: ONNX Runtime (librería declarada), con integración en un daemon C++20 en tiempo real según el repositorio del autor. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; el autor indica ejecución a 50 Hz bajo MuJoCo con BAM M6.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Entrada → salida | Contexto | Licencia | Generalización zero-shot |
|---|---|---|---|---|---|
| Microduck Universal ReActor `v3_5k` | 5,01 MiB ONNX, MLP 1024→768→512 | 120-D → 14-D | no aplica | Apache 2.0 | 84/85 (98,82%) en 3 datasets no vistos |
| Microduck Universal ReActor `v1` | 2,31 MiB ONNX, MLP 512→512→256 | 98-D → 14-D | no aplica | Apache 2.0 | no reportada |
| Políticas de motion tracking para humanoides de propósito general (por ejemplo, las publicadas para Unitree G1/H1) | no disponible en la información proporcionada | no disponible | no aplica | varía | no disponible |

No se dispone en la información proporcionada de comparativas con otras políticas de control para el mismo robot Microduck ni con modelos de motion tracking de otros humanoides con métricas equivalentes.

## Limitaciones y advertencias

- Modelo específico para el robot Microduck de Pollen Robotics con el actuador BAM M6; no es transferible directamente a otros humanoides sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona lingüísticamente y no soporta tool calling ni agentes conversacionales.
- La generalización zero-shot se ha evaluado sobre tres conjuntos de mocap y dos vídeos; el rendimiento en dominios muy distintos (movimientos acrobáticos extremos, contacto físico, terrenos irregulares) no está documentado.
- El pipeline vídeo-a-robot depende de un estimador de pose 3D externo; los errores de estimación de pose pueden degradar el seguimiento (RMSE de 8,27° en el caso de danza, superior al de mocap directo).
- No se documentan sesgos, pero al derivar de mocap humano puede heredar sesgos de estilo y morfología de los datasets de origen (Bandai-Namco, LAFAN1, `g1-moves`).
- Riesgo de alucinación no aplica en el sentido lingüístico; el riesgo equivalente es la ejecución de movimientos físicamente inviables que provoquen caídas, aunque el autor reporta 0 caídas en las pruebas de vídeo.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; conviene revisar las licencias de los datasets de mocap de origen si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB reportado, lo que sugiere que los pesos pueden no estar subidos o que el conteo no refleja el contenido real; verificar antes de usar en producción.
- No se documentan requisitos de seguridad física para despliegue en hardware real; es responsabilidad del integrador validar la política en simulación antes de ejecutarla en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SilentMrE/microduck-universal-reactor
- Repositorio del códigobase, políticas Arena Grand Slam, pipeline Video-to-Duck y daemon C++20: https://github.com/eric-rolph/microduck-robot-brain
- Pollen Robotics (fabricante del robot Microduck): no disponible en la información proporcionada
- Paper o blog técnico del modelo: no disponible en la información proporcionada
