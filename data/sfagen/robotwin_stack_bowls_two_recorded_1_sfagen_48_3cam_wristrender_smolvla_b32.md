# SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender_smolvla_b32

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) basada en SmolVLA, un modelo compacto de robótica desarrollado por Hugging Face y presentado en el artículo arXiv 2506.01844. Se trata de un ajuste fino (fine-tuning) de `lerobot/smolvla_base` sobre el conjunto de datos `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender`, orientado a la tarea concreta de apilar dos cuencos de tamaño mediano mediante un brazo robótico.

El modelo consume el estado del robot (6 dimensiones) y tres cámaras (vista alta, muñeca izquierda y muñeca derecha, a 256x256 píxeles) y produce un vector de acción de 14 dimensiones. Con 450 millones de parámetros en pesos safetensors y un tamaño de repositorio de 0,9 GB, está diseñado para ejecutarse en hardware de consumo, lo que lo hace relevante para flujos de imitación robótica accesibles sin infraestructura de gran escala.

El interés actual radica en que SmolVLA demuestra que políticas VLA competitivas pueden entrenarse y desplegarse con presupuestos reducidos, integrándose en el ecosistema LeRobot (versión 0.6.2 en este entrenamiento) para grabación de datos, entrenamiento y despliegue en robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA; transformer multimodal con codificador visual y cabeza de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control por paso, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica; no se documentan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es una política de visión-lenguaje-acción compacta que combina un codificador visual para las tres cámaras (256x256x3 cada una) con un modelo de lenguaje pequeño y una cabeza que mapea representaciones multimodales a acciones continuas. En este repositorio, la entrada incluye `observation.state` de forma (6,) y tres flujos visuales (`camera1`, `camera2`, `camera3`), y la salida es un vector `action` de forma (14,), típico de un brazo robótico con pinza.

El ajuste fino se realizó con LeRobot 0.6.2 sobre el dataset `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender`, que contiene 49 episodios, 18.862 fotogramas a 30 FPS y la tarea "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it." La configuración de entrenamiento fue: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documentan detalles sobre RLHF, DPO ni composición ampliada del dataset más allá de los episodios citados.

## Capacidades

- Control robótico por imitación: genera acciones continuas de 14 dimensiones para un brazo con pinza a partir de observaciones visuales y de estado.
- Percepción multimodal: procesa tres cámaras simultáneas (vista alta y dos vistas de muñeca) a 256x256.
- Ejecución de tareas de manipulación: apilado de cuencos de tamaño mediano según la instrucción textual de la tarea.
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa como texto al ejecutar la política.
- Despliegue en hardware de consumo: el tamaño de 450 M de parámetros permite inferencia local.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento matemático ni generación de texto conversacional.

## Casos de uso

- Apilado de cuencos en laboratorio de robótica: ejecutar la política con `lerobot-rollout` sobre un brazo equipado con tres cámaras para reproducir la tarea de apilar dos cuencos medianos, usando la instrucción textual como condicionamiento.
- Investigación en imitación robótica: servir como punto de partida para estudiar generalización de políticas VLA entrenadas con 49 episodios y 18.862 fotogramas en una tarea acotada.
- Reentrenamiento con nuevos datos: usar `lerobot-train` partiendo de `lerobot/smolvla_base` o de esta política para adaptar la tarea a otros objetos o posiciones.
- Prototipado en hardware de consumo: desplegar la política en equipos con GPU de gama media o consumer, dado el tamaño de 0,9 GB del repositorio y los 450 M de parámetros.
- Validación de pipelines de datos: emplear el dataset asociado y la política para comprobar el flujo completo de LeRobot (grabación, visualización, entrenamiento y rollout).
- Benchmarking de políticas compactas: comparar el rendimiento de SmolVLA ajustado frente a políticas más grandes en la misma tarea de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, aunque el dato no está documentado.
- GPU recomendadas: no disponibles en la información proporcionada; la model card indica que SmolVLA puede desplegarse en hardware de consumo.
- Compatibilidad con GPU de consumo: sí, según la descripción del modelo base ("consumer-grade hardware"); no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA ajustado, stack bowls) | 450 M | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otras políticas VLA de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sin resultados de evaluación: la model card declara que no hay métricas de éxito en robot real, por lo que el rendimiento real es desconocido.
- Especialización estrecha: entrenada para una única tarea ("apilar cuencos medianos") con 49 episodios; la generalización a otras tareas u objetos no está garantizada.
- Dependencia de la configuración de cámaras: las claves de observación (`camera1`, `camera2`, `camera3`) deben coincidir con las usadas en el entrenamiento; un montaje distinto puede degradar el comportamiento.
- Riesgo de alucinación en el sentido de acciones incorrectas: como política de imitación, puede producir trayectorias erróneas fuera de la distribución de entrenamiento.
- Idiomas no documentados: no se especifica soporte multilingüe para la instrucción textual.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no se documentan restricciones adicionales.
- Caveat de producción: no se han publicado tasas de éxito, latencias ni pruebas de robustez ante cambios de iluminación, posiciones o distracciones.

## Enlaces

- Hugging Face: https://huggingface.co/SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristrender
