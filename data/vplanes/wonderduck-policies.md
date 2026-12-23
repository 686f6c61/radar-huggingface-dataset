# vplanes/wonderduck-policies

## Resumen

WonderDuck policies es una coleccion de politicas de control entrenadas mediante aprendizaje por refuerzo para el robot bipedo Hiwonder WonderDuck, publicadas por el usuario vplanes en Hugging Face bajo licencia Apache 2.0. El repositorio agrupa quince clips de movimiento expresivo de corta duracion (entre 2,5 y 18,25 segundos) y cuatro habilidades adicionales: una voltereta hacia delante, una politica de sentarse/levantarse, una patada con el pie izquierdo y un picoteo sentado. Todas las politicas se entrenaron en simulacion con mjlab y se han probado en un robot real sin caidas.

El interes de este repositorio es practico: demuestra un flujo completo de sim2real para un robot bipedo de bajo coste, con ficheros ONNX listos para ejecutar a 50 Hz, normalizador de observaciones integrado y metadatos de runtime (codificacion de comando `time_phase`, periodo de fase, nombres de articulaciones y posiciones por defecto). El autor documenta de forma inusualmente honesta los limites de cada politica, incluyendo pruebas reales con mediciones de rango articular, numero de oscilaciones y tilt maximo.

No se dispone de informacion sobre arquitectura de red, numero de parametros ni longitud de contexto: no es un modelo de lenguaje, sino un conjunto de politicas de control motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politicas de control entrenadas con RL en mjlab; se infiere MLP por el formato ONNX y el tamano reducido, pero no se especifica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (ficheros ONNX exportados sin cuantizar) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), con normalizador de observaciones integrado |

Datos adicionales de interfaz:

| Parametro | Valor |
|---|---|
| Entrada | 61 observaciones (politicas de clip, skills y walk) |
| Salida | 14 objetivos articulares |
| Frecuencia de control | 50 Hz |
| Metadatos runtime | `command_encoding = time_phase`, `phase_period_s`, `joint_names`, `default_joint_pos` |
| Repositorio | 0,0 GB, 0 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-15 |

## Arquitectura y entrenamiento

No se detalla la arquitectura de red en la informacion disponible. Lo que si se documenta es el metodo de entrenamiento: aprendizaje por refuerzo en simulacion con mjlab, con variantes entrenadas desde cero con empujes mas firmes y frecuentes (sufijo `_push`) y una variante con fine-tuning de empujes a partir de un clip ya entrenado (sufijo `_pushft`). El clip de danza `clip_tremendous_more` se entreno 2.000 iteraciones adicionales respecto a `clip_tremendous`.

Las politicas se exportan a ONNX con el normalizador de observaciones integrado y con metadatos que el runtime lee directamente. Los clips usan una codificacion de comando basada en fase temporal (`time_phase`), mientras que las habilidades y el walk no llevan ese comando. Las politicas `sitstand_v1.onnx` y `ball_kick_left_v1.onnx` mantienen la misma interfaz que las politicas de stock de Hiwonder, incluyendo las entradas de estado `h_in`/`c_in` y metadatos de patada en el caso del kick.

El repositorio incluye tambien una carpeta `stock/` con las politicas originales de Hiwonder y Pollen Robotics, sin modificar y no entrenadas por el autor, ademas de un `policies.json` con tablas en formato legible por maquina y un SHA-256 por fichero.

## Capacidades

- Ejecucion de clips de movimiento expresivo sobre pies plantados: `excited`, `sassy`, `proud`, `shy`, `hmph`, `giggle`, con variantes `_push` y `_pushft`.
- Danza de 18,25 segundos (`clip_tremendous` y `clip_tremendous_more`) disenada contra un ritmo de 110 BPM, sin audio incluido.
- Voltereta hacia delante sobre la cabeza (`roulade_v1.onnx`), con retorno a posicion erguida.
- Politica de sentarse y levantarse (`sitstand_v1.onnx`) compatible con el slot de Hiwonder.
- Patada con el pie izquierdo (`ball_kick_left_v1.onnx`) con la misma interfaz que la politica de stock.
- Picoteo sentado hacia el pie izquierdo (`peck_left_v1b.onnx`).
- Caminata comandada por velocidad (`walk_v3.onnx`).
- Habilidad de nuzzle en posicion erguida (`nuzzle_v4.onnx`).
- Control a 50 Hz con 61 observaciones y 14 objetivos articulares.

## Casos de uso

- Animacion expresiva de un robot de compania: los clips de 2,5 a 3,5 segundos permiten dotar al WonderDuck de reacciones breves (entusiasmo, timidez, orgullo) encadenadas en una sesion, como demuestra el autor al ejecutar ocho clips seguidos mas `clip_excited_push` el 2026-12-12.
- Coreografia o demo de producto: `clip_tremendous` y `clip_tremendous_more` ofrecen una danza de 18,25 segundos con 27-29 oscilaciones de rodilla y 19-21 de cabeza, adecuada para demostraciones en ferias o videos promocionales.
- Investigacion en sim2real para bipedos de bajo coste: el repositorio sirve como referencia reproducible de politicas ONNX con metadatos de runtime y SHA-256 por fichero, util para comparar tecnicas de entrenamiento con empujes (`_push` frente a `_pushft`).
- Pruebas de robustez en laboratorio: las variantes `_push` se entrenaron con empujes mas firmes y frecuentes, lo que permite estudiar el compromiso entre expresividad (medida en oscilaciones) y estabilidad (medida en tilt maximo).
- Integracion en el runtime de Hiwonder: `sitstand_v1.onnx` y `ball_kick_left_v1.onnx` respetan la interfaz de las politicas de stock, por lo que pueden sustituirlas en el slot correspondiente sin cambiar el codigo de integracion.
- Desarrollo de habilidades de locomocion: `walk_v3.onnx` implementa una caminata comandada por velocidad que puede usarse como base para experimentos de navegacion con el robot.
- Educacion y divulgacion en robotica: el conjunto de clips y habilidades, documentado con mediciones reales de rango articular y tilt, es material didactico para explicar RL aplicado a robots bipedos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona en su lugar mediciones de ejecucion en el robot real (grabacion a 25 Hz de articulaciones e IMU):

