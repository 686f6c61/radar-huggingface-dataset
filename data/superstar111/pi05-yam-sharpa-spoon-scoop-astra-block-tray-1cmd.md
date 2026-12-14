# Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-tray-1cmd

## Resumen

π0.5-yam-sharpa-spoon-scoop es una política de visión-lenguaje-acción (VLA) desarrollada por el usuario Superstar111 y derivada del modelo base π0.5 de Physical Intelligence. Está especializada en una única tarea de manipulación robótica: coger una cuchara de su soporte y usarla para recoger garbanzos de una bandeja, todo ello con un único comando de lenguaje ("pick up the spoon and scoop the beans"). El modelo se ha entrenado exclusivamente en simulación mediante Isaac Lab y el framework openpi, sobre un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un checkpoint de investigación con una tarea fija, entrenado con 300 episodios aceptados generados por un controlador profesor escrito por un agente de código (denominado "Astra"). Su interés técnico reside en la metodología: verificación de cobertura del dataset antes del entrenamiento, un profesor con nueve condiciones de aceptación y una política resultante que, según el autor, generaliza sobre variaciones de altura del lecho de garbanzos, orientación de la cuchara y posición de la bandeja.

El repositorio ocupa 12,4 GB y contiene pesos en formato openpi. No se ha ejecutado en el robot real, no declara licencia y no tiene descargas ni interacciones en el momento de redactar esta ficha. Cualquier evaluación de su rendimiento en hardware físico está, por tanto, pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, fine-tuning de openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comando de ejemplo en ingles) |
| Licencia | no disponible |
| Formato de pesos | pesos openpi (repositorio de 12,4 GB); no se especifica safetensors ni GGUF |
| Config de entrenamiento | `pi05_maggie_2skill_hcw_nojit`, 6000 pasos, batch 32, seed 43 |
| Hardware de entrenamiento | 2 x RTX PRO 6000 Blackwell |
| Entrada sensorial | vistas head, wrist y cam1 a 284 x 160 |
| Salida | acciones articulares para brazo YAM Ultra 2 + mano Sharpa Wave (28 articulaciones) |

## Arquitectura y entrenamiento

El modelo parte de la base π0.5 y se ajusta con openpi (commit d197906) bajo la configuración `pi05_maggie_2skill_hcw_nojit`, durante 6000 pasos con batch 32 y semilla 43, sobre 2 x RTX PRO 6000 Blackwell. La política consume tres vistas de cámara renderizadas en simulación (head, wrist y cam1) a resolución 284 x 160 y produce acciones para las 28 articulaciones de la mano Sharpa Wave junto con el brazo YAM Ultra 2.

El dataset de entrenamiento, empaquetado como `astra_p1_n300`, contiene 300 episodios aceptados y 98.700 filas. No procede de teleoperación humana ni de un planificador scripted, sino de un controlador profesor escrito por un agente de código (Codex, "Astra"), cuya versión tras 100 rollouts de ajuste superó 390 de 390 episodios en arranques nuevos. Cada episodio aceptado cumple un conjunto estricto de condiciones: agarre de potencia cerrado sobre el mango en al menos el 80 % de los fotogramas sostenidos, 5 a 20 mm del extremo del mango libres más allá de la mano, mano a al menos 30 mm de la mesa y 10 mm del soporte durante la recogida, sin solapamiento superior a 1,0 mm entre eslabones no adyacentes de la mano, todos los eslabones del robot a al menos 10 mm de la bandeja durante todo el episodio, y al menos un garbanzo transportado. La innovación metodológica destacable es la verificación de cobertura previa al entrenamiento: el conjunto de este modelo alcanza el 100 % en todos los bins de layout (posición del mango respecto a la bandeja, giro de la cuchara, altura del lecho), frente a los déficits del conjunto anterior b1_v1.

## Capacidades

- Ejecución de una tarea de manipulación fija: recoger una cuchara de su soporte y usarla para scoopar garbanzos de una bandeja, en un único episodio de 32,9 s.
- Control de una mano antropomórfica de 28 articulaciones (Sharpa Wave) con agarre de potencia cerrado sobre el mango.
- Percepción multimodal a partir de tres vistas de cámara (head, wrist, cam1).
- Generalización sobre variaciones de layout: posición del mango respecto a la bandeja (dentro de 40 mm, 40-65 mm, más de 65 mm), giro de la cuchara (±10° y más), altura del lecho de garbanzos (4,5 a 6,0 capas), y desplazamientos de la bandeja, el soporte y el quemador de hasta 20 mm y 5°.
- Condición de seguridad integrada: mantiene todos los eslabones del robot a al menos 10 mm de la bandeja durante todo el episodio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, diálogo multilingüe, visión general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en políticas VLA para manipulación con manos antropomórficas: sirve como checkpoint de referencia para estudiar cómo una política π0.5 se comporta en una tarea de scooping con 28 articulaciones, comparando su cobertura de layout con la de b1_v1.
- Generación de datos sintéticos y aumento de dataset: los 300 episodios aceptados con sus 98.700 filas y las tres vistas a 284 x 160 pueden reutilizarse para entrenar o evaluar otras políticas en el mismo simulador dextool.
- Validación de metodologías de verificación de cobertura: el modelo es un caso práctico de cómo comprobar la distribución del dataset antes del entrenamiento y descartar bins infrarrepresentados, replicable en otros pipelines de openpi.
- Estudio de profesores generados por agentes de código: permite analizar si un controlador escrito por un agente (Astra) produce datos de calidad suficiente para destilar una política, comparando la tasa de aceptación (390 de 390) con la de profesores previos.
- Pruebas de transferencia sim-a-real en brazos YAM Ultra 2 con mano Sharpa Wave: el checkpoint incluye indicaciones sobre el montaje de la mano y el offset de la articulación 6, útil para equipos que preparen el despliegue en el rig físico.
- Benchmark de robustez ante variaciones de escena: al cubrir alturas de lecho de 4,5 a 6,0 capas y orientaciones de cuchara de hasta ±20°, puede emplearse para medir la sensibilidad de políticas VLA a cambios geométricos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El autor reporta métricas internas de la recolección de datos y de la cobertura del dataset:

