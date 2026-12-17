# OpenRAL/rskill-nav2-mobile_base-navigate_to_pose

## Resumen

`rskill-nav2-mobile_base-navigate_to_pose` es un paquete de integración (rSkill) publicado por OpenRAL que envuelve la acción `nav2_msgs/action/NavigateToPose` del stack de navegación Nav2 de ROS 2 como una habilidad ejecutable dentro del marco OpenRAL. No contiene pesos ni modelo neuronal: es un manifiesto y un adaptador (`ROSActionRskill`) que permite al Reasoner de OpenRAL despachar navegación de base móvil por la misma ruta `ExecuteRskill` que usan las habilidades VLA.

El paquete resuelve la interoperabilidad entre un agente de razonamiento y la pila de navegación estándar de ROS 2: acepta un `geometry_msgs/PoseStamped` en coordenadas absolutas (`map`) o relativas (`base_link`), delega en Nav2 la planificación y el control, y devuelve el resultado de la acción con el código de error y el resumen de ejecución. Funciona en modo "solo resultado": Nav2 publica `/cmd_vel` directamente y el puente de base móvil del HAL aplica esos comandos, sin pasar por el kernel de seguridad de OpenRAL.

Es relevante porque demuestra un patrón de composición modular en robótica: habilidades clásicas de ROS 2 (navegación, manipulación) y habilidades basadas en modelos (VLA) exponen la misma interfaz de despacho al razonador. La licencia es Apache-2.0, el pipeline declarado es `robotics` y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; adaptador `ROSActionRskill` sobre la acción ROS 2 `nav2_msgs/action/NavigateToPose` |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no contiene pesos; dtype declarado: fp32) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: el artefacto empaquetado es un manifiesto rSkill + README, sin pesos |

Datos adicionales declarados en el manifiesto:

| Campo | Valor |
|---|---|
| Acciones | `navigate` |
| Objetos | ninguno |
| Escenas | `indoor` |
| Embodiment | `mobile_base` (cualquier robot con base planar) |
| Runtime | pytorch (declarado) |
| Latencia declarada | 60000.0 ms |
| VRAM mínima | no disponible (null) |
| Kind | `ros_action` |
| Rol | `s1` |
| Inferencia | `false` |

## Arquitectura y entrenamiento

No hay entrenamiento: el paquete envuelve la pila Nav2 existente. El adaptador `ROSActionRskill` es un shim fino sobre un `ActionClient` de ROS 2. En `_configure_impl` importa de forma perezosa `nav2_msgs.action.NavigateToPose`, abre un `ActionClient` en `/navigate_to_pose` usando el nodo proporcionado por `RskillRunnerNode` y parsea una sola vez `ros_integration.default_goal_json`.

En la primera llamada a `_step_impl(world_state)` envía el objetivo, sondea los futuros de aceptación y resultado mientras el nodo anfitrión hace spin de rclpy, y como `result_trajectory_field` es `null`, lanza `ROSRskillGoalSatisfied` en caso de éxito. El runner captura esa excepción y cierra el objetivo `ExecuteRskill` con `success=True`, reenviando el resumen de finalización (estado terminal, `error_code`/`error_msg` de Nav2 y la pose y frame enviados) como `Result.outcome_summary`.

El objetivo por defecto es la pose identidad en `base_link`, de modo que un despacho sin parámetros es un no-op. El Reasoner rellena `goal_params_schema` y lo envía como `goal_params_json`, que el adaptador fusiona en profundidad sobre el objetivo por defecto. Con `completes_task_on_success: true`, un resultado SUCCEEDED de Nav2 (dentro de `xy_goal_tolerance` y `yaw_goal_tolerance`) cierra la tarea activa del razonador; para pasos intermedios se envía con `final_step: false`. La procedencia upstream es `nav2_msgs/action/NavigateToPose` y la librería planificadora Nav2, ambas Apache-2.0; el costmap y el árbol de comportamiento son los subsistemas propios de Nav2.

## Capacidades

