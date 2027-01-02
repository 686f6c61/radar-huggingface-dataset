# team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep-smolvla_fft_600k-steps37500-decay37500

## Resumen
`team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep-smolvla_fft_600k-steps37500-decay37500` es un modelo de politica vision-lenguaje-accion (VLA) basado en SmolVLA, desarrollado por el equipo `team-sobits` y fine-tuneado desde `lerobot/smolvla_base` mediante la libreria LeRobot. Resuelve el problema de control roboto de manipulacion movil: a partir de dos camaras (cabeza y mano izquierda) y de un vector de estado de 20 dimensiones, predice un vector de accion de 20 dimensiones a 10 FPS.

El modelo esta especializado en una unica tarea de imitacion: "Throw the plastic bottle into the trash bin". Se ha entrenado con 200 episodios y 42.390 fotogramas reales recogidos a 10 FPS, y se distribuye con licencia Apache 2.0 en formato safetensors dentro de un repositorio de 9,5 GB. Su relevancia practica radica en que demuestra el flujo completo de LeRobot (captura de datos, fine-tuning con optimizer AdamW y despliegue con `lerobot-rollout`) sobre un manipulador movil real con dos camaras.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la documentacion proporcionada; el alcance del recuento de parametros del Hub aparece sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion, derivada de `lerobot/smolvla_base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot (version 0.6.1) |
| Tipo de robot | `mobile_manipulator` |
| Camaras | `head_camera`, `hand_left_camera` |
| Entrada `observation.state` | STATE, forma `(20,)` |
| Entrada `observation.images.head_camera` | VISUAL, forma `(3, 480, 640)` |
| Entrada `observation.images.hand_left_camera` | VISUAL, forma `(3, 480, 640)` |
| Salida `action` | ACTION, forma `(20,)` |
| Frecuencia del dataset | 10 FPS |
| Tamano del repo | 9,5 GB |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura SmolVLA descrita en el articulo arXiv:2506.01844, un modelo VLA compacto y eficiente pensado para ejecutarse en hardware de consumo. La politica consume dos imagenes RGB de 480x640 (camara de cabeza y camara de mano izquierda) junto a un vector de estado de 20 valores, y emite un vector de accion de 20 valores. El modelo base `lerobot/smolvla_base` se ha fine-tuneado con la libreria LeRobot 0.6.1 (fine-tuning completo, segun la nomenclatura `fft` del identificador).

El entrenamiento se realizo durante 37.500 pasos con batch size de 16, optimizer AdamW, learning rate de 0,0001 y semilla 1000. El dataset de partida, `team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep`, contiene 200 episodios y 42.390 fotogramas recogidos a 10 FPS para la tarea "Throw the plastic bottle into the trash bin". No se han publicado datos sobre composicion del dataset, numero total de tokens ni uso de RLHF o DPO.

## Capacidades
- Prediccion de acciones de control para un manipulador movil a partir de observaciones visuales y de estado.
- Politica de imitacion especializada en una tarea concreta: lanzar una botella de plastico a una papelera.
- Entrada multimodal: dos camaras RGB (`head_camera` y `hand_left_camera`) con resolucion 480x640 mas `observation.state` de 20 dimensiones.
- Salida de acciones continuas de 20 dimensiones compatible con el robot `mobile_manipulator` de LeRobot.
- Integracion con el registro y la infraestructura de LeRobot (`lerobot-rollout`, `lerobot-train`).
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes multi-paso, capacidades multilingues, modo de razonamiento, vision generica ni audio.

## Casos de uso
- Seleccion de objetos y deposito en contenedor: el modelo ejecuta la tarea "Throw the plastic bottle into the trash bin" usando las camaras de cabeza y mano izquierda, adecuado por estar fine-tuneado sobre 200 episodios reales de esa tarea exacta.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible para comparar metodos de fine-tuning con LeRobot a 10 FPS y 37.500 pasos.
- Prototipado de politicas VLA con dos camaras: la entrada 480x640 por camara permite evaluar el efecto de la disposicion de sensores en tareas de manipulacion movil.
- Automatizacion de recogida de residuos en entornos domesticos o de laboratorio: recoge y deposita botellas de plastico en una papelera con un robot movil equipado con dos camaras.
- Evaluacion de despliegue en hardware de consumo: SmolVLA se describe como desplegable en hardware de gama de consumo, lo que permite probar el modelo en estaciones de trabajo con GPU domestica.
- Generacion de datos y ciclos de mejora: el modelo se puede ejecutar con `lerobot-rollout --strategy.type=base` durante una duracion definida e integrarse en ciclos de evaluacion y reentrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han aportado resultados de evaluacion en robot real para esta politica (no hay tabla de trials, exitos ni tasa de exito).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se indican parametros ni cuantizaciones; el repo ocupa 9,5 GB en safetensors).
- GPU recomendadas: no disponible; la model card solo afirma que SmolVLA puede desplegarse en hardware de gama de consumo.
- Compatibilidad con GPU de consumo: no disponible de forma concreta.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` sobre el robot `mobile_manipulator`; entrenamiento con `lerobot-train --policy.device=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La frecuencia del dataset de entrenamiento es de 10 FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`team-sobits/...smolvla_fft...`) | Politica VLA fine-tuneada | no disponible | no disponible | apache-2.0 | Hub de Hugging Face, lerobot |
| `lerobot/smolvla_base` | Politica VLA base | no disponible | no disponible | no disponible en la informacion | Hub de Hugging Face, lerobot |
| Otras politicas de LeRobot | Politicas de imitacion | no disponible | no disponible | no disponible | Hub de Hugging Face, lerobot |

No se dispone de datos de rendimiento, parametros ni contexto de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Especializacion extrema: el modelo esta entrenado unicamente para "Throw the plastic bottle into the trash bin"; no se espera que generalice a otras tareas, objetos o entornos.
- Ausencia de evaluacion: no hay tasa de exito publicada en robot real (trials/successes), por lo que no se puede acreditar su fiabilidad en produccion.
- Dependencia de configuracion: los nombres de camara deben coincidir con `head_camera` y `hand_left_camera`, y la resolucion esperada es 480x640; cambios de montaje o calibracion pueden degradar el comportamiento.
- Sensibilidad al dominio: el dataset es "real" con 200 episodios y 42.390 fotogramas, pero no se documentan variaciones de iluminacion, posiciones de objetos ni distractores.
- Idiomas: no disponibles; el unico texto asociado es la instruccion de tarea en ingles.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si existe riesgo de acciones erroneas sin senal de confianza documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el modelo base y el dataset pueden tener condiciones propias que deben verificarse.
- Alcance de parametros sin verificar: no debe inferirse VRAM ni tamano de pesos a partir del recuento del Hub.
- Repositorio de gran tamano (9,5 GB): requiere espacio de disco y ancho de banda considerables para su descarga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep-smolvla_fft_600k-steps37500-decay37500
- Dataset: https://huggingface.co/datasets/team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_real-pnp_tea_trash_big_merged-abs-200ep
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
