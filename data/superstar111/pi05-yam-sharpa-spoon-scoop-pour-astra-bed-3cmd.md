# Superstar111/pi05-yam-sharpa-spoon-scoop-pour-astra-bed-3cmd

## Resumen

π0.5-yam-sharpa-spoon-scoop-pour-astra-bed-3cmd es una política de visión-lenguaje-acción (VLA) derivada de π0.5 y ajustada con la herramienta openpi de Physical Intelligence. La desarrolla el usuario Superstar111 y está pensada para controlar un brazo robótico YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones, ejecutando una tarea de manipulación de tres etapas encadenadas: coger una cuchara, recoger garbanzos y verterlos en una olla.

El modelo resuelve el problema de convertir instrucciones en lenguaje natural en comandos de articulación de baja frecuencia (10 Hz) a lo largo de un episodio de 479 observaciones (47,9 s). Cada etapa se activa con un comando distinto ("pick up the spoon", "scoop the beans", "pour the beans into the pot"), lo que lo convierte en un ejemplo de segmentación por instrucciones dentro de una misma política.

Es relevante por su enfoque de destilación desde un controlador generado por un agente de código (denominado Astra) en lugar de datos humanos o planificadores scriptados, y por publicar un protocolo de evaluación estricto con comprobaciones geométricas y físicas. El entrenamiento se realizó íntegramente en simulación (Isaac Lab) y el modelo no se ha probado en el robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5, ajustada con openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (episodios de 479 observaciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de la base π0.5 y se ajusta mediante openpi (commit eca022d, configuración `pi05_maggie_2skill_hcw_nojit`, semilla 43). El entrenamiento se ejecutó en 4 GPU RTX PRO 6000 Blackwell Server Edition en paralelo de datos, con un total de 9250 pasos sobre 143.700 filas (2,060 pasadas equivalentes a batch 32). Los pesos publicados son los de EMA en el paso 9249.

Los datos provienen de un profesor que es un controlador escrito por un agente de código (Codex, "Astra"), no de demostraciones humanas ni de un planificador scriptado. Se recolectaron 390 episodios aceptados de 390 intentos (340 sobre arranques de entrenamiento), de los que se usaron 300 para entrenamiento y 25 arranques de validación aparte. El pack `astra_sa_n300` contiene 900 segmentos y 143.700 filas (35.860 de pickup, 62.840 de scoop y 45.000 de pour), con tres vistas (head, wrist, cam1) a 284 x 160 renderizadas en simulación. La escena varía la altura del lecho de garbanzos (4,5 a 6,0 capas), el número de garbanzos sueltos (12 a 36) y la colocación de los objetos (hasta 20 mm y 5 grados), con autocolisión del robot activada.

## Capacidades

- Generación de acciones de control a 10 Hz para un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones.
- Ejecución de tareas encadenadas de manipulación: agarre de cuchara, scoop de garbanzos y vertido en olla.
- Cambio de comportamiento guiado por instrucción en lenguaje natural durante el episodio (tres comandos distintos).
- Percepción multimodal con tres vistas de cámara (head, wrist, cam1) a resolución 284 x 160.
- Cumplimiento de restricciones físicas y geométricas impuestas por el evaluador (agarre cerrado, holgura del mango, altura sobre la mesa, ausencia de solapamientos entre eslabones no vecinos).
- No se documentan capacidades de tool calling, agentes multi-paso generales, matemáticas, código ni audio.

## Casos de uso

- Investigación en destilación de políticas VLA: sirve como ejemplo reproducible de cómo destilar un controlador generado por un agente de código en una política π0.5, con protocolo de aceptación y validación documentado.
- Benchmark de manipulación encadenada en simulación: el episodio de tres etapas con criterios geométricos estrictos permite comparar políticas sobre una tarea compuesta en lugar de habilidades aisladas.
- Estudio de segmentación por instrucciones: el cambio de comando a mitad de episodio es útil para analizar cómo una política VLA conmuta entre subobjetivos sin reentrenamiento.
- Evaluación de robustez ante variaciones de escena: las variaciones de altura del lecho, orientación de la cuchara y colocación de objetos permiten medir generalización en simulador.
- Base para ajuste fino en tareas de pick-and-place con manos antropomórficas: la configuración de 28 articulaciones y autocolisión es un punto de partida para políticas con manos diestras.
- Docencia y prototipado en robótica: el modelo y su model card detallada permiten reproducir el pipeline openpi en laboratorios con GPUs de gama alta.
- No debe usarse en producción real sin validación previa en el robot, dado que no se ha probado en hardware físico.

## Benchmarks y rendimiento

La model card reporta resultados en simulación sobre los 25 arranques de validación, con 2 muestras por arranque, a 2, 5 y 7 filas ejecutadas por consulta (el servidor responde 10) y 479 pasos por episodio. El éxito se define por la regla completa (agarre cerrado en al menos el 80 % de los fotogramas con la cuchara en la mano, holgura del mango de 5 a 20 mm, mano al menos 30 mm sobre la mesa y 10 mm del descanso, sin solapamientos superiores a 1,0 mm entre eslabones no vecinos, al menos un garbanzo transportado al final del scoop y al menos uno en la olla al final del vertido, y límites físicos respetados).

| Condición | Resultado |
|---|---|
| Cobertura de layouts en recolección (handle a menos de 40 mm de pared) | 11 de 12 (92 %) |
| Cobertura de layouts en recolección (handle a 40-65 mm) | 42 de 42 (100 %) |
| Cobertura de layouts en recolección (handle a más de 65 mm) | 286 de 286 (100 %) |
| Cuchara girada más de 10° horario | 91 de 92 (99 %) |
| Lecho de 4,5 a 5,0 capas | 97 de 98 (99 %) |
| Éxito de la cadena completa en validación | no disponible en el extracto proporcionado |

No se han publicado resultados numéricos de la cadena completa en el fragmento disponible de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que sugiere pesos en precisión completa o mixta.
- GPU de entrenamiento documentadas: 4 x RTX PRO 6000 Blackwell Server Edition en paralelo de datos.
- GPU recomendadas para inferencia: no documentadas; por tamaño del repo, se requiere al menos una GPU con 16-24 GB de VRAM para pesos en precisión reducida, aunque no se confirma.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí en RTX 4090 o superiores si se aplica cuantización, pero no hay datos publicados.
- Opciones de despliegue: openpi (cliente-servidor, el servidor responde 10 filas por consulta) y el simulador dextool (commit e90e6f5) para evaluación.
- Latencia y throughput: no disponibles; el control opera a 10 Hz y el servidor devuelve 10 acciones por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5-yam-sharpa-spoon-scoop-pour-astra-bed-3cmd | no disponible | no disponible | Manipulación encadenada en simulación | no disponible | Hugging Face, 0 descargas |
| Superstar111/pour_v1_1cmd (gemelo) | no disponible | no disponible | Misma tarea con un solo comando | no disponible | Hugging Face |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | Repositorio openpi |
| Otros checkpoints openpi de la misma familia | no disponible | no disponible | Manipulación diversa | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo en simulación (Isaac Lab); no se ha ejecutado en el robot real.
- El montaje de la mano y la articulación 6 no están verificados en el hardware; la model card advierte de no aplicar la conversión de joint 6 de checkpoints anteriores.
- La pose de la cámara de muñeca es geométrica, no calibrada, y no está verificada en el robot.
- El cambio de comando en simulación depende de una comprobación del simulador (pickup check) que el robot real no tiene; en hardware debe sustituirse por un operador o un tiempo fijo, sin probar.
- Requiere una persona junto al botón de parada de emergencia durante la ejecución.
- Licencia no disponible, lo que impide confirmar el uso comercial.
- Idiomas y sesgos no documentados.
- Riesgo de alucinación no aplicable en el sentido textual, pero sí de fallo silencioso en la política (acciones incorrectas sin señal de error).
- No se documentan capacidades de tool calling, agentes generales ni matemáticas.
- El modelo gemelo `pour_v1_1cmd` usa un solo comando, lo que puede generar confusión al elegir checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-pour-astra-bed-3cmd
- Modelo gemelo: https://huggingface.co/Superstar111/pour_v1_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Simulador dextool (commit e90e6f5): no disponible como enlace directo en la información proporcionada
- Isaac Lab: no disponible como enlace directo en la información proporcionada
