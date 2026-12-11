# Superstar111/pi05-yam-sharpa-knot14-video-h20-5k

## Resumen

Este repositorio contiene un checkpoint de politica robótica basado en π0.5 (pi0.5), el modelo vision-language-action de Physical Intelligence, ajustado mediante la librería openpi. El modelo ha sido entrenado para una tarea concreta: atar un nudo corredizo (overhand knot) en una cuerda que parte de una posición en arco sobre la mesa, usando dos brazos robóticos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total). El autor del ajuste es el usuario de Hugging Face Superstar111.

El ajuste se ha realizado exclusivamente en simulación, con 300 trayectorias exitosas generadas por un agente de código autónomo que construyó y afinó un controlador a partir de una descripción de tarea de una sola frase. La variante "video" indica que el agente trabajó con vídeos humanos de atado de nudos. El checkpoint corresponde al paso 5.000 de la primera etapa de entrenamiento (de 6.000 pasos totales), antes de completar la decaída de la tasa de aprendizaje.

Es relevante como ejemplo de especialización de un VLA de propósito general a una tarea de manipulación diestra de alta complejidad (56 grados de libertad, dos brazos y dos manos), y como muestra del flujo de trabajo openpi para fine-tuning de π0.5. No obstante, no hay ninguna evaluación registrada de este checkpoint, ni en simulación ni en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (pi0.5) de Physical Intelligence, ajustada con openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreto con máximo de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible (sujeta a los términos del modelo base pi05_base de Physical Intelligence) |
| Formato de pesos | parametros de openpi (checkpoint/params, pesos EMA en safetensors según el formato de openpi) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π0.5, un VLA que combina un modelo de lenguaje/visión con una cabeza de acciones. La configuración de entrenamiento es `pi05_knot_h20`: entrada de estado discreta (máximo 512 tokens), horizonte de acción de 20 pasos a 10 Hz, anchura de acción de 56 (las proyecciones de acción del modelo base se ampliaron de 32 a 56 conservando sus valores). Se usó AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64. La etapa 1 consta de 6.000 pasos partiendo de `pi05_base`, con tasa de aprendizaje coseno de 5e-5 a 5e-6 y 500 pasos de warm-up, sobre 4 GPUs H200.

Los datos de entrenamiento son 300 trayectorias simuladas exitosas, re-renderizadas desde las articulaciones y la cuerda registradas: ambos robots y la cuerda se trazaron por rayos y se superpusieron sobre fotografías de la mesa del laboratorio, en tres vistas (cámara de cabeza y una cámara en cada muñeca). Las imágenes son de 284 x 160 píxeles, guardadas como JPEG de calidad 95. En total, 259.001 filas de entrenamiento (una por instante de consulta), cada una con un bloque de 20 filas de objetivos articulares. La instrucción es única para todo el episodio: "tie an overhand knot in the rope". No se documenta RLHF ni DPO.

## Capacidades

- Generación de acciones motoras de 56 dimensiones (20 pasos a 10 Hz) condicionadas por imágenes y estado articular.
- Percepción visual multi-cámara: cámara de cabeza y dos cámaras de muñeca (izquierda y derecha).
- Control bimanual coordinado de dos brazos YAM con dos manos Sharpa Wave.
- Manipulación diestra de cuerda deformable para atar un nudo corredizo.
- Condicionamiento por instrucción en lenguaje natural (una única frase de tarea).
- Entrada de estado articular medido y del comando previo enviado, con acciones expresadas como offsets sobre el comando previo para los brazos y como objetivos absolutos para las manos.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en manipulación diestra bimanual: servir de punto de partida para estudiar el atado de nudos con dos brazos y manos de 22 articulaciones, aprovechando el horizonte de acción de 20 pasos a 10 Hz.
- Fine-tuning sobre openpi: reutilizar el checkpoint como inicialización para nuevas tareas de cuerda o de manipulación deformable, dado que parte de `pi05_base` y usa la configuración `pi05_knot_h20`.
- Evaluación de políticas entrenadas en simulación: emplear el modelo para medir la brecha sim-a-real en tareas de atado, ya que el autor indica que no se ha probado en robot real.
- Estudio de datos sintéticos y re-renderizado: analizar cómo afecta el entrenamiento con trayectorias re-renderizadas sobre fotografías reales a la transferencia visual.
- Comparación de variantes de datos: contrastar esta variante "video" con los modelos "clean" del mismo autor entrenados sin vídeos humanos, para aislar el efecto de las demostraciones humanas.
- Reproducción de pipelines de entrenamiento: usar `RUN_INFO.txt` y las estadísticas de normalización incluidas para replicar el job en un clúster con GPUs H200.
- Docencia y divulgación: ilustrar el flujo completo de openpi desde un modelo base VLA hasta una política especializada en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay ninguna evaluación registrada de este checkpoint, ni en simulación ni en robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB (checkpoint completo con pesos EMA).
- GPU de entrenamiento documentadas: 4 x H200 para la etapa de 6.000 pasos con batch 64.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, se requiere una GPU de datacenter con memoria suficiente para cargar los pesos, aunque no se especifica la cifra exacta.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: openpi (commit modificado `cf1fba9`, no incluido en el repositorio) con la configuración `pi05_knot_h20` y las transformaciones de política correspondientes.
- Latencia y throughput: no disponibles; la política genera bloques de 20 acciones a 10 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-yam-sharpa-knot14-video-h20-5k (este) | no disponible | no disponible | Atado de nudo bimanual, simulación | no disponible (sujeta a pi05_base) | Hugging Face, 0 descargas |
| pi05-yam-sharpa-knot14-video-h20-6k | no disponible | no disponible | Misma tarea, paso 5.999 del mismo run | no disponible | Hugging Face |
| pi05_base (Physical Intelligence) | no disponible | no disponible | VLA generalista | términos de openpi | openpi / Physical Intelligence |

No se dispone de datos de rendimiento comparables entre estos modelos; la comparación se limita a procedencia, tarea y disponibilidad.

## Limitaciones y advertencias

- No hay ninguna evaluación registrada de este checkpoint, ni en simulación ni en robot real; su rendimiento es desconocido.
- Entrenado exclusivamente en simulación; no se ha ejecutado en un robot físico, por lo que la brecha sim-a-real no está caracterizada.
- El checkpoint corresponde al paso 5.000 de una etapa de 6.000, antes de completar la decaída de la tasa de aprendizaje; puede no ser el punto óptimo del run.
- La cámara de muñeca izquierda se sitúa en la imagen especular del asiento de la derecha y no se ha medido en un robot, lo que introduce incertidumbre en la calibración.
- La política está especializada en una única instrucción ("tie an overhand knot in the rope") y no se documenta generalización a otras tareas o frases.
- Requiere un fork modificado de openpi (commit `cf1fba9`) no incluido en el repositorio; sin él, la configuración y las transformaciones no están disponibles.
- La licencia no está indicada; el uso comercial queda sujeto a los términos del modelo base pi05_base de Physical Intelligence, que deben consultarse en openpi.
- Riesgo de alucinación y sesgos: no documentados para esta política; al ser un modelo de acciones, el riesgo principal es la ejecución de movimientos no válidos o inseguros.
- El repositorio incluye rutas del clúster de entrenamiento en `RUN_INFO.txt`, lo que puede exponer información interna de la infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h20-5k
- Checkpoint relacionado (paso 5.999): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h20-6k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
