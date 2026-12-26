# YusJade/smolvla-stackcube-ee-delta-bimodal-a2

## Resumen

SmolVLA StackCube-v1 Experiment A2 Bimodal Arc+Yaw es un modelo de politica visuomotora (VLA, vision-language-action) de codigo abierto publicado por YusJade dentro del ecosistema LeRobot. Se trata de un fine-tuning de SmolVLA sobre el entorno de manipulacion robotica StackCube-v1 de ManiSkill, entrenado para predecir acciones de efector final en el espacio `pd_ee_delta_pose` (desplazamiento y rotacion del end-effector) a partir de observaciones multimodales (vision e informacion del estado).

El modelo no es un LLM generativo en sentido estricto, sino un checkpoint experimental de robótica con 450.046.176 parametros (~450 M) y pesos en safetensors, disenado como benchmark controlado de 20.000 pasos para comprobar si el Flow Matching en `pd_ee_delta_pose` sufre promediado de modos (mode averaging) o si realmente separa distribuciones de accion multimodales. Para ello, el dataset de entrenamiento impone una bimodalidad estricta y perfectamente balanceada 50/50 entre dos modos de agarre: un modo L (desvio perpendicular de +6 cm con yaw canonico) y un modo R (desvio de -6 cm con yaw ortogonal de +/-90 grados), cuya media cae justo sobre una linea recta de 0 cm y sobre la esquina del cubo.

Su relevancia es acotada pero tecnica: sirve como sonda de investigacion para arquitecturas VLA basadas en flow matching y como artefacto reproducible para desarrolladores que quieran evaluar politicas de manipulacion en simulacion antes de abordar experimentos con hardware real. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en flow matching (SmolVLA / LeRobot) con backbone multimodal y cabeza de acciones sobre `pd_ee_delta_pose` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 durante entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de accion robotica; no gestiona lenguaje natural como tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0.9 GB) |
| Libreria | LeRobot |
| Pipeline | robotics |
| Datasets de entrenamiento | YusJade/StackCube-v1_clean_s3001-4000_t2_n2000_ee_delta_bimodal_arc_yaw_11d (1.948 episodios emparejados, 241.067 frames) |

## Arquitectura y entrenamiento

El modelo sigue la familia SmolVLA dentro de LeRobot: una politica visuomotora que combina un backbone multimodal (vision + estado) con un receptor de acciones basado en flow matching, que genera trayectorias de accion de horizonte corto (`chunk_size=16`, `H=4`) mediante integracion de un campo de velocidades. La salida representa deltas de pose del efector final (`pd_ee_delta_pose`) en un espacio de 11 dimensiones, segun el nombre del dataset bimodal (arc, yaw y 11 dimensiones).

El entrenamiento se ejecuto durante 20.000 pasos sobre el dataset StackCube-v1 de ManiSkill, con configuracion BF16, batch efectivo de 32x2, `lr=1e-4` para el modelo y `vlm_lr=1e-5` para el backbone VLM, y EMA de 0.99. El dataset impone una bimodalidad exacta 50/50 entre dos estrategias de agarre (desvio de +6 cm con yaw canonico frente a -6 cm con yaw ortogonal +/-90 grados) cuyo promedio cae sobre una trayectoria que no resuelve la tarea. El mejor checkpoint declarado es `step_016000`. La innovacion tecnica principal es el diseno del benchmark como sonda de mode averaging: si el flujo aprende la media de ambos modos, el modelo fallara sistematicamente; si aprende a separarlos, la evaluacion por episodio debe mostrar exito en el agarre real.

## Capacidades

- Generacion de secuencias de accion robotica de corto horizonte (chunks de 16 subpasos) en el espacio de efector final (`pd_ee_delta_pose`), condicionadas por observaciones visuales y de estado.
- Manipulacion robótica en simulacion, especificamente en el entorno StackCube-v1 de ManiSkill (apilado de cubos).
- Modelado de distribuciones multimodales de accion mediante flow matching, con dos modos de agarre definidos explicitamente en el dataset.
- Inferencia en bucle cerrado en simulacion: el modelo produce acciones que se ejecutan en el entorno y las nuevas observaciones realimentan la siguiente prediccion.
- Integracion con el stack LeRobot para carga, evaluacion y despliegue de politicas.
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, razonamiento textual ni generacion de lenguaje natural, al tratarse de una politica de accion.

## Casos de uso

- Investigacion en flow matching para politicas VLA: evaluar si el campo de velocidades separa modos de accion o los promedia, replicando el benchmark A2 con el dataset bimodal publicado. Es el proposito original del checkpoint.
- Validacion de arquitecturas VLA antes de hardware real: ejecutar el modelo en ManiSkill para comprobar la viabilidad de una politica de 450 M parametros en una tarea de manipulacion acotada (apilado de cubos) antes de portarla a un brazo fisico.
- Generacion de baselines reproducibles: usar el checkpoint `step_016000` junto con la curva de evaluacion periodica (ID y OOD) como referencia en experimentos comparativos de politicas visuomotoras.
- Estudio de bimodalidad y mode averaging en robótica: el diseno 50/50 con yaw ortogonal permite analizar empiricamente como se comporta la cabeza de flow matching cuando la media de los modos es inviable.
- Prototipado docente: sirve como caso practico de entrenamiento de politicas con LeRobot y de evaluacion en bucle cerrado en un simulador open source (ManiSkill).
- Diagnostico de sensibilidad a condiciones OOD: el modelo incluye evaluacion ID y OOD en cada checkpoint intermedio, lo que permite analizar su degradacion bajo perturbaciones del entorno receptor.

