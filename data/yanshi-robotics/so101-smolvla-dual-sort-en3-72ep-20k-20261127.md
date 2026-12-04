# yanshi-robotics/so101-smolvla-dual-sort-en3-72ep-20k-20261127

## Resumen

SmolVLA es un modelo vision-lenguaje-accion (VLA) compacto disenado para control robotico de bajo coste computacional. Este repositorio concreto es un fine-tuning de `lerobot/smolvla_base` realizado por yanshi-robotics para una tarea especifica de clasificacion de snacks ("dual sort") sobre un robot SO-101 de tipo `so_follower`, entrenado con 72 episodios de demostracion a 30 FPS.

El modelo resuelve el problema de la manipulacion robotica imitativa end-to-end: recibe el estado articular del robot (6 dimensiones) y varias camaras (top, wrist y una camara vacia de 480x640) y emite directamente las acciones de control (6 dimensiones). Su interes radica en que demuestra que un VLA de apenas 450 millones de parametros puede ejecutarse en hardware de consumo, abaratando el ciclo de iteracion en robotica de investigacion.

Este checkpoint esta especializado en tres tareas concretas de picking-and-placing sobre cajas izquierda, central y derecha, con un entrenamiento de 20.000 pasos, batch size 64, optimizador AdamW y learning rate 1e-4 sobre LeRobot 0.6.1. No es un modelo de proposito general: es una politica de imitacion para un setup fisico concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (SmolVLA), transformer multimodal con codificador visual y experto de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (politica de imitacion, no modelo de lenguaje de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las tareas se especifican en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un VLA compacto presentado en el paper arXiv 2506.01844. La arquitectura combina un codificador visual para las imagenes de las camaras con un experto de acciones que mapea las observaciones (estado + vision + instruccion de tarea en lenguaje natural) a un vector de accion de 6 dimensiones. El modelo base `lerobot/smolvla_base` se ha preentrenado y este checkpoint se ha afinado por imitacion supervisada sobre un dataset propio de 72 episodios y 19.605 frames.

El entrenamiento se realizo con LeRobot 0.6.1: 20.000 pasos, batch size 64, AdamW con learning rate 1e-4 y semilla 1000. No se documentan fases de RLHF, DPO ni refuerzo; es aprendizaje por imitacion puro sobre demostraciones humanas. El dataset contiene tres tareas: introducir el snack "yellow twist" en la caja derecha, el "pumpkin seed crisp" en la caja central y el "brown macadamia snack" en la caja izquierda.

## Capacidades

- Control robotico de manipulacion end-to-end: genera acciones de 6 dimensiones a partir de observaciones multimodales.
- Percepcion visual multicamara: consume tres vistas de 256x256 y una camara adicional de 480x640 (marcada como `empty_camera_0`, probablemente sin senal util).
- Condicionamiento por instruccion en lenguaje natural: la tarea se pasa como texto ("Put the yellow twist snack into the right box.", etc.).
- Ejecucion de politicas de imitacion en tiempo real a 30 FPS sobre el robot SO-101.
- Despliegue en hardware de consumo segun la model card del modelo base.
- No soporta tool calling, agentes multi-paso ni razonamiento simbolico: es una politica de control, no un asistente conversacional.
- Capacidades multilingues: no disponibles; las instrucciones de tarea estan en ingles.

## Casos de uso

- Clasificacion automatizada de objetos en linea de montaje: el modelo toma el estado del robot y las vistas de camara y decide donde colocar cada pieza; encaja en celdas de pick-and-place con tres destinos fijos.
- Investigacion en aprendizaje por imitacion: sirve como checkpoint de referencia para comparar tecnicas de fine-tuning de SmolVLA sobre el mismo dataset de 72 episodios.
- Prototipado rapido de politicas roboticas de bajo coste: al ejecutarse en hardware de consumo, permite iterar en laboratorio sin acceso a clusters GPU.
- Demostraciones educativas de VLA: util para ensenar el pipeline completo de LeRobot (grabacion, entrenamiento, rollout) con un caso real y acotado.
- Benchmark interno de robustez visual: al incluir camaras top y wrist, permite evaluar como afectan cambios de iluminacion o posicion de objetos a una politica concreta.
- Base para fine-tuning en tareas de sorting mas amplias: el checkpoint puede reutilizarse como punto de partida para nuevos datasets con mas clases de objetos o cajas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de exito en robot real ni de metricas de simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors, la huella en precision completa ronda los 1,8 GB de pesos, mas overhead de activaciones y buffers de camara.
- GPU recomendadas: no especificadas en la informacion; la model card del modelo base afirma que puede desplegarse en hardware de consumo.
- Cabe en GPU de consumo: si, segun la afirmacion generica del modelo base; no se detallan modelos concretos (RTX 3060, 4090, etc.).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`) y el ecosistema `lerobot-train` para reentrenamiento.
- Latencia y throughput: no disponibles; el dataset se grabo a 30 FPS, lo que sugiere que la politica debe operar a esa frecuencia, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-smolvla-dual-sort-en3-72ep-20k (este) | 450 M | no disponible | Sorting de 3 objetos en SO-101 | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA general base para fine-tuning | no disponible en la informacion | Hugging Face |
| Alternativas VLA de mayor tamano (p. ej. familias tipo OpenVLA) | no disponible en la informacion | no disponible | Manipulacion general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una politica especializada: solo funciona correctamente con el setup fisico (robot SO-101, camaras top y wrist) y los objetos del dataset de entrenamiento.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que su robustez ante cambios de iluminacion, posicion o distractores es desconocida.
- Riesgo de sobreajuste: 72 episodios y 20.000 pasos de entrenamiento sobre tres tareas muy concretas sugieren poca generalizacion fuera de la distribucion de entrenamiento.
- La camara `empty_camera_0` de 480x640 aparece como entrada pero su nombre sugiere que no aporta informacion; conviene verificar que el pipeline de inferencia la gestione correctamente.
- Sesgos conocidos: no documentados; al ser un modelo de control, los sesgos se manifiestan como fallos de manipulacion, no como sesgos sociales.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- Idiomas: las instrucciones de tarea estan en ingles; no se documenta soporte multilingue.
- No apto para tareas de lenguaje general, razonamiento o codigo: es un modelo de accion, no un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanshi-robotics/so101-smolvla-dual-sort-en3-72ep-20k-20261127
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/yanshi-robotics/so101-dual-sort-en3-72ep-20261127
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=yanshi-robotics/so101-dual-sort-en3-72ep-20261127
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
