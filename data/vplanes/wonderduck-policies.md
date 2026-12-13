# vplanes/wonderduck-policies

## Resumen

WonderDuck expressive clips es una coleccion de quince politicas de control en formato ONNX desarrolladas por el usuario vplanes para el robot bipedo Hiwonder WonderDuck. Cada politica ejecuta un clip de movimiento expresivo corto (entre 2,5 y 18,25 segundos) sobre pies plantados y devuelve el control a la politica de equilibrio estatico. Los clips cubren gestos como "excited", "sassy", "proud", "shy", "hmph" y "giggle", ademas de una coreografia de baile de 18 segundos disenada contra un ritmo de 110 BPM.

El modelo no es un modelo de lenguaje ni un modelo fundacional: es un conjunto de politicas de aprendizaje por refuerzo entrenadas en simulacion (entorno mjlab) y transferidas a un robot real mediante sim2real. Cada fichero ONNX recibe 61 observaciones y emite 14 objetivos articulares a 50 Hz, con el normalizador de observaciones embebido y metadatos de codificacion temporal (`time_phase`) que el runtime lee directamente.

Su relevancia es practica y acotada: demuestra un flujo completo de entrenamiento en simulacion, exportacion a ONNX y ejecucion en hardware real de bajo coste, con mediciones honestas de lo que funciona y lo que no. El autor documenta explicitamente que muchos clips son poses mas que movimientos, que la mayoria cae ante un empujon ligero en simulacion y que se requiere un daemon parcheado (`robotd` de la rama `wonderduck-alive`) para alimentar la codificacion temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control neuronal (aprendizaje por refuerzo), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de observacion de 61 valores por paso) |
| Tipos de cuantizacion | no disponible (los ficheros ONNX se distribuyen tal cual) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un fichero por clip) |

Especificaciones de control:

| Parametro | Valor |
|---|---|
| Observaciones de entrada | 61 |
| Salidas | 14 objetivos articulares |
| Frecuencia de control | 50 Hz |
| Codificacion de comando | `time_phase` (twist = [cos(2πt/T), sin(2πt/T), 0]) |
| Numero de politicas | 15 clips |
| Duracion de clips | 2,5 s a 18,25 s |
| Metadatos embebidos | `phase_period_s`, `joint_names`, `default_joint_pos`, entradas de actuador y articulacion |

## Arquitectura y entrenamiento

Cada clip es una politica independiente entrenada mediante aprendizaje por refuerzo en simulacion, presumiblemente con el entorno mjlab citado en las etiquetas. La politica mapea un vector de 61 observaciones (estado articular, IMU y fase temporal) a 14 objetivos de articulacion, ejecutados a 50 Hz. La innovacion principal es la codificacion `time_phase`: el daemon alimenta un par `[cos(2πt/T), sin(2πt/T)]` donde `t` es el tiempo desde el inicio del clip y `T` su duracion, de modo que la politica sabe en que punto de la coreografia se encuentra. Esta codificacion no existe en el daemon oficial de Hiwonder ni en el de Pollen Robotics, por lo que se requiere la rama parcheada `wonderduck-alive`.

El autor distingue dos variantes de entrenamiento: los clips con sufijo `_push` se entrenaron desde cero con empujones mas firmes y frecuentes; `_pushft` partio del clip `excited` ya terminado y conservo el movimiento original. No se documentan el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de modelo. El baile `tremendous_more` se entreno 2.000 iteraciones adicionales respecto a `tremendous`.

## Capacidades

