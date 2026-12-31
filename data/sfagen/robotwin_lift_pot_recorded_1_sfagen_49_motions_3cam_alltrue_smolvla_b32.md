# SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_motions_3cam_alltrue_smolvla_b32

## Resumen

SmolVLA es un modelo vision-lenguaje-accion (VLA) compacto orientado a robótica, desarrollado por Hugging Face dentro del ecosistema LeRobot y publicado junto al paper arXiv:2506.01844. Convierte observaciones multimodales (imágenes de cámara y estado de las articulaciones) en comandos de accion continua de bajo nivel, lo que permite controlar brazos robóticos mediante imitacion sin disenar controladores especificos.

Esta ficha concreta corresponde a un fine-tuning de `lerobot/smolvla_base` realizado por el usuario SFAgen sobre el dataset `robotwin_lift_pot_recorded_1_sfagen_49_motions_3cam_alltrue`. El modelo aprende una unica tarea: levantar una olla redonda de cocina con asas usando dos brazos, a partir de 50 episodios y 6231 fotogramas grabados a 30 FPS con tres camaras (alta, muneca izquierda y muneca derecha). La entrada es un vector de estado de 6 dimensiones mas tres imagenes de 3x256x256, y la salida es un vector de accion de 14 dimensiones.

Su relevancia practica reside en que SmolVLA esta disenado para ejecutarse en hardware de consumo, lo que reduce la barrera de entrada para laboratorios y desarrolladores que quieren reproducir politicas de manipulacion bimanual. El modelo pesa aproximadamente 450 millones de parametros y se distribuye bajo licencia Apache 2.0 con formato safetensors y libreria LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta de SmolVLA, base transformer multimodal |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors de precision completa) |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.9 GB |
| Libreria | lerobot (v0.6.2) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | arm (brazo, configuracion bimanual) |
| Camaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada | observation.state (6,), 3 imagenes (3, 256, 256) |
| Salida | action (14,) |

## Arquitectura y entrenamiento

SmolVLA es una politica vision-lenguaje-accion que combina un codificador visual, un modelo de lenguaje compacto como columna vertebral de razonamiento y un modulo generador de acciones que produce comandos continuos a partir de las representaciones fusionadas. La variante entrenada aqui recibe tres vistas de camara de 256x256 píxeles y un vector de estado articular de 6 dimensiones, y devuelve 14 valores de accion, coherentes con un control bimanual (dos brazos de 7 grados de libertad cada uno, presumiblemente).

El fine-tuning se ha realizado en LeRobot 0.6.2 con 20.000 pasos, tamano de lote 32, optimizador AdamW y tasa de aprendizaje 0,0001, fijando semilla 1000. El dataset consta de 50 episodios, 6231 fotogramas a 30 FPS, dedicados exclusivamente a la tarea "Raise the round kitchenpot with handles using both arms". No se documenta en la informacion disponible si hubo RLHF, DPO ni que volumen de datos preentrenamiento uso el modelo base.

## Capacidades

- Generacion de acciones roboticas continuas: convierte observaciones visuales y estado articular en un vector de 14 acciones.
- Manipulacion bimanual: la dimension de la salida (14,) y el uso de camaras en ambas munecas indican coordinacion de dos brazos para levantar un objeto con asas.
- Percepcion multimodal: procesa tres flujos visuales simultaneos ademas del estado de las articulaciones.
- Ejecucion condicionada por tarea: acepta un prompt textual de tarea ("Raise the round kitchenpot with handles using both arms") mediante `lerobot-rollout`.
- Aprendizaje por imitacion: el modelo ha sido entrenado sobre demostraciones humanas o de simulacion registradas en el dataset.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multiturno, modo thinking, vision generativa ni capacidades multilingues generales.

## Casos de uso

