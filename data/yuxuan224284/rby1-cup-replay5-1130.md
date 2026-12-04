# Yuxuan224284/rby1-cup-replay5-1130

## Resumen

`Yuxuan224284/rby1-cup-replay5-1130` no es un modelo de aprendizaje automatico en el sentido convencional, sino un paquete de datos de reproduccion (replay) para el robot humanoide RBY1. Contiene cinco trayectorias de articulaciones en formato CSV y NPZ que reproducen en hardware real el movimiento de recogida de un vaso y su deposito sobre una base o posavasos, tal y como se registraron durante el entrenamiento del modelo de politica `rby1-pi05-cup-coaster-v2-1129`. El autor lo publica como utilidad de diagnostico: si la reproduccion en el robot fisico funciona, la cadena de simulacion, cinematica inversa (IK) y calibracion es correcta y el fallo, si existe, esta en la inferencia del modelo o en sus entradas.

El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y fue creado el 30 de noviembre de 2026. La licencia es Apache 2.0. No se declaran idiomas soportados ni parametros de red neuronal, ya que el contenido son trayectorias articulares, no pesos de un transformer.

Su relevancia es practica para equipos que trabajan con el RBY1 y el modelo pi05: proporciona un test reproducible de la cadena completa de control, con criterios de exito definidos (vaso vertical, base completa sobre el posavasos, desplazamiento del posavasos inferior a 3 cm) y datos de verificacion en MuJoCo. No debe confundirse con un modelo generativo ni con un checkpoint entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es una red neuronal; son trayectorias articulares de robot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CSV y NPZ (trayectorias articulares a 15 Hz); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no contiene una arquitectura de aprendizaje. Se compone de cinco trayectorias de articulaciones (`cup_P01_ep0`, `cup_P09_ep7`, `cup_P10_ep8`, `cup_P15_ep13`, `cup_P18_ep16`) muestreadas a 15 Hz, con columnas de tiempo, fase (`entry`, `approach`, `insert`, `dwell`, `close`, `transport`, `release`), articulaciones del torso (1 a 6), brazo derecho (1 a 7), cabeza (1 a 2) y brazo izquierdo (1 a 7), ademas de comandos de pinza (`gripper_closed`, `left_gripper_open_per_finger_m`, `left_gripper_total_opening_m`) y un indice de fotograma de demostracion humana (`human_frame`).

Las trayectorias provienen de `out/ft_1128v9_rt_ik/ft_cup_1127`, es decir, las etiquetas de articulaciones consistentes usadas para entrenar el modelo v2 `Yuxuan224284/rby1-pi05-cup-coaster-v2-1129`, sin modificacion. Cada una parte de la postura inicial de pi05, recoge el vaso, lo deposita y anade un segundo final de apertura de pinza con el brazo quieto. Torso, brazo derecho y cabeza permanecen fijos durante toda la secuencia. Se ofrecen versiones a 0.5x y 1x de velocidad; la de 0.5x dura entre 52 y 65 s con velocidad articular maxima de aproximadamente 0.17 rad/s. La validacion se hizo en MuJoCo con interpolacion PCHIP, con los mismos criterios de exito que la evaluacion del modelo, y los resultados estan en `verification/verification.json`.

## Capacidades

- Reproduccion de trayectorias articulares en el robot RBY1 real, con cinco escenas distintas de colocacion de vaso y posavasos.
- Diagnostico de la cadena simulacion-IK-calibracion: exito en reproduccion implica que la trayectoria simulada es valida en hardware.
- Verificacion de calibracion de camara de cabeza mediante comparacion de la vista en vivo con `placement/<nombre>_raw.jpg` (desviacion esperada de aproximadamente 1 px).
- Comprobacion de la postura inicial de pi05 mediante `reset/reset_to_start.py` y `reset/pi05_start_posture.yaml`.
- Reproduccion a dos velocidades (0.5x y 1x) para validacion progresiva con parada de emergencia.
- Interpolacion PCHIP a la frecuencia del controlador mediante `examples/replay_reference.py`, con modo `--dry-run` para inspeccionar duracion y velocidad maxima.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Validacion de la cadena de simulacion e IK antes de desplegar el modelo pi05: si la reproduccion a 1x funciona en el robot real, la discrepancia observada en inferencia se puede atribuir al modelo o a sus entradas, no a la simulacion ni a la calibracion.
- Puesta a punto de un RBY1 recien montado: las cinco trayectorias permiten comprobar que la postura inicial, los limites articulares y la pinza responden como se espera antes de ejecutar politicas aprendidas.
- Calibracion de la camara de cabeza: el script `reset/check_camera_view.py` compara la vista en vivo (800x500) con la referencia y detecta desviaciones de varios pixeles que indicarian un cambio en la postura de cabeza o torso, o en la posicion relativa robot-mesa.
- Depuracion de fallos de agarre: al registrar en que fase falla la reproduccion (aproximacion, insercion en el borde, cierre, elevacion o deposito) y la desviacion entre pinza y borde del vaso, el equipo puede aislar si el problema es de colocacion del objeto, de calibracion o de IK.
- Pruebas de integracion del controlador: `examples/replay_reference.py` solo depende de numpy y scipy y expone un `send_command` que se conecta a la interfaz de control propia, lo que sirve como test de regresion del bucle de control a 15 Hz.
- Comparacion de escenas: las cinco posiciones de vaso y posavasos (coordenadas en el marco `base`, en metros, con yaw del posavasos entre 0 y 89 grados) permiten evaluar la repetibilidad del robot en configuraciones geometricas distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye resultados de reproduccion en simulacion (MuJoCo) con el criterio estrecho, resumidos a continuacion:

| Trayectoria | Duracion 1x / cierre de pinza | Resultado en simulacion (1x) | Desviacion del vaso respecto al centro del posavasos | Elevacion del vaso |
|---|---|---|---|---|
| `cup_P01_ep0` | 29.7 s / 20.1 s | Exito criterio estrecho | 1.1 cm | 6.8 cm |
| `cup_P09_ep7` | 30.1 s / 22.1 s | Exito criterio estrecho | 1.6 cm | 8.8 cm |
| `cup_P10_ep8` | 29.3 s / 20.7 s | Exito criterio estrecho | 0.1 cm | 4.1 cm |
| `cup_P15_ep13` | 26.0 s / 18.0 s | Exito criterio estrecho | 0.7 cm | 5.6 cm |
| `cup_P18_ep16` | 32.6 s / 23.3 s | Exito criterio estrecho | 0.6 cm | 6.5 cm |

Los cinco casos tambien superan el criterio estrecho a 0.5x. No hay datos de rendimiento en hardware real en la informacion proporcionada.

## Requisitos de hardware

- No requiere GPU: el artefacto son trayectorias articulares, no pesos de red neuronal.
- Requiere un robot RBY1 fisico con controlador capaz de recibir comandos articulares a 15 Hz o de interpolar las trayectorias a su frecuencia.
- Dependencias de software minimas: numpy y scipy para `examples/replay_reference.py`; MuJoCo solo si se desea repetir la verificacion en simulacion.
- Almacenamiento despreciable: el repositorio ocupa 0.0 GB.
- Para la verificacion en simulacion se necesita un entorno MuJoCo con la mesa, el vaso y el posavasos configurados igual que en la escena original.
- No aplica latencia o throughput de inferencia; la restriccion practica es la velocidad articular maxima (aproximadamente 0.17 rad/s a 0.5x) y la frecuencia de publicacion de comandos del controlador.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros paquetes de reproduccion comparables para el RBY1 ni para el modelo pi05. Como referencia interna, el unico artefacto relacionado mencionado es el checkpoint de politica `Yuxuan224284/rby1-pi05-cup-coaster-v2-1129`, del que estas trayectorias son las etiquetas de entrenamiento; no es un sustituto, sino el modelo cuya inferencia se pretende diagnosticar con este paquete.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no procesa imagenes; cualquier uso fuera de la reproduccion de trayectorias en el RBY1 carece de sentido.
- Solo cubre cinco escenas concretas de recogida de vaso y deposito en posavasos; no generaliza a otras tareas, objetos ni posiciones.
- Exige que la colocacion del vaso y del posavasos coincida con las imagenes `placement/<nombre>_raw.jpg`, incluida la orientacion del asa; una desviacion puede provocar colision de la pinza con el asa.
- Requiere que la postura inicial sea exactamente la de pi05 (`reset/pi05_start_posture.yaml`); si el robot parte de otra configuracion, la reproduccion no es valida.
- La calibracion de la camara de cabeza debe verificarse antes de cada experimento; una desviacion de varios pixeles invalida la comparacion con la referencia.
- La version a 1x alcanza la velocidad de entrenamiento; se recomienda ejecutar primero a 0.5x con la parada de emergencia al alcance.
- No se han publicado resultados de reproduccion en hardware real, solo en simulacion; el exito en MuJoCo no garantiza exito en el robot fisico.
- El repositorio tiene cero descargas y cero likes, y fue publicado el mismo dia de su creacion; no hay evidencia de uso independiente ni mantenimiento posterior.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; los datos de calibracion y las posturas son especificos de su montaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yuxuan224284/rby1-cup-replay5-1130
- Modelo de politica relacionado (v2): https://huggingface.co/Yuxuan224284/rby1-pi05-cup-coaster-v2-1129
- Perfil del autor: https://huggingface.co/Yuxuan224284
