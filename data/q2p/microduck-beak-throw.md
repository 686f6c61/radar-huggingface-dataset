# q2p/microduck-beak-throw

## Resumen

`microduck-beak-throw` es una política de control robótico entrenada para el robot bípedo Microduck de Pollen Robotics. Desarrollada por el usuario q2p, la política implementa una habilidad de un solo disparo: el robot realiza un movimiento de balanceo, lanza una pelota de 24 mm y 3 g desde el pico y recupera la postura erguida sobre dos patas. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino una red neuronal de política (policy) que mapea observaciones de 61 dimensiones a 14 acciones de control articular a 50 Hz.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de investigación en robótica con sim2real, validado únicamente en simulación (50 ensayos aleatorizados) y explícitamente no validado en hardware físico. El modelo se distribuye en formato ONNX junto con un checkpoint de entrenamiento RSL-RL y un parche de runtime necesario para su despliegue en el robot.

La arquitectura subyacente es una red de política entrenada con RSL-RL en el entorno de simulación Mjlab, exportada a ONNX con el normalizador de observaciones integrado. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de política (policy network) entrenada con RSL-RL en Mjlab; exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (exportación ONNX estándar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`beak_throw.onnx`, `alpha_stand.onnx`) y checkpoint PyTorch (`model_2150.pt`) |
| Entrada | `obs[1,61]` float32 |
| Salida | `actions[1,14]` float32 |
| Frecuencia de control | 50 Hz |
| Duración de la habilidad | 2,4 s (episódica) |
| Escala de acción | 1,0 |
| Pose de entrada | de pie (standing) |
| Normalizador | integrado en el ONNX |

## Arquitectura y entrenamiento

La política se entrenó en el entorno `Mjlab-BeakThrow-Hardware-MicroDuck`, definido en el repositorio `pollen-robotics/microduck_rl` en el commit `d424a0c`. El checkpoint seleccionado es `model_2150.pt`, procedente del run `q2p/beak-hardware-straight-v3-20260901-a100`, lo que sugiere entrenamiento en una GPU A100. El algoritmo de entrenamiento es RSL-RL, un framework de aprendizaje por refuerzo para políticas de locomoción y manipulación.

La tarea simula una pelota como cuerpo rígido libre sujeto por almohadillas compliantes superiores e inferiores, un labio frontal redondeado, un tope trasero y mejillas laterales; la pelota no está soldada ni se teletransporta durante el lanzamiento. La red de 14 acciones controla cuerpo y cabeza, mientras que el runtime sincroniza la boca. La fase de la habilidad se codifica en los slots de twist como `[cos(2π phase), sin(2π phase), 0]`. La exportación ONNX incluye el normalizador de observaciones integrado, de modo que el consumidor no necesita aplicar normalización externa.

## Capacidades

- Lanzamiento de pelota de 24 mm y 3 g aproximadamente 0,53 m hacia delante desde el pico.
- Secuencia de habilidad en cuatro fases: balanceo aprendido (0,00–0,30 s, boca a +20°), chasquido (0,30–0,34 s, boca a +30°), seguimiento y recuperación (0,34–1,00 s, boca abierta) y transición a la política de pie `alpha_stand.onnx` tras 2,4 s.
- Control de cuerpo y cabeza mediante 14 acciones; sincronización de la boca delegada al runtime.
- Recuperación a postura erguida sobre dos patas al finalizar la habilidad.
- Integración con el runtime de Microduck mediante el comando `robotctl robot do beak-throw`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en sim2real: reproducir la tarea exacta en simulación con el parche y overlay públicos y el checkpoint `model_2150.pt`, sin necesidad de robot físico, para estudiar transferencia de políticas.
- Benchmark de políticas de manipulación con objetos libres: la pelota no está soldada, lo que permite evaluar el control de contacto y compliance en el pico.
- Estudio de clamps anatómicos en runtime: la red excede el límite estricto de objetivos articulares en 50/50 ensayos (mediana 0,751 rad), por lo que el clamp del runtime es obligatorio; útil como caso de estudio de seguridad en control.
- Docencia en aprendizaje por refuerzo robótico: ejemplo completo de entrenamiento RSL-RL, exportación ONNX y despliegue en un robot bípedo de bajo coste.
- Pruebas de integración de runtime: validar el parche `microduck-runtime.patch` y la configuración `[policy]` en `robotd.toml` antes de cargar políticas en hardware.
- Evaluación de habilidades episódicas con transición entre políticas: la política encadena `beak_throw.onnx` con `alpha_stand.onnx`, útil para estudiar composición de habilidades.
- No apto para producción ni para uso comercial sin validación en hardware; el primer ensayo físico debe realizarse con el pico vacío.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta validación en simulación: 50/50 ensayos aleatorizados lanzaron, aterrizaron, superaron la puerta de ≥0,50 m hacia delante y ≤0,20 m lateral, y recuperaron la postura. La red bruta excedió el límite estricto de objetivos articulares en 50/50 ensayos (mediana 0,751 rad).

## Requisitos de hardware

- Inferencia en robot: runtime de Microduck sobre Radxa (despliegue vía `scripts/dev-push.sh --docker radxa@<robot>`).
- Inferencia en simulación: portátil sin GPU dedicada; MuJoCo en macOS requiere `mjpython`.
- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y la red es de tamaño reducido (entrada 61, salida 14).
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en una A100 según el nombre del run.
- Opciones de despliegue: ONNX Runtime a través del runtime de Microduck; simulación con Mjlab y MuJoCo.
- Latencia y throughput: control a 50 Hz, duración episódica de 2,4 s.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Validación |
|---|---|---|---|---|
| microduck-beak-throw | Política RSL-RL para Microduck | obs[1,61] → actions[1,14] | Apache 2.0 | Simulación (50/50), hardware no validado |
| Política flamingo (mencionada en la model card) | Política para Microduck | no disponible | no disponible | no disponible |
| alpha_stand.onnx | Política de mantenimiento de postura | no disponible | Apache 2.0 (incluida en el repo) | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las políticas comparables en la información proporcionada.

## Limitaciones y advertencias

- Validación exclusivamente en simulación; no validada en hardware físico.
- La red bruta excede el límite estricto de objetivos articulares en 50/50 ensayos (mediana 0,751 rad); el clamp anatómico del runtime es obligatorio.
- Es una política supervisada experimental, no una habilidad segura para producción.
- El primer ensayo físico debe realizarse con el pico vacío.
- Requiere un runtime parcheado; no puede instalarse como un simple cambio de política como la política flamingo.
- Antes de usar en hardware hay que leer `hardware/INSTALL_AND_TEST.md` y completar `hardware/HARDWARE_COMPATIBILITY.md`; se requiere suelo acolchado de alta fricción, protección ocular, zona de exclusión despejada y comandos de aborto y desactivación de par preescritos.
- El liner de referencia debe medirse y adaptarse al pico físico antes de cualquier ensayo con carga.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas ni multilingües.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual; el riesgo principal es el fallo físico de la habilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/q2p/microduck-beak-throw
- Repositorio fuente e issues: https://github.com/llama/microduck-beak-throw
- Runtime de Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Entorno de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl
- Documentación de compartición de políticas: https://github.com/pollen-robotics/microduck_rl/blob/main/docs/sharing-policies.md
- Vídeo de previsualización: https://huggingface.co/q2p/microduck-beak-throw/resolve/main/media/preview.mp4
