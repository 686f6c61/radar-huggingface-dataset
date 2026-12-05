# thehanazhang/b601-button-pi05-contact-v1

## Resumen

El modelo `b601-button-pi05-contact-v1`, publicado por el usuario thehanazhang, es un ajuste fino (fine-tuning) derivado de `b601-button-pi05-step-3000` orientado a una tarea muy concreta de robótica: la calibración del contacto en la pulsación de un botón con un brazo robótico B601-RS. No es un modelo de lenguaje generalista, sino una política de control (policy) entrenada dentro del ecosistema LeRobot, que combina un modelo base tipo π0.5 con un "action expert" que genera secuencias de acciones a 15 Hz a partir de observaciones de cámara y estado de las articulaciones.

El modelo parte de una arquitectura de tipo vision-language-action (VLA): procesa observaciones visuales y produce comandos de posición articular. Este fine-tuning concreto modifica únicamente los cuatro últimos bloques transformer del action expert y la proyección de acciones, con el objetivo de que la política termine sus predicciones en la pose de contacto marcada visualmente, en lugar de incluir un retroceso posterior. Se entrenó con 1.460 observaciones de aproximación y pulsación marcada procedentes de 65 episodios.

La relevancia es acotada pero clara: ilustra un flujo de trabajo de edición de pesos quirúrgica sobre un modelo VLA existente para corregir un comportamiento específico (el punto final de la trayectoria), validado de forma offline con métricas geométricas de contacto. Los resultados publicados en la model card muestran mejoras medibles en coincidencias de contacto (de 4/96 a 17/96) y en error de altura (de 47,6 mm a 18,5 mm), aunque el contacto físico real no se ha verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 con action expert; fine-tuning de los 4 últimos bloques transformer y la proyección de acciones |
| Parametros totales | 4.143.404.816 (≈4,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (contrato de 15 Hz de entrada y acción; horizonte por chunks) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |
| Modelo base | thehanazhang/b601-button-pi05-step-3000 (commit c64fb037) |
| Dataset de entrenamiento | thehanazhang/b601-button-press-pi05 (commit 7d36436) |
| Tamaño del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo es una política de control robótico construida sobre π0.5, con un action expert que genera comandos de posición articular a 15 Hz. Este fine-tuning concreto no reentrena el modelo completo: modifica solo los cuatro últimos bloques transformer del action expert y la capa de proyección de acciones. Mantiene el contrato de entrada y acción original (15 Hz, mapeo de cámara y normalización sin cambios).

El entrenamiento adicional usó 1.460 observaciones de aproximación y pulsación marcada de 65 episodios. La innovación técnica principal es un cambio en el objetivo de aprendizaje: las acciones futuras siguen la demostración medida cuatro fotogramas por delante y se detienen en la pose de pulsación marcada visualmente; las acciones posteriores de cada chunk mantienen esa pose. Esto convierte el punto final aprendido de una secuencia que incluía el retroceso a una secuencia que termina en el contacto. La selección de paso (360 de una ejecución de 360 pasos) se hizo con 14 episodios del take 007; el take 009 se excluyó del ajuste y de la selección de paso, reservándose para validación. No se menciona uso de RLHF/DPO ni datos adicionales más allá de los 65 episodios citados.

## Capacidades

- Generación de secuencias de acción de posición articular para un brazo robótico B601-RS a 15 Hz.
- Percepción visual a partir de dos cámaras (mapeo de cámara preservado del modelo base).
- Predicción de trayectorias de aproximación y pulsación con terminación en pose de contacto marcada.
- Mantenimiento de pose tras el contacto dentro del chunk de acciones.
- Control bajo límites de velocidad articular (validado con límite de 22°/s por articulación a 15 Hz en las pruebas de replay).
- No soporta tool calling, function calling, agentes de texto ni capacidades multilingües: es una política de control, no un modelo de lenguaje.
- No dispone de feedback de fuerza de contacto; emite peticiones de posición articular.

## Casos de uso

- Automatización de pulsación de botones en líneas de montaje: la política puede aproximarse y detenerse en la pose de contacto marcada, adecuada para tareas repetitivas de accionamiento de interruptores donde se requiere terminar en contacto sin retroceso.
- Calibración de puntos finales en políticas VLA existentes: sirve como ejemplo de edición quirúrgica de pesos (solo 4 bloques y la proyección) para corregir el comportamiento terminal de un modelo preentrenado sin reentrenar todo.
- Investigación en robótica de manipulación de precisión: útil para estudiar la diferencia entre proximidad geométrica offline y contacto físico real, dado que el modelo documenta explícitamente esa brecha.
- Validación offline de políticas antes de despliegue físico: el modelo incluye artefactos de validación (validation.json, limited_replay.json) que permiten reproducir la evaluación geométrica con la URDF del B601.
- Replay rate-limited en simulación o banco de pruebas: los tests de aproximación con límite de velocidad (22°/s) permiten evaluar el comportamiento bajo restricciones de seguridad antes de ejecutar en hardware.
- Desarrollo de pipelines de fine-tuning sobre LeRobot: como referencia de flujo de trabajo para ajustar políticas π0.5 con datasets pequeños y validación por retención de episodios.

## Benchmarks y rendimiento

Los datos disponibles son de validación offline geométrica (no benchmarks estándar de NLP). Se presentan a continuación las métricas publicadas en la model card comparando el modelo padre con el editado:

| Medida retenida (take 009) | Padre | Editado |
|---|---:|---:|
| Coincidencias de contacto (cualquier botón) | 4/96 | 17/96 |
| Coincidencias de botón solicitado | 4/96 | 17/96 |
| Error horizontal medio en pulsación demostrada | 18,7 mm | 17,9 mm |
| Error absoluto medio de altura en pulsación demostrada | 47,6 mm | 18,5 mm |
| Error de altura con signo medio (positivo por encima) | +40,6 mm | -13,6 mm |
| Puntos finales sin restricción más de 8 mm por debajo de la altura demostrada | 14/96 | 57/96 |
| Error absoluto medio del brazo a diez pasos (grados) | 3,64 | 3,52 |
| Coincidencias de contacto en aproximación con límite de velocidad | 3/64 | 20/64 |
| Coincidencias de botón solicitado en aproximación limitada | 3/64 | 20/64 |
| Entrada en región de contacto en seis chunks replicados | 2/32 | 8/32 |
| Superación de cobertura de pose de cámara antes del contacto | 27/32 | 24/32 |
| Salida del hueco inicial tras diez acciones limitadas | 10/32 | 26/32 |

Tolerancias de evaluación: coincidencia de contacto dentro de 12 mm horizontal y 8 mm vertical de una referencia. El punto final bruto más bajo quedó 61,1 mm por debajo de su referencia. Estas métricas miden proximidad geométrica offline, no contacto físico ni accionamiento del interruptor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,14 mil millones de parámetros y pesos en safetensors (repositorio de 9,4 GB, lo que sugiere precisión de 16 bits), se requeriría del orden de 8-9 GB solo para los pesos; el consumo real depende del runtime de LeRobot y de los buffers de visión.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB), aunque no se confirma compatibilidad.
- ¿Cabe en GPU consumer? Probablemente sí por tamaño de pesos, pero no verificado en la documentación.
- Opciones de despliegue: librería LeRobot; el autor menciona un "arm launcher" que fija una revisión específica de Hugging Face mediante un despliegue "Dreamscale". No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de control).
- Latencia y throughput: no disponibles. El contrato de control es de 15 Hz, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / frecuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b601-button-pi05-contact-v1 | 4,14 mil millones | 15 Hz (contrato de entrada/acción) | Pulsación de botón B601-RS | no disponible | Hugging Face (0 descargas) |
| b601-button-pi05-step-3000 (padre) | no disponible (mismo base π0.5) | 15 Hz | Pulsación de botón B601-RS | no disponible | Hugging Face |
| π0.5 (modelo base genérico) | no disponible en esta información | no disponible | VLA generalista | no disponible | Referenciado como base |

No se dispone de datos de benchmarks comparables con otras políticas VLA en la información proporcionada.

## Limitaciones y advertencias

- El contacto físico, la fuerza de contacto y el accionamiento del interruptor no se han verificado con los pesos editados; la validación es puramente offline y geométrica.
- Los puntos finales brutos pueden extenderse por debajo de la pose de pulsación demostrada (el más bajo, 61,1 mm por debajo de su referencia), lo que supone riesgo de sobrepresión en hardware real.
- El modelo no tiene feedback de fuerza de contacto; solo emite peticiones de posición articular.
- Las tolerancias de evaluación (12 mm horizontal, 8 mm vertical) se eligieron sin medir el radio físico de la tapa del botón, por lo que no garantizan contacto real.
- El replay de seis chunks aproxima el feedback de observación y asume seguimiento ideal; el contacto con objetos y la operación en nuevas disposiciones de montaje requieren evaluación física.
- El take 009 se excluyó del ajuste y de la selección de paso, pero se usó para validación; el fallo conocido se reservó para revisión de fallos, lo que puede introducir sesgo en la selección.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Modelo altamente especializado en un robot y tarea concretos (B601-RS, pulsación de botón); no es generalizable a otras tareas sin reentrenamiento.
- Sesgos conocidos y riesgo de alucinación en el sentido de NLP no aplicables; el riesgo equivalente es la generación de trayectorias que no corresponden a la realidad física.
- El repositorio registra 0 descargas y 0 likes, sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thehanazhang/b601-button-pi05-contact-v1
- Modelo base (step 3000): https://huggingface.co/thehanazhang/b601-button-pi05-step-3000/tree/c64fb03703a0a84153c64ce496d6e4d9a8512949
- Dataset de entrenamiento: https://huggingface.co/datasets/thehanazhang/b601-button-press-pi05/tree/7d36436053fc48d496fdac2ca55f3c7d2cf1b771
- Validación de contacto emparejada: validation.json (referenciado en la model card)
- Replay con límite de velocidad y permutación de prompts: limited_replay.json (referenciado en la model card)
- Contrato de entrada: b601_contract.json (referenciado en la model card)
