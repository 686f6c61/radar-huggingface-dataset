# spinworks-tech/pebble

## Resumen

Pebble es una política robótica de imitación desarrollada por Paolo Di Prodi (Spinworks Ltd) que permite controlar un brazo manipulador de bajo coste SO-101 a partir de dos cámaras (frontal y de muñeca) y una instrucción en lenguaje natural. Frente al enfoque dominante de modelos visión-lenguaje-acción de gran tamaño, Pebble apuesta por una arquitectura mínima: una red convolucional de 0,89 millones de parámetros que predice los siguientes 16 objetivos de articulación (0,8 s a 20 Hz), combinada con un codificador de texto all-MiniLM-L6-v2 de 22 millones de parámetros, una tabla de búsqueda que empareja la frase del usuario con la tarea más cercana y un paso de confirmación explícito.

El modelo está pensado para ejecutarse íntegramente en CPU en una Raspberry Pi 5, sin acelerador de IA, con un pico de memoria de unos 200 MB en escritorio. Es relevante ahora porque demuestra que es posible obtener políticas de manipulación funcionales con menos de 1 millón de parámetros en hardware de borde de menos de 100 euros, un umbral muy por debajo de los cientos de millones o miles de millones de parámetros habituales en VLA.

Hay que destacar que se trata de un lanzamiento temprano: todos los resultados publicados provienen de simulación (MuJoCo con el brazo SO-101) y el modelo aún no se ha probado sobre el brazo físico. El repositorio ocupa 0,1 GB, no tiene descargas ni "likes" registrados y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional pequeña (política) + codificador de texto all-MiniLM-L6-v2 + tabla de búsqueda y paso de confirmación |
| Parametros totales | 0,89 M (política) + 22 M (codificador de texto) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (política de horizonte fijo: 16 pasos de acción; el codificador de texto procesa una instrucción por invocación) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; el modelo card no documenta cuantizaciones) |
| Idiomas soportados | No disponible de forma general; las instrucciones de ejemplo y las pruebas de comprensión están en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Pebble combina cuatro componentes. La política es una red convolucional de 0,89 M de parámetros que recibe dos imágenes RGB de 128x128 (cámara frontal y cámara de muñeca) junto con los ángulos de las articulaciones del brazo, y produce los siguientes 16 objetivos de articulación, equivalentes a 0,8 s de control a 20 Hz. El codificador de texto, all-MiniLM-L6-v2 (22 M de parámetros), transforma la instrucción del usuario en un vector una sola vez por instrucción, no en cada paso de control. Una tabla de búsqueda empareja ese vector con la redacción de tarea más cercana aprendida y rechaza la petición si la distancia supera un umbral. Por último, un paso de confirmación muestra al usuario la tarea interpretada ("¿te refieres a *poner el bloque rojo en la bandeja azul*?") y solo ejecuta el movimiento tras una respuesta afirmativa.

El entrenamiento es de imitación a partir de un demostrador programado: el modelo card describe la política como aprendida de un "scripted demonstrator" en simulación MuJoCo. El escenario contiene dos bloques (rojo y verde) y dos bandejas (azul y amarilla), siempre los cuatro presentes, con posiciones, pose inicial, color de la mesa e iluminación aleatorizados en cada intento. Se entrenaron cuatro instrucciones ("put the {red, green} block in the {blue, yellow} tray") y tres ejecuciones de entrenamiento. No se documentan el número de tokens, la composición del dataset ni el uso de RLHF o DPO, algo esperable en una política de imitación en lugar de un LLM. La innovación principal no es arquitectónica sino de sistema: sustituir un VLA generalista por un controlador mínimo acoplado a un módulo de recuperación de instrucciones y una confirmación humana.

## Capacidades

- Control de un brazo SO-101 de 5 articulaciones con pinza, a partir de dos cámaras (frontal y de muñeca) y los ángulos articulares.
- Predicción de hasta 16 objetivos de articulación por inferencia (0,8 s a 20 Hz), planificando el movimiento en CPU.
- Emparejamiento de instrucciones en lenguaje natural con la tarea aprendida más cercana mediante un codificador de texto y una tabla de búsqueda.
- Rechazo explícito de peticiones no relacionadas o suficientemente distintas de las tareas conocidas.
- Paso de confirmación antes de mover el brazo, para mitigar errores de interpretación.
- Uso de pistas visuales (color, posición) para distinguir bloques y bandejas en escenas aleatorizadas.
- Ejecución en Raspberry Pi 5 sin acelerador de IA, con un pico de memoria de unos 200 MB.
- No dispone de generación de texto libre, razonamiento multi-paso, tool calling, capacidades multilingües generales, visión más allá de las dos cámaras del sistema ni modo de razonamiento.

