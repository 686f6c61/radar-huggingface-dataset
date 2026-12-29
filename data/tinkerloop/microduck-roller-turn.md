# tinkerloop/microduck-roller-turn

## Resumen

Microduck roller turn es una política de aprendizaje por refuerzo para el robot bípedo Microduck de Pollen Robotics equipado con patines de ruedas. Desarrollada por el usuario tinkerloop, extiende el modelo previo microduck-roller-stride (que solo permitía desplazarse hacia delante) añadiendo la capacidad de girar cualquier ángulo solicitado, mantener una trayectoria recta y conservar la cabeza orientada hacia la dirección de avance para que la cámara frontal vea el camino.

El modelo se distribuye como un archivo ONNX (policy.onnx) con el normalizador de observaciones ya integrado, y se ejecuta a 50 Hz consumiendo 65 observaciones y emitiendo 15 acciones. Es un modelo de política para robótica, no un modelo de lenguaje: no procesa texto ni imágenes, sino vectores de estado del robot. Su relevancia radica en que demuestra control de giro continuo en un bípedo con ruedas dentro de MuJoCo/mjlab, un dominio con pocos resultados públicos reproducibles.

La ficha se publica el 27 de diciembre de 2026 y se actualiza el 29 de diciembre de 2026. El repositorio ocupa 0.0 GB según Hugging Face, no registra descargas ni likes, y el autor advierte explícitamente de que todo se ha medido únicamente en simulación y nunca se ha probado sobre hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (PPO) entrenada en mjlab (MuJoCo Warp); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 entradas y 15 salidas a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (policy.onnx), con normalizador de observaciones embebido |

## Arquitectura y entrenamiento

La política se entrenó con PPO en el simulador mjlab (MuJoCo Warp), con 4096 instancias del robot en paralelo durante 1600 iteraciones. El punto de partida fue la política de desplazamiento rodante ya entrenada (microduck-roller-stride): los pesos asociados a las nuevas entradas se inicializaron a cero, de modo que el comportamiento inicial era idéntico al del modelo base y el ajuste fino añadía el giro de forma incremental. La tarea de entrenamiento se registra como Mjlab-Velocity-Flat-MicroDuck-Rollers-Turn.

La interfaz de observación mantiene las 65 entradas estándar, pero cinco cambian de significado: obs[53] recibe el error de rumbo en radianes (máximo ±0,5, positivo significa girar más a la izquierda); obs[58] y obs[59] codifican el seno y el coseno del reloj del movimiento actual; obs[60] indica giro pequeño (1 izquierda, −1 derecha, 0 ninguno) y obs[61] giro grande con la misma codificación. El script steering.py, en Python puro sin dependencias del simulador, traduce un rumbo deseado en esas cinco entradas y es la pieza pensada para portar a hardware real. Las ruedas de colisión originales, que son mallas facetadas y apenas rodaban, se sustituyeron por elipsoides suaves; la fricción del rodamiento es una estimación, no una medida.

## Capacidades

- Patinaje bípedo sobre ruedas desplazándose una pierna cada vez.
- Giro controlado en cualquier ángulo solicitado mediante los comandos de giro pequeño y giro grande.
- Mantenimiento de rumbo en línea recta con corrección automática del error de curso.
- Orientación de la cabeza hacia la dirección de avance para que la cámara frontal vea el camino (8–11° por debajo del horizonte).
- Inicio estable desde parado: 0 caídas en 100 intentos.
- Resistencia parcial a empujones de 0,5 m/s aplicados cada 2 s durante recorridos de 13 s (8 caídas en 40 intentos).
- Interfaz estándar de 65 observaciones y 15 acciones a 50 Hz con escala de acción 1,0, compatible con los scripts de Microduck RL salvo por el nuevo significado de cinco entradas.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, tool calling ni razonamiento simbólico.

## Casos de uso

- Navegación en interiores con ruta predefinida: el modelo sigue un curso fijado mediante steering.py y corrige desviaciones de hasta 1° tras giros de 15°, 30°, 90° y 150°, adecuado para recorridos repetitivos en pasillo o laboratorio simulado.
- Investigación en control de giro para bípedos con ruedas: sirve como línea base reproducible en mjlab con 4096 entornos paralelos y recompensas publicadas en training/.
- Evaluación de robustez ante perturbaciones: el protocolo de empujones de 0,5 m/s cada 2 s permite comparar políticas bajo una carga de perturbación estandarizada.
- Validación de pipelines de simulación a hardware: steering.py no depende del simulador, por lo que puede portarse a un bucle de control que reciba el yaw de un giroscopio real antes de probar el resto del sistema.
- Docencia y demostración de RL en robótica: el modelo incluye play.py con modo ventana (control con flechas izquierda y derecha), modo headless con ruta fija y generación de vídeo, lo que facilita reproducir los resultados sin escribir código de entrenamiento.
- Pruebas de integración de percepción a bordo: al mantener la cabeza orientada al avance, la salida de la cámara frontal es utilizable por un modelo de visión acoplado aguas abajo en el robot.
- Banco de pruebas para fusión de sensores: cuantificar la deriva del giroscopio que sustituiría a la dirección corporal exacta del simulador es un caso directo dado que el autor señala ese punto como principal obstáculo para el despliegue real.

