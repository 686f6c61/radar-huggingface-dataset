# Siddarth09/Carry-Box

## Resumen

Carry-Box es una policy de aprendizaje por refuerzo (PPO, motion-tracking) para el robot humanoide Unitree G1 de 29 grados de libertad con manos de goma y sin pinza. La policy ejecuta una tarea de "bear hug" (abrazo de oso): levantar y transportar una caja de 0,336 × 0,336 × 0,340 m con masa entre 1,3 y 5,3 kg, aplicando presion con manos, antebrazos y torso. El entrenamiento se realizo en mjlab / MuJoCo Warp con la libreria RSL-RL 5.2.

El repositorio contiene el checkpoint `M3-train-005b` (iteracion 59.499) junto con una segunda skill de apertura de puerta de frigorifico en la carpeta `fridge/`. Se distribuye en ONNX (actor con normalizador de observaciones integrado) y PyTorch (`actor.pt`), con el layout de observaciones y el config resuelto del entrenamiento. Es relevante porque documenta de forma muy transparente el gap sim-to-sim entre los clips de entrenamiento (99,8 % de exito) y un sujeto held-out (8,0 %), lo que resulta representativo de las dificultades actuales del loco-manipulation en humanoides.

La policy es de tipo "teacher": requiere estado privilegiado de simulacion (posicion exacta de la caja) y una referencia de movimiento del dataset DiPLO anclada a la caja. No hay validacion en hardware y la skill subida solo transporta la caja, sin dejarla en el suelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP actor (175 → 1024 → 512 → 256 → 128 → 29, activacion ELU); critico asimetrico de 340 entradas durante el entrenamiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (policy de control continuo); observacion de 175 dimensiones, accion de 29 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye ONNX y PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de control robotico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, entrada `obs` [1, 175], salida [1, 29]) y PyTorch (`actor.pt`, `actor_state_dict` compatible con RSL-RL 5.2) |

## Arquitectura y entrenamiento

La policy es un MLP de tracking de movimiento entrenado con PPO en RSL-RL 5.2 sobre 4096 entornos paralelos, durante 59.500 iteraciones en ejecuciones consecutivas con warm-start, en una unica GPU RTX 5060 de portatil. La observacion de 175 dimensiones combina `command` (58, posiciones y velocidades articulares de referencia), `motion_anchor_ori_b` (6), `base_ang_vel` (3), `joint_pos` (29), `joint_vel` (29), `actions` (29), `projected_gravity` (3), `motion_box_pose_b` (9) y `box_pose_b` (9, privilegiada, estado exacto del simulador). La accion (29) se aplica como `q_target = default_joint_pos + action_scale * action` a 50 Hz sobre actuadores PD. El critico asimetrico dispone de 340 entradas, incluyendo fuerzas de contacto de brazos y torso.

El entrenamiento aplica dominio de randomizacion amplio: ganancias PD, armature, perdida de friccion y amortiguamiento; retardos de actuador de 0 a 30 ms; friccion de pies, brazos y caja; masa de la caja con curriculum hasta 1,3–5,3 kg; desplazamiento del centro de masas de la pelvis; y empujones de velocidad cada 1–3 s. El 30 % de los episodios arrancan a mitad del transporte con la caja ya en los brazos, y el resto antes del agarre, con la caja desplazada hasta ±0,15 m y rotada hasta ±25°. Un curriculum de robustez avanza con el exito: velocidad de reproduccion de la referencia de 0,5 a 1,25×, colocaciones de caja mas amplias y ruido gaussiano de 2 cm en la observacion de pose de la caja. Se penaliza la tasa de accion y la aceleracion articular. Los datos de movimiento proceden del dataset DiPLO (gated, licencia no declarada).

## Capacidades

- Control de cuerpo completo de locomocion y manipulacion en el Unitree G1 (29 DOF): levantar y transportar una caja mediante abrazo con manos, antebrazos y torso.
- Seguimiento de referencias de movimiento (joint positions y velocities) ancladas a la caja, con reproduccion de velocidad variable entre 0,5 y 1,25×.
- Robustez a empujones de velocidad, ruido en la observacion de pose de caja y variaciones de masa dentro del rango de entrenamiento.
- Ejecucion determinista de la accion media (`policy.onnx` omite la componente de ruido de la distribucion PPO).
- Skill adicional de apertura de puerta de frigorifico en la carpeta `fridge/` (366/500 en 8 de 11 clips held-out).
- No soporta tool calling, agentes, vision ni audio: es exclusivamente una policy motora, sin percepcion.

## Casos de uso

- Transporte de cajas en simulacion para investigacion sim-to-sim: la policy sirve de linea base de manipulacion con abrazo en MuJoCo Warp, evaluando metricas de tracking de referencia y exito de transporte sobre el dataset DiPLO.
- Destilacion de una policy student con percepcion: la model card indica que las policies student se destilaron en simulacion a partir de este tipo de teacher privilegiado, lo que es un uso directo del checkpoint.
- Evaluacion de robustez frente a ruido y retardo: permite reproducir las tablas publicadas (ruido de 1-10 cm, retardos de 20-200 ms, masas fuera de rango) como test estandarizado de controladores humanoides.
- Aprendizaje por refuerzo curricular: integra una receta documentada (curriculum de robustez y de masa) que puede reutilizarse para entrenar nuevas skills en otros humanoides con la misma libreria RSL-RL.
- Prototipado de control de cuerpo completo en setups de bajo coste: se entrena en una RTX 5060 de portatil, lo que lo hace asequible para validar pipelines de RL antes de escalar a clusters.
- Benchmark de estilos de agarre: el esquema abrazo frente a pinza en manos de goma sin gripper es un caso de comparacion concreto en tareas de manejo de objetos rigidos.
- Generacion de trayectorias de referencia: la policy expone un comando de movimiento anclado a la caja que puede servir para animar o validar retargeting de clips.