- Ejecucion de clips expresivos de movimiento sobre pies plantados: 15 politicas con gestos como entusiasmo, descaro, orgullo, timidez, enfado y risa.
- Coreografia de baile de 18,25 segundos con movimiento amplio de rodillas y cabeza (rango de rodilla de 63,7° y 27 oscilaciones en `tremendous`).
- Retorno automatico a la politica de equilibrio estatico al terminar cada clip.
- Entrada y salida en tiempo real a 50 Hz compatible con el runtime del robot.
- Normalizacion de observaciones embebida en el fichero ONNX, sin preprocesado externo.
- Metadatos autodescriptivos (`joint_names`, `default_joint_pos`, `phase_period_s`) que el daemon lee para configurar la ejecucion.
- Robustez parcial ante empujones en los clips `_push` y `_pushft` (por ejemplo, `clip_excited_push` aguanta 1,0 N sin caer en 3 de 3 rollouts).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Demostracion de robotica expresiva en ferias y presentaciones: los clips `excited`, `sassy` y `tremendous` producen movimiento visible y son adecuados para captar atencion en un stand, encadenados con pausas para controlar la temperatura de los motores.
- Prueba de extremo a extremo de un pipeline sim2real: sirve como caso de referencia para validar entrenamiento en mjlab, exportacion a ONNX y despliegue en hardware real con un solo robot y una sola ejecucion por clip.
- Desarrollo de runtimes de robot: la codificacion `time_phase` y los metadatos embebidos son un ejemplo concreto de contrato entre politica y daemon, util para quien disene o parchee runtimes de Hiwonder.
- Investigacion en robustez de politicas de equilibrio: los datos de caida ante empujones de 0,7 a 1,5 N en simulacion permiten comparar variantes entrenadas con perturbaciones (`_push`, `_pushft`) frente a las originales.
- Educacion y talleres de aprendizaje por refuerzo aplicado: el repositorio documenta limites, mediciones reales y errores de forma transparente, lo que lo convierte en material didactico sobre las brechas entre simulacion y realidad.
- Prototipado de interaccion humano-robot de bajo coste: los clips cortos de 2,5 a 3,5 segundos encajan en rutinas de recepcion o acompanamiento donde se necesita un gesto breve y legible sin locomocion.
- Base para entrenar variantes propias: al estar bajo Apache 2.0 y en ONNX, se pueden reutilizar como punto de partida o como referencia de exportacion para otros robots bipedos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). El autor proporciona mediciones de ejecucion real y de simulacion:

| Clip | Duracion | Rango de rodilla | Oscilaciones de rodilla | Oscilaciones de cabeza | Inclinacion maxima | Caidas en simulacion |
|---|---|---|---|---|---|---|
| `clip_excited` | 3,0 s | 29,7° | 17 | 13 | 1,6° | cae a 0,7 N |
| `clip_excited_pushft` | 3,0 s | 32,9° | 11 | 2 | 2,7° | no disponible |
| `clip_excited_push` | 3,0 s | 28,2° | 1 | 2 | 1,8° | aguanta 1,0 N (0/3) |
| `clip_sassy` | 3,5 s | 20,6° | 9 | 1 | 4,9° | cae 2 de 3 a 0,7 N |
| `clip_sassy_push` | 3,5 s | 31,8° | 7 | 1 | 5,8° | no disponible |
| `clip_proud` | 3,0 s | 27,7° | 1 | 1 | 8,8° | cae a 1,0 N |
| `clip_proud_push` | 3,0 s | 53,2° | 1 | 1 | 9,3° | no disponible |
| `clip_shy` | 3,5 s | 26,9° | 1 | 1 | 4,1° | cae a 1,5 N |
| `clip_shy_push` | 3,5 s | 25,1° | 3 | 0 | 4,1° | no disponible |
| `clip_hmph` | 3,5 s | 24,9° | 2 | 1 | 3,9° | cae a 1,5 N |
| `clip_hmph_push` | 3,5 s | 51,4° | 1 | 1 | 4,2° | no disponible |
| `clip_giggle` | 2,5 s | 14,3° | 1 | 1 | 4,1° | cae a 1,0 N |
| `clip_giggle_push` | 2,5 s | 15,6° | 1 | 0 | 3,9° | no disponible |
| `clip_tremendous` | 18,25 s | 63,7° | 27 | 19 | 32,4° | 2 caidas en 48 rollouts (9 en 48 con friccion alta) |
| `clip_tremendous_more` | 18,25 s | 67,7° | 29 | 21 | 32,0° | no disponible |

