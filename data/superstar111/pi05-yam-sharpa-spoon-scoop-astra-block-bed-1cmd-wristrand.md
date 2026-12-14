# Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-bed-1cmd-wristrand

## Resumen

π0.5 es una política visión-lenguaje-acción (VLA) desarrollada por Physical Intelligence, y este repositorio concreto es un fine-tune de esa arquitectura realizado por el usuario Superstar111 mediante la librería openpi. El modelo está entrenado para controlar un brazo robótico YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones, resolviendo una tarea única: coger una cuchara y recoger garbanzos de un lecho, todo ello bajo una sola instrucción en lenguaje natural ("pick up the spoon and scoop the beans"). El entrenamiento se ha realizado exclusivamente en simulación (Isaac Lab), por lo que no hay validación en el robot real.

La relevancia de esta ficha es doble. Por un lado, documenta el estado del arte de los modelos VLA de tipo π0.5 aplicados a manipulación diestra con manos de múltiples dedos, un dominio donde la recogida de datos es especialmente costosa. Por otro lado, su model card es inusualmente transparente: detalla la receta de recolección, las reglas de aceptación de episodios, los fallos conocidos del profesor y las coberturas por subconjunto de layout, lo que permite evaluar con rigor la fiabilidad esperada antes de desplegarlo.

El modelo tiene 12,4 GB de pesos, se distribuye con la etiqueta openpi y no declara licencia ni idiomas soportados. Su nombre interno es B3b y se apoya en un controlador profesor generado por un agente de código (Codex, "Astra"), no en demostraciones humanas ni en un planificador scriptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, fine-tune con openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB; se infiere safetensors pero no se confirma) |

## Arquitectura y entrenamiento

Se trata de una política π0.5, es decir, un modelo visión-lenguaje-acción que combina un backbone de lenguaje y visión con una cabeza de acciones, fine-tuneado mediante openpi para el par cinemático YAM Ultra 2 + Sharpa Wave (28 articulaciones). El entrenamiento se realizó íntegramente en el simulador dextool (commit e90e6f5) sobre Isaac Lab, con colisiones entre eslabones de la mano activadas y autocolisión del robot habilitada según la configuración por defecto del simulador.

El dataset consta de 300 episodios de entrenamiento aceptados, generados por un controlador profesor escrito por un agente de código. Cada episodio dura 32,9 s y debe cumplir reglas estrictas: agarre de potencia cerrado sobre el mango en al menos el 80 % de los fotogramas sostenidos, 5 a 20 mm del extremo del mango libres más allá de la mano, mano a 30 mm o más sobre la mesa y a 10 mm o más del soporte durante la recogida, sin solapamiento superior a 1,0 mm entre eslabones no vecinos y al menos un garbanzo transportado. La novedad respecto a b3_v0 es la aleatorización del fondo de la cámara de muñeca en 242 de los 300 episodios (58 conservan la vista normal), además de variaciones de altura del lecho (4,5 a 6,0 capas), número de garbanzos sueltos (12 a 36), colocación del soporte, bandeja y quemador (hasta 20 mm y 5°) y orientación de la cuchara (hasta 20° y 10 mm de deslizamiento). No se variaron las poses de cámara, la iluminación, la posición inicial del brazo ni la mesa.

## Capacidades

- Generación de acciones de manipulación diestra para un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones.
- Ejecución de una tarea compuesta de extremo a extremo bajo una única instrucción en lenguaje natural: coger la cuchara y recoger garbanzos.
- Control fino de agarre de potencia sobre un mango cilíndrico, con criterios geométricos verificables (contacto con la palma, dedos envolventes, pulgar cerrando).
- Planificación implícita multi-paso dentro de un episodio de 32,9 s: aproximación, agarre, elevación, desplazamiento y recogida.
- Robustez parcial a variaciones de layout: altura del lecho, número de garbanzos, posición de soporte, bandeja y quemador, orientación de la cuchara.
- Robustez a cambios de fondo en la cámara de muñeca gracias a la aleatorización aplicada en 242 de 300 episodios.
- No soporta tool calling, function calling ni razonamiento multi-turno en el sentido de un LLM conversacional; es una política de acción.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general o audio: no disponibles.

## Casos de uso

- Investigación en manipulación diestra simulada: permite reproducir y comparar políticas π0.5 sobre el mismo par brazo-mano y el mismo simulador, sirviendo como línea base para estudiar el efecto de la aleatorización del fondo de la cámara de muñeca.
- Estudio de robustez a variaciones de layout: al estar particionados los resultados por altura del lecho y giro de la cuchara, es útil para analizar qué subconjuntos del espacio de estados degradan el rendimiento y diseñar campañas de recolección dirigidas.
- Generación de datos sintéticos para entrenamiento posterior: la política puede ejecutarse en el simulador para producir rollouts adicionales con los que ampliar el dataset, especialmente en los layouts con cobertura insuficiente (mango a menos de 65 mm de la pared de la bandeja).
- Evaluación de profesores automáticos: el modelo documenta un profesor generado por un agente de código con un fallo conocido (pulgar contra la pared de la bandeja), por lo que sirve como caso de estudio de verificación de controladores y de reglas de aceptación.
- Prueba de transferencia sim-a-real en robótica de manipulación: aunque no se ha ejecutado en el robot real, es un candidato para experimentos controlados de transferencia con una persona al e-stop, dado que la model card especifica el offset de la articulación 6 y las comprobaciones previas necesarias.
- Docencia y divulgación sobre VLA: la ficha detallada de recolección, reglas de aceptación y cobertura por bins la convierte en un ejemplo didáctico de cómo documentar un modelo de robótica con trazabilidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de recolección y cobertura, no comparables con MMLU, HumanEval o GSM8K:

