# Tron-Hayato/smolvla-policy

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots reales mediante aprendizaje por imitacion. Esta ficha concreta, `Tron-Hayato/smolvla-policy`, es un fine-tuning del checkpoint base `lerobot/smolvla_base` sobre un dataset propio de demostraciones con un robot SO-100 (tipo `so_follower`), orientado a una unica tarea: agarrar un objeto. El modelo consume el estado articular de 6 dimensiones y tres imagenes de camara de 256x256, y produce un vector de accion de 6 dimensiones.

La relevancia de SmolVLA radica en que demuestra que un VLA de ~450 millones de parametros puede ejecutarse en hardware de consumo, algo impensable en modelos VLA de mayor escala como OpenVLA o pi0. Este fine-tuning particular es un ejemplo de politica de robot de bajo coste: 64 episodios, 28.800 frames a 30 FPS y 20.000 pasos de entrenamiento con batch de 8.

Conviene subrayar que no es un modelo de lenguaje general: no genera texto libre ni responde preguntas. Es una politica de control que mapea observaciones multimodales a acciones motoras, y su utilidad esta acotada al robot, camaras y tarea con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), transformer con encoder visual y decoder de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de control, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas verificadas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA combina un encoder visual y un modelo de lenguaje compacto con un cabezal de acciones, siguiendo el paradigma VLA descrito en el paper arXiv:2506.01844. El modelo recibe tres imagenes de 256x256 (camaras `front` y `wrist`, mas una tercera entrada visual) junto con el estado del robot de 6 dimensiones, y emite acciones de 6 dimensiones. El diseno prioriza la eficiencia computacional para permitir inferencia en hardware de consumo, a diferencia de VLA de mayor tamano.

El fine-tuning se realizo sobre el dataset `Tron-Hayato/record-act-merged`, con 64 episodios, 28.800 frames a 30 FPS y una unica instruccion de tarea ("Grab the object"). La configuracion de entrenamiento fue de 20.000 pasos, batch de 8, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.1. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de aprendizaje por imitacion supervisado sobre demostraciones.

## Capacidades

- Control robotico de extremo a extremo: mapea observaciones (estado de 6 articulaciones + 3 camaras) a comandos de accion de 6 dimensiones.
- Aprendizaje por imitacion: ejecuta la tarea "Grab the object" replicando las demostraciones del dataset de entrenamiento.
- Percepcion visual multi-camara: procesa simultaneamente imagenes de camara frontal y de muneca a 256x256.
- Despliegue en hardware de consumo: segun la model card, el modelo base SmolVLA esta pensado para ejecutarse en equipos asequibles.
- Integracion con LeRobot: compatible con `lerobot-rollout` y `lerobot-train` para ejecucion y reentrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto libre.
- Capacidades multilingues: no disponibles; el modelo no esta orientado a tareas linguisticas.

## Casos de uso

- Manipulacion robotica de pick-and-place: el modelo ejecuta la tarea de agarre para la que fue entrenado sobre un SO-100, usando las camaras frontal y de muneca para localizar el objeto.
- Prototipado rapido de politicas de robot: sirve como punto de partida para fine-tuning con `lerobot-train` sobre nuevos datasets, aprovechando el checkpoint base `lerobot/smolvla_base`.
- Investigacion en aprendizaje por imitacion: permite reproducir el pipeline completo de grabacion, entrenamiento y despliegue con 64 episodios y 20.000 pasos, un coste asequible para laboratorios pequenos.
- Educacion y demos de robotica: su bajo requisito de hardware y su integracion con LeRobot lo hacen adecuado para talleres y cursos practicos.
- Benchmarking de VLA compactos: util como referencia para comparar la eficacia de politicas de ~450 M de parametros frente a alternativas mayores en tareas de agarre.
- Automatizacion de tareas repetitivas en entornos controlados: en celdas de trabajo con posiciones e iluminacion estables, puede sustituir a un operador humano en la operacion de agarre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica. No se dispone de tasas de exito en robot real, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros, la inferencia en precision FP32 ronda los 1,8 GB de pesos, y en FP16/BF16 unos 0,9 GB, a lo que hay que sumar el coste del encoder visual y los buffers de imagen.
- GPU recomendadas: no especificadas en la model card; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores. El paper del modelo base lo orienta a hardware de consumo.
- Cabe en GPU de consumo: si, con margen amplio dado el tamano del modelo.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con `--policy.path=Tron-Hayato/smolvla-policy`; el entrenamiento se realiza con `lerobot-train`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tron-Hayato/smolvla-policy | 450 M | VLA (fine-tuning) | no aplica | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | VLA base | no aplica | apache-2.0 | Hugging Face |
| OpenVLA | no disponible en la informacion | VLA | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros y licencia; no se han publicado tasas de exito ni benchmarks que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Especializacion extrema: entrenado para una unica tarea ("Grab the object"), un unico tipo de robot (`so_follower`) y una configuracion concreta de camaras; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: la model card no reporta tasas de exito ni pruebas en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dataset pequeno: 64 episodios y 28.800 frames son una base limitada; el modelo puede sobreajustar a posiciones, iluminacion y objetos presentes en las demostraciones.
- Dependencia de las camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento (`front`, `wrist`); una configuracion distinta invalida la politica.
- Sin capacidades linguisticas: no es adecuado para generacion de texto, razonamiento, codigo ni atencion al cliente.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si en forma de acciones erroneas o inseguras ante situaciones fuera de distribucion.
- Sesgos: no documentados; al derivar de un dataset propio y reducido, puede heredar sesgos de las demostraciones del autor.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el usuario asume la responsabilidad de validar la seguridad del despliegue fisico.
- Advertencia de seguridad: cualquier uso en robot real requiere supervision y limites de par/velocidad, dado que no hay garantias de comportamiento seguro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tron-Hayato/smolvla-policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Tron-Hayato/record-act-merged
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Tron-Hayato/record-act-merged
