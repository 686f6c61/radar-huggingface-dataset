# yixiaosz/pi0_button_press_1218

## Resumen

`pi0_button_press_1218` es un adaptador LoRA de PEFT sobre el modelo base `lerobot/pi0_base`, un modelo de política robótica que combina un VLM PaliGemma-2B con un "Action Expert" basado en Gemma-300M. Lo publica el usuario `yixiaosz` y está entrenado específicamente para una tarea de manipulación: pulsar un botón rojo montado en una pared con un brazo robótico RM65-6F de 6 grados de libertad equipado con una mano izquierda DexHand-021, en el simulador MuJoCo.

El modelo resuelve el problema de generar trayectorias de control de bajo nivel (posiciones objetivo de las articulaciones del brazo) a partir de observaciones visuales y del estado articular, generalizando ante posiciones aleatorias del botón, poses iniciales del brazo y condiciones de iluminación variables. Su relevancia radica en que demuestra un flujo de trabajo de fine-tuning con LoRA muy ligero (26,67 M de parámetros entrenables, el 0,66 % del modelo base) para especializar una política robótica generalista en una tarea concreta con solo 100 episodios de teleoperación.

El repositorio ocupa 0,1 GB y contiene únicamente el adaptador (`adapter_model.safetensors`, ~102 MB) junto con los ficheros de preprocesado y postprocesado de LeRobot; no incluye los pesos completos del modelo base, que deben descargarse por separado de `lerobot/pi0_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM PaliGemma-2B (encoder visual + language model) + Action Expert Gemma-300M; adaptador LoRA sobre el modelo base `lerobot/pi0_base` |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base combina PaliGemma-2B y Gemma-300M; el adaptador LoRA tiene 26,67 M de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en `bfloat16` con mezcla selectiva de precision) |
| Idiomas soportados | No disponible (el prompt de tarea es en ingles: `"press the red button on the box"`) |
| Licencia | MIT |
| Formato de pesos | PEFT LoRA en `safetensors` (`adapter_model.safetensors`), con ficheros de preprocesado/postprocesado de LeRobot (`policy_preprocessor.json`, `policy_postprocessor.json`) |

## Arquitectura y entrenamiento

El modelo base `lerobot/pi0_base` es una política de visión-lenguaje-acción (VLA) formada por un VLM PaliGemma-2B que procesa las observaciones visuales y el prompt textual, y un Action Expert basado en Gemma-300M que genera los comandos de acción. El adaptador LoRA se aplica sobre los módulos `q/k/v/o/gate/up/down_proj` del `language_model` de PaliGemma y del `gemma_expert`, además de las proyecciones MLP de estado, acción y tiempo. El encoder visual permanece congelado (`freeze_vision_encoder = true`).

El entrenamiento se realizó con LoRA de rango `r = 16`, `lora_alpha = 32` y `dropout = 0.0`, durante 15.000 pasos con `batch_size = 4` (aproximadamente 9,2 épocas) sobre el dataset `yixiaosz/button_press_dataset_1218`, compuesto por 100 episodios teleoperados en MuJoCo con 6.498 fotogramas a 30 Hz. Se usó `AdamW` con `lr = 2.5e-5`, `weight_decay = 0.01`, `grad_clip = 1.0`, warmup lineal de 1.000 pasos y decaimiento coseno hasta `2.5e-6`, en `bfloat16` con mezcla selectiva de precisión (torre visual y normalizaciones en `float32`). La horizonte de acción es de 50 pasos (1,67 s a 30 Hz) con `num_inference_steps = 10`.

## Capacidades

- Generación de acciones robóticas: predice bloques de 50 pasos de posiciones objetivo de las articulaciones del brazo (`float32[50, 6]`) a 30 Hz para un controlador de posición.
- Percepción visual multimodal: procesa dos vistas RGB de 3×224×224 (vista externa 3/4 y vista de muñeca frontal).
- Condicionamiento por lenguaje: acepta un prompt de tarea (`"press the red button on the box"`) para orientar la política.
- Política de manipulación especializada: pulsar un botón rojo en una pared con un brazo RM65-6F y una mano DexHand-021.
- Generalización ante variaciones: posiciones aleatorias del botón, poses iniciales del brazo y condiciones de iluminación/apariencia.
- Integración con LeRobot: incluye procesadores de pre/postprocesado con normalización `MEAN_STD` de estado y acciones, y tokenización automática.
- No dispone de tool calling, modo de razonamiento explícito, capacidades de audio ni generación de texto general; es una política de control, no un asistente conversacional.

## Casos de uso

- Automatización de tareas de pulsación en entornos simulados: el modelo genera trayectorias de 50 pasos (1,67 s) que un controlador de posición ejecuta para pulsar un botón con el brazo RM65-6F; es adecuado porque está entrenado específicamente para esa tarea y generaliza ante posiciones aleatorias del botón.
- Evaluación de políticas VLA en investigación: sirve como referencia reproducible de fine-tuning LoRA sobre `lerobot/pi0_base` con un dataset pequeño (100 episodios), útil para comparar métodos de adaptación eficiente en robótica.
- Prototipado de control por imitación en MuJoCo: permite validar pipelines de teleoperación y despliegue cerrado (closed-loop) en simulación antes de trasladar la política a hardware real.
- Benchmarking de generalización visual: las 20 configuraciones de test con iluminación y apariencia aleatorias permiten medir la robustez de la política ante cambios de dominio visual.
- Base para transferencia a otras tareas de manipulación: el adaptador LoRA y la configuración de entrenamiento pueden reutilizarse como plantilla para especializar el mismo modelo base en tareas similares (pulsar interruptores, accionar palancas) con nuevos datasets teleoperados.
- Integración en pipelines de robótica con LeRobot: los ficheros de preprocesado y postprocesado incluidos permiten cargar la política directamente con la API de LeRobot y encadenarla a un bucle de control a 30 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una demo de evaluación con rollouts cerrados en MuJoCo sobre 20 configuraciones de test no vistas (posiciones de botón, poses iniciales e iluminación aleatorias), pero no incluye métricas numéricas de éxito ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa ~102 MB y el modelo base combina PaliGemma-2B y Gemma-300M, por lo que en `bfloat16` los pesos del modelo base rondan los 4-5 GB, más overhead de activaciones y dos imágenes de 3×224×224.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, cabría en GPUs consumer de gama alta con suficiente VRAM, aunque el autor no especifica hardware de referencia.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 8-12 GB o más de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: la model card muestra carga mediante `peft` + `lerobot` (`PeftConfig`, `PeftModel`, `get_policy_class`, `make_pre_post_processors`) en CUDA con `bfloat16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles; la política ejecuta `num_inference_steps = 10` por bloque de 50 acciones a 30 Hz, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yixiaosz/pi0_button_press_1218` | Adaptador LoRA de 26,67 M sobre PaliGemma-2B + Gemma-300M | No disponible | Pulsar botón con RM65-6F + DexHand-021 en MuJoCo | MIT | Hugging Face (26 descargas) |
| `lerobot/pi0_base` | PaliGemma-2B + Gemma-300M | No disponible | Política VLA generalista de robótica | No disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Otras políticas VLA comparables (p. ej. OpenVLA, RT-2) | No disponible en la informacion proporcionada | No disponible | Manipulación robótica generalista | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

La comparación directa con alternativas no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base `lerobot/pi0_base`, del que este repositorio es un adaptador LoRA especializado.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada únicamente para pulsar un botón rojo con un brazo RM65-6F y una mano DexHand-021; no se ha validado en otras tareas, robots ni entornos reales.
- Dependencia del modelo base: el repositorio solo contiene el adaptador LoRA (~102 MB); es obligatorio descargar `lerobot/pi0_base` para poder ejecutarlo.
- Entrenamiento en simulación: todos los datos provienen de MuJoCo; el rendimiento en hardware físico no está documentado y puede degradarse por la brecha sim-to-real.
- Dataset pequeño: 100 episodios y 6.498 fotogramas (~9,2 épocas); la cobertura de condiciones visuales y poses iniciales es limitada.
- Evaluación sin métricas: solo se ofrece una demo en vídeo sobre 20 configuraciones de test; no hay tasas de éxito numéricas que permitan valorar la fiabilidad.
- Dependencia de la vista de cámara: las entradas esperan dos imágenes RGB de 3×224×224 con nombres concretos (`base_0_rgb`, `left_wrist_0_rgb`); cambios en la configuración de cámaras requieren remapeo.
- Prompt de tarea fijo en inglés: `"press the red button on the box"`; no se documenta soporte multilingüe ni otros prompts.
- Licencia MIT: permite uso comercial, pero el modelo base `lerobot/pi0_base` tiene su propia licencia que debe verificarse por separado.
- Sin datos de sesgos, alucinación o robustez fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yixiaosz/pi0_button_press_1218
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaosz/button_press_dataset_1218
- Demo de evaluación (vídeo): https://huggingface.co/yixiaosz/pi0_button_press_1218/resolve/main/assets/eval_demo.mp4