## Casos de uso

- Manipulación pick-and-place de bajo coste: el modelo mueve un bloque a una bandeja a partir de una instrucción hablada o escrita, con un ciclo de unos 5 s por intento exitoso en simulación. Es adecuado porque toda la inferencia ocurre en CPU sobre una Raspberry Pi 5, eliminando la necesidad de GPU.
- Educación en robótica: el código y los pesos (0,1 GB) permiten que estudiantes entrenen y evalúen políticas de imitación en MuJoCo sin infraestructura de GPU, con el escenario de bloques y bandejas como banco de pruebas reproducible.
- Investigación en políticas con menos de 1 M de parámetros: sirve como línea base para comparar arquitecturas compactas de imitación frente a VLA grandes, dado que el modelo publica su tasa de éxito con intervalos de confianza y ablaciones (cámaras en negro dan 0,0 %).
- Prototipado de robots de borde con presupuesto limitado: la combinación de Raspberry Pi 5 (2 GB recomendados), brazo SO-101 y dos cámaras permite construir una estación de manipulación completa sin acelerador ni servidores externos.
- Demostración de interfaces de confirmación humana: el paso de confirmación y el rechazo de instrucciones no relacionadas (100 % de rechazo en las 15 peticiones no relacionadas evaluadas) lo convienen en un caso de estudio sobre seguridad en la interpretación de comandos.
- Evaluación de comprensión de instrucciones: el conjunto de pruebas con paráfrasis (100 % de acierto en 32 reordenamientos), peticiones indirectas (50 % de acierto, 25 % de rechazo, 25 % de propuesta errónea) y peticiones similares no enseñadas (87,5 % de propuesta errónea, detenida solo por la confirmación) permite medir el comportamiento de un módulo de recuperación de intenciones.

## Benchmarks y rendimiento

Resultados en simulación (MuJoCo, brazo SO-101, 3 ejecuciones de entrenamiento x 200 escenas nuevas cada una):

| Modelo | Éxito [intervalo 95 %] |
|---|---|
| Pebble | 82,3 % [77,8, 86,5] |
| Demostrador programado del que aprendió | 93,0 % |
| Pebble con las cámaras tapadas | 0,0 % |

Desglose de errores de Pebble en esas pruebas:

| Métrica | Valor |
|---|---|
| Bloque equivocado acabó en una bandeja | 0,0 % |
| Bloque correcto en bandeja equivocada | 0,2 % |
| Fallos totales por agarre fallido | 88 de 106 intentos fallidos (el bloque nunca se levantó) |
| Duración de un intento exitoso | Aproximadamente 5 s |

Comprensión de instrucciones (frases escritas para probar, nunca vistas en entrenamiento):

| Tipo de frase | Primera interpretación correcta | Rechazo | Tarea equivocada propuesta |
|---|---|---|---|
| Parafraseada, p. ej. "pop the red one in the blue tray" (32) | 100 % | 0 % | 0 % |
| Indirecta, p. ej. "the lime block goes with the navy tray" (16) | 50 % | 25 % | 25 % |
| No relacionada, p. ej. "call my mother" (15) | No disponible | 100 % | No disponible |
| Similar pero no enseñada, p. ej. "swap the two blocks" (16) | No disponible | 12,5 % | 87,5 % (detenida solo por la confirmación) |

Resultados en un banco anterior (LIBERO-Goal, 10 tareas de cocina), con el mismo diseño de política:

| Configuración | Éxito en redacciones nuevas |
|---|---|
| Con la tabla de búsqueda | 88–89 % |
| Sin la tabla de búsqueda | 76 % |

Latencia (solo redes, sin captura de cámara ni redimensionado de imagen):

| Equipo | Comprender una instrucción | Planificar 16 acciones |
|---|---|---|
| Raspberry Pi 5 (solo CPU) | No disponible (TBD en el modelo card) | No disponible (TBD en el modelo card) |
| Intel i5-7400 de escritorio, 1 hilo | 7 ms | 7,3 ms |
| Intel i5-7400 de escritorio, 4 hilos | 16 ms | 3,9 ms |

## Requisitos de hardware