## Benchmarks y rendimiento

Resultados publicados por el autor en simulación, sin ruido de exploración y con fricción de rueda de 0,0005 N·m:

| Medida | Resultado |
|---|---|
| Error de curso tras giros de 15°, 30°, 90° y 150° | como máximo 1° |
| Velocidad en línea recta | aproximadamente 0,6 m/s |
| Caídas al arrancar desde parado | 0 en 100 |
| Caídas con empujones de 0,5 m/s cada 2 s en recorridos de 13 s | 8 en 40 |
| Elevación de rueda delantera en giro amplio (ángulo máximo del pie) | 18° izquierda, 18° derecha |
| Dirección de la cámara | 8–11° por debajo del horizonte |

Tiempo de inicio del giro: hasta 2,8 s mientras el robot alcanza el punto adecuado de su ciclo. No se han publicado comparativas con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y no se publica el número de parámetros de la red.
- GPU recomendadas: no disponible; el entrenamiento empleó mjlab (MuJoCo Warp) con 4096 entornos paralelos, lo que requiere una GPU con soporte de Warp, pero no se indica modelo concreto.
- Ejecución en GPU de consumo: no confirmada en la información disponible; play.py funciona en modo ventana, headless y con renderizado de vídeo sobre MuJoCo, sin requisitos de aceleración declarados.
- Opciones de despliegue: ONNX embebido en MuJoCo a través de los scripts de microduck_rl (commit 5cb94ac); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: control a 50 Hz (paso de 0,02 s); no se publican medidas de latencia ni throughput del ONNX en hardware concreto.
- Ejecución en macOS: se indica usar mjpython para el modo ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / interfaz | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinkerloop/microduck-roller-turn | no disponible | 65 obs, 15 acciones a 50 Hz | Giro hasta 150° con error ≤1°; 0,6 m/s; 8 caídas en 40 con empujones | Apache 2.0 | Hugging Face, ONNX |
| tinkerloop/microduck-roller-stride | no disponible | 65 obs, 15 acciones a 50 Hz | Solo avance; el giro no está soportado | Apache 2.0 | Hugging Face |
| Otras políticas de Microduck en microduck_rl | no disponible | interfaz de 65 obs / 15 acciones | No detalladas en la información disponible | Apache 2.0 | GitHub |

No se dispone de datos sobre políticas de giro para bípedos con ruedas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Todo el modelo está medido en simulación: no se ha ejecutado sobre un Microduck real. El propio autor recomienda sujetar el robot y tener a mano la forma de cortar la alimentación.
- El giro no empieza de inmediato: el robot debe alcanzar el punto adecuado de su ciclo, lo que puede tardar hasta 2,8 s.
- Los empujones fuertes siguen provocando caídas: 8 en 40 en el ensayo con empujones de 0,5 m/s cada 2 s.
- El robot añade ocasionalmente un giro pequeño para corregir el rumbo, comportamiento que puede ser indeseado en aplicaciones sensibles a la trayectoria.
- El patinaje en giro es incompleto: el pie trasero pasa en el aire el 71% del tiempo esperado y el pie delantero el 59%.
- No puede frenar ni seguir una velocidad solicitada; la velocidad surge de la política y no es un parámetro controlable.
- Las ruedas están idealizadas: las mallas de colisión originales se sustituyeron por elipsoides suaves y la fricción del rodamiento es una estimación. En la política anterior, este valor alteraba significativamente la velocidad.
- Requiere la dirección corporal como entrada: en simulación es exacta, pero en hardware provendría de un giroscopio con deriva progresiva.
- No es una política de locomoción intercambiable: reutiliza la forma de la observación, pero cinco entradas han cambiado de significado y un controlador estándar de marcha no funcionaría sin adaptarlas.
- Licencia Apache 2.0, compatible con uso comercial; se hereda de microduck_rl. El autor declara que la política y el código están bajo esa misma licencia.
- Los checkpoints de entrenamiento no se incluyen en el repositorio, por lo que reproducir el entrenamiento parte de cero y el autor no ha probado a hacerlo.
- Los comentarios de los archivos de entrenamiento están en ruso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinkerloop/microduck-roller-turn
- Modelo base: https://huggingface.co/tinkerloop/microduck-roller-stride
- Robot Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Entorno de simulación y entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Simulador mjlab: https://github.com/mujocolab/mjlab
- Vídeo de giros: https://huggingface.co/tinkerloop/microduck-roller-turn/resolve/main/media/turns.mp4
- Vídeo de los giros de 90° en plano cercano: https://huggingface.co/tinkerloop/microduck-roller-turn/resolve/main/media/turns_closeup_half_speed.mp4
- Vídeo de la cámara de la cabeza: https://huggingface.co/tinkerloop/microduck-roller-turn/resolve/main/media/robot_camera_half_speed.mp4
