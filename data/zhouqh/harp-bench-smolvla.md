# zhouqh/harp-bench-smolvla

## Resumen

SmolVLA baseline para HARP-Bench es una política de manipulación robótica entrenada con imitación, publicada por el usuario zhouqh como parte del benchmark HARP-Bench (paper arXiv 2611.11123, repositorio UMass-Embodied-AGI/harp). El modelo es una de las cuatro políticas baseline de LeRobot (junto con ACT, Diffusion Policy y π0) entrenadas conjuntamente sobre 37 tareas del benchmark, y su función es servir como referencia reproducible para evaluar agentes de manipulación robótica que operan junto a humanos.

Arquitectura de tipo vision-language-action (VLA) construida sobre la arquitectura, configuración y tokenizador de SmolVLM2-500M, aunque sin cargar los pesos preentrenados del VLM. El checkpoint final tiene 450.046.176 parámetros y predice objetivos absolutos de posición articular de un brazo Franka más el estado del gripper (dimensión de acción 8). El contexto visual se compone de una cámara frontal (head RGB) y una cámara de muñeca derecha (right-wrist RGB), ambas a 256×256.

Su relevancia actual es doble: por un lado, ofrece un baseline público y auditable para HARP-Bench; por otro, documenta de forma exhaustiva el protocolo de entrenamiento (presupuesto de ejemplos, hiperparámetros, runtime fijado por revisión) lo que permite reproducir y comparar resultados con rigor. No es un modelo de lenguaje generalista: es una política de control robótico para inferencia en tareas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLM2-500M (arquitectura, config y tokenizador), con cross-attention entre VLM y experto de acciones; 16 capas VLM |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; `tokenizer_max_length` = 48 tokens de instrucción; `n_obs_steps` = 1 |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantización) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la licencia de la política no se indica; el dataset fuente declara MIT en la revisión fijada) |
| Formato de pesos | safetensors (payload `pretrained_model/` de LeRobot, 1,12 GiB) |
| Dimensión de acción | 8 (posición absoluta de articulaciones Franka + gripper) |
| Chunk de acción | 50 pasos (`chunk_size` = 50, `n_action_steps` = 50) |
| Resolución de imagen | 3×256×256 por cámara (head y wrist), redimensionado con padding a 512×512 |
| Pasos de inferencia | 10 (`num_steps`) |
| Entradas | `observation.image`, `observation.wrist_image`, `observation.state` (8) |
| Salida | `action` (8) |

## Arquitectura y entrenamiento

El modelo sigue el diseño SmolVLA: un codificador visual congelado (`freeze_vision_encoder=true`) y un transformer VLM de 16 capas que se combina mediante cross-attention (`attention_mode=cross_attn`) con un experto de acciones de anchura 0,75× (`expert_width_multiplier=0.75`). Solo se entrena el experto (`train_expert_only=true`) y la proyección de estado (`train_state_proj=true`). La normalización es MEAN_STD para acciones y estado, e IDENTITY para visual. La política predice un chunk de 50 acciones en 10 pasos de difusión.

El entrenamiento se realizó sobre el dataset `zhouqh/harp_vla_data` (LeRobot v3, `qpos_target_abs`, 20 Hz, backend PyAV), con 37 tareas, 36 instrucciones de lenguaje y 300 episodios por tarea: 11.100 episodios y 4.373.192 frames. Se consumieron exactamente 6.400.000 ejemplos (aproximadamente 1,46 pasadas sobre el dataset), con 100.000 pasos de optimizador, batch global 64, AdamW con lr 1e-4, weight decay 1e-10, betas (0,9; 0,95), grad clip 10 y scheduler cosine decay con warmup (1.000 pasos de warmup, 30.000 de decay, lr final 2,5e-6). Se usaron 4 nodos × 8 GPU NVIDIA B200, semilla 1000, sin aumento de imagen y con `use_amp=false`. Punto crítico de inicialización: aunque se referencia el repositorio SmolVLM2 para arquitectura, configuración, tokenizador y processor, la configuración emitida registra `load_vlm_weights=false` y `pretrained_path=null`, por lo que **no debe describirse como un fine-tune de pesos preentrenados de SmolVLM2**. El runtime está fijado por revisión (LeRobot `26ff40ddd784280efc133a8e5af1a76e5ac731c2`, Python 3.12, PyTorch 2.8.0, TorchVision 0.23.0, Diffusers 0.35.2, Datasets 4.4.1, PyAV 15.1.0).

## Capacidades

- Control robótico de manipulación: predice objetivos absolutos de posición articular de un brazo Franka más el estado del gripper (acción de dimensión 8).
- Ejecución de tareas guiadas por instrucción en lenguaje natural (36 instrucciones distintas en el benchmark).
- Percepción visual multimodal: procesa simultáneamente imagen frontal (head RGB) e imagen de muñeca (right-wrist RGB) a 256×256.
- Condicionamiento por estado propioceptivo: recibe `observation.state` de dimensión 8.
- Generación de chunks de acción: emite 50 acciones por inferencia en 10 pasos, lo que permite control a 20 Hz con planificación por bloques.
- Aprendizaje por imitación: entrenado exclusivamente con demostraciones, sin RLHF ni DPO.
- No soporta tool calling, function calling, agentes multi-paso, ni generación de texto libre; no es un modelo conversacional.
- Capacidades multilingües: no disponible (la instrucción se procesa con tokenizador de SmolVLM2, longitud máxima 48 tokens).

