# shailes-h/pi05-telearms-three-cube-pyramid-stacking-datav7-rigdrv8-1epoch

## Resumen

pi05-telearms-three-cube-pyramid-stacking-datav7-rigdrv8-1epoch es un ajuste fino completo del modelo base lerobot/pi05_base, desarrollado por el usuario shailes-h, para una tarea concreta de manipulacion robotica bimanual: apilar tres cubos (verde, azul y rojo) formando una piramide estable. El modelo parte de la politica pi0.5 de LeRobot, que combina un backbone de vision-lenguaje PaliGemma (gemma_2b) con un experto de acciones (gemma_300m) y utiliza flow matching para generar trayectorias de accion.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje generalista, sino de un checkpoint de politica robotica entrenado sobre un unico dataset de demostraciones de teleoperacion (TeleArms) con un rig concreto (YAM bimanual) y un dominio visual especifico. Su interes reside en la reproducibilidad del recetario de entrenamiento (hiperparametros completos, semilla, hardware y curvas de perdida publicadas) y en servir como referencia para quien quiera replicar o adaptar un fine-tune de pi0.5 a tareas de ensamblaje con dos brazos.

El modelo tiene 4.143.404.816 parametros en bfloat16, un tamano de repositorio de 9,4 GB y se distribuye en formato safetensors bajo la libreria lerobot. No se declara licencia ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (PaliGemma gemma_2b como vision-lenguaje + experto de acciones gemma_300m), flow matching |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizer max length 200 para el prompt de tarea) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Dimension de accion | 14-D absoluta (2 x 6 articulaciones + 2 pinzas), entrenada como relativa, padded a 32 |
| Dimension de estado | 32 (max_state_dim 32) |
| Camaras requeridas | base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb (224x224, las tres obligatorias) |
| Chunk de accion | chunk_size 50, n_action_steps 50, 10 pasos de denoising en inferencia |
| Modelo base | lerobot/pi05_base |
| Dataset de entrenamiento | shailes-h/telearms-three-cube-pyramid-stacking-datav7-rigdrv8 (LeRobot v3.0, 30 fps) |

## Arquitectura y entrenamiento

La politica sigue la arquitectura pi0.5: un backbone de vision-lenguaje PaliGemma (gemma_2b) que procesa las tres imagenes de camara y el prompt de tarea, acoplado a un experto de acciones (gemma_300m) que genera las acciones mediante flow matching. En inferencia se aplican 10 pasos de denoising para producir chunks de 50 acciones. El ajuste fino es completo: los 4.143.404.816 parametros son entrenables, incluido el codificador visual (sin congelar, sin LoRA ni PEFT), en bfloat16 con gradient checkpointing activado y atencion SDPA.

El entrenamiento se realizo sobre 3.726 episodios y 4.103.424 frames (split 3.353 train / 373 held-out), con batch global de 2048 (8 GPU B200 x batch 128 x acumulacion 2, DDP), AdamW con beta=(0.9, 0.95), weight decay 0.01, clipping de norma global 1.0, LR pico 0.0002 con warmup lineal de 180 pasos y luego constante, semilla 1000 y 1.804 pasos de optimizador (1 epoch). Se aplicaron aumentos de imagen (ColorJitter, SharpnessJitter, RandomAffine), perturbacion de estado (dropout p=0.3, ruido gaussiano sigma=0.05, pinzas excluidas) y 50 parafrasis del prompt de tarea. El entrenamiento consumio 474 minutos en 8 NVIDIA B200, con perdida final de entrenamiento de 0.025.

## Capacidades

