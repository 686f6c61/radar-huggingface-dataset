# Superstar111/pi05-yam-sharpa-knot14-video-h50-15k

## Resumen

Este repositorio contiene un checkpoint de política robótica basada en π0.5 (pi0.5), un modelo de visión-lenguaje-acción (VLA) desarrollado originalmente por Physical Intelligence y aquí ajustado mediante la librería openpi por el usuario Superstar111. El modelo está especializado en una única tarea: atar un nudo de as de guía (overhand knot) con una cuerda que parte de una posición en arco sobre la mesa, usando dos brazos robóticos YAM equipados con manos Sharpa Wave (56 articulaciones en total). Se entrenó y evaluó exclusivamente en simulación, sin despliegue en robot real.

El checkpoint corresponde a 15.000 pasos de entrenamiento totales, repartidos en tres tramos con reinicio de warm-up y decaimiento coseno del learning rate. Según la model card, es el mejor de los checkpoints evaluados hasta la fecha, con 4 nudos reales de 16 inicios evaluados en simulación MuJoCo-Warp. La tarea se especifica con un único comando de texto fijo durante todo el episodio.

La relevancia de este modelo es acotada: se trata de un experimento de investigación sobre manipulación diestra con dos brazos y manos de muchos grados de libertad, no de un modelo de propósito general. Su interés radica en la arquitectura de acción (horizonte 50 a 10 Hz, ancho de acción 56) y en el uso de datos "video" derivados de vídeos humanos de atado de nudos para guiar a un agente autónomo en la generación de trayectorias de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action) sobre openpi, config `pi05_knot_h50` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreto con máximo 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompt fijo en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi en `checkpoint/params/` (formato nativo de openpi, no especificado) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se ajusta con la configuración `pi05_knot_h50`, que introduce dos modificaciones: una política específica para atar nudos con dos brazos y una proyección de acción ensanchada de 32 a 56 dimensiones (manteniendo los valores originales). La entrada de estado es discreta con un máximo de 512 tokens; la salida es un horizonte de acción de 50 pasos a 10 Hz con ancho 56 (28 articulaciones por brazo: 6 de brazo y 22 de mano). Las columnas de brazo (0-5 y 28-33) se interpretan como offsets respecto a `previous_command_rad`, mientras que las de mano son objetivos absolutos en radianes.

El entrenamiento usó 300 trayectorias simuladas exitosas generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase; en la variante "video", el agente trabajó con vídeos humanos de atado de nudos. Cada trayectoria se re-renderizó desde las articulaciones y la cuerda registradas, con path tracing sobre fotografías del banco de laboratorio, en tres vistas (cámara de cabeza y una por muñeca), a 284x160 píxeles y JPEG calidad 95. En total, 259.001 filas de entrenamiento, cada una con un chunk de 50 filas de objetivos articulares. Se usó AdamW con clipping de gradiente a 1.0, EMA 0.999, augmentación de imagen por defecto de openpi y batch 64. El entrenamiento se dividió en tres tramos (6.000 + 4.000 + 5.000 pasos) con learning rates pico de 5e-5, 3e-5 y 2e-5 respectivamente, sobre 4, 2 y 4 GPUs H200.

## Capacidades

- Generación de comandos motores para dos brazos YAM con manos Sharpa Wave (56 articulaciones) a partir de tres vistas de cámara y el estado articular medido.
- Ejecución de una tarea de manipulación diestra de largo horizonte: atar un nudo de as de guía en una cuerda.
- Seguimiento de un prompt de texto fijo ("tie an overhand knot in the rope") durante todo el episodio.
- Predicción de chunks de acción de 50 pasos a 10 Hz, con ejecución en bucle cerrado (la política se consulta cada 50 pasos).
- Condicionamiento sobre el comando previo (`previous_command_rad`) para producir offsets relativos en las articulaciones del brazo.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni capacidades multilingües más allá del prompt fijo.
- No se ha validado en robot real; todas las capacidades descritas son en simulación.

## Casos de uso