| Clip | Duracion | Rango de rodilla | Oscilaciones de rodilla | Oscilaciones de cabeza | Tilt maximo |
|---|---|---|---|---|---|
| `clip_excited` | 3,0 s | 29,7° | 17 | 13 | 1,6° |
| `clip_excited_pushft` | 3,0 s | 32,9° | 11 | 2 | 2,7° |
| `clip_excited_push` | 3,0 s | 28,2° | 1 | 2 | 1,8° |
| `clip_sassy` | 3,5 s | 20,6° | 9 | 1 | 4,9° |
| `clip_sassy_push` | 3,5 s | 31,8° | 7 | 1 | 5,8° |
| `clip_proud` | 3,0 s | 27,7° | 1 | 1 | 8,8° |
| `clip_proud_push` | 3,0 s | 53,2° | 1 | 1 | 9,3° |
| `clip_shy` | 3,5 s | 26,9° | 1 | 1 | 4,1° |
| `clip_shy_push` | 3,5 s | 25,1° | 3 | 0 | 4,1° |
| `clip_hmph` | 3,5 s | 24,9° | 2 | 1 | 3,9° |
| `clip_hmph_push` | 3,5 s | 51,4° | 1 | 1 | 4,2° |
| `clip_giggle` | 2,5 s | 14,3° | 1 | 1 | 4,1° |
| `clip_giggle_push` | 2,5 s | 15,6° | 1 | 0 | 3,9° |
| `clip_tremendous` | 18,25 s | 63,7° | 27 | 19 | 32,4° |
| `clip_tremendous_more` | 18,25 s | 67,7° | 29 | 21 | 32,0° |

Resultados de las habilidades en robot real y simulacion:

| Fichero | Prueba en robot | Resultado real | Simulacion |
|---|---|---|---|
| `roulade_v1.onnx` | 2026-12-14, una voltereta, suelo acolchado | Voltereta completa, invertido 0,95 s, erguido a los 1,9 s, servo mas caliente a 42 °C | 288 ejecuciones sin caida; erguido a los 1,3 s de mediana (1,8 s con servos al 60 %) |
| `sitstand_v1.onnx` | 2026-12-13, script desatendido, suelo de baldosas | Sentarse sin caida, tilt max 9,2°; levantarse sin caida, tilt max 9,1° | Altura de tronco de 56 mm al sentarse y vuelta a erguido en el simulador de replay de Hiwonder |
| `ball_kick_left_v1.onnx` | 2026-12-13, script desatendido, sin balon | 2 patadas sin caida, tilt max 7,1° y 6,4° (stock de Hiwonder: 18,8-20,9°) | Balon a 1,33 m/s (1,13 m/s con servos al 60 %); otra ejecucion dio 1,56 / 1,43 m/s sin explicacion |

## Requisitos de hardware

- No se especifican requisitos de GPU ni VRAM; las politicas son ficheros ONNX pequenos (el repositorio ocupa 0,0 GB) y el autor no publica cifras de latencia ni throughput.
- El objetivo de ejecucion es el robot fisico Hiwonder WonderDuck, con control a 50 Hz sobre 61 observaciones y 14 salidas articulares.
- El autor indica que los clips requieren un daemon del robot parcheado, una rama del runtime de Hiwonder enlazada en la documentacion.
- No se mencionan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `vplanes/wonderduck-policies` | Politicas RL para WonderDuck en ONNX | no disponible | no disponible | Mediciones reales por clip (ver tabla) | apache-2.0 | Hugging Face, 0 descargas |
| Politicas stock de Hiwonder / Pollen Robotics (`stock/`) | Politicas originales del robot | no disponible | no disponible | Incluidas sin modificar en el mismo repo | no disponible | Incluidas en el repositorio |
| Otras politicas sim2real para bipedos de bajo coste | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Varios clips son poses mas que movimientos: `proud`, `shy`, `hmph` y `giggle` registran solo 1-3 oscilaciones de rodilla en robot real.
- La mayoria de las politicas caen ante un empujon ligero en simulacion, segun advierte el autor.
- Los clips necesitan un daemon del robot parcheado (rama del runtime de Hiwonder); no funcionan con el runtime de stock sin modificaciones.
- La voltereta golpea la cabeza contra el suelo y solo se probo una vez, sobre suelo acolchado.
- La patada nunca se probo con un balon delante en el robot real.
- El picoteo es mucho mas pequeno en el robot que en simulacion.
- La velocidad del balon en simulacion varia entre ejecuciones (1,33 frente a 1,56 m/s) sin explicacion documentada.
- La danza alcanza un tilt maximo de 32,4°, muy superior al del resto de clips (1,6-9,3°), lo que implica mayor riesgo de inestabilidad.
- No hay audio incluido; la danza se diseno contra un ritmo de 110 BPM que debe aportarse externamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de robustez en produccion.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma porque no aplican a un modelo de control motor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vplanes/wonderduck-policies
- Repositorio del robot Hiwonder WonderDuck: https://github.com/Hiwonder/wonderduck
- Fichero de politicas de stock: https://huggingface.co/vplanes/wonderduck-policies/blob/main/stock/README.md
- Tablas en formato maquina legible con SHA-256: https://huggingface.co/vplanes/wonderduck-policies/blob/main/policies.json