## Benchmarks y rendimiento

Resultados del checkpoint M3-train-005b en 500 episodios, fisica nominal, inicios previos al agarre, una sola semilla de entrenamiento. El exito es "carried" (caja seguida hasta el final del clip), sin comprobar que la caja se deposite.

| Condicion | Carried (IC Wilson 95 %) |
|---|---|
| Training clips | 499/500 = 99,8 % [98,9 %, 100,0 %] |
| Sujeto held-out (sub7) | 40/500 = 8,0 % [5,9 %, 10,7 %]; 133 fallos en lift, 324 en hold, 3 en carry/place |

Robustez sobre training clips (corrupcion solo en la observacion de pose de la caja, exito carry-only):

| Condicion | Exito |
|---|---|
| Ruido de posicion de caja 1 / 2 / 5 / 10 cm | 99,8 / 98,4 / 98,0 / 95,6 % |
| Retardo de pose de caja 20 / 60 / 100 / 200 ms | 97,8 / 97,2 / 69,0 / 33,0 % |
| Observacion de caja congelada / puesta a cero | 5,4 % / 0,0 % |
| Masa de caja 0,75–1,25 kg / 5,5–6,5 kg (fuera de entrenamiento) | 71,4 % / 99,6 % |

Checkpoints posteriores no subidos (referenciados en la model card):

| Checkpoint | Training clips: placed | Held-out: placed | Held-out: carried |
|---|---|---|---|
| M3-train-006 / 65.500 (retardo de pose) | 0/500 = 0,0 % | no evaluado | 81/500 = 16,2 % |
| M3-train-007b / 55.000 (reanudado, recompensa de dejar la caja) | 433/500 = 86,6 % | 18/500 = 3,6 % | 41/500 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; este es un modelo de control, no un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; por tamano de la MLP (175 → 1024 → 512 → 256 → 128 → 29) y el nodo ONNX de 0,0 GB de repositorio, la inferencia cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas para inferencia: RTX 4090, A100, H100 o tarjetas integradas; el repositorio no publica latencia medida.
- Cabe en GPU consumer: si, sin datos publicados de rendimiento; el entrenamiento completo se realizo en una RTX 5060 de portatil.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, onnxruntime-gpu) para `policy.onnx`; PyTorch con RSL-RL 5.2 para `actor.pt`; el entorno de evaluacion es MuJoCo Warp / mjlab.
- Latencia y throughput estimados: no disponibles; la policy genera acciones a 50 Hz segun el layout de io_layout.json.

## Comparativa con modelos similares

No disponible. La model card no cita modelos comparables del mismo tamano ni policies publicas de loco-manipulation equivalentes sobre el Unitree G1.

## Limitaciones y advertencias

- Todos los resultados son en simulacion: no hay validacion en hardware, y las policies y el planner usan estado privilegiado (poses de objetos y estados de articulaciones) no disponible en el robot sin percepcion.
- No hay percepcion: la policy consume `box_pose_b` con el estado exacto del simulador; sin ese dato (observacion congelada o a cero) el exito cae al 5,4 % o 0 %.
- El checkpoint subido solo transporta la caja; al final del clip sigue sujetandola y no la deposita. La comprobacion de deposito se anadio a la evaluacion el 2026-12-19 y no se ha ejecutado sobre este checkpoint.
- Gap severo sim-to-sim: 99,8 % en clips de entrenamiento frente a 8,0 % en el sujeto held-out sub7, cuyos clips tienen inicios y alturas de levantamiento distintos.
- Sensibilidad a retardo: el exito baja a 69,0 % con 100 ms y a 33,0 % con 200 ms de retardo en la observacion.
- La policy es de tipo teacher y depende de una referencia de movimiento DiPLO anclada a la caja; sin el clip de referencia no hay comportamiento.
- Incertidumbre estadistica: los recuentos varian aproximadamente ±5 episodios entre ejecuciones por no determinismo de la GPU; solo se ha usado una semilla de entrenamiento.
- Licencia no declarada en el repositorio. Los datos de entrenamiento proceden del dataset DiPLO, que es gated y cuya licencia no se especifica; el dataset y los ficheros derivados no se incluyen. Hay que aclarar las condiciones de uso comercial antes de cualquier despliegue.
- La segunda skill (apertura de puerta de frigorifico) tiene 366/500 de exito en 8 de 11 clips held-out y comparte las mismas limitaciones de estado privilegiado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existen casos de uso validados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Siddarth09/Carry-Box
- Codigo, setup de entrenamiento y desglose de recompensas: https://github.com/siddarth09/Loco-manip (carpeta `system1/skills/boxcarry`)
- Skill de puerta de frigorifico: https://huggingface.co/Siddarth09/Carry-Box/tree/main/fridge
- Dataset DiPLO: https://huggingface.co/datasets/Atarilab/diplo-dataset
