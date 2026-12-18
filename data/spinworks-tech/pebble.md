# spinworks-tech/pebble

## Resumen

Pebble es una política robótica de imitación desarrollada por Paolo Di Prodi (Spinworks Ltd) que controla un brazo robótico de bajo coste SO-101 a partir de dos cámaras (frontal y de muñeca) y una instrucción en lenguaje natural. La política es una red convolucional de tan solo 0,89 millones de parámetros que, junto a un codificador de texto de 22 millones de parámetros (all-MiniLM-L6-v2) y una tabla de búsqueda de instrucciones conocidas, planifica los siguientes 16 objetivos articulares (0,8 s a 20 Hz) en CPU.

El modelo está pensado para ejecutarse en una Raspberry Pi 5 sin acelerador de IA, con un consumo de memoria de unos 200 MB en su pico. Es una release temprana: los resultados publicados provienen únicamente de simulación (MuJoCo con el brazo SO-101) y todavía no se ha probado en un brazo físico. Su relevancia radica en demostrar que una política de imitación muy pequeña, con un mecanismo explícito de emparejamiento de instrucciones y confirmación humana, puede alcanzar un 82,3 % de éxito en tareas de pick-and-place en escenarios aleatorizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional pequeña (política) + codificador de texto all-MiniLM-L6-v2 + tabla de búsqueda |
| Parametros totales | 0,89M (política) + 22M (codificador de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el codificador procesa una instrucción por vez) |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (instrucciones en inglés según los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`, `text.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

La política es una red convolucional de 0,89M de parámetros que recibe dos imágenes de 128x128 píxeles (cámara frontal y de muñeca) junto con los ángulos articulares del brazo, y produce los siguientes 16 objetivos articulares (vector de 7 dimensiones por paso). El codificador de texto es all-MiniLM-L6-v2 (22M de parámetros), que se ejecuta una sola vez por instrucción para generar un código de tarea. Una tabla de búsqueda (`known.json`) empareja la frase del usuario con la formulación más cercana de las cuatro instrucciones entrenadas, o rechaza la petición si la similitud no supera un umbral. Antes de mover el brazo, el sistema muestra la tarea entendida y espera confirmación.

El entrenamiento es por imitación (imitation learning) a partir de un demostrador programado (scripted demonstrator), que obtiene un 93,0 % de éxito en simulación. No se dispone de datos sobre el número de tokens, la composición del dataset ni si se empleó RLHF o DPO. En un benchmark anterior (LIBERO-Goal, 10 tareas de cocina), el mismo diseño de política con la tabla de búsqueda alcanzó un 88-89 % de éxito con formulaciones nuevas, frente al 76 % sin la tabla.

## Capacidades

- Control de un brazo robótico SO-101 simulado en MuJoCo a partir de dos cámaras de 128x128 y el estado articular.
- Planificación de 16 objetivos articulares por inferencia (0,8 s a 20 Hz).
- Comprensión de instrucciones en lenguaje natural limitada a las cuatro tareas entrenadas: "put the {red, green} block in the {blue, yellow} tray".
- Emparejamiento de formulaciones reescritas de las instrucciones conocidas (100 % de acierto en el primer intento con 32 frases reformuladas).
- Rechazo explícito de peticiones no relacionadas (100 % de rechazo con 15 peticiones no relacionadas).
- Paso de confirmación humana antes de ejecutar el movimiento.
- Ejecución en CPU (Raspberry Pi 5 y escritorio) sin acelerador de IA.
- No soporta tool calling, agentes multi-paso, visión general ni razonamiento fuera de las tareas entrenadas.

## Casos de uso

- Automatización de pick-and-place en laboratorios educativos: el modelo permite que un brazo SO-101 de bajo coste ejecute tareas de colocar bloques en bandejas siguiendo instrucciones en lenguaje natural, con un coste de cómputo que cabe en una Raspberry Pi 5.
- Prototipado rápido de políticas de imitación en simulación: investigadores pueden evaluar el diseño de política convolucional pequeña con emparejamiento de instrucciones antes de invertir en hardware físico, usando MuJoCo como entorno de referencia.
- Demostración de robótica en el borde (edge robotics): el modelo sirve como ejemplo reproducible de inferencia en CPU con unos 200 MB de memoria pico, útil para validar pipelines de ONNX Runtime en dispositivos sin GPU.
- Validación de mecanismos de confirmación humana en robótica: el paso de confirmación explícita permite estudiar cómo detectar y corregir errores de comprensión de instrucciones antes de que el brazo se mueva.
- Benchmark de comprensión de instrucciones con rechazo: la tabla de búsqueda y el umbral de rechazo se pueden reutilizar para evaluar cuánto tolera un sistema robótico formulaciones indirectas o ambiguas.
- Integración en cadenas de control personalizadas: el script `pebble.py` expone las funciones `understand`, `instruction` y `act`, lo que facilita incrustar la política en un bucle de control propio con cámaras y normalización de estado articular.

## Benchmarks y rendimiento

Resultados en simulación (SO-101 en MuJoCo, 3 ejecuciones de entrenamiento x 200 escenarios nuevos cada una):

| Modelo | Éxito [intervalo 95 %] |
|---|---|
| Pebble | 82,3 % [77,8; 86,5] |
| Demostrador programado (referencia) | 93,0 % |
| Pebble con cámaras en negro | 0,0 % |

Comprensión de instrucciones (frases nunca vistas en entrenamiento):

| Tipo de frase | Primer acierto | Rechazo | Tarea incorrecta propuesta |
|---|---|---|---|
| Reformuladas (32) | 100 % | 0 % | 0 % |
| Indirectas (16) | 50 % | 25 % | 25 % |
| No relacionadas (15) | - | 100 % | - |
| Similares no enseñadas (16) | - | 12,5 % | 87,5 % (detenido por la confirmación) |

Velocidad medida en escritorio Intel i5-7400 (solo redes, sin captura ni redimensionado):

| Equipo | Entender instrucción | Planificar 16 acciones |
|---|---|---|
| Raspberry Pi 5 (solo CPU) | TBD | TBD |
| Intel i5-7400, 1 hilo | 7 ms | 7,3 ms |
| Intel i5-7400, 4 hilos | 16 ms | 3,9 ms |

En el benchmark LIBERO-Goal (10 tareas de cocina), el mismo diseño de política con la tabla de búsqueda obtuvo un 88-89 % de éxito frente al 76 % sin ella.

## Requisitos de hardware

- Memoria pico: aproximadamente 200 MB con codificador de texto, tabla de búsqueda y política cargados (medido en escritorio).
- Raspberry Pi 5: 1 GB debería funcionar con Raspberry Pi OS Lite; 2 GB es la configuración recomendada; 4 GB o más es más de lo necesario.
- GPU: no se requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- Despliegue: ONNX Runtime (`onnxruntime`), con `numpy` y `tokenizers` como dependencias. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 7 ms para entender una instrucción y 7,3 ms para planificar 16 acciones en un i5-7400 a 1 hilo; 16 ms y 3,9 ms a 4 hilos. Los tiempos en Raspberry Pi 5 están marcados como TBD en la model card.
- Tamaño de los ficheros: `policy.onnx` 3,8 MB (float32); `text.onnx` 90 MB.

## Comparativa con modelos similares

No se han publicado comparativas con modelos comparables en la información disponible. El modelo se describe como una política de imitación específica para el brazo SO-101 y no como un modelo vision-language-action general, por lo que no hay alternativas directamente equivalentes documentadas en la model card.

## Limitaciones y advertencias

- Release temprana: los resultados son únicamente de simulación; el modelo no se ha probado en un brazo físico.
- No es un modelo vision-language-action general: solo elige entre las cuatro tareas entrenadas y no puede ejecutar tareas nuevas a partir de palabras.
- No entiende negación ni opuestos: "sacar el bloque rojo de la bandeja azul" se empareja con "meterlo en"; el paso de confirmación es la única salvaguarda y solo funciona si la persona lee la pregunta.
- En frases indirectas el primer acierto cae al 50 % y en peticiones similares no enseñadas el 87,5 % propone una tarea incorrecta (detenida solo por la confirmación).
- La mayoría de los fallos son agarres fallidos: en 88 de 106 intentos fallidos el bloque nunca se levantó.
- Los tiempos en Raspberry Pi 5 están pendientes de medir (TBD).
- Faltan instrucciones para la configuración de cámaras, normalización del estado articular y escala de acciones en un brazo real (marcado como TBD).
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo no dispone de datos sobre sesgos, idiomas soportados ni cuantizaciones; la model card no los documenta.

## Enlaces

- Hugging Face: https://huggingface.co/spinworks-tech/pebble
- Autor (Paolo Di Prodi): https://huggingface.co/robomotic
- Spinworks Ltd: https://spinworks.tech
- Ficheros del repo: `policy.onnx`, `text.onnx`, `tokenizer.json`, `known.json`, `pebble.py`, `reference.npz`
