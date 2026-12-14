# Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-1cmd

## Resumen

π0.5-yam-sharpa-spoon-scoop-astra-block-1cmd es una política de visión-lenguaje-acción (VLA) derivada de π0.5, la familia de modelos robóticos de Physical Intelligence, y ajustada mediante la herramienta openpi. El autor la publica bajo el identificador Superstar111 y está diseñada para una tarea única y muy concreta: que un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones recoja una cuchara de su soporte y sirva judías con ella. El modelo se entrenó exclusivamente en simulación (Isaac Lab) y, según la model card, todavía no se ha ejecutado en el robot real.

El interés técnico no está en la arquitectura, heredada de π0.5, sino en el método de generación de datos: el "profesor" no es un humano ni un planificador scriptado, sino un agente de código (Codex, apodado "Astra") que escribió y ajustó un controlador completo contra el evaluador del simulador. Los episodios aceptados de ese controlador constituyen las 300 demostraciones de entrenamiento. El resultado es un ejemplo temprano de destilación de un controlador generado por agente de código en una política neuronal, con todas las advertencias de sim-a-real que ello implica.

El repositorio ocupa 12,5 GB y no declara licencia ni idiomas soportados. Es un artefacto de investigación, no un modelo de producción: la propia model card documenta fallos de auto-colisión en la mano y una tasa no despreciable de contacto con la mesa durante el agarre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, ajustada con openpi |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el prompt de comando es en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,5 GB; openpi usa safetensors/JAX) |

## Arquitectura y entrenamiento

La política parte de π0.5, un modelo VLA que combina un backbone de visión-lenguaje con un experto de acción que genera secuencias motoras condicionadas por imágenes y una instrucción en lenguaje natural. El ajuste se realizó con openpi en el commit d197906 (c49008b más el prompt de un solo comando), configuración `pi05_maggie_2skill_hcw_nojit`, durante 6000 pasos con semilla 43 sobre una única RTX PRO 6000. No se detallan el número de parámetros ni la composición del corpus preentrenado de π0.5.

Los datos de entrenamiento son 300 episodios aceptados del controlador profesor sobre escenas de entrenamiento, empaquetados como `astra_p1_n300`: 300 segmentos y 93.600 filas, con el filtro de reposo de checkpoints anteriores (conservar 3 fotogramas de una racha estática). Las vistas son head, wrist y cam1 a 284 x 160, renderizadas con el soporte de bloques en apariencia nominal. Cada episodio dura 32,9 s (329 pasos) e incluye la secuencia completa de recogida y cucharada. Las condiciones de aceptación son estrictas: agarre de potencia cerrado sobre el mango en al menos el 80 % de los fotogramas sostenidos, 5 a 20 mm del extremo del mango libres más allá de la mano, mano al menos 30 mm sobre la mesa durante toda la recogida y al menos 10 mm lejos del soporte, y al menos una judía transportada. En los 300 episodios, el punto más bajo de la mano durante la recogida promedió 36,7 mm sobre la mesa, con mínimo de 35,4 mm.

## Capacidades

- Ejecución de una tarea manipulativa compuesta de dos habilidades encadenadas (recoger cuchara y servir judías) a partir de un único comando en inglés.
- Control de un brazo de 7 grados de libertad con una mano antropomórfica de 28 articulaciones, incluyendo agarre de potencia cerrado.
- Política condicionada por tres vistas de cámara (head, wrist, cam1) a 284 x 160.
- Generalización limitada a variaciones de posición y orientación del soporte, la bandeja y la cuchara (hasta 20 mm y 5 grados en soporte y bandeja; hasta 10 mm y 20 grados en la cuchara).
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, diálogo multilingüe ni otras tareas fuera de la secuencia entrenada.

## Casos de uso