Otras mediciones: el motor mas caliente paso de 37 °C a 62 °C en unos 100 s de clips encadenados, y una rodilla alcanzo 80 °C tras una sesion mayoritariamente estatica. Todos los clips se ejecutaron al menos una vez en el robot real sin caida.

## Requisitos de hardware

- Hardware objetivo: robot bipedo Hiwonder WonderDuck con su daemon `robotd` parcheado (rama `wonderduck-alive`).
- VRAM estimada: no disponible; los ficheros ONNX son de muy baja complejidad y el repositorio ocupa 0,0 GB, por lo que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no aplica; no se requiere GPU para ejecutar las politicas a 50 Hz.
- Cabe en GPU de consumo: si, aunque no es necesario; cualquier CPU moderna es suficiente para la inferencia.
- Opciones de despliegue: ONNX Runtime dentro del daemon del robot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms); no se publican cifras de latencia de inferencia por paso.
- Requisito de plataforma: daemon con soporte de codificacion `time_phase`; el daemon oficial de Hiwonder y el de Pollen Robotics no lo tienen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WonderDuck expressive clips (vplanes) | Politicas RL para robot bipedo | no disponible | no aplica | Apache 2.0 | Hugging Face, 15 clips ONNX |
| Politica de equilibrio de Hiwonder WonderDuck | Politica RL de locomocion/equilibrio | no disponible | no aplica | no disponible | Runtime oficial de Hiwonder |
| Politicas de Pollen Robotics | Politicas RL para robot humanoide Reachy | no disponible | no aplica | no disponible | Runtime de Pollen Robotics |

No se dispone de datos publicos de parametros ni de rendimiento comparables para las alternativas; la comparacion se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Validacion muy limitada: un solo robot, un solo suelo (baldosas) y una sola ejecucion por clip; no hay evidencia sobre moqueta, otras unidades o robots desgastados.
- Muchos clips son poses estaticas: `proud`, `shy`, `hmph`, `giggle` y todos los `_push` entrenados desde cero muestran entre una y tres oscilaciones de pierna en tres segundos, lo que se percibe como "se inclino un poco".
- Fragilidad ante perturbaciones en simulacion: `clip_excited` cae con 0,7 N, `clip_proud` y `clip_giggle` con 1,0 N, y `clip_shy` y `clip_hmph` con 1,5 N; no se probo en el robot real.
- El baile falla a veces en simulacion: 2 caidas en 48 rollouts con `clip_tremendous`, y 9 en 48 con un modelo de friccion mas adherente; en el robot real se inclino hasta 32° sin caer, en una unica ejecucion.
- Calentamiento de motores: de 37 °C a 62 °C en 100 s de clips encadenados y 80 °C en una rodilla tras una sesion previa; requiere pausas y monitorizacion de temperatura.
- Dependencia de un daemon parcheado: sin la rama `wonderduck-alive` no funciona, y un daemon que exija una pose de origen comun rechazara los ficheros si su `default_joint_pos` difiere.
- El reflejo de caida permanece activo durante los clips en el parche del autor, a diferencia del daemon de Hiwonder, que lo desactiva.
- Riesgo de seguridad fisica: se recomienda despejar un metro alrededor, suelo duro y plano, lejos de bordes de mesa y permanecer al alcance durante la primera ejecucion de cada clip; no tocar el robot durante el clip.
- Sin audio incluido: el bano esta disenado contra un ritmo de 110 BPM pero no se distribuye la pista.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en produccion desaconseja desplegarlo sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vplanes/wonderduck-policies
- Rama parcheada del runtime (fork de Hiwonder): https://github.com/valentinplanes/wonderduck/tree/wonderduck-alive
- Repositorio del robot Hiwonder WonderDuck: https://github.com/Hiwonder/wonderduck
