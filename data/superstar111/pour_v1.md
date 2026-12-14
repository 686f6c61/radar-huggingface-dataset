# Superstar111/pour_v1

## Resumen

Superstar111/pour_v1 es una política vision-language-action (VLA) construida sobre π0.5 y afinada con el framework openpi de Physical Intelligence. El modelo controla un brazo robótico YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones para ejecutar una tarea de manipulación en tres etapas (recoger la cuchara, cargar garbanzos y verterlos en una olla) a lo largo de un episodio de 47,9 segundos y 479 observaciones a 10 Hz.

La particularidad del modelo es que se le conmutan tres comandos de lenguaje durante el episodio: "pick up the spoon", "scoop the beans" y "pour the beans into the pot". El autor lo describe como un "estudiante" de un controlador profesor escrito por un agente de código (Codex, denominado "Astra"), no de demostraciones humanas ni de un planificador scriptado. El entrenamiento se realizó íntegramente en simulación con Isaac Lab y el modelo no se ha ejecutado en el robot real.

El repositorio ocupa 12,4 GB y no registra descargas ni interacciones en el momento de la consulta. Se trata de un artefacto de investigación muy específico, con una model card inusualmente detallada en cuanto a protocolo de evaluación y cobertura de escenarios, pero sin datos publicados de benchmarks estándar ni información sobre licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5, afinada con openpi (commit eca022d) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (episodios de 479 observaciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comandos de entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El modelo parte de la base π0.5 y se afina con openpi usando la configuración `pi05_maggie_2skill_hcw_nojit`, semilla 43, en 4 GPU RTX PRO 6000 Blackwell Server Edition en paralelo de datos. Se entrenaron 9250 pasos sobre 143.700 filas (pack `astra_sa_n300`), equivalentes a 2,060 pasadas con batch 32. Los pesos publicados son los del EMA en el paso 9249. No se detalla la composición interna de la arquitectura más allá de su naturaleza VLA, ni el número de parámetros, ni si hubo RLHF o DPO.

Los datos provienen de un controlador profesor escrito por un agente de código, validado en 25 de 25 arranques reservados antes de la recolección. Se aceptaron 390 de 390 episodios (340 de 340 en arranques de entrenamiento), de los cuales se usaron 300 para entrenamiento y se reservaron 25 arranques de validación. El pack contiene 900 segmentos y 143.700 filas (35.860 de pickup, 62.840 de scoop y 45.000 de pour), con vistas de cabeza, muñeca y cam1 a 284 x 160 píxeles renderizadas en simulación. La escena incluye cama de garbanzos de altura variable (4,5 a 6,0 capas), entre 12 y 36 garbanzos sueltos, autocolisión activada y posiciones de bandeja, base de la cuchara y quemador con olla perturbadas hasta 20 mm y 5 grados.

## Capacidades

- Control robótico de manipulación de tres etapas encadenadas (pickup, scoop, pour) con conmutación de comandos de lenguaje a mitad de episodio.
- Seguimiento de instrucciones de lenguaje natural por etapa, con cambios disparados por una comprobación del simulador o por observación fija.
- Política visomotora que consume tres vistas de cámara (cabeza, muñeca, cam1) a 284 x 160.
- Ejecución de agarre de potencia cerrado sobre el mango de la cuchara con restricciones geométricas verificadas.
- Operación con mano de 28 articulaciones (Sharpa Wave) sobre brazo YAM Ultra 2.
- No se documentan capacidades de tool calling, agentes multi-paso generales, matemáticas, código ni multimodalidad fuera del bucle visomotor.

## Casos de uso

- Investigación en imitación desde profesores automáticos: el modelo sirve para estudiar cómo un controlador generado por un agente de código puede destilarse en una política VLA, comparando con su gemelo `pour_v1_1cmd` entrenado con un solo comando.
- Benchmark de manipulación encadenada en simulación: útil para evaluar políticas en tareas de varias etapas con criterios de éxito geométricos estrictos (agarre cerrado en al menos el 80 % de los fotogramas, holgura de 5 a 20 mm, etc.).
- Estudio de robustez a variaciones de layout: el modelo se entrenó con cobertura documentada por bin (distancia del mango a la pared, giro de la cuchara, altura de la cama), lo que permite analizar generalización ante esas perturbaciones.
- Prueba de conmutación de comandos en políticas VLA: sirve para investigar cómo afecta cambiar la instrucción a mitad de episodio frente a una única instrucción.
- Base para transferencia sim-a-real: aunque no se ha probado en el robot, es un punto de partida para estudiar el desajuste de calibración de la cámara de muñeca y del offset de la articulación 6.
- Docencia y reproducción de pipelines openpi: el detalle de configuración, semilla y número de pasos permite replicar el entrenamiento en infraestructura similar (4 x RTX PRO 6000).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card reporta resultados de simulación sobre 25 arranques de validación con 2 muestras cada uno y 2, 5 y 7 filas ejecutadas por consulta, pero el texto proporcionado se corta antes de ofrecer las cifras de éxito por etapa, por lo que no se pueden reproducir aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 12,4 GB, lo que da una cota inferior orientativa del espacio en disco.
- GPU de entrenamiento documentadas: 4 x RTX PRO 6000 Blackwell Server Edition en paralelo de datos.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo sugiere que podría requerir GPUs de gama alta o profesionales.
- Opciones de despliegue: el autor cita openpi (commit eca022d) y un servidor que responde 10 filas por consulta; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control opera a 10 Hz en simulación.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superstar111/pour_v1 | π0.5 + openpi | Pickup/scoop/pour con 3 comandos | 479 observaciones | no disponible | Hugging Face |
| Superstar111/pour_v1_1cmd | π0.5 + openpi | Misma tarea con un solo comando | no disponible | no disponible | Hugging Face |
| π0.5 (base) | — | Política VLA generalista | no disponible | no disponible | Referenciado vía openpi |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (Isaac Lab); no se ha ejecutado en el robot real.
- El montaje de la mano y la articulación 6 no están verificados en el banco: en simulación la articulación 6 lee +7,9 grados en la postura de reposo con la palma hacia abajo, sin offset; cualquier diferencia en el robot real debe tratarse como offset.
- La pose de la cámara de muñeca en entrenamiento es geométrica, no calibrada, y no está verificada en el robot.
- La conmutación del primer comando en simulación depende de una comprobación del simulador que el robot real no tiene; en el banco debe hacerla un operador o fijarse por tiempo, y no se ha probado.
- Requiere una persona junto al botón de parada de emergencia durante la ejecución.
- Licencia no especificada: no hay garantía de uso comercial.
- Idiomas no declarados; los comandos de entrenamiento están en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Cobertura limitada a la escena descrita (cama de garbanzos, bandeja, quemador con olla); no se documenta generalización fuera de ella.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pour_v1
- Modelo gemelo: https://huggingface.co/Superstar111/pour_v1_1cmd
- openpi: https://github.com/Physical-Intelligence/openpi