- Manipulacion bimanual de objetos con asas: el modelo puede ejecutarse en un brazo dual equipado con camara cenital y dos camaras de muneca para levantar una olla redonda; su salida de 14 dimensiones encaja con 7 grados de libertad por brazo.
- Investigacion en aprendizado por imitacion: permite reproducir experimentos de SmolVLA con un dataset de 50 episodios y 6231 fotogramas como referencia para comparar tecnicas de fine-tuning.
- Prototipado en simulacion robotica: el escenario "robotwin_lift_pot" sugiere despliegue en simuladores tipo RoboTwin para validar politicas antes de transferirlas a hardware real.
- Laboratorios con presupuesto limitado de GPU: el modelo, con 450 millones de parametros, puede ejecutarse en GPU de consumo, lo que hace viable montar bancos de pruebas de politicas VLA sin clústeres.
- Formacion y docencia: sirve para ensenar el flujo completo de LeRobot (grabacion, entrenamiento, rollout) con un caso real de tarea unica.
- Evaluacion comparativa de arquitecturas VLA compactas: al estar bajo Apache 2.0 y en safetensors, se puede integrar en estudios comparativos frente a otras politicas de manipulacion.
- Reentrenamiento sobre nuevos objetos: la configuracion de entrenamiento (20.000 pasos, batch 32, LR 0,0001) es reutilizable para fine-tunear el modelo base sobre otras tareas de "levantar objeto".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han reportado resultados de evaluacion para esta politica. El paper de SmolVLA (arXiv:2506.01844) contiene resultados experimentales del modelo base, no de este fine-tuning.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 450 millones de parametros en safetensors (0,9 GB en el repo), la inferencia en precision completa requiere del orden de 2 a 4 GB de VRAM considerando pesos y buffers de vision.
- GPU recomendadas: no disponible en la documentacion; por tamano, caben en GPU de consumo como RTX 3090, RTX 4090 o inferiores con suficiente VRAM.
- Cabe en GPU de consumo: si, segun la documentacion de SmolVLA, que afirma que puede desplegarse en hardware de consumo.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) y `lerobot-train` para reentrenamiento; no se documentan integraciones con vLLM, llama.cpp ni TGI, que no son aplicables a un modelo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA fine-tuned) | 450 M | no disponible | Levantar olla bimanual (tarea unica) | Apache 2.0 | Hub de Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista base para fine-tuning | no disponible | Hub de Hugging Face |
| Otras politicas VLA (p. ej. OpenVLA, pi0) | no disponible en la informacion | no disponible | Manipulacion robotica general | no disponible en la informacion | no disponible en la informacion |

No se ha proporcionado informacion de otros modelos comparables en el material disponible; la comparativa detallada con alternativas queda por tanto limitada a la referencia al modelo base.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para la tarea "Raise the round kitchenpot with handles using both arms"; fuera de ese cometido no hay garantias de comportamiento.
- Dataset reducido: 50 episodios y 6231 fotogramas son una base muy pequena, lo que aumenta el riesgo de sobreajuste a posiciones, iluminacion y condiciones de la simulacion o del montaje original.
- Cero evaluaciones publicadas: no hay tasa de exito reportada, por lo que no puede asumirse fiabilidad en produccion.
- Dependencia de configuracion exacta: las claves de observacion (observation.state, observation.images.camera1/2/3) y la resolucion 256x256 deben coincidir con las de entrenamiento; cualquier desviacion invalida la politica.
- Posible discrepancia de nombres de camara: la model card menciona cam_high, cam_left_wrist y cam_right_wrist, mientras que la tabla de entradas usa camera1, camera2 y camera3; conviene verificar el mapeo antes de desplegar.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero exige conservar avisos de copyright y licencia.
- Sin informacion sobre sesgos, alucinaciones en el sentido linguistico ni comportamiento multilingue, ya que el modelo no es un generador de texto general.
- No se documenta soporte de tool calling, agentes ni razonamiento multiturno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_motions_3cam_alltrue_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_motions_3cam_alltrue
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_motions_3cam_alltrue
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
