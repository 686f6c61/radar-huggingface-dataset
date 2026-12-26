# YusJade/smolvla-stackcube-ee-delta-unimodal

## Resumen

SmolVLA StackCube-v1 Unimodal End-Effector Delta es un checkpoint de politica robotica obtenido al afinar `lerobot/smolvla_base` sobre la tarea `StackCube-v1` del simulador ManiSkill3. Lo publica el usuario YusJade en Hugging Face y esta pensado para control de un brazo robotico mediante deltas de pose del efector final (`pd_ee_delta_pose`, accion de 7 dimensiones) a partir de un estado continuo de 11 dimensiones con rotacion en representacion `ee_rot6d`.

El modelo parte de la arquitectura SmolVLA de LeRobot, que combina un VLM de aproximadamente 500 millones de parametros (`SmolVLM2-500M`) con un experto de acciones entrenado por flow matching. El checkpoint completo tiene 450.046.176 parametros y ocupa 1,0 GB en el repositorio, distribuido en `model.safetensors` junto con `config.json` y estadisticas de normalizacion. La relevancia es practica: demuestra que un VLM pequeno con un experto de acciones por flow matching puede resolver una tarea de manipulacion de precision en simulacion con una tasa de exito del 58 % en 50 semillas no vistas, frente al 4 % de una linea base en espacio articular.

