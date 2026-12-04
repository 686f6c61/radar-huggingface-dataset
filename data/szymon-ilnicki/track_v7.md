# Szymon-Ilnicki/track_v7

## Resumen

Track_v7 es una política de visión-lenguaje-acción (VLA) para robótica, obtenida mediante ajuste fino del modelo base SmolVLA (lerobot/smolvla_base) sobre un conjunto de datos propio de conducción de un vehículo a escala F1TENTH en circuito. El modelo lo publica el usuario Szymon-Ilnicki en Hugging Face y se distribuye con licencia Apache 2.0. Su propósito es controlar un robot tipo F1TENTH a partir de dos cámaras y un estado de dos dimensiones, generando acciones de dos dimensiones (por ejemplo, dirección y aceleración) para completar vueltas en un circuito, en sentido horario o antihorario, y con consignas de paso de cono por izquierda o derecha.

SmolVLA es una arquitectura compacta de tipo VLA que combina un codificador visual, un modelo de lenguaje pequeño y un decodificador de acciones, diseñada para ejecutarse en hardware de consumo. Este ajuste concreto parte de los pesos base y se entrena con 228 episodios y 32.308 fotogramas a 10 FPS, lo que da un total aproximado de 3.231 segundos de demostraciones (unos 54 minutos). El resultado es una política de imitación especializada en una tarea y un robot concretos, no un modelo de propósito general.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de ajuste fino de SmolVLA con LeRobot 0.7.0 para un robot de bajo coste; por otro, sirve de referencia sobre qué esperar (y qué no) de una política VLA pequeña entrenada con pocos datos y sin evaluación publicada. El modelo tiene 450.046.176 parámetros y un repositorio de 1,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), ajuste fino del modelo base lerobot/smolvla_base |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles en el dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Tipo de robot | f1tenth |
| Camaras de entrada | camera1, camera2, cada una (3, 240, 424) |
| Estado de entrada | observation.state, forma (2,) |
| Salida | action, forma (2,) |
| Frecuencia de datos | 10 FPS |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolVLA, una arquitectura VLA compacta que procesa observaciones multimodales (imágenes de dos cámaras y un vector de estado de dos dimensiones) y emite directamente un vector de acción de dos dimensiones. La política consume `observation.images.camera1` y `observation.images.camera2` con resolución 240x424 y tres canales, junto con `observation.state` de forma (2,), y produce `action` de forma (2,). El entrenamiento se realizó con LeRobot 0.7.0 mediante imitación supervisada sobre el dataset local/track_v7.

El dataset de entrenamiento contiene 228 episodios y 32.308 fotogramas a 10 FPS, con ocho consignas de tarea que combinan sentido de giro (horario/antihorario), velocidad (lenta/normal) y paso de cono por izquierda o derecha. La configuración de entrenamiento es de 20.000 pasos con batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá de las propias del modelo base SmolVLA (paper arXiv:2506.01844).

## Capacidades

- Control robótico de un vehículo F1TENTH a partir de dos flujos de cámara y un estado de dos dimensiones.
- Ejecución de tareas de conducción en circuito: vueltas en sentido horario y antihorario, a velocidad lenta o normal.
- Ejecución de maniobras de paso de cono por izquierda o derecha según la consigna de tarea.
- Condicionamiento por instrucción en lenguaje natural (las ocho tareas del dataset están descritas en inglés).
- Política de imitación entrenada de extremo a extremo, sin necesidad de un planificador explícito.
- Inferencia en hardware de consumo, según las características del modelo base SmolVLA.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Conducción autónoma de un F1TENTH en circuito: la política recibe las dos cámaras y el estado del vehículo y emite las acciones de control para completar vueltas, lo que permite validar algoritmos de imitación en un robot a escala real de bajo coste.
- Navegación con evitación de obstáculos simples: las tareas de "pass cone on left/right" permiten usar el modelo para estudiar cómo una política VLA sigue consignas espaciales concretas en un entorno controlado.
- Docencia e investigación en robótica: sirve como ejemplo reproducible de ajuste fino de SmolVLA con LeRobot, con configuración de entrenamiento y dataset documentados, útil en cursos y laboratorios.
- Benchmark interno de imitación: al ser un ajuste sobre smolvla_base, permite comparar el efecto del ajuste fino con 228 episodios frente al modelo base en la misma pista.
- Pruebas de despliegue en hardware de consumo: al tratarse de un modelo de 450 millones de parámetros, se puede ejecutar en estaciones de trabajo con GPU de gama media para experimentar con latencias y frecuencias de control.
- Generación de datos sintéticos de conducción: la política puede usarse como controlador de referencia para grabar nuevas trayectorias y ampliar el dataset con variaciones de iluminación o posiciones de conos.
- Prototipado rápido de políticas VLA: el flujo `lerobot-train` y `lerobot-rollout` documentado permite reutilizar este modelo como punto de partida para otras pistas o robots similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en precisión completa se sitúa en torno a 1,8 GB solo de pesos, más memoria para activaciones y buffers de imagen.
- GPU recomendadas: no especificadas en la información disponible; el modelo base SmolVLA está diseñado para hardware de consumo, por lo que se puede usar una RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se documenta la cifra exacta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), así como el ecosistema de LeRobot para entrenamiento (`lerobot-train`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput estimados: no disponibles. La frecuencia de los datos de entrenamiento es de 10 FPS, lo que sugiere un objetivo de control en torno a 10 Hz, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Szymon-Ilnicki/track_v7 | 450.046.176 | no disponible | VLA para F1TENTH | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base | Apache 2.0 | Hugging Face |
| Otras politicas LeRobot para F1TENTH | no disponible | no disponible | Politicas de imitacion | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: no se conoce la tasa de éxito real de la política en robot físico.
- Entrenada con solo 228 episodios y unos 54 minutos de datos, lo que limita la generalización a condiciones no vistas (iluminación, posiciones de conos, otra pista).
- Especializada en un robot concreto (F1TENTH) y en dos cámaras con nombres y resoluciones específicos; no es portable directamente a otro hardware sin reentrenamiento.
- Las consignas de tarea están en inglés y limitadas a las ocho variantes del dataset; no se documenta comportamiento en otros idiomas ni con instrucciones fuera de distribución.
- Riesgo de sobreajuste a la pista y a las condiciones de grabación, con posible degradación ante cambios de entorno.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de control robótico su evaluación de sesgos se centra en el comportamiento físico.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el robot objetivo antes de cualquier despliegue.
- No se documenta cuantización ni formatos alternativos, lo que puede complicar el despliegue en hardware embebido de muy bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Szymon-Ilnicki/track_v7
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset de entrenamiento: https://huggingface.co/datasets/local/track_v7
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/track_v7