## Casos de uso

- Baseline de referencia en HARP-Bench: sirve para comparar nuevas políticas de manipulación contra un punto de partida reproducible, con protocolo de entrenamiento y presupuesto de ejemplos documentados y auditables (hashes de checkpoint y dataset).
- Manipulación robótica asistida por humanos: la política está entrenada en tareas del benchmark HARP, orientado a escenarios donde el robot opera junto a personas, con percepción de cámara frontal y de muñeca.
- Control de brazo Franka en laboratorio: al predecir posiciones absolutas de articulaciones (`qpos_target_abs`), se integra directamente en stacks de control que aceptan comandos de posición a 20 Hz.
- Investigación en aprendizaje por imitación: permite reproducir el entrenamiento con el dataset público `zhouqh/harp_vla_data` y el runtime fijado, aislando el efecto de cambios en arquitectura o datos.
- Evaluación de generalización entre tareas: al cubrir 37 tareas con 36 instrucciones, se puede medir la transferencia de una sola política conjunta frente a políticas por tarea.
- Prototipado de pipelines VLA en LeRobot: el checkpoint se carga con `make_policy_from_pretrained` y sirve como plantilla para sustituir el experto de acciones o el codificador visual.
- Auditoría de reproducibilidad: los ficheros `checkpoint_manifest.json`, `SHA256SUMS` y `training_provenance.json` permiten verificar la integridad del checkpoint en entornos de producción o revisión por pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de entrenamiento y el checkpoint, pero no incluye tasas de éxito ni métricas de evaluación sobre las 37 tareas de HARP-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,12 GiB en safetensors (450 M parámetros en fp32); en fp16/bf16 la huella de pesos ronda 0,9 GB, y con activaciones y buffers de imagen (dos cámaras a 256×256, redimensionado a 512×512) se estima un uso total en el rango de 2-4 GB, aunque no se dispone de medición publicada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se realizó en NVIDIA B200 (4 nodos × 8 GPU), pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; no hay datos publicados de latencia en estas tarjetas.
- Opciones de despliegue: LeRobot (`make_policy_from_pretrained`), que es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son aplicables a una política de control robótico.
- Latencia y throughput: no disponibles. La política ejecuta 10 pasos de inferencia por chunk de 50 acciones, lo que en principio permite control a 20 Hz si la latencia por chunk se mantiene por debajo de 2,5 s, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA (este checkpoint) | 450 M | 1 paso de observación, 2 cámaras 256×256, instrucción de 48 tokens | VLA con experto de acciones y cross-attention | No disponible | Hugging Face (`zhouqh/harp-bench-smolvla`) |
| ACT | No disponible en la información | No disponible | Baseline LeRobot en HARP-Bench | No disponible | Referenciado en el benchmark HARP |
| Diffusion Policy | No disponible en la información | No disponible | Baseline LeRobot en HARP-Bench | No disponible | Referenciado en el benchmark HARP |
| π0 | No disponible en la información | No disponible | Baseline LeRobot en HARP-Bench | No disponible | Referenciado en el benchmark HARP |

Los cuatro modelos se entrenaron con el mismo presupuesto de 6.400.000 ejemplos y el mismo protocolo, lo que hace la comparación metodológicamente limpia, pero no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling; usarlo fuera de control robótico no tiene sentido.
- Específico de hardware: las acciones son posiciones absolutas de articulaciones de un brazo Franka; no es transferible sin recalibración a otros robots o esquemas de acción.
- Entrenado solo con demostraciones (imitación pura): no hay RLHF ni DPO, por lo que puede fallar fuera de la distribución de las 37 tareas del benchmark.
- Licencia de la política no disponible: antes de uso comercial es imprescindible contactar con el autor; la licencia MIT del dataset no se extiende automáticamente a los pesos.
- Idiomas soportados no disponibles: las instrucciones se limitan a las 36 del benchmark y a 48 tokens de tokenizador.
- No debe describirse como fine-tune de SmolVLM2: los pesos del VLM no se cargaron (`load_vlm_weights=false`), por lo que las capacidades lingüísticas del VLM original no están garantizadas.
- Checkpoint solo de inferencia: no se publican estados de optimizador ni RNG, por lo que no se puede reanudar el entrenamiento desde este repositorio.
- Riesgo de sobreajuste al renderizado NYX y al esquema `vla_steps_v2_qpos_target`: la apariencia visual sintética del dataset puede no transferir a cámaras reales sin ajuste fino.
- Sin métricas publicadas: no hay tasas de éxito ni comparativas numéricas con los otros baselines, lo que limita la evaluación objetiva.
- Sesgos: no documentados; al ser un modelo de control entrenado con datos sintéticos, puede heredar sesgos del renderizador y de la distribución de tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhouqh/harp-bench-smolvla
- Dataset fuente: https://huggingface.co/datasets/zhouqh/harp_vla_data
- Revisión fijada del dataset: https://huggingface.co/datasets/zhouqh/harp_vla_data/tree/46691c4098ae2ca46a131745d1fe386d63a3fc33
- Paper HARP-Bench: https://arxiv.org/abs/2611.11123
- Código del benchmark: https://github.com/UMass-Embodied-AGI/harp
- Sitio web del benchmark: https://harp-bench.vercel.app/