| Metrica | Este modelo | b1_v1 |
|---|---|---|
| Mango a menos de 40 mm de pared de bandeja (aceptados) | 12 de 12 (100 %) | 0 de 12 (0 %) |
| Mango a 40-65 mm de pared de bandeja | 42 de 42 (100 %) | 18 de 42 (43 %) |
| Mango a más de 65 mm de pared de bandeja | 286 de 286 (100 %) | 286 de 286 (100 %) |
| Cuchara girada más de 10° horario | 92 de 92 (100 %) | 59 de 92 (64 %) |
| Cuchara girada 0-10° horario | 69 de 69 (100 %) | 66 de 69 (96 %) |
| Cuchara girada 0-10° antihorario | 93 de 93 (100 %) | 93 de 93 (100 %) |
| Cuchara girada más de 10° antihorario | 86 de 86 (100 %) | 86 de 86 (100 %) |
| Lecho 4,5-5,0 capas | 98 de 98 (100 %) | 85 de 98 (87 %) |
| Lecho 5,0-5,5 capas | 134 de 134 (100 %) | 124 de 134 (92 %) |
| Lecho 5,5-6,0 capas | 108 de 108 (100 %) | 95 de 108 (88 %) |

Métricas del profesor durante la recolección: mano a 73,1 mm de media sobre la mesa en la recogida (mínimo 69,9 mm) y solapamiento máximo de 0,45 mm entre eslabones no adyacentes de la mano. No se reportan tasas de éxito de la política entrenada en simulación ni en el robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,4 GB y no se especifica cuantización ni tamaño de parámetros.
- GPU recomendadas: no disponible para inferencia. El entrenamiento se realizó con 2 x RTX PRO 6000 Blackwell.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (12,4 GB) sugiere que podría caber en GPUs con 16-24 GB de VRAM en precisión reducida, pero no hay datos que lo verifiquen.
- Opciones de despliegue: openpi (framework de Physical Intelligence); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de acciones robóticas.
- Latencia y throughput: no disponible.
- Requisito operativo: el autor indica ejecutar la recogida con una persona en el paro de emergencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5-yam-sharpa-spoon-scoop (este) | no disponible | no disponible | Scooping con cuchara, YAM Ultra 2 + Sharpa Wave | no disponible | Hugging Face, 0 descargas |
| b1_v1 (referencia del autor) | no disponible | no disponible | Misma tarea, profesor previo | no disponible | No referenciado en la información |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible en la información | openpi |

La comparación con b1_v1 se limita a la cobertura del dataset (tabla anterior); no hay datos de rendimiento de la política entrenada para ninguno de los dos. No se dispone de información sobre otros modelos comparables de la misma categoría con la que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (Isaac Lab); no se ha ejecutado en el robot real, por lo que el rendimiento físico es desconocido.
- Tarea única y fija: no es un modelo generalista; solo ejecuta la recogida y scooping descritos.
- Montaje de la mano y articulación 6: entrenado con el montaje girado como modelo principal; no debe aplicarse la conversión de la articulación 6 que necesitan los cinco checkpoints anteriores. En simulación la articulación 6 lee +7,9° en la postura de reposo con la palma hacia abajo, sin offset; no verificado en el rig.
- Cámara de muñeca: su pose en entrenamiento es geométrica (según el asiento del montaje), no calibrada, y no está verificada en el rig.
- Colisión entre eslabones de la mano: el simulador tiene autocolisión activada y cada episodio mantiene dos eslabones no adyacentes a menos de 1,0 mm de solapamiento (máximo 0,45 mm); el solapamiento propio del modelo no se detalla en los resultados.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Idiomas no declarados; el único comando documentado está en inglés.
- Sin descargas ni validación externa: no hay evidencia independiente de su comportamiento.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero la política puede fallar ante layouts fuera de la distribución cubierta (posiciones de cámara, iluminación, brazo y mesa no variaron en el entrenamiento).
- Requiere supervisión humana con paro de emergencia durante la ejecución en hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-tray-1cmd
- Framework openpi: https://github.com/Physical-Intelligence/openpi
- Simulador dextool (commit e90e6f5): no disponible como enlace directo en la información proporcionada
- Modelo base π0.5: no disponible como enlace directo en la información proporcionada
