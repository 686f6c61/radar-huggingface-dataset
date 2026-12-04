# OpenRAL/rskill-moveit-multi-motion

## Resumen

rskill-moveit-multi-motion es un "rSkill" (skill de robotica) publicado por OpenRAL dentro de su ecosistema de razonamiento y ejecucion para robots. No es un modelo de lenguaje ni una red neuronal entrenada: es un paquete de integracion que expone la planificacion de movimiento de MoveIt 2 como una accion invocable por un razonador, de modo que un agente pueda ordenar a un brazo robotico o a una camara que se mueva a un objetivo sin colisiones.

El skill traduce objetivos expresados en terminos del propio robot (una pose con nombre como "home", una pose cartesiana del efector final, una direccion hacia la que apuntar una camara o valores articulares) a una peticion `moveit_msgs/MoveGroup` sobre el topico `/move_action`, usando el planificador OMPL en modo plan-only. El resultado es una trayectoria articular que el runner reproduce como acciones `JOINT_POSITION` y que pasa por el kernel de seguridad del sistema.

Es relevante porque unifica en un solo skill todos los robots que soporta OpenRAL (Franka Panda, UR5e, UR10e, ALOHA Agilex, SO-100/SO-101, Unitree G1, entre otros), lo que simplifica el despliegue de agentes roboticos multi-embodiment. El repositorio tiene 0 GB, no incluye pesos y declara `inference: false`: su valor esta en la logica de integracion, no en el aprendizaje automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (skill de planificacion basado en MoveIt 2 + OMPL; sin modelo aprendido) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (documentacion y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (repositorio de codigo, 0.0 GB) |

Parametros adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Tipo de skill | `ros_action`, rol `s1` |
| Integracion ROS | `moveit_msgs/MoveGroup` en `/move_action` |
| Planificador | OMPL (`pipeline_id: ompl`) |
| Modo | `plan_only: true` |
| IK | KDL o pick_ik |
| Runtime | PyTorch (declarado), dtype fp32 |
| VRAM minima | No disponible |
| Latencia declarada | 2000 ms |
| Acciones expuestas | `reach`, `look` |
| Embodiments soportados | aloha_agilex, droid_franka_robotiq, franka_panda, g1, makermods_metal, makermods_metal_station, openamrobot_v2, openarm_v2, panda_mobile, r1pro, rizon4, rizon_dual, so100_follower, so101_follower, ur10e, ur5e |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El skill es una capa de adaptacion sobre MoveIt 2 (distribucion Jazzy): `openral_rskill.moveit_goal.lower_moveit_goal` reduce el objetivo recibido en `goal_params_json` a un adaptador de articulaciones, pose o look-at sobre `ROSActionRskill`, dentro de un grupo de planificacion del modelo MoveIt del robot (`openral_home`, uno por efector final y uno por camara movil).

El launch de despliegue genera el modelo MoveIt a partir del manifiesto del robot (`openral_core.moveit_config`) y ejecuta `move_group` con OMPL, usando los voxels del kernel de seguridad como octomap a traves de `moveit_scene_node`. La cinematica inversa la resuelven KDL o pick_ik. El contrato observacion-accion es plan-only: `move_group` devuelve una trayectoria y el runner reproduce cada waypoint como accion `JOINT_POSITION` en `/openral/candidate_action`, donde el kernel de seguridad la valida. `Action.joint_names` indica las articulaciones que mueve el plan y el resto se mantiene; un estado inicial ligeramente fuera de limite se envia recortado (`clamped_start_state`).

## Capacidades

- Planificacion de movimiento libre de colisiones para brazos y camaras mediante MoveIt 2 y OMPL.
- Cuatro tipos de objetivo: `named_pose` (pose declarada en el manifiesto, como "home"), `pose` (posicion y orientacion RPY del efector final), `look_at` (apuntar una camara a un punto o direccion) y `joints` (valores articulares objetivo).
- Seleccion del efector final mediante el campo `arm` cuando el robot tiene varios.
- Soporte multi-robot: un unico skill cubre 16 embodiments distintos.
- Integracion con ROS 2 mediante la accion `MoveGroup` sobre `/move_action`.
- Uso del grid de voxels del kernel de seguridad (`/openral/world_voxels`) como octomap para evitar obstaculos.
- Validacion de seguridad de cada waypoint antes de la ejecucion.
- No incluye capacidades de vision, lenguaje, tool calling generico ni razonamiento: esas funciones corresponden al razonador que invoca el skill.

## Casos de uso

- Manipulacion industrial con UR5e o UR10e: el razonador envia un objetivo `pose` con la posicion y orientacion del efector final y el skill devuelve una trayectoria OMPL validada por el kernel de seguridad, apta para tareas de pick-and-place en linea.
- Investigacion con Franka Panda o Panda Mobile: reposicionar el brazo a una pose con nombre ("home") entre experimentos sin escribir codigo de planificacion especifico.
- Robots de bajo coste SO-100/SO-101: dotar a plataformas de seguidor economicas de planificacion libre de colisiones sin integrar MoveIt manualmente.
- Robots humanoides como Unitree G1 o R1 Pro: enviar objetivos articulares (`joints`) o poses de efector para gestos y alcances coordinados con el resto del stack.
- Camaras montadas en cadena cinematica: usar `look_at` para orientar una camara hacia un punto de interes o una direccion concreta, util en inspeccion o seguimiento visual.
- Agentes roboticos multi-embodiment: un mismo agente puede operar flotas heterogeneas (ALOHA, DROID, OpenArm, Rizon) porque el skill abstrae el modelo MoveIt generado por robot.
- Automatizacion de laboratorio con brazos colaborativos: mover el brazo a poses predefinidas de forma repetible y con validacion de colisiones antes de cada ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una latencia de 2000 ms y no aporta metricas de exito de planificacion, tiempo de planificacion ni tasas de colision.

## Requisitos de hardware

- VRAM: no aplica; el skill no ejecuta inferencia neuronal y declara `min_vram_gb: null`.
- CPU: el coste computacional recae en `move_group` (OMPL) y en la IK (KDL o pick_ik); se recomienda una CPU moderna con varios nucleos para planificacion en tiempo util.
- GPU: no es necesaria para el skill; el runtime declarado es PyTorch en fp32, pero no hay pesos que cargar.
- Cabe en cualquier equipo que ejecute ROS 2 Jazzy y MoveIt 2, incluidos ordenadores de a bordo y mini-PC.
- Despliegue: ROS 2 Jazzy, MoveIt 2, `move_group` con OMPL, `moveit_scene_node` y el runner de OpenRAL; no se mencionan vLLM, llama.cpp ni Ollama porque no aplican.
- Latencia: 2000 ms declarados en el manifiesto; el throughput depende del robot, del planificador y de la complejidad del entorno.

## Comparativa con modelos similares

| Skill / sistema | Enfoque | Robots soportados | Planificacion | Licencia | Pesos |
|---|---|---|---|---|---|
| rskill-moveit-multi-motion (OpenRAL) | Skill ROS 2 sobre MoveIt 2 + OMPL | 16 embodiments | OMPL, plan-only, IK KDL/pick_ik | Apache-2.0 | No aplica |
| MoveIt 2 (directo) | Framework de planificacion | Cualquiera con modelo SRDF | OMPL y otros | BSD-3-Clause | No aplica |
| OMPL (directo) | Libreria de planificacion | Independiente del robot | Multiples planificadores | BSD-3-Clause | No aplica |
| Otros rSkills de OpenRAL | Acciones especializadas del ecosistema | Variable | Segun skill | Apache-2.0 (segun etiqueta) | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no aprende; cualquier capacidad cognitiva debe aportarla el razonador que lo invoca.
- Modo plan-only: el skill devuelve trayectorias, no ejecuta el movimiento por si mismo; la ejecucion depende del runner y del kernel de seguridad.
- Depende de que el robot tenga un modelo MoveIt generado correctamente a partir del manifiesto; un modelo mal configurado produce planes invalidos.
- La planificacion OMPL puede fallar o tardar en entornos muy congestionados; no se documentan tasas de exito.
- Solo documentacion en ingles; no hay soporte declarado de otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero se apoya en MoveIt 2 y OMPL (BSD-3-Clause), cuyas condiciones deben respetarse.
- No hay datos publicados de sesgos, alucinacion ni robustez en produccion; al no ser un modelo generativo, esos riesgos no aplican del mismo modo, pero si la fiabilidad de la planificacion ante entornos dinamicos.
- El repositorio tiene 0 GB y 0 descargas: es un artefacto reciente (creado en diciembre de 2026) sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-moveit-multi-motion
- MoveIt 2: https://moveit.picknik.ai/
- OMPL: https://ompl.kavrakilab.org/
- Repositorio de OpenRAL: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo interactiva: no disponible en la informacion proporcionada