## Benchmarks y rendimiento

El autor publica evaluacion en bucle cerrado (exito en episodios) periodica sobre dos pistas, ID (10 episodios) y OOD (20 episodios):

| Step | Track | Hits | Success Rate |
|---|---|---|---|
| step_002000 | ID | 0/10 | 0.0% |
| step_002000 | OOD | 2/20 | 10.0% |
| step_004000 | ID | 3/10 | 30.0% |
| step_004000 | OOD | 3/20 | 15.0% |
| step_006000 | ID | 4/10 | 40.0% |
| step_006000 | OOD | 4/20 | 20.0% |
| step_008000 | ID | 5/10 | 50.0% |
| step_008000 | OOD | 9/20 | 45.0% |
| step_010000 | ID | 5/10 | 50.0% |
| step_010000 | OOD | 9/20 | 45.0% |
| step_012000 | ID | 7/10 | 70.0% |
| step_012000 | OOD | 12/20 | 60.0% |
| step_014000 | ID | 3/10 | 30.0% |
| step_014000 | OOD | 12/20 | 60.0% |
| step_016000 | ID | 4/10 | 40.0% |
| step_016000 | OOD | 12/20 | 60.0% |
| step_018000 | ID | 6/10 | 60.0% |
| step_018000 | OOD | 8/20 | 40.0% |
| step_020000 | ID | 6/10 | 60.0% |
| step_020000 | OOD | 11/20 | 55.0% |

El mejor resultado en ID es 70.0% en `step_012000`; en OOD se alcanza 60.0% de forma sostenida entre `step_012000` y `step_016000`. El autor no publica resultados de la sonda `multimodal_probe_best/` ("pending or unavailable"), por lo que no se dispone de analisis cuantitativo del mode averaging.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M parametros en BF16, el peso ocupa algo menos de 1 GB; en la practica, sumando activaciones y batching en inferencia de robotics, se recomienda reservar al menos 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con >=8 GB, incluida una RTX 4090, A100 o H100; para inferencia de un solo entorno no es necesario hardware de centro de datos.
- Encaja en GPU de consumo: si, en tarjetas de gama media-alta (RTX 3060/4060 Ti de 8-12 GB o superiores); el cuello de botella real suele ser la GPU necesaria para renderizar ManiSkill en simulacion.
- Opciones de despliegue: pila LeRobot con PyTorch sobre CUDA; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM de texto). Para ejecucion en robot real se usaria LeRobot con el checkpoint y el entorno `pd_ee_delta_pose`.
- Latencia y throughput estimados: no disponibles; dependen del entorno de simulacion y de la cadencia de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YusJade/smolvla-stackcube-ee-delta-bimodal-a2 | 450 M | no disponible | 70.0% ID / 60.0% OOD (mejor) | Apache 2.0 | Hugging Face |
| SmolVLA base (LeRobot/Hugging Face) | no disponible en esta informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otras politicas VLA de manipulacion (SmolVLA/DP/ACT) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

La comparativa queda limitada al dataset publicado dentro de la familia SmolVLA; no se dispone de resultados comparables con otras politicas en la informacion proporcionada. El modelo se distingue de otros SmolVLA por su proposito de sonda experimental de bimodalidad, no por un rendimiento superior en tarea.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo en StackCube-v1 de ManiSkill en `pd_ee_delta_pose`; no generaliza a otras tareas, robots o encuadres sin reentrenamiento.
- Rendimiento moderado: el mejor resultado en ID es 70.0% y en OOD 60.0%, con caidas importantes en checkpoints intermedios (e.g., 30.0% en ID en `step_014000`); no es una politica de calidad de produccion.
- Sesgo hacia la tarea y dataset especificos: el 50/50 bimodal inducido artificialmente condiciona fuertemente las acciones; el modelo no aprende estrategias mas alla de los dos modos presentes.
- Riesgo de mode averaging: el propio checkpoint busca detectarlo; si el campo de velocidades colapsa a la media, la politica fallara de forma sistematica y no se detecta mediante metricas de validacion de perdida.
- Imperfecciones de evaluacion: solo 10 episodios ID y 20 OOD por checkpoint; el intervalo de confianza de los porcentajes es amplio (e.g., 7/10 versus 4/10 implican solapamiento estadistico significativo).
- Sin documentacion de idiomas, contexto textual, tool calling ni capacidades de agentes: no es adecuado como LLM y careceria de sentido usarlo en aplicaciones de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo de LeRobot y ManiSkill puede tener sus propias licencias y terminos (no verificados en esta informacion).
- Sin resultados de la sonda `multimodal_probe_best/`: la pregunta cientifica central del experimento no esta respondida en el repositorio.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de uso externo ni de soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YusJade/smolvla-stackcube-ee-delta-bimodal-a2
- Dataset de entrenamiento: https://huggingface.co/datasets/YusJade/StackCube-v1_clean_s3001-4000_t2_n2000_ee_delta_bimodal_arc_yaw_11d
- LeRobot (libreria de carga y evaluacion): https://github.com/huggingface/lerobot
- SmolVLA (familia base): https://huggingface.co/lerobot/smolvla_base
- ManiSkill (simulador y entorno StackCube-v1): https://maniskill.readthedocs.io/
- Informe del experimento: no disponible (la sonda `multimodal_probe_best/` figura como pendiente en la model card)