- Generacion de trayectorias de accion bimanual de 14 dimensiones para la tarea de apilado de tres cubos en piramide.
- Percepcion visual multimodal a partir de tres camaras sincronizadas (frontal y dos de muneca) a 224x224.
- Seguimiento de instrucciones en lenguaje natural: acepta el prompt de tarea y variantes parafraseadas (50 en entrenamiento).
- Ejecucion de politicas de chunking: predice 50 acciones por inferencia con 10 pasos de flow matching.
- Manipulacion bimanual coordinada: las dos pinzas se controlan conjuntamente dentro del vector de accion.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking; es una politica robotica, no un modelo conversacional.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Replicacion de la tarea de apilado en piramide: desplegar el checkpoint en un rig YAM bimanual con las tres camaras y el prompt de tarea para ejecutar el ensamblaje de los tres cubos; es el uso previsto y unico documentado.
- Referencia de recetario de fine-tune: usar los hiperparametros publicados (LR, warmup, batch, aumentos, flow matching Beta(1.5, 1.0)) como punto de partida para ajustar pi05_base a otras tareas de ensamblaje.
- Estudio de domain randomisation: comparar el efecto del rig DR v8 (shadow map 2048) frente a otros rigs sobre la robustez visual en el mismo dataset.
- Evaluacion de generalizacion con parafrasis: medir la sensibilidad del modelo a las 50 variantes del prompt de tarea incluidas en el entrenamiento.
- Benchmark interno de politicas bimanuales: usar la perdida held-out publicada (0.0507 en paso 500, 0.0506 en 1000, 0.0476 en 1500) como linea base para comparar otros checkpoints sobre el mismo split.
- Analisis de estabilidad de apilado: estudiar el comportamiento del chunk de 50 acciones y los 10 pasos de denoising en tareas que requieren liberacion controlada de objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta perdida de evaluacion sobre el split held-out:

| Paso | Eval loss |
|---|---|
| 500 | 0.0507 |
| 1000 | 0.0506 |
| 1500 | 0.0476 |

Perdida final de entrenamiento: 0.025 (grad norm 0.052, LR 2.0e-04, epoch 1.01). No se reportan tasas de exito en tarea real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.143.404.816 parametros en bfloat16 el peso ronda los 8,3 GB, por lo que se necesita al menos una GPU con 16-24 GB para cargar el modelo sin cuantizar, mas overhead de activaciones y las tres imagenes de entrada.
- GPU recomendadas: el entrenamiento se realizo en 8 NVIDIA B200; para inferencia se puede usar una sola GPU de gama alta (A100, H100, L40S, RTX 4090) siempre que quepa el modelo.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bfloat16, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: la via documentada es lerobot con PI05Policy.from_pretrained; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica robotica de este tipo).
- Latencia y throughput: no disponibles; el entrenamiento consumio 15,6 s/paso en 8 B200, dato no representativo de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros checkpoints de pi0.5 ni de politicas bimanuales comparables (por ejemplo, otros fine-tunes del mismo autor como pi05-telearms-yam-cube-v5-s2r-red-left-of-blue-1epoch, del que solo se cita el recetario, sin cifras comparables).

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para una unica tarea (piramide de tres cubos) en un rig YAM concreto; no es reutilizable fuera de ese dominio sin reentrenamiento.
- Requiere exactamente tres camaras (frontal y dos de muneca) a 224x224; la ausencia o desalineacion de cualquiera de ellas invalida la inferencia.
- Dependencia del prompt de tarea: el rendimiento puede degradarse con instrucciones fuera de las 50 parafrasis vistas en entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas o inestables: la perdida held-out (0.0476-0.0507) no garantiza exito en tarea real y no se publican tasas de exito.
- Sesgos de dominio: el dataset proviene de teleoperacion humana con domain randomisation v8; cambios de iluminacion, fondo o geometria del rig pueden degradar el comportamiento.
- Solo 1 epoch de entrenamiento y un unico checkpoint; no hay informacion sobre robustez ante perturbaciones fisicas.
- Idiomas no declarados; el prompt de tarea esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shailes-h/pi05-telearms-three-cube-pyramid-stacking-datav7-rigdrv8-1epoch
- Dataset de entrenamiento: https://huggingface.co/datasets/shailes-h/telearms-three-cube-pyramid-stacking-datav7-rigdrv8
- Recetario de referencia citado: https://huggingface.co/shailes-h/pi05-telearms-yam-cube-v5-s2r-red-left-of-blue-1epoch
- Modelo base: https://huggingface.co/lerobot/pi05_base
