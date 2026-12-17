# winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_birdeyes_policy

## Resumen

`orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_birdeyes_policy` es una política de vision-lenguaje-acción (VLA) basada en SmolVLA, un modelo compacto de robótica de código abierto publicado por Hugging Face (paper arXiv:2506.01844) y adaptado aquí por el usuario `winston-junjie-feng`. Está entrenada mediante aprendizaje por imitación para la tarea concreta "place the orange stressball into the box" sobre un robot `so_follower` (SO-100/SO-101 de LeRobot), usando dos cámaras (`claw` y `birdeyes`) más una tercera vista de observación.

El modelo parte de `lerobot/smolvla_base` y se ha ajustado con 50 episodios (36.742 fotogramas a 30 FPS) durante 20.000 pasos con batch size 16 y optimizador AdamW. Con unos 450 millones de parámetros y un repositorio de 0,9 GB, es lo suficientemente pequeño para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios y aficionados que quieren desplegar políticas robóticas sin infraestructura de datacenter.

La ficha describe una política especializada de un solo task, no un modelo de propósito general: sus capacidades se limitan a la manipulación aprendida de colocar una pelota naranja antiestrés dentro de una caja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer con encoder visual y decoder de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control por paso; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrada de instrucción textual en inglés: "place the orange stressball into the box") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-lenguaje-acción compacto que combina un encoder visual (procesa las imágenes de las cámaras a 256×256) con un backbone de lenguaje preentrenado y un cabezal de predicción de acciones. La política consume `observation.state` (vector de 6 dimensiones), tres imágenes `observation.images.camera1/2/3` de forma (3, 256, 256) y emite un vector `action` de 6 dimensiones, típico de un brazo manipulador de 6 grados de libertad. El modelo base es `lerobot/smolvla_base`, preentrenado por Hugging Face y documentado en arXiv:2506.01844.

El ajuste se realizó con LeRobot 0.7.0 sobre el dataset `winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130`: 50 episodios, 36.742 fotogramas a 30 FPS, una única tarea. Configuración: 20.000 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-4, semilla 1000. No se documenta uso de RLHF, DPO ni refuerzo; es aprendizaje por imitación supervisado (behavior cloning). No se especifican innovaciones adicionales como decodificación especulativa o atención lineal en esta ficha.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para el robot `so_follower`.
- Percepción visual multi-cámara: procesa tres vistas simultáneas (cámara de pinza `claw`, vista cenital `birdeyes` y una tercera cámara) a 256×256.
- Condicionamiento por instrucción textual: acepta una descripción de tarea en inglés ("place the orange stressball into the box").
- Ejecución de políticas de imitación en bucle cerrado a 30 FPS.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No dispone de tool calling, function calling, modo de razonamiento explícito, capacidades de agente multi-paso ni generación de texto libre; es una política de acción, no un LLM conversacional.

## Casos de uso

- Automatización de pick-and-place en laboratorio: ejecutar la tarea de colocar la pelota naranja en la caja sobre un brazo SO-100/SO-101 con dos cámaras, usando `lerobot-rollout` con `--strategy.type=base` y `--duration` para controlar la duración.
- Recogida de datos para mejora iterativa: usar la política como punto de partida y grabar episodios adicionales con LeRobot para ampliar el dataset y reentrenar con `lerobot-train`.
- Benchmark de políticas VLA compactas: servir como referencia reproducible (semilla 1000, 20.000 pasos) para comparar variantes de SmolVLA en tareas de manipulación simples.
- Prototipado educativo de aprendizaje por imitación: demostrar el flujo completo grabar dataset → entrenar → desplegar en hardware de consumo con un caso de una sola tarea.
- Validación de configuración multi-cámara: probar el efecto de las vistas `claw` y `birdeyes` en la precisión de agarre y colocación sobre el mismo robot.
- Integración en pipelines de robótica de bajo coste: desplegar en un PC con GPU consumer conectado al brazo mediante puertos serie y cámaras OpenCV a 640×480 y 30 FPS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, más el overhead de las tres imágenes de entrada.
- GPU recomendadas: no especificadas por el autor; el paper de SmolVLA indica despliegue en hardware de consumo.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090), aunque no hay cifras oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), con `--policy.device=cuda` para entrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la política está pensada para control a 30 FPS según el dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA fine-tuned) | 450 M | 3 imagenes 256x256 + estado 6D | Sin evaluacion publicada | apache-2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | Resultados del paper arXiv:2506.01844 | apache-2.0 | Hugging Face |
| Otras politicas LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

La comparativa se limita al modelo base y a otras políticas del ecosistema LeRobot; no se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Política de una sola tarea: solo está entrenada para "place the orange stressball into the box"; no generaliza a otras instrucciones ni objetos.
- Dataset muy pequeño (50 episodios, 36.742 fotogramas): riesgo alto de sobreajuste y baja robustez ante cambios de iluminación, posición de objetos o distractores.
- Sin evaluación en robot real: no hay tasa de éxito medida, por lo que el rendimiento en producción es desconocido.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento (`claw`, `birdeyes`, tercera cámara); un montaje distinto degrada el control.
- Dependencia del robot `so_follower`: no es portable a otras morfologías sin reentrenamiento.
- Idiomas: la instrucción textual está en inglés; no se documenta soporte multilingüe.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y las dependencias de LeRobot deben cumplir sus propias licencias.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_birdeyes_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
