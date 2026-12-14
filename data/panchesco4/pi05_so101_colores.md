# Panchesco4/pi05_so101_colores

## Resumen

`Panchesco4/pi05_so101_colores` es un fine-tune del modelo base `lerobot/pi05_base` (π0.5, vision-language-action) especializado en una tarea robótica concreta: con cuatro cubos de colores (rojo, azul, verde, amarillo) sobre una mesa, el brazo robótico SO-101 debe coger el cubo del color indicado en la instrucción y depositarlo en la casilla del mismo color. Lo desarrolla el usuario Panchesco4 y se publica en Hugging Face bajo la librería LeRobot con el pipeline `robotics`.

El modelo combina percepción visual (dos cámaras de 640x480), comprensión de instrucciones en lenguaje natural y generación de acciones motoras en chunks de 50 pasos, con 4.143.404.816 parámetros en pesos completos y un repositorio de 9,4 GB. Su relevancia radica en que demuestra que un fine-tune de imitación con solo 100 episodios teleoperados (37.011 frames a 30 fps) puede superar ampliamente a alternativas como SmolVLA en la misma tarea: 11 de 11 aciertos en robot real y una correlación de 0,91 en la prueba offline de generalización a colores no grabados, frente a 0,10 de SmolVLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5, fine-tune de `lerobot/pi05_base` |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bfloat16) |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) en bfloat16 de `lerobot/pi05_base`, un modelo vision-language-action de la familia π0.5. Recibe dos cámaras RGB de 640x480 (wrist camera en el slot `left_wrist_0_rgb` y cámara cenital en `base_0_rgb`, con el tercer slot vacío), el estado del robot (6 articulaciones en grados y pinza en porcentaje) y una instrucción textual del tipo `Pick up the <color> cube and place it in the <color> square`. Genera acciones motoras en chunks de 50 pasos.

El entrenamiento se realizó sobre el dataset `Panchesco4/so101_colores`: 100 episodios teleoperados (25 por color, 37.011 frames a 30 fps), durante 8.000 pasos con batch de 32. Se aplicó aumento de datos de brillo, contraste, nitidez y transformaciones afines, excluyendo deliberadamente hue y saturación porque el color es la variable de la tarea. El entrenamiento se ejecutó en una NVIDIA GB10 durante aproximadamente 46 horas (20,5 s/paso) con LeRobot 0.7.0. No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de acciones motoras para el brazo robótico SO-101 en chunks de 50 pasos a 30 fps.
- Comprensión de instrucciones en inglés con la plantilla `Pick up the <color> cube and place it in the <color> square`, para los colores red, blue, green y yellow.
- Percepción visual multi-cámara: cámara de muñeca y cámara cenital, ambas a 640x480.
- Condicionamiento por estado del robot: 6 articulaciones en grados y pinza en porcentaje.
- Generalización a colores no vistos en el episodio grabado (correlación offline de 0,91 entre rotación base predicha y cubo solicitado).
- Inferencia remota mediante `lerobot-policy-server` con modo chunk y round trip de 0,22 s por chunk (1,67 s de movimiento).
- No dispone de tool calling, agentes multi-paso ni capacidades de visión general fuera de la tarea robótica.

## Casos de uso

- Automatización de picking por color en laboratorio: el modelo coge el cubo del color dictado en la instrucción y lo coloca en la casilla correspondiente, con 11 de 11 aciertos en robot real en las pruebas del autor. Adecuado para demostraciones de manipulación guiada por lenguaje.
- Investigación en imitation learning: sirve como referencia reproducible para comparar fine-tunes de π0.5 frente a SmolVLA sobre el mismo dataset de 100 episodios, con métricas offline y en robot.
- Benchmark de generalización composicional: la prueba offline de pedir un color distinto al grabado (correlación 0,91) permite evaluar si el modelo condiciona la acción al lenguaje y no solo a la imagen.
- Prototipado de despliegue cliente-servidor en robótica: el modo `remote` con `lerobot-policy-server` y round trip de 0,22 s por chunk permite separar la inferencia del robot en una red Ethernet directa.
- Educación y formación en robótica: el pipeline completo con LeRobot 0.7.0, SO-101 y dos cámaras OpenCV sirve como ejemplo didáctico de VLA aplicado a una tarea acotada.
- Base para nuevos fine-tunes: al derivar de `lerobot/pi05_base`, puede reentrenarse con datos propios de otra mesa, otros objetos o nuevas instrucciones, aunque el autor advierte que fuera de su configuración hará falta datos propios.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| En robot real | 11 de 11 (blue 5, red 2, yellow 2, green 2) |
| Offline, pidiendo un color distinto al grabado (correlación entre rotación base predicha y cubo solicitado) | 0,91 |
| Misma prueba offline con SmolVLA entrenado con los mismos datos (30.000 pasos) | 0,10 |
| Offline servido por red | 0,84 |
| Offline con cámaras intercambiadas por error de serving | 0,67 |

Los resultados en robot provienen de pocos ensayos, juzgados a ojo por el operador, en un solo robot y una sola mesa. Dos ensayos previos con las cámaras intercambiadas por un error de serving no se contabilizan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.143.404.816 parámetros en bfloat16, el peso ronda los 8,3 GB, por lo que se necesita al menos una GPU con más de 8 GB de VRAM; el dato exacto no se especifica.
- GPU recomendadas: no disponible. El entrenamiento se hizo en una NVIDIA GB10 durante unas 46 horas.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos sería viable en GPUs de 12-16 GB o superiores, pero no hay dato oficial.
- Opciones de despliegue: LeRobot 0.7.0 con `lerobot-rollout` (estrategia base o inferencia remota vía `lerobot-policy-server` con `--inference.type=remote`, modo chunk y encoding raw). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: round trip de 0,22 s por chunk sobre cable Ethernet directo, equivalente a 1,67 s de movimiento por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Panchesco4/pi05_so101_colores` | 4.143.404.816 | no disponible | 11/11 en robot; 0,91 offline | gemma | Hugging Face, 0 descargas, 0 likes |
| SmolVLA (entrenado con los mismos datos, 30.000 pasos) | no disponible | no disponible | 0,10 offline | no disponible | no disponible |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado para una sola mesa, una sola alfombrilla, estos cubos concretos y estas posiciones de cámara; en otros entornos hará falta datos propios.
- No señala cuándo ha terminado la tarea.
- Mueve un brazo real: hay que mantener distancia de seguridad y tener previsto cortar la alimentación.
- El orden de las cámaras importa: el modelo las distingue por su posición en `input_features` (muñeca primero), no por nombre. Si se reescribe `config.json` y se intercambian, no da error pero la puntuación offline baja de 0,84 a 0,67.
- Solo se probó la plantilla de instrucción `Pick up the <color> cube and place it in the <color> square`; otras formulaciones no se han validado.
- El tokenizer es `google/paligemma-3b-pt-224`: hay que aceptar su licencia en Hugging Face e iniciar sesión antes de ejecutar el rollout.
- El comando de rollout local en el ordenador del robot no fue probado; los resultados se obtuvieron con el modelo en un segundo equipo usando `lerobot-policy-server`.
- Licencia Gemma: sujeto a Gemma Terms of Use y Prohibited Use Policy; revisar restricciones antes de uso comercial.
- Los resultados en robot son pocos ensayos juzgados a ojo por el operador, en un único robot y una única mesa.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Panchesco4/pi05_so101_colores
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Panchesco4/so101_colores
- Tokenizer: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
