# UFACTORY-Developer/ufactory_genesis_rl

## Resumen

`ufactory_genesis_rl` es un repositorio de checkpoints de politicas de aprendizaje por refuerzo (RL) para brazos manipuladores de UFACTORY, desarrollado por UFACTORY-Developer. Se entrenan con PPO mediante `rsl-rl` sobre el simulador fisico Genesis 1.6.0 y estan integrados con el stack `ufactory_genesis` v0.4.0 bajo el controlador `JointServoDrive`. El repositorio no contiene un modelo de lenguaje, sino redes neuronales pequenas tipo MLP que mapean observaciones de estado del robot a incrementos de posicion articular o cartesiana.

El paquete cubre dos tareas: *Reach* (alcance de un objetivo en el espacio de trabajo) para cinco manipuladores (`xarm5`, `xarm6`, `xarm7`, `uf850`, `lite6`) y *Pick & Place* de mesa para `xArm6` con `Gripper G2`. La relevancia ahora es que ofrece politicas listas para usar y reproducibles con tasas de exito evaluadas en holdout superiores al 99 % en Reach y del 98,44-100 % en Pick & Place, junto con scripts de evaluacion cuantitativa y visualizacion GLB.

Cada checkpoint es un MLP de 2 o 3 capas ocultas (dependiendo de la tarea) entrenado con miles de entornos paralelos (`4096` en Reach, `2048` en Pick & Place). El tamano del repositorio es de 0,1 GB, lo que permite desplegar las politicas en GPUs de consumo e incluso en entornos de simulacion de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP con activacion ELU; politica PPO (no transformer) |
| Parametros totales | No disponible (MLPs de 2-3 capas: `[256, 256, 128]` para Reach, `[256, 256]` para Pick & Place) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; horizonte de episodio de 5 s (Reach) y hasta 8 s / 400 pasos (Pick & Place) |
| Tipos de cuantizacion | No publicados en la informacion disponible; pesos en PyTorch `.pt` |
| Idiomas soportados | No aplica (politicas de control robotico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` |

## Arquitectura y entrenamiento

Las politicas son perceptrones multicapa pequenos entrenados con `rsl-rl` PPO. En *Reach* se usa un MLP `[256, 256, 128]` con activacion ELU y distribucion Beta para las acciones; las observaciones tienen dimension 21, 24 o 27 segun el robot (5, 6 o 7 grados de libertad) y las acciones son incrementos normalizados de posicion articular en `[-1, 1]`, mapeados a un maximo de `0.01 rad/paso`. El entrenamiento emplea `4096` entornos paralelos, `300` iteraciones y semilla `7`.

En *Pick & Place* se utiliza un MLP `[256, 256]` ELU con distribucion gaussiana acotada (`std_range: [0.16, 0.65]`) y la receta de estabilidad de semillas `C10`. Las observaciones son de 70 dimensiones y las acciones de 4 dimensiones (incrementos XYZ cartesianos y apertura del gripper G2, con pasos maximos de `5 mm` y `3 mm`). Se entrenaron `2048` entornos paralelos durante `1200` iteraciones. La politica se ejecuta a 50 Hz (paso de 20 ms) y se interpola sobre ticks de servo de firmware a 250 Hz con `substeps = 2`.

La fisica proviene de Genesis 1.6.0 con el perfil `g2_calibrated_v1` para el gripper, sensores nativos `ContactForce` y `Contact`, y controlador `JointServoDrive`. No se reportan tecnicas de RLHF, DPO ni decodificacion especulativa; el foco es el entrenamiento por refuerzo en simulacion con evaluacion en holdout y replay GLB.

## Capacidades

- Control de alcance (Reach) para brazos xArm5, xArm6, xArm7, uf850 y lite6 hasta 5 robot(s) simultaneos con `B=1` o `B=4`.
- Control de pick-and-place de mesa para xArm6 con Gripper G2, incluyendo agarre, elevacion, transporte y liberacion.
- Politica determinista en inferencia; las acciones son incrementos de posicion en espacio articular (Reach) o cartesiano (Pick & Place).
- Evaluacion cuantitativa integrada (tasa de exito, distancia terminal, fuerza de presion maxima, rechazos IK).
- Replay y visualizacion GLB en tiempo real con `examples.rl.reach.visualize` y `examples.rl.pick_place.visualize`.
- No incluye generacion de texto, vision, audio, tool calling ni razonamiento de multiples pasos; es una politica de control motor.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el checkpoint `pick_place/xarm6-pick-place/seed-10/model_best.pt` resuelve la tarea completa con 70 dimensiones de observacion y acciones cartesianas de 4 dimensiones a 50 Hz; es adecuado para prototipos que requieran ciclos de hasta 8 s.
- Tareas de alcance preciso en celulas robotizadas: las politicas Reach cumplen un criterio estricto de distancia terminal menor de 5 mm en las cinco plataformas UFACTORY, lo que facilita integrarlas en flujos de posicionamiento previo a operaciones de montaje.
- Evaluacion y benchmarking interno de simuladores: los scripts de `examples.rl.reach.evaluate` y `examples.rl.pick_place.evaluate` permiten medir tasa de exito y presion maxima de forma reproducible (por ejemplo, 64 o 512 episodios con semillas fijas).
- Generacion de datos de demostracion en Genesis: al ejecutarse sobre el simulador, las politicas pueden generar trayectorias etiquetadas para entrenar modelos de imitacion o para validar controladores `JointServoDrive`.
- Pruebas de robustez de grippers y perfiles fisicos: el checkpoint de Pick & Place evalua contacto con el perfil `g2_calibrated_v1` y sensores `ContactForce`/`Contact`, util para validar calibraciones antes de pasar a hardware real.
- Visualizacion y depuracion de politicas en tiempo real: con `B=1` o `B=4`, los comandos de visualizacion GLB permiten inspeccionar el comportamiento de hasta cuatro brazos en paralelo antes de desplegar en una maquina.

## Benchmarks y rendimiento

Resultados de holdout para Reach (512 objetivos aleatorios por semilla):

| Robot | DOF | Obs/Act | Checkpoint | Exito (17000 / 17001) | Distancia terminal media |
|---|---:|---:|---|---|---:|
| xarm5 | 5 | 21 / 5 | `model_299.pt` | 100,0 % / 100,0 % | 4,33 / 4,39 mm |
| xarm6 | 6 | 24 / 6 | `model_225.pt` | 99,61 % / 99,41 % | 4,59 / 4,58 mm |
| xarm7 | 7 | 27 / 7 | `model_299.pt` | 99,80 % / 100,0 % | 4,28 / 4,28 mm |
| uf850 | 6 | 24 / 6 | `model_299.pt` | 99,22 % / 100,0 % | 4,31 / 4,28 mm |
| lite6 | 6 | 24 / 6 | `model_299.pt` | 100,0 % / 100,0 % | 4,34 / 4,33 mm |

Resultados de Pick & Place (`xarm6` + `gripper_g2`, checkpoint `seed-10/model_best.pt`, 1200 iteraciones):

| Evaluacion | Resultado | Presion maxima | Error objetivo medio / mediana | Replay GLB |
|---|---|---|---|---|
| Dual holdout (17000 / 17500) | 100 % (64/64) / 99,22 % (127/128) | No disponible | No disponible | No aplica |
| Blind eval 18010, 64 eps, RTX 5090 | 100 % (64/64) | 0,594 mm | 4,20 / 3,82 mm | PASS |
| Blind eval 18010, 64 eps, RTX 4060 Ti | 98,44 % (63/64) | 0,646 mm | 4,46 / 4,18 mm | PASS |

El benchmark de 10 semillas del entrenamiento Pick & Place indica que 5/10 semillas pasaron evaluacion ciega estricta, con 316/320 (98,75 %) de exito combinado y 0 rechazos IK.

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; los modelos son MLPs de pocos cientos de miles de parametros, por lo que la inferencia cabe con holgura en GPU de consumo.
- GPU recomendadas: los datos de evaluacion citan RTX 5090 y RTX 4060 Ti; el rendimiento de simulacion depende de Genesis mas que del tamano de la politica.
- GPU de consumo: si, cabe en RTX 4060 Ti y superiores.
- Despliegue: inferencia via Python sobre PyTorch y `rsl-rl` dentro del repositorio `ufactory_genesis`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la politica se ejecuta a 50 Hz (20 ms/paso) con interpolacion a 250 Hz en firmware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ufactory_genesis_rl` (este) | Politicas RL PPO para manipuladores UFACTORY | MLP de 2-3 capas | Horizonte 5-8 s | Reach 99,2-100 %; Pick & Place 98,44-100 % | MIT | Hugging Face + GitHub `ufactory_genesis` |
| Alternativas de politicas RL para manipulacion (otros autores) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal; no soporta texto, vision, tool calling ni razonamiento simbolico.
- Las politicas se evaluan en Genesis 1.6.0 con perfiles fisicos concretos (`g2_calibrated_v1`, `JointServoDrive`); el rendimiento fuera de esa configuracion o en hardware real no esta documentado.
- Los espacios de trabajo estan acotados (por ejemplo, Reach: x 0,15-0,55 m, y -0,30-0,30 m, z 0,05-0,50 m; lite6 con rango reducido); objetivos fuera de esos limites no estan cubiertos.
- En Pick & Place, solo 5 de 10 semillas del benchmark pasaron la evaluacion estricta; el checkpoint publicado `seed-10` es el que reporta los mejores resultados y no se ofrece informacion sobre el resto.
- La tarea de Pick & Place esta diseñada para un cubo de 30 mm y un gripper G2; no hay datos de generalizacion a otros objetos o tamaños.
- No se han publicado datos sobre cuantizacion, latencias en hardware real ni sesgos, por lo que las cifras de exito proceden exclusivamente de simulacion y evaluacion local.
- La licencia MIT permite uso comercial, aunque el autor no ofrece garantias de seguridad para robots reales.

## Enlaces

- Hugging Face: https://huggingface.co/UFACTORY-Developer/ufactory_genesis_rl
- Repositorio `ufactory_genesis`: https://github.com/xArm-Developer/ufactory_genesis
- Simulador Genesis: https://github.com/Genesis-Embodied-AI/Genesis
- Libreria rsl-rl: no disponible en la informacion proporcionada
