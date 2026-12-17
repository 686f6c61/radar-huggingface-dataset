# UFACTORY-Developer/ufactory_genesis_rl

## Resumen

`ufactory_genesis_rl` es un repositorio de checkpoints de politicas de aprendizaje por refuerzo (RL) para brazos roboticos de UFACTORY, publicados por UFACTORY-Developer. No es un modelo de lenguaje: contiene pesos entrenados con PPO (implementacion `rsl-rl`) para dos tareas de manipulacion simuladas en Genesis 1.5.0, concretamente con el driver `JointServoDrive` de `ufactory_genesis` v0.3.13.

El repositorio cubre dos tareas: "Reach" (alcanzar un objetivo con el efector final sin carga) para cinco manipuladores (`xarm5`, `xarm6`, `xarm7`, `uf850`, `lite6`), y "Pick & Place" (coger y colocar un cubo de 30 mm en mesa) para `xArm6` con `Gripper G2`. Las politicas son redes MLP pequenas (hasta `[256, 256, 128]` con activacion ELU) que operan a 50 Hz en incrementos normalizados de posicion articular o cartesiana.

Es relevante ahora porque ofrece checkpoints listos para usar con metricas de validacion reproducibles (semillas holdout independientes, evaluacion ciega y replay GLB), algo poco comun en repositorios de RL para robotica, y con licencia MIT, lo que facilita su reutilizacion en investigacion y prototipado. El tamano del repo es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) con activacion ELU; politica de RL entrenada con PPO (`rsl-rl`) |
| Parametros totales | No disponible (redes de tipo `[256, 256, 128]` y `[256, 256]`; el numero exacto de parametros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje). Horizonte de episodio: 5 s en Reach, hasta 8 s (400 pasos) en Pick & Place a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`), cargados con `rsl-rl` |
| Libreria | `rsl-rl` |
| Pipeline | `reinforcement-learning` |
| Dimension observacion / accion (Reach) | 21/5 (`xarm5`), 24/6 (`xarm6`, `uf850`, `lite6`), 27/7 (`xarm7`) |
| Dimension observacion / accion (Pick & Place) | 70 / 4 |
| Frecuencia de control | 50 Hz (paso de 20 ms) |

## Arquitectura y entrenamiento

Las politicas son redes neuronales de tipo MLP entrenadas con PPO mediante la libreria `rsl-rl`, sobre el simulador Genesis 1.5.0 y el driver `JointServoDrive` de `ufactory_genesis` v0.3.13. En Reach se usa una MLP `[256, 256, 128]` con ELU y distribucion Beta, `4096` entornos paralelos, `300` iteraciones y semilla 7. Las acciones son incrementos normalizados de posicion articular en `[-1, 1]` que se escalan a un maximo de `0.01 rad/paso`.

En Pick & Place se emplea una MLP `[256, 256]` con ELU y gaussiana acotada (`std_range: [0.16, 0.65]`), receta de estabilidad de semillas `C10`, `2048` entornos paralelos y parada temprana con doble conjunto holdout (`seed=17000` con 64 episodios y `seed=17500` con 128 episodios). Las acciones son incrementos cartesianos XYZ mas incremento de apertura del gripper (5 mm y 3 mm por paso respectivamente). El checkpoint publicado se detuvo en la iteracion 600.

No se detalla en la informacion disponible el numero total de pasos de entrenamiento, la composicion del dataset (es RL en simulacion, sin dataset supervisado) ni si hubo tecnicas adicionales como curricula o domain randomization, mas alla de la receta `C10` mencionada.

## Capacidades

- Control de alcance de objetivo ("reach") para cinco robots UFACTORY: `xarm5`, `xarm6`, `xarm7`, `uf850` y `lite6`, con efector final partiendo de `(300, 0, 300) mm` y `RPY = (180, 0, 0)`.
- Criterio de exito estricto en Reach: distancia terminal `< 5 mm` (`success_distance_m = 0.005`).
- Manipulacion pick-and-place extremo a extremo para `xArm6` + `Gripper G2`: agarre de cubo de 30 mm, elevacion de al menos 65 mm, traslado a `(300, 300) mm` y soltado limpio con holgura de 0-3 mm, apertura de gripper >= 35 mm, presion posterior <= 1 mm, retencion de 0,2 s y cero colisiones robot-mesa.
- Generacion de acciones en tiempo real a 50 Hz, con inferencia GLB para un brazo o cuatro brazos en Reach.
- Evaluacion cuantitativa reproducible mediante scripts (`evaluate`) con semillas holdout y metricas de exito y distancia.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Prototipado de politicas de alcance en simulacion: usar los checkpoints de Reach para validar rapidamente el pipeline de control articular de un `xarm6` o `xarm7` en Genesis antes de entrenar tareas propias, gracias a que ya alcanzan 100% de exito en holdout con distancia media de ~4,2 mm.
- Benchmark de referencia para nuevos entrenamientos: comparar una politica propia de Reach contra los checkpoints publicados usando las mismas semillas holdout (17000 y 17001) y el script `evaluate`, lo que permite medir mejoras de forma objetiva.
- Automatizacion de pick-and-place en celulas de laboratorio: el checkpoint de `xArm6` + `Gripper G2` ejecuta agarre, elevacion, traslado y soltado con 100% de exito en evaluacion ciega (64/64) y presion maxima de 0,647 mm, adecuado para tareas de manipulacion de piezas de 30 mm en mesa.
- Generacion de datos sinteticos y videos de demostracion: el script `visualize` con `--headless --record` permite grabar episodios de pick-and-place para documentacion, articulos o datasets de imitacion.
- Evaluacion de robustez de controladores: el repositorio incluye validacion con doble holdout, evaluacion ciega y replay GLB, util para verificar que una politica no sobreajusta al conjunto de entrenamiento antes de desplegarla.
- Integracion en pipelines de investigacion en robotica con licencia permisiva: al ser MIT y usar `rsl-rl`, los checkpoints pueden incorporarse a proyectos academicos o comerciales sin restricciones de licencia, sirviendo como linea base en estudios comparativos de PPO frente a otros algoritmos.
- Simulacion multi-brazo: Reach soporta inferencia GLB con `-b 4`, util para escenarios de varios brazos coordinados en un mismo entorno Genesis.

## Benchmarks y rendimiento

Resultados de Reach en holdout (semillas 17000 y 17001, 512 objetivos aleatorios cada una):

| Robot | DOF | Obs / Act | Checkpoint | Exito holdout (17000 / 17001) | Distancia terminal media (17000 / 17001) |
|---|---:|---:|---|---|---:|
| `xarm5` | 5 | 21 / 5 | `model_299.pt` | 100% / 100% | 4,16 / 4,16 mm |
| `xarm6` | 6 | 24 / 6 | `model_299.pt` | 100% / 100% | 4,20 / 4,28 mm |
| `xarm7` | 7 | 27 / 7 | `model_225.pt` | 100% / 100% | 4,23 / 4,26 mm |
| `uf850` | 6 | 24 / 6 | `model_299.pt` | 100% / 99,8% | 4,10 / 4,11 mm |
| `lite6` | 6 | 24 / 6 | `model_299.pt` | 100% / 100% | 4,28 / 4,29 mm |

Resultados de Pick & Place (`xarm6` + `gripper_g2`, checkpoint `seed-1/model_best.pt`, parada temprana en iteracion 600):

| Metrica | Valor |
|---|---|
| Holdout dual (17000 / 17500) | 100% (64/64) / 100% (128/128) |
| Evaluacion ciega (semilla 18001, 64 episodios) | 100% (64/64) |
| Presion maxima (18001) | 0,647 mm (limite <= 1,0 mm) |
| Error medio / mediano al objetivo (18001) | 4,94 / 4,85 mm (limite <= 20 mm) |
| Replay GLB `B=1` | PASS |
| Benchmark de 10 semillas (v0.3.13) | 8/10 (80,0%) semillas pasan evaluacion ciega estricta; 511/512 (99,80%) exito combinado; 0 rechazos IK |

No se han publicado resultados de benchmarks frente a otros modelos o algoritmos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; las redes son MLP pequenas (hasta `[256, 256, 128]`), por lo que la huella de memoria del modelo es minima y el cuello de botella real es la simulacion Genesis.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible; la inferencia GLB y la evaluacion con `-B 128` o `-B 32` requieren GPU para el simulador Genesis, pero no se especifica cual.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repo (0,1 GB) y la arquitectura MLP, aunque no se confirma en la documentacion.
- Opciones de despliegue: inferencia via scripts del repositorio `ufactory_genesis` (`examples.rl.reach.visualize`, `examples.rl.reach.evaluate`, `examples.rl.pick_place.visualize`, `examples.rl.pick_place.evaluate`) sobre Genesis 1.5.0 y `rsl-rl`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Se conoce la frecuencia de control de 50 Hz (paso de 20 ms) y que Reach se entrena con 4096 entornos paralelos y Pick & Place con 2048, pero no se reportan tiempos de inferencia en produccion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna del propio repositorio, se pueden comparar las dos familias de checkpoints:

| Aspecto | Reach (`reach/`) | Pick & Place (`pick_place/`) |
|---|---|---|
| Robots soportados | 5 (`xarm5`, `xarm6`, `xarm7`, `uf850`, `lite6`) | 1 (`xarm6` + `Gripper G2`) |
| Arquitectura MLP | `[256, 256, 128]` ELU + Beta | `[256, 256]` ELU + gaussiana acotada |
| Entornos paralelos | 4096 | 2048 |
| Iteraciones | 300 (225 para `xarm7`) | 600 (parada temprana) |
| Dimension obs / act | 21/5 a 27/7 | 70 / 4 |
| Exito reportado | 100% (99,8% en un caso) | 100% en holdout y evaluacion ciega |
| Licencia | MIT | MIT |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser RL en simulacion, el comportamiento depende del modelo fisico del simulador (perfil `g2_calibrated_v1`, `JointServoDrive`) y puede degradarse con diferencias de friccion, masas o calibracion en el robot real.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de politicas que funcionen en simulacion y fallen en transferencia sim-a-real; la documentacion no reporta validacion en hardware fisico.
- Limitaciones de contexto o idioma: no aplica; las limitaciones son de espacio de trabajo. En Reach, el espacio de objetivos es x `0,15-0,55` m, y `-0,30-0,30` m, z `0,05-0,50` m (reducido para `lite6` a x `0,15-0,35`, y `-0,20-0,20`, z `0,05-0,35`). En Pick & Place, el cubo se muestrea en x `[300, 500]` mm, y `[-200, 200]` mm.
- Restricciones de licencia: MIT, sin restricciones para uso comercial; se debe conservar el aviso de copyright.
- Caveats para produccion: el benchmark de 10 semillas de Pick & Place muestra que solo 8/10 semillas pasan la evaluacion estricta, por lo que la receta de entrenamiento no es totalmente determinista; el checkpoint publicado es una semilla concreta (`seed-1`). Ademas, la dependencia de versiones concretas (`ufactory_genesis` v0.3.13, Genesis 1.5.0, `rsl-rl`) puede complicar la reproducibilidad si esas versiones cambian. No se reportan pruebas de latencia en tiempo real ni de despliegue en hardware.

## Enlaces

- Hugging Face: https://huggingface.co/UFACTORY-Developer/ufactory_genesis_rl
- Repositorio `ufactory_genesis`: https://github.com/xArm-Developer/ufactory_genesis
- Simulador Genesis: https://github.com/Genesis-Embodied-AI/Genesis
- Libreria `rsl-rl`: no se proporciona URL en la informacion disponible (referenciada como `rsl-rl` en la model card)