- Investigación en manipulación diestra con dos brazos: el modelo sirve como referencia para estudiar políticas VLA con 56 grados de libertad y manos de muchos dedos en tareas de deformación de cuerdas.
- Benchmark de atado de nudos en simulación: útil para comparar variantes de datos ("video" frente a "clean") y de número de pasos de entrenamiento sobre un protocolo de evaluación fijo de 50 inicios.
- Estudio de transferencia desde vídeos humanos: la variante "video" permite analizar si el uso de vídeos humanos en la generación de datos mejora la política frente a la variante "clean".
- Desarrollo de pipelines de evaluación en MuJoCo-Warp: el protocolo descrito (renderizado de tres vistas desde el estado simulado, consulta cada 50 pasos, hasta 2.000 pasos) es reutilizable para otras políticas VLA.
- Base para fine-tuning en tareas de deformación lineal (cuerdas, cables, tejidos) con configuraciones openpi modificadas.
- Análisis de arquitecturas de acción con horizonte largo (50 pasos a 10 Hz) y offsets relativos frente a comandos absolutos en robótica bimanual.

## Benchmarks y rendimiento

| Modelo | Datos | Pasos | Nudos reales en simulacion (4 dic 2026) |
|---|---|---|---|
| pi05-yam-sharpa-knot14-video-h50-6k | video | 6.000 | 0 de 8 |
| pi05-yam-sharpa-knot14-video-h50-10k | video | 10.000 | 2 de 50 (1 de los primeros 16) |
| pi05-yam-sharpa-knot14-video-h50-15k (este) | video | 15.000 | 4 de 16 (los otros 34 de 50 en evaluacion) |
| pi05-yam-sharpa-knot14-video-h50-20k | video | 20.000 | en evaluacion |
| pi05-yam-sharpa-knot14-video-h50-25k | video | 25.000 | en evaluacion |
| pi05-yam-sharpa-knot14-clean-h50-6k | clean | 6.000 | 0 de 8 |

Criterio de nudo real: la cuerda mantiene un nudo de as de guía en cada uno de los últimos 10 pasos, se observan al menos 3 cruces desde arriba al final, ninguna mano sujeta la cuerda al final y el inicio no era ya un nudo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: el entrenamiento usó GPUs H200 (4, 2 y 4 por tramo). Para inferencia no se especifican requisitos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (commit `cf1fba9`, no incluido en el repositorio) con la config `pi05_knot_h50`; requiere el código modificado que añade la política de nudos bimanual y la proyección de acción ensanchada.
- Latencia y throughput: la política se consulta cada 50 pasos y ejecuta 50 filas a 10 Hz; no se proporcionan cifras de latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-yam-sharpa-knot14-video-h50-15k | no disponible | no disponible | Atar nudo de as de guía (simulación) | no disponible | Hugging Face |
| pi05-yam-sharpa-knot14-clean-h50-6k | no disponible | no disponible | Misma tarea, datos sin vídeos humanos | no disponible | Hugging Face |
| pi05-yam-sharpa-knot14-video-h50-10k | no disponible | no disponible | Misma tarea, 10.000 pasos | no disponible | Hugging Face |
| pi05_base (openpi) | no disponible | no disponible | Política VLA base de propósito general | no disponible en la información | openpi |

Las alternativas comparables son variantes del mismo experimento; no se dispone de datos para comparar con otros modelos VLA de terceros.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulación; no se ha ejecutado en un robot real.
- Rendimiento bajo: 4 nudos reales de 16 inicios evaluados (25%), con 34 inicios pendientes de evaluación.
- Tarea única y prompt fijo; no generaliza a otras instrucciones ni tareas.
- El código necesario para cargar la política (openpi modificado, commit `cf1fba9`) no está incluido en el repositorio.
- La licencia no está especificada, por lo que el uso comercial queda sin aclarar.
- La cámara de muñeca izquierda se sitúa en la imagen especular de la derecha y no se ha medido en un robot real, lo que puede introducir discrepancias en el despliegue físico.
- El conjunto de datos de entrenamiento son 300 trayectorias generadas por un agente autónomo, no demostraciones humanas directas; puede contener sesgos del controlador generador.
- Riesgo de alucinación motora: al ser una política de acción, puede producir comandos inviables fuera de la distribución de estados de entrenamiento.
- Los resultados de evaluación son parciales y fechados el 4 de diciembre de 2026; los checkpoints de 20.000 y 25.000 pasos aún no tienen resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint 6k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint 10k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint 20k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint 25k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Checkpoint 6k (clean): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
