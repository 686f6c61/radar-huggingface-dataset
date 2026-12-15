# zsoo0o/smolvla_so101_color_cup_3task_20k

## Resumen

SmolVLA SO101 color cup (3 tasks, 20k steps) es un modelo de política visuomotora (vision-language-action, VLA) especializado en robótica manipulativa, desarrollado por el usuario zsoo0o como un fine-tuning de `lerobot/smolvla_base`. Está entrenado para controlar un brazo robótico SO101 en tres tareas concretas de pick-and-place con objetos de colores (rojo, verde y azul) y tres recipientes (derecha, centro, izquierda), usando dos cámaras (`top` y `wrist`) a 30 fps.

El modelo resuelve el problema de mapear observaciones visuales y una instrucción en lenguaje natural a acciones de control continuas del robot, sin necesidad de programar trayectorias manualmente. Es relevante porque demuestra que un VLA de tamaño moderado (~450 millones de parámetros) puede adaptarse a una tarea robótica específica en una GPU de consumo (RTX 5080 Laptop de 16 GB) en unas 4 horas y 20 minutos, lo que reduce la barrera para experimentar con políticas robóticas entrenadas por imitación.

El checkpoint se publica en formato safetensors dentro de la librería LeRobot 0.7.0, con un tamaño de repositorio de 0,9 GB, y está pensado para ser desplegado directamente con `lerobot-rollout` sobre un robot SO101 follower.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) sobre base `lerobot/smolvla_base`; encoder de visión congelado y action expert entrenado |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje de contexto largo; consume observaciones por paso) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (instrucciones en inglés en las tareas de entrenamiento) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot 0.7.0) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/smolvla_base`, una política visuomotora de tipo VLA que combina un encoder de visión, un módulo de lenguaje para interpretar la instrucción de tarea y un "action expert" que produce las acciones de control del robot. En este fine-tuning se congeló el encoder de visión y se entrenó únicamente el action expert, lo que reduce el coste computacional y el riesgo de sobreajuste en un dataset pequeño.

El entrenamiento se realizó sobre el dataset `zsoo0o/so101_color_cup_3task_200eps`, con 200 episodios y 75.908 frames a 30 fps. Se ejecutaron 20.000 pasos con batch de 32 (aproximadamente 8,4 épocas), learning rate de 1e-4 con decaimiento coseno hasta 2,5e-6 y warmup. La pérdida final fue de 0,058. El entrenamiento se completó en una RTX 5080 Laptop de 16 GB en unas 4 horas y 20 minutos. Las cámaras se mapearon como `top` → `camera1` y `wrist` → `camera2`.

## Capacidades

- Generación de acciones de control para un brazo robótico SO101 en tareas de pick-and-place.
- Interpretación de instrucciones en lenguaje natural para seleccionar la tarea: objeto rojo a la taza derecha, objeto verde a la taza central y objeto azul a la taza izquierda.
- Fusión de dos vistas de cámara (`top` y `wrist`) a 640×480 y 30 fps para estimar la posición del objeto y del recipiente.
- Ejecución de políticas de imitación entrenadas con LeRobot 0.7.0 mediante `lerobot-rollout`.
- Control en bucle cerrado a 30 fps con observaciones visuales en tiempo real.
- No dispone de capacidades de generación de texto libre, razonamiento general, código ni tool calling; su salida es acción motora, no lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo permite que un brazo SO101 recoja objetos de colores y los deposite en la taza indicada por la instrucción, usando las cámaras `top` y `wrist` para localizar objeto y destino en cada paso.
- Prototipado rápido de políticas robóticas: al estar entrenado en una GPU de consumo en ~4 h, sirve como plantilla para validar pipelines de imitación con LeRobot antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: el checkpoint permite reproducir el experimento con 200 episodios y 75.908 frames, y comparar el efecto de congelar el encoder de visión frente a entrenarlo completo.
- Clasificación y separación por color en cinta o mesa: las tres tareas cubren los colores rojo, verde y azul y tres posiciones de taza, por lo que el modelo puede usarse como base para tareas de sorting con instrucciones textuales.
- Benchmark interno de VLA de tamaño pequeño: con ~450 M de parámetros y 0,9 GB de repo, es adecuado para medir latencia y throughput en hardware modesto antes de invertir en modelos mayores.
- Educación y demos de robótica: el despliegue con `lerobot-rollout` y un SO101 follower permite mostrar en directo cómo una instrucción en lenguaje natural se traduce en movimiento del brazo.
- Integración en celdas de ensamblaje simples: puede emplearse como política base para tareas repetitivas de recogida y colocación cuando el espacio de objetos y destinos está acotado a los tres colores y tres tazas entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida final de entrenamiento (0,058) y los datos de entrenamiento (20.000 pasos, batch 32, ~8,4 épocas, RTX 5080 Laptop 16 GB, ~4 h 20 min).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 0,9 GB en safetensors y tiene ~450 M de parámetros, por lo que la inferencia en fp32 rondaría los 1,8 GB de pesos más overhead de cámaras y buffers.
- GPU recomendadas: el entrenamiento se realizó en una RTX 5080 Laptop de 16 GB; para inferencia se espera que quepa en GPUs de consumo con 8 GB o más, aunque no hay datos publicados de VRAM mínima.
- Cabe en GPU de consumo: sí, según el hardware de entrenamiento reportado (RTX 5080 Laptop 16 GB); no se especifican modelos inferiores probados.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=zsoo0o/smolvla_so101_color_cup_3task_20k`, sobre robot `so101_follower` con dos cámaras OpenCV a 640×480, 30 fps, fourcc MJPG.
- Latencia y throughput estimados: no disponible; el bucle de control se ejecuta a 30 fps según la configuración de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zsoo0o/smolvla_so101_color_cup_3task_20k | ~450 M | no disponible | pérdida final 0,058 en entrenamiento; sin benchmarks publicados | no disponible | Hugging Face, librería LeRobot |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face, modelo base |
| Otros VLA de robótica (p. ej. familias OpenVLA, RT-2) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría; la única referencia directa es su modelo base `lerobot/smolvla_base`.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tres tareas concretas (objeto rojo → taza derecha, verde → taza central, azul → taza izquierda); fuera de ese espacio de instrucciones y objetos no hay garantía de comportamiento correcto.
- El dataset de entrenamiento es pequeño (200 episodios, 75.908 frames), lo que aumenta el riesgo de sobreajuste a las condiciones de iluminación, posiciones y fondo de la mesa de captura.
- El encoder de visión se mantuvo congelado durante el fine-tuning, lo que limita la adaptación a cambios visuales respecto al modelo base.
- No hay información sobre sesgos, licencia ni restricciones de uso comercial; la licencia figura como no disponible, por lo que debe verificarse antes de cualquier despliegue en producción.
- No se han publicado benchmarks ni métricas de éxito en tareas reales; la pérdida de entrenamiento no es un indicador directo de tasa de éxito en el robot.
- El modelo no es un modelo de lenguaje general: no genera texto, no razona fuera del bucle de control y no soporta tool calling ni agentes.
- La inferencia depende de la librería LeRobot 0.7.0 y de la configuración exacta de cámaras (`camera1` top, `camera2` wrist, 640×480, 30 fps, MJPG); desviaciones en la configuración pueden degradar el rendimiento.
- No hay información sobre cuantizaciones ni sobre latencia medida, por lo que los requisitos de hardware en producción deben validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/zsoo0o/smolvla_so101_color_cup_3task_20k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/zsoo0o/so101_color_cup_3task_200eps
- Librería LeRobot: https://github.com/huggingface/lerobot
