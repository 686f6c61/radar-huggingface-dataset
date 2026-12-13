# Superstar111/pour_once20clean_rerun_meascam_h50_s6k_1cmd_zedaug_5k

## Resumen

Este repositorio contiene un checkpoint intermedio (paso 5.000 de 6.000) de una política π0.5 ajustada mediante openpi para una tarea robótica de manipulación. El modelo ejecuta tres habilidades encadenadas en un solo episodio —coger una cuchara, recoger garbanzos de una bandeja y verterlos en una olla— bajo una única instrucción en lenguaje natural: "pick up the spoon, scoop the beans and pour them into the pot". El brazo empleado es un YAM Ultra 2 con una mano Sharpa Wave de 28 articulaciones, y el entrenamiento se realizó íntegramente en simulación.

Se trata de un modelo de visión-lenguaje-acción (VLA) derivado de π0.5, la arquitectura de Physical Intelligence, con ajuste fino completo sobre 300 trayectorias simuladas generadas por un agente de codificación autónomo en una sesión de 24 horas y sin vídeos humanos. El repositorio es un *rerun*: repite la descripción de tarea y receta de un modelo anterior, pero entrenado sobre las trayectorias de una nueva sesión repetida.

Es relevante como ejemplo de política VLA de horizonte largo (50 acciones a 10 Hz) entrenada con datos sintéticos y una sola instrucción compuesta, aunque conviene subrayar que este checkpoint concreto no fue evaluado ni en simulación ni en robot, y que el modelo nunca se ha ejecutado sobre hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (visión-lenguaje-acción, transformer) con entrada de estado discreta |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en formato openpi nativo) |
| Idiomas soportados | no disponible (instrucción de entrenamiento en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (`checkpoint/params/`), con `norm_stats.json` y `SHA256SUMS` |
| Horizonte de acción | 50 pasos a 10 Hz |
| Articulaciones | 28 (6 del brazo como offsets, 22 de la mano absolutas) |
| Entradas | estado de 28 ángulos medidos + 28 objetivos previos, 3 imágenes RGB 160×284 |
| Salida | `actions` de forma (50, 28) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de π0.5, la arquitectura VLA de Physical Intelligence, implementado sobre el commit `8b72ad9` de openpi (una versión modificada que añade las configuraciones de vertido, no incluida en el repositorio). La configuración `pi05_…_2skill_hcw_openpiaug_cam1geo_h50` usa entrada de estado discreta, horizonte de acción de 50 pasos a 10 Hz y 28 articulaciones: 6 del brazo expresadas como offsets respecto al comando anterior y 22 de la mano en valores absolutos.

El entrenamiento partió de los pesos base de π0.5 y usó 96.282 filas de entrenamiento (una por instante de consulta, tras el filtro de inactividad del empaquetador), cada una con un bloque de 50 objetivos articulares. Los datos son 300 trayectorias simuladas generadas por un agente autónomo en una sesión de 24 horas, sin vídeos humanos, y re-renderizadas desde sus articulaciones y poses de objeto en tres vistas (cámara de cabeza, de muñeca y cam1 fija en el borde lejano de la mesa) a 284×160 píxeles. Se aplicó *colour jitter* de openpi en cada vista y un recorte aleatorio del 95 % con rotación de hasta 5 grados en las vistas de cabeza y cam1.

La receta: 6.000 pasos, batch 64, schedule coseno (pico 5e-5 a 5e-6, warm-up 500), AdamW con recorte de gradiente a 1.0, EMA 0.999, semilla 43 y estadísticas de normalización de este dataset, sobre 4 NVIDIA H200. Se conservaron el paso 5.000 (este repositorio) y el paso final 5.999 (evaluado, no publicado).

## Capacidades

- Manipulación robótica de tres habilidades encadenadas en un episodio: coger la cuchara, recoger garbanzos y verterlos en la olla.
- Ejecución bajo una única instrucción compuesta en lenguaje natural para todo el episodio.
- Control de un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones (6 del brazo + 22 de la mano).
- Política de horizonte largo: predice bloques de 50 acciones a 10 Hz por consulta.
- Entrada multimodal: tres vistas RGB (cabeza, muñeca, cam1) más estado articular medido y objetivos previos.
- Reglas de la tarea "once20": al menos 20 garbanzos recogidos y vertidos, cada habilidad exactamente una vez, cama superior 10–35 mm bajo el borde de la bandeja, movimiento continuo y dentro de los límites del robot real.
- No soporta tool calling, function calling, agentes de texto ni capacidades multilingües: es una política de acción, no un modelo de lenguaje conversacional.

## Casos de uso

- Investigación en políticas VLA con datos sintéticos: sirve para estudiar cómo se comporta π0.5 ajustado sobre trayectorias generadas por un agente autónomo sin vídeos humanos, comparando con la sesión anterior.
- Reproducción de experimentos de manipulación encadenada: permite repetir la receta (config, vistas, batch, semilla 43, 4×H200) y contrastar el efecto del *rerun* sobre una nueva sesión de datos.
- Evaluación de checkpoints intermedios: al ser el paso 5.000 de 6.000, es útil para analizar la curva de aprendizaje y comparar con el paso final 5.999 (no publicado).
- Benchmark de encadenamiento de habilidades: la tarea exige tres habilidades en un episodio de 900 pasos (90 s), lo que lo hace adecuado para medir éxito compuesto y no solo habilidades aisladas.
- Estudio de robustez de horizonte: al existir una variante con horizonte 20 sobre los mismos datos, permite comparar horizontes de acción bajo idéntica receta.
- Base para ajuste fino posterior: al ser un fine-tune completo desde π0.5 con estadísticas de normalización incluidas, puede servir de punto de partida para nuevas tareas de vertido en el mismo montaje.
- Validación de protocolos de evaluación en simulación: el protocolo de 50 filas por consulta (25 inicios retenidos × 2 muestras, 900 pasos) es reutilizable para comparar políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint. El autor indica explícitamente que el paso 5.000 (este repositorio) nunca fue evaluado, ni en simulación ni en robot. Los únicos datos disponibles corresponden al paso final 5.999 de la misma ejecución, que no está en este repositorio:

| Modelo (checkpoint) | Cogió | Recogió | Vertió | Pasa todas las comprobaciones |
|---|---|---|---|---|
| Este *rerun*, paso 5.999 (no publicado) | 50/50 | 48/50 | 48/50 | 36/50 |
| Modelo anterior, paso 5.999 | 36/50 | 36/50 | 36/50 | 29/50 |
| Este *rerun*, paso 5.000 (este repositorio) | no evaluado | no evaluado | no evaluado | no evaluado |

Protocolo: bucle cerrado en simulación, imágenes renderizadas por las mismas cámaras que en entrenamiento, 50 filas ejecutadas por consulta (25 inicios retenidos × 2 muestras), 50 episodios de 900 pasos, una sola instrucción, evaluados por las comprobaciones del propio evaluador. "Pasa todas las comprobaciones" excluye la comprobación de remover (no aplica a esta tarea) e incluye la de recuento de garbanzos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, pero no se detalla el desglose entre pesos y estadísticas.
- GPU de entrenamiento: 4 NVIDIA H200 (según la model card).
- GPU recomendadas para inferencia: no disponible; π0.5 requiere típicamente GPU de datacenter, pero no se confirma en la información.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: openpi (commit `8b72ad9` con las configuraciones de vertido, no incluidas). Este repositorio no incluye *serving bundle*, a diferencia de los del modelo anterior.
- Interfaz de servicio: petición con `observation/state` (28 ángulos medidos + 28 objetivos previos en radianes) y tres imágenes uint8 RGB de 160×284; respuesta `actions` (50, 28) a 10 Hz.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Horizonte | Datos | Éxito (paso 5.999) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este *rerun* (paso 5.000) | π0.5 VLA | 50 @ 10 Hz | 300 trayectorias simuladas, sin vídeo | no evaluado | no disponible | público (solo paso 5.000) |
| `pour_once20clean_meascam_h50_s6k_1cmd_zedaug` | π0.5 VLA | 50 @ 10 Hz | 300 trayectorias simuladas, sin vídeo | 29/50 | no disponible | público (paso 5.999 y 5.000) |
| `pour_once20clean_rerun_meascam_h20_s6k_1cmd_zedaug_5k` | π0.5 VLA | 20 @ 10 Hz | mismos datos que este *rerun* | no disponible | no disponible | público (paso 5.000) |
| π0.5 base (Physical Intelligence) | VLA | no disponible | no disponible | no disponible | no disponible | referencia |

## Limitaciones y advertencias

- Este checkpoint (paso 5.000) no fue evaluado: no hay evidencia de rendimiento ni en simulación ni en robot.
- El modelo se entrenó solo en simulación y nunca se ha ejecutado sobre un robot real; el salto a hardware físico no está validado.
- El paso final 5.999, que sí fue evaluado, no está publicado, por lo que no puede reproducirse el resultado reportado.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- El repositorio no incluye *serving bundle*; desplegarlo exige reconstruir el entorno openpi con la versión modificada (`8b72ad9`) que añade las configuraciones de vertido.
- La instrucción de entrenamiento está en inglés y la tarea es única y muy específica; no hay capacidades multilingües ni generalización a otras instrucciones.
- Riesgo de sobreajuste al montaje: las cámaras, el brazo YAM Ultra 2 y la mano Sharpa Wave concretos forman parte de la distribución de entrenamiento.
- Los datos provienen de un agente autónomo sin supervisión humana en la generación; aunque todas las trayectorias pasaron una re-comprobación, la diversidad es limitada (una sola sesión, 300 trayectorias).
- `RUN_INFO.txt` contiene rutas y nombres de máquinas del clúster de entrenamiento, lo que puede exponer información de infraestructura.
- No se dispone de información sobre sesgos, alucinación en el sentido lingüístico ni límites de contexto, al no ser un modelo de lenguaje general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_once20clean_rerun_meascam_h50_s6k_1cmd_zedaug_5k
- Modelo anterior que este *rerun* repite: https://huggingface.co/Superstar111/pour_once20clean_meascam_h50_s6k_1cmd_zedaug
- Checkpoint paso 5.000 del modelo anterior: https://huggingface.co/Superstar111/pour_once20clean_meascam_h50_s6k_1cmd_zedaug_5k
- Variante con horizonte 20 sobre los mismos datos: https://huggingface.co/Superstar111/pour_once20clean_rerun_meascam_h20_s6k_1cmd_zedaug_5k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