El foco del experimento es el cambio de modalidad de control: pasar de espacio articular a deltas de pose del efector final y de estado unimodal. El autor reporta una mejora de 14,5 veces sobre la linea base articular, con una tasa de exito del 90 % en semillas de entrenamiento y del 65 % en un conjunto OOD de 20 semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA: VLM SmolVLM2-500M (texto + conector) con experto de acciones mediante flow matching |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (input de estado 11D con `ee_rot6d` y horizonte de accion `chunk_size=16`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `smolvla_norm_stats.json` |
| Libreria | lerobot |
| Pipeline | robotics |
| Modo de control | `pd_ee_delta_pose` (accion 7D), horizonte de ejecucion `H=4` |
| Dimension del estado | 11D continuo (`ee_rot6d`) |
| Dataset de entrenamiento | YusJade/StackCube-v1_clean_s3001-4000_n1000_ee_delta_11d (973 episodios, 108.787 frames) |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre `lerobot/smolvla_base`. La parte de percepcion y lenguaje es un SmolVLM2 de 500 millones de parametros; en el afinado se congelo el VLM de texto y conector, con `vlm_lr=1e-5`, mientras que el experto de acciones por flow matching se entrenó con `lr=1e-4`. La cabeza de accion genera trayectorias mediante flow matching con `chunk_size=16` y ejecuta solo los primeros `action_horizon_exec=4` pasos, lo que introduce re-planificacion cada 4 pasos.

El entrenamiento se realizo sobre el dataset `YusJade/StackCube-v1_clean_s3001-4000_n1000_ee_delta_11d`: 973 episodios limpios, 108.787 frames, con el giro en yaw del cubo plegado en 4 pliegues al intervalo [-45°, +45°] para reducir la variabilidad de orientacion. Se ejecutaron 20.000 pasos (11,77 epocas) con batch efectivo 64 (32 x 2), EMA de 0,99 y BF16. La perdida final reportada es `MA500 = 0,02644`, con minimo de 0,01438. No se menciona uso de RLHF ni DPO; el ajuste es de imitacion supervisada con objetivo de flow matching.

## Capacidades

- Generacion de acciones de manipulacion robotica en el espacio de deltas de pose del efector final (7D) condicionada por estado continuo 11D con `ee_rot6d`.
- Ejecucion de la tarea `StackCube-v1` de ManiSkill3: apilar un cubo sobre otro.
- Control con horizonte de accion corto (`chunk_size=16`, ejecucion de 4 pasos) que permite replanificacion frecuente.
- Integracion nativa con LeRobot mediante `SmolVLAPolicy.from_pretrained`.
- Entrada unimodal: solo estado del robot (no se reporta uso de imagen en esta variante, pese a que la base SmolVLA incluye componente visual).
- Capacidades de lenguaje, vision general, tool calling o agentes: no disponibles en este checkpoint, orientado exclusivamente a politica de control.

## Casos de uso

- Simulacion de referencia en investigacion: usar el checkpoint como linea base reproducible en ManiSkill3 `StackCube-v1` para comparar variantes de control (espacio articular frente a delta de efector final) con 50 semillas OOD.
- Evaluacion de politicas VLA pequenas: servir de punto de partida para medir el impacto de congelar el VLM y entrenar solo el experto de acciones por flow matching en tareas de precision.
- Desarrollo de politicas de apilado en entornos simulados: el modelo ejecuta la secuencia de aproximacion, agarre y colocacion con tolerancias de orientacion reducidas gracias al plegado de yaw.
- Generacion de datos sinteticos y evaluacion automatizada: el repositorio incluye videos por episodio y un resumen de evaluacion de 50 semillas que permiten auditar el comportamiento sin reejecutar la simulacion.
- Estudio de sim-to-real en manipulacion: la representacion de estado 11D con `ee_rot6d` y acciones delta de efector final es una interfaz habitual para transferir politicas a brazos reales, aunque no se reporta validacion en hardware.
- Comparacion de modalidades de control: el checkpoint sirve para contrastar la tasa de exito del 58 % en delta de efector final frente al 4 % de la linea base articular en el mismo conjunto OOD.
- Base para afinado en tareas de apilado con objetos distintos: al mantener la arquitectura SmolVLA y la licencia Apache 2.0, el checkpoint se puede reentrenar sobre otros datasets de LeRobot sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Benchmark | Split / semillas | Modo de control | Tasa de exito | Notas |
|---|---|---|---|---|
| Evaluacion periodica ID (`step_018000` / `step_020000`) | `train` (3001:3010, 10 semillas) | `pd_ee_delta_pose` (H=4) | 90,0 % / 80,0 % | Experto: media de 113,7 pasos |
| Evaluacion periodica OOD (`step_020000`) | `eval` (2001:2020, 20 semillas no vistas) | `pd_ee_delta_pose` (H=4) | 65,0 % (13/20) | Linea base articular: 10,0 % |
| Gate formal OOD de 50 semillas (`step_020000`) | `eval` (2001:2050, 50 semillas no vistas) | `pd_ee_delta_pose` (H=4) | 58,0 % (29/50) | IC de Wilson al 95 %: [44,2 %, 70,6 %]; media de 118,1 pasos; 14,5 veces sobre el 4,0 % (2/50) de la linea base articular |

Perdida final: `MA500 = 0,02644` (minimo `0,01438`). No hay datos de benchmarks de lenguaje o vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Por el numero de parametros (450 M) y el formato BF16, la inferencia en precision completa requiere del orden de 1 GB de pesos mas el estado de inferencia; no se publican mediciones.
- GPU recomendadas: no especificadas. Por tamano del modelo, una GPU de consumo actual puede alojarlo, aunque no hay datos de latencia en el repositorio.
- Cabe en GPU de consumo: si, segun el tamano de 450 M de parametros; no se documenta que modelos concretos se han probado.
- Opciones de despliegue: LeRobot (`SmolVLAPolicy.from_pretrained`), con evaluacion en ManiSkill3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion reporta longitud de episodio (media de 118,1 pasos en OOD), no tiempo por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA StackCube-v1 ee-delta (este checkpoint) | 450.046.176 | No disponible; `chunk_size=16`, ejecucion H=4 | 58,0 % en 50 semillas OOD; 90,0 % ID | Apache 2.0 | Hugging Face, libreria LeRobot |
| `lerobot/smolvla_base` | ~450 M (base de este checkpoint) | No disponible | No reportado en esta informacion | Apache 2.0 | Hugging Face, LeRobot |
| Linea base en espacio articular (`StackCube-v1`) | No disponible | No disponible | 4,0 % (2/50) en el mismo gate OOD | No disponible | Evaluacion interna del autor |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en el simulador ManiSkill3; no hay validacion en robot real ni evaluacion sim-to-real.
- La tasa de exito en OOD se situa en el 58,0 % con un intervalo de confianza amplio ([44,2 %, 70,6 %]), insuficiente para uso autonomo en produccion.
- Variabilidad entre checkpoints: la tasa ID cae del 90,0 % al 80,0 % entre `step_018000` y `step_020000`.
- Entrada unimodal: la variante se entrena solo con estado del robot; no se documenta el uso de imagen, lo que limita su aplicacion a tareas donde el estado sea suficiente.
- El dataset reduce la orientacion del cubo a un rango de yaw de [-45°, +45°] con 4 pliegues; orientaciones fuera de ese rango no estan cubiertas por el entrenamiento.
- Modelo de un solo autor, sin publicacion revisada, con 0 descargas y 0 likes en el momento de la consulta: la reproducibilidad depende de los artefactos incluidos en el repositorio.
- Licencia Apache 2.0: no hay restricciones de uso comercial, pero se debe conservar la atribucion y el aviso de licencia.
- Riesgo de alucinacion en el sentido de acciones fuera de distribucion: al ser una politica de imitacion, puede generar trayectorias plausibles pero incorrectas sin senal de incertidumbre.
- No se proporcionan medidas de seguridad fisica, fuerzas de agarre ni limites de juntas, imprescindibles antes de cualquier despliegue en hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YusJade/smolvla-stackcube-ee-delta-unimodal
- Dataset de entrenamiento: https://huggingface.co/datasets/YusJade/StackCube-v1_clean_s3001-4000_n1000_ee_delta_11d
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