- Navegación de base móvil a una pose objetivo mediante la acción `NavigateToPose` de Nav2.
- Objetivos absolutos en coordenadas de mundo con `pose.header.frame_id: "map"` (por ejemplo, ir a (3.5, 2.1)).
- Objetivos relativos a la pose actual con `pose.header.frame_id: "base_link"`, útiles para giros, avance y marcha atrás; Nav2 transforma vía tf2 al aceptar el objetivo, sin que el LLM tenga que componer cuaterniones contra la pose en vivo.
- Modo solo resultado: Nav2 publica `/cmd_vel` directamente y la evitación de colisiones depende de su costmap y su árbol de comportamiento.
- Integración con el bucle de razonamiento de OpenRAL: despacho por `ExecuteRskill`, relleno de `goal_params_schema` y recepción de `Result.outcome_summary`.
- Gestión de tareas multi-paso: `completes_task_on_success` permite cerrar la tarea en el éxito o marcar el paso como no final (`final_step: false`) para encadenar acciones posteriores.
- Sin soporte de tool calling genérico, agentes de texto, visión, audio ni capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Navegación autónoma indoor en robots con base planar: el Reasoner emite un objetivo en `map` y Nav2 planifica y ejecuta el desplazamiento; el adaptador devuelve estado terminal y códigos de error para que el agente decida si reintentar o replanificar.
- Giros y maniobras cortas relativas: usar `base_link` para "gira 90 grados" o "retrocede 0.5 m" evita que el LLM tenga que calcular la pose global y componer cuaterniones, ya que tf2 resuelve la transformación al aceptar el objetivo.
- Encadenamiento de tareas compuestas: en una misión como "ve a la cocina y coge la taza", el paso de navegación se despacha con `final_step: false` y la tarea permanece activa para la habilidad de manipulación posterior.
- Integración de habilidades clásicas y VLA bajo una única interfaz: el mismo camino `ExecuteRskill` sirve para habilidades neuronales y para acciones ROS 2, lo que simplifica el orquestador del agente.
- Validación en simulación tipo RoboCasa: el paquete incluye una grabación de episodio exitoso de navegación en RoboCasa, útil como referencia de integración y para pruebas de regresión del pipeline.
- Supervisión de flotas o robots de servicio en interiores: al exponer el resultado con `error_code`/`error_msg` de Nav2, un sistema de monitorización puede registrar fallos de planificación, objetivos inalcanzables o timeouts de la acción.
- Prototipado rápido de agentes robóticos: al no requerir entrenamiento ni pesos, se puede desplegar sobre cualquier robot con Nav2 operativo y un puente de base móvil en el HAL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento declarado en el manifiesto es una latencia de 60000.0 ms, que corresponde al timeout o latencia esperada de la acción de navegación, no a una medida de inferencia.

## Requisitos de hardware

- VRAM: no aplica; el paquete no contiene pesos ni ejecuta inferencia neuronal (`inference: false`, `min_vram_gb: null`).
- GPU: no se requiere GPU para el adaptador; el cómputo lo realizan los nodos de Nav2 en CPU (planificación, costmap, controlador).
- Cabe en cualquier equipo capaz de ejecutar ROS 2 y Nav2, incluidos robots embebidos con CPU de gama media; no hay requisito de GPU consumer.
- Despliegue: se integra en el runtime de OpenRAL (`RskillRunnerNode` con rclpy) y requiere un servidor de acción `/navigate_to_pose` de Nav2 activo, además del puente `MobileBaseBridge` del HAL para aplicar `/cmd_vel`.
- Latencia y throughput: el manifiesto declara `latency_ms: 60000.0`; no se proporcionan medidas de throughput. La latencia real dependerá de la distancia, el mapa y la configuración de Nav2.

## Comparativa con modelos similares

| Aspecto | rskill-nav2-mobile_base-navigate_to_pose | rskill-moveit (habilidad hermana de OpenRAL) | Habilidad VLA de OpenRAL (referenciada en la documentación) |
|---|---|---|---|
| Tipo | Adaptador de acción ROS 2 (`ros_action`) | Adaptador de acción ROS 2 para manipulación | Habilidad neuronal basada en modelo VLA |
| Pesos | Ninguno | Ninguno | Sí (no se detallan) |
| Modo de ejecución | Solo resultado; Nav2 publica `/cmd_vel` | Replay de trayectoria articular waypoint a waypoint (`result_trajectory_field` definido) | Publica `ActionChunk` en `/openral/candidate_action` |
| Paso por el kernel de seguridad de OpenRAL | No | No (misma ruta de resultado) | Sí |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Contexto / parámetros | No aplica | No aplica | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Implicación de seguridad: al no publicarse ningún `ActionChunk` en `/openral/candidate_action`, el supervisor de seguridad de OpenRAL no ve los comandos de velocidad de Nav2; ni el kernel en C++ ni el nodo supervisor en Python están en esa ruta. El `MobileBaseBridge` del HAL mapea cada mensaje `/cmd_vel` a una acción `BODY_TWIST` y la aplica directamente.
- Los límites de velocidad de `BODY_TWIST` del kernel solo se aplican a chunks que llegan por `/openral/candidate_action` y únicamente si `robot.yaml` define `max_base_linear_speed_m_s` y `max_base_angular_speed_rad_s`; ambos son ilimitados por defecto.
- La evitación de colisiones depende por completo del costmap y del árbol de comportamiento de Nav2, y del `velocity_smoother` de Nav2 para limitar la velocidad.
- El paquete no incluye pesos ni modelo; no puede ejecutarse sin un stack Nav2 operativo, un mapa y los topics de sensores (láser, odometría, cámara) que Nav2 consume por su cuenta.
- `world_state.joint_state` se ignora: no hay realimentación articular en el contrato de observación.
- Ámbito restringido a escenas indoor y a robots con base planar; no cubre manipulación, percepción ni navegación outdoor.
- Idioma declarado únicamente inglés.
- El objetivo por defecto es la pose identidad en `base_link`, por lo que un despacho sin parámetros no produce movimiento; conviene validar siempre `goal_params_json`.
- Sin datos publicados de benchmarks, descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que limita la evidencia de uso en producción.
- Uso comercial permitido por la licencia Apache-2.0, con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-nav2-mobile_base-navigate_to_pose
- Acción upstream `NavigateToPose`: https://github.com/ros-navigation/navigation2/blob/main/nav2_msgs/action/NavigateToPose.action
- Documentación de Nav2: https://docs.nav2.org/
- Catálogo de rSkills de OpenRAL: https://openral.com/rskills
- Vídeo de episodio exitoso en RoboCasa: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/deployment/robocasa-navigation_ros2-nav_success/full.mp4
