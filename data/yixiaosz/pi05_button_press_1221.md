# yixiaosz/pi05_button_press_1221

## Resumen

`yixiaosz/pi05_button_press_1221` es un ajuste fino mediante LoRA del modelo de robotica `lerobot/pi05_base` (la politica pi 0.5 de LeRobot, compuesta por un VLM PaliGemma-2B y un Gemma-300M como "action expert"). Lo ha desarrollado el usuario `yixiaosz` para una tarea muy concreta: que un brazo robotico RM65-6F de 6 grados de libertad, equipado con una mano diestra DexHand-021, pulse un boton rojo montado en una pared dentro del simulador MuJoCo, con posiciones del boton, poses iniciales del brazo y condiciones visuales aleatorizadas.

El modelo no es un LLM de proposito general, sino un adaptador de politica visuomotora que consume dos vistas RGB (vista externa 3/4 y vista de muneca), el estado articular de 6 articulaciones y un prompt textual, y devuelve un chunk de 50 acciones articulares a 30 Hz. Su relevancia radica en que demuestra un flujo completo de fine-tuning PEFT sobre una politica fundacional de robotica con un dataset pequeno (100 episodios teleoperados, 6.498 frames) y un adaptador de solo ~102 MB, lo que permite reentrenar y desplegar politicas especializadas sin tocar los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visuomotora pi 0.5: VLM PaliGemma-2B + action expert Gemma-300M, con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA ocupa ~102 MB; el modelo base es PaliGemma-2B + Gemma-300M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en bfloat16) |
| Idiomas soportados | No disponible (prompt de tarea en ingles: `"press the red button on the box"`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`), con ficheros de preprocesado/postprocesado en safetensors y JSON |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, una politica de robotica que combina un VLM PaliGemma-2B (encoder de vision congelado durante el ajuste) con un action expert Gemma-300M que genera las acciones. Sobre esa base se aplica un adaptador LoRA con rango `r = 16`, `lora_alpha = 32` y `dropout = 0.0`, adaptando los modulos `q/k/v/o/gate/up/down_proj` tanto del `language_model` de PaliGemma como del `gemma_expert`, ademas de las proyecciones del MLP de accion/tiempo. El encoder de vision permanece congelado (`freeze_vision_encoder = true`).

El entrenamiento se realizo sobre el dataset `yixiaosz/button_press_dataset_1218` (100 episodios teleoperados en MuJoCo, 6.498 frames a 30 Hz) durante 15.000 pasos con `batch_size = 4` (aproximadamente 9,2 epocas), en `bfloat16` con precision mixta selectiva (torre de vision y normalizaciones en `float32`). Se uso normalizacion por cuantiles (`q01`-`q99`) para estado y accion, optimizador AdamW (`lr = 2.5e-5`, `weight_decay = 0.01`, `grad_clip = 1.0`) con 1.000 pasos de warmup lineal y decaimiento coseno hasta `2.5e-6`. La horizonte de accion es `chunk_size = 50` pasos (1,67 s a 30 Hz) con `num_inference_steps = 10`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones de control articular: predice chunks de 50 pasos de objetivos de posicion para las 6 articulaciones del brazo RM65-6F a 30 Hz.
- Percepcion visual multimodal: consume dos imagenes RGB de 3x224x224 (vista externa 3/4 y vista de muneca) junto con el estado articular.
- Condicionamiento por prompt textual: la tarea se especifica con el texto `"press the red button on the box"`.
- Generalizacion a variaciones: evaluado en 20 configuraciones de test no vistas con posicion del boton, pose inicial del brazo y condiciones de iluminacion/apariencia aleatorizadas.
- Ejecucion en bucle cerrado: el modelo esta pensado para rollouts de MuJoCo en tiempo real a 30 fps.
- No dispone de capacidades de generacion de texto libre, codigo, matematicas, tool calling ni razonamiento multi-paso; es una politica de control, no un asistente conversacional.

## Casos de uso

- Investigacion en manipulacion robotica simulada: servir como punto de partida para reproducir el experimento de pulsado de boton en MuJoCo y comparar variantes de fine-tuning LoRA sobre pi 0.5 con el mismo dataset.
- Transferencia a tareas de pulsado en entornos reales: el adaptador puede reentrenarse con datos teleoperados reales del RM65-6F y DexHand-021 manteniendo el modelo base congelado, reduciendo el coste de entrenamiento a ~102 MB de pesos adaptados.
- Benchmark de politicas fundacionales: usar el adaptador como referencia para medir la degradacion o mejora de pi 0.5 al especializarse en una tarea de contacto fisico con un solo boton.
- Aprendizaje por imitacion con pocos datos: el flujo completo (100 episodios, 6.498 frames) sirve de plantilla para validar que un dataset de ese tamano es suficiente para una tarea de manipulacion simple.
- Integracion en pipelines LeRobot: el modelo se carga con `lerobot` y `peft` y se ejecuta con los preprocesadores incluidos (`policy_preprocessor.json`, `policy_postprocessor.json`), por lo que puede insertarse en un bucle de evaluacion automatizado.
- Docencia y formacion en robotica: ejemplo didactico de como adaptar un VLM a control motor mediante LoRA, con configuracion de entrenamiento y evaluacion completamente documentadas.
- Validacion de robustez visual: el conjunto de evaluacion con iluminacion y apariencia aleatorizadas permite estudiar la sensibilidad del VLM congelado a cambios de dominio sin reentrenar el encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye un video de evaluacion cualitativa (`assets/eval_demo.mp4`) con rollouts en bucle cerrado sobre 20 configuraciones de test no vistas, pero no se reportan tasas de exito, errores de posicion ni metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base combina PaliGemma-2B y Gemma-300M; en `bfloat16` los pesos del modelo base rondan los 4-5 GB, a los que se suman ~102 MB del adaptador LoRA y las activaciones de dos imagenes de 224x224.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria esperar ejecucion en GPU consumer de gama alta (RTX 3090/4090, 24 GB) y en GPUs de datacenter (A100, H100), pero el autor no lo especifica.
- Cabe en GPU consumer: no confirmado por el autor; el tamano del modelo base (2B + 300M) sugiere que si en tarjetas de 16-24 GB en `bfloat16`.
- Opciones de despliegue: `lerobot` con `peft` (carga del adaptador sobre `lerobot/pi05_base`), segun el codigo de ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion se realiza a 30 fps en MuJoCo con `num_inference_steps = 10` y chunks de 50 pasos, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yixiaosz/pi05_button_press_1221` | Adaptador LoRA ~102 MB sobre pi05_base (PaliGemma-2B + Gemma-300M) | No disponible | Sin metricas publicadas; video cualitativo en 20 configs de test | MIT | Hugging Face (0 descargas, 0 likes) |
| `lerobot/pi05_base` | PaliGemma-2B + Gemma-300M | No disponible | Modelo base sin fine-tuning para esta tarea | No disponible en la informacion | Hugging Face |
| Otras politicas LeRobot (p. ej. pi0, ACT, Diffusion Policy) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a la categoria generica de politicas de LeRobot, ya que la informacion proporcionada no incluye datos de alternativas concretas.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo ha sido entrenado para pulsar un boton rojo en MuJoCo con un brazo RM65-6F y una DexHand-021; no generaliza a otras tareas, objetos ni morfologias sin reentrenamiento.
- Dependencia del prompt exacto: la tarea se condiciona con la cadena `"press the red button on the box"`; no se documenta comportamiento con otras instrucciones.
- Evaluacion unicamente cualitativa: no hay tasas de exito ni metricas numericas publicadas, por lo que no se puede cuantificar la fiabilidad en produccion.
- Simulacion frente a realidad: todos los datos de entrenamiento y evaluacion son de MuJoCo; no hay evidencia de transferencia sim-to-real.
- Encoder de vision congelado: al no ajustarse la torre de vision, la robustez ante cambios visuales fuertes depende del VLM base.
- Sin datos de sesgos, alucinacion o limitaciones de contexto: al ser una politica de control, estas categorias no aplican de forma directa, pero no se documenta nada al respecto.
- Licencia MIT: permite uso comercial, pero el modelo base `lerobot/pi05_base` tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yixiaosz/pi05_button_press_1221
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaosz/button_press_dataset_1218
- Video de evaluacion: https://huggingface.co/yixiaosz/pi05_button_press_1221/resolve/main/assets/eval_demo.mp4