- Memoria: unos 200 MB en pico con codificador de texto, tabla de búsqueda y política cargados (medido en escritorio).
- Raspberry Pi 5: 1 GB debería funcionar con Raspberry Pi OS Lite (sin escritorio), con poco margen para cámaras y código de control; 2 GB es la configuración recomendada; 4 GB o más es más de lo que necesita.
- GPU: no se requiere ni se recomienda; el modelo está diseñado para CPU. No se documentan requisitos de VRAM de GPU.
- Otras máquinas: un Intel i5-7400 de escritorio ejecuta la política en 3,9 ms con 4 hilos.
- Brazo: SO-101 u otro brazo de 5 articulaciones con pinza, objetivos a 20 Hz.
- Cámaras: módulo USB de 640x480 MJPEG en la muñeca (unos 60-70° de campo de visión, foco fijo) y Raspberry Pi Camera Module 3 de lente estándar como frontal, con cable de 500 mm, situada a unos 58 cm delante de la base del brazo y 38 cm por encima de la mesa, inclinada unos 40° hacia abajo.
- Configuración de cámara: bloquear exposición y balance de blancos tras el calentamiento (Pebble distingue objetos en parte por color), bloquear el foco (la Camera Module 3 tiene autofoco), montar la cámara frontal de forma rígida y evitar efectos de ojo de pez.
- Despliegue: pesos en ONNX, ejecutados en el dispositivo; el modelo card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de robótica ONNX.
- Latencia y throughput: en escritorio, 3,9 ms por planificación de 16 acciones con 4 hilos; los tiempos en Raspberry Pi 5 no están medidos (marcados como TBD en el modelo card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Enfoque | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Pebble | 0,89 M (política) + 22 M (texto) | 16 acciones por inferencia | Política de imitación compacta con recuperación de instrucciones en CPU | Apache 2.0 | ONNX en Hugging Face, 0 descargas | 82,3 % en simulación MuJoCo (200 escenas x 3 ejecuciones); 88–89 % en LIBERO-Goal |
| Políticas VLA generalistas (categoría) | No disponible | No disponible | Visión-lenguaje-acción de extremo a extremo | No disponible | No disponible | No disponible |
| Modelos comparables a LIBERO-Goal (categoría) | No disponible | No disponible | Políticas de manipulación entrenadas en LIBERO | No disponible | No disponible | No disponible |

No se han documentado en la información disponible comparativas numéricas directas de Pebble frente a modelos concretos de su categoría; las únicas referencias son el demostrador programado (93,0 %) y la versión sin tabla de búsqueda (76 % en LIBERO-Goal).

## Limitaciones y advertencias

- Lanzamiento temprano: todos los resultados son de simulación y el modelo no se ha probado aún sobre un brazo físico. El propio modelo card lo indica de forma explícita.
- No es un VLA generalista: elige entre las cuatro tareas aprendidas ("put the {red, green} block in the {blue, yellow} tray") y no puede ejecutar por instrucción un tipo de tarea nuevo.
- No comprende negaciones ni opuestos: "sacar el bloque rojo de la bandeja azul" se empareja con la tarea de meterlo. El paso de confirmación es la única salvaguarda y solo funciona si la persona lee la pregunta.
- El paso de confirmación no filtra todos los errores: en las 16 peticiones similares no enseñadas, el 87,5 % propuso la tarea equivocada y solo la detuvo la confirmación.
- Tasa de fallo apreciable en simulación: 82,3 % de éxito, lejos del demostrador programado (93,0 %); la mayoría de los fallos (88 de 106) son agarres no consumados, no errores de interpretación.
- Sin resultados de latencia en Raspberry Pi 5: el modelo card marca los tiempos en el dispositivo como TBD.
- Rendimiento del módulo de comprensión muy dependiente de la cercanía de la frase a la redacción enseñada: 100 % en paráfrasis, 50 % en peticiones indirectas.
- Sensibilidad a la cámara: la distinción de objetos depende en parte del color, por lo que un balance de blancos automático o un montaje no rígido de la cámara frontal degradan la política.
- La detección de objetos se limita al escenario entrenado (dos bloques de color y dos bandejas siempre presentes).
- Datos de entrenamiento no documentados: no se publican número de demos, número de tokens, composición del dataset ni procesos de RLHF/DPO.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no hay restricciones adicionales documentadas más allá de las de la propia licencia.
- Sesgos conocidos: no disponible. Al ser un modelo entrenado en un escenario simulado concreto, no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spinworks-tech/pebble
- Autor en Hugging Face: https://huggingface.co/robomotic
- Spinworks Ltd: https://spinworks.tech/
- Repositorio o demo adicionales, paper y blog: no disponibles en la información proporcionada.