- Investigación en destilación de controladores: reproducir el pipeline en el que un agente de código genera un controlador en simulador y sus episodios aceptados se destilan en una política VLA, como banco de pruebas para estudiar la calidad de la imitación.
- Estudio de sim-a-real en manipulación diestra: usar el checkpoint como caso documentado de transferencia fallida o parcial, con métricas concretas de auto-colisión y contacto con la mesa que sirven de línea base.
- Evaluación de robustez de agarres: analizar cómo varía la tasa de éxito al ejecutar distinto número de filas por consulta (2, 5 o 7), un parámetro de despliegue que la model card reporta explícitamente.
- Benchmark interno de políticas VLA: comparar contra π0.5 base u otras políticas openpi en la misma escena Isaac Lab con el mismo evaluador y las mismas condiciones de aceptación.
- Generación de datos sintéticos para otras políticas: los 300 episodios aceptados y el empaquetado `astra_p1_n300` pueden reutilizarse como conjunto de demostraciones para entrenar variantes con agarres corregidos.
- Docencia y divulgación: ilustrar de forma tangible los límites de entrenar en un simulador que permite la interpenetración de eslabones del propio robot.

## Benchmarks y rendimiento

Resultados en simulación sobre 25 escenas de validación, 2 muestras cada una, 329 pasos por episodio, evaluados por el evaluador del propio profesor. Éxito significa al menos una judía transportada, cuchara en la mano al final, dentro de los límites físicos y con las condiciones de agarre; "solo cucharada" relaja las condiciones de agarre.

| Filas ejecutadas por consulta | Éxito | Solo cucharada | Al menos 1 judía | Al menos 3 judías | Cuchara en mano al final | Punto más bajo de la mano (media) | Toca la mesa |
|---|---|---|---|---|---|---|---|
| 2 | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | 6 de 50 episodios |
| 5 | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | 1 de 50 episodios |
| 7 | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | 0 de 50 episodios (mínimo -1,6 mm) |

El profesor, controlador escrito por el agente de código, alcanzó 25 de 25 episodios en las colocaciones de test reservadas según su propia evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no procede aplicarlos a una política VLA.

## Requisitos de hardware

- Entrenamiento documentado: una RTX PRO 6000, 6000 pasos, openpi d197906.
- VRAM de inferencia: no disponible; el repo pesa 12,5 GB, lo que da una cota inferior orientativa del orden de decenas de GB en precisión completa.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del repo y el stack openpi/JAX, se requiere una GPU de datacenter con al menos 24-48 GB de VRAM.
- GPU de consumo: no confirmado; probablemente no cabe en tarjetas de 8-16 GB sin cuantización, y no se documentan opciones de cuantización.
- Despliegue: openpi (servidor de políticas); la model card menciona un servidor que siempre responde 10 filas y un cliente que decide cuántas ejecutar por consulta.
- Latencia y throughput: no disponibles; el episodio completo son 329 pasos (32,9 s) en simulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5-yam-sharpa-spoon-scoop-astra-block-1cmd | no disponible | no disponible | Recoger cuchara y servir judías (YAM Ultra 2 + Sharpa Wave) | no disponible | Hugging Face, 0 descargas |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible en la información | openpi |
| Otras políticas openpi ajustadas | no disponible | no disponible | Tareas manipulativas específicas | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo en simulación; no verificado en el robot real.
- Auto-colisión de eslabones de la mano: en 25 de 25 rollouts a 7 filas por consulta, los eslabones se solapan entre 7,7 y 9,0 mm en el 76-79 % de los fotogramas (pulgar a través de índice, corazón, anular y meñique; índice con palma; meñique con anular). En la mano real esto es físicamente imposible y los motores se bloquearán; hay que vigilar corriente y temperatura.
- Contacto con la mesa durante la recogida: 6 de 50 episodios a 2 filas por consulta, 1 a 5 y 0 a 7, con mínimo de -1,6 mm. Recomendación explícita de operar con una persona en la parada de emergencia.
- El soporte de bloques no se movió de forma independiente de la bandeja en entrenamiento (error de siembra del generador), por lo que el modelo no generaliza a movimientos independientes.
- Montaje de la mano y articulación 6 sin verificar en el banco; si la lectura a la postura de reposo con palma hacia abajo difiere de +7,9°, esa diferencia es el offset a aplicar.
- Pose de la cámara de muñeca geométrica, no calibrada, y sin verificar en el banco.
- Licencia no declarada: no hay autorización explícita para uso comercial.
- Sin datos de sesgos, idiomas ni alucinación aplicables; el prompt de comando está en inglés.
- Modelo de autor individual con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-1cmd
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