| Metrica interna | Valor |
|---|---|
| Episodios de recoleccion | 390 |
| Episodios aceptados en total | 388 de 390 |
| Episodios aceptados en starts de entrenamiento | 338 de 340 |
| Episodios de entrenamiento finales | 300 |
| Duracion por episodio | 32,9 s |
| Cobertura global (barra 90 %) | FAIL |
| Mango a menos de 40 mm de pared de bandeja | 0 de 12 (0 %) |
| Mango a 40-65 mm de pared de bandeja | 18 de 42 (43 %) |
| Mango a mas de 65 mm de pared de bandeja | 286 de 286 (100 %) |
| Cuchara girada mas de 10° horario | 59 de 92 (64 %) |
| Cuchara girada 0-10° horario | 66 de 69 (96 %) |
| Cuchara girada 0-10° antihorario | 93 de 93 (100 %) |
| Cuchara girada mas de 10° antihorario | 86 de 86 (100 %) |
| Lecho 4,5-5,0 capas | 85 de 98 (87 %) |
| Lecho 5,0-5,5 capas | 124 de 134 (92 %) |
| Lecho 5,5-6,0 capas | 95 de 108 (88 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 12,4 GB de pesos, por lo que en precisión completa se necesita al menos ese orden de magnitud más overhead de activaciones y del backbone visión-lenguaje.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del repo, se requiere una GPU con al menos 16-24 GB de VRAM para pesos en FP16/BF16, y previsiblemente A100 o H100 para entrenamiento o inferencia con batch.
- ¿Cabe en GPU de consumo? No confirmado; con 12,4 GB de pesos en FP16, una RTX 4090 (24 GB) podría alojar los pesos, pero no se dispone de datos de latencia ni de consumo real.
- Opciones de despliegue: openpi (librería oficial de Physical Intelligence) es el marco indicado en las etiquetas; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuadas para una política VLA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (B3b, π0.5 fine-tune) | no disponible | no disponible | Manipulacion diestra YAM Ultra 2 + Sharpa Wave, simulacion | no disponible | Hugging Face, 0 descargas |
| b3_v0 (referencia interna del autor) | no disponible | no disponible | Misma tarea, sin autocolision ni aleatorizacion de fondo | no disponible | Referenciado en la model card |
| b1_v1 (Superstar111) | no disponible | no disponible | Receta base de la que deriva este modelo | no disponible | Hugging Face |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | Politica VLA generalista | no disponible | openpi / Physical Intelligence |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion (Isaac Lab); no se ha ejecutado en el robot real, por lo que el rendimiento sim-a-real es desconocido.
- Fallo conocido del profesor: en 38 de 390 episodios de recoleccion el pulgar presiono la parte superior de la pared de la bandeja (hasta 21 N), solo cuando el mango estaba a menos de 65 mm de la pared. Se excluyeron los 34 episodios afectados, de modo que el conjunto de entrenamiento no contiene ninguna demostracion con el mango a menos de 40 mm de la pared; el comportamiento del modelo en ese régimen es desconocido.
- Cobertura global FAIL respecto a la barra del 90 %: varios bins de layout quedan por debajo (mango cerca de pared de bandeja, cuchara girada más de 10° horario, lecho en los extremos de altura).
- Requiere verificar en el rig el offset de la articulación 6: en simulacion lee +7,9° en la postura de reposo con la palma hacia abajo y sin offset; si el rig difiere, esa diferencia es el offset a aplicar. No verificado en el robot.
- La pose de la camara de muñeca en entrenamiento es geometrica (segun el asiento del montaje), no calibrada, y no esta verificada en el rig.
- Recomendacion explicita de ejecutar la recogida con una persona al e-stop.
- Sesgos conocidos: no documentados; al ser una politica de accion, el riesgo de alucinacion se traduce en acciones fisicas incorrectas, no en texto.
- Restricciones de licencia para uso comercial: no disponible; la licencia no aparece declarada.
- Limitaciones de contexto o idioma: no disponibles.
- Caveat de produccion: no usar en el rig sin antes corregir el profesor (contacto con la bandeja como condicion dura) y reentrenar, tal como indica el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-astra-block-bed-1cmd-wristrand
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Modelo de referencia b1_v1: https://huggingface.co/Superstar111/b1_v1
- Simulador dextool (commit e90e6f5): no disponible como enlace directo en la informacion proporcionada
- Paper de π0.5: no disponible en la informacion proporcionada
- Blog o demo oficial: no disponible en la informacion proporcionada
