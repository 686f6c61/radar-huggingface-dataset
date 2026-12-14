# zhouqh/harp-bench-pi0

## Resumen

HARP-Bench π0 es un checkpoint de política de manipulación robótica basado en la arquitectura π0 de Physical Intelligence, publicado por el usuario zhouqh como uno de los cuatro baselines de LeRobot (junto con ACT, Diffusion Policy y SmolVLA) del benchmark HARP-Bench. Este benchmark evalúa la manipulación robótica en entornos donde el robot opera junto a personas, y el modelo se ha entrenado de forma conjunta sobre las 37 tareas del benchmark.

El modelo parte de `lerobot/pi0_base` y se ha afinado mediante imitation learning sobre el dataset `zhouqh/harp_vla_data`, que contiene 11.100 episodios y 4.373.192 frames de un robot Franka renderizado con NYX. La política predice posiciones absolutas de las articulaciones del Franka más el estado del gripper (dimensión de acción 8), a partir de observaciones visuales (cámara frontal y muñeca derecha) y el estado del robot.

Es relevante porque proporciona un punto de referencia reproducible y auditado (con hashes SHA-256 del dataset, configuración y checkpoint) para comparar políticas VLA en tareas de manipulación colaborativa humano-robot. El checkpoint final corresponde al paso 100.000 de entrenamiento y consume exactamente 6,4 millones de ejemplos, con una arquitectura PaliGemma (Gemma 2B) como codificador visión-lenguaje y un experto de acción Gemma 300M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0 (vision-language-action): PaliGemma (`gemma_2b`) como columna vertebral visión-lenguaje + experto de acción (`gemma_300m`) con flow matching |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `tokenizer_max_length` = 48 tokens; `n_obs_steps` = 1 |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bfloat16) |
| Idiomas soportados | no disponible (instrucciones en inglés según el dataset: 36 instrucciones de lenguaje) |
| Licencia | no disponible (la licencia del dataset fuente es MIT en la revisión fijada; la del modelo no se especifica) |
| Formato de pesos | safetensors (payload `pretrained_model/` de LeRobot, 8,28 GiB) |

## Arquitectura y entrenamiento

La política sigue la arquitectura π0: un modelo visión-lenguaje PaliGemma con variante `gemma_2b` procesa las imágenes (cámara base, muñeca izquierda y muñeca derecha, cada una a 3×224×224) junto con la instrucción de lenguaje (máximo 48 tokens) y el estado del robot (dimensión 32). Un experto de acción `gemma_300m` genera acciones mediante flow matching con 10 pasos de inferencia, produciendo chunks de 50 acciones (`chunk_size` = 50, `n_action_steps` = 50). La salida son 8 dimensiones: 7 posiciones absolutas de articulaciones del Franka más el estado del gripper. El encoder visual no está congelado (`freeze_vision_encoder` = false) y no se entrena solo el experto (`train_expert_only` = false).

El entrenamiento se realizó con imitation learning sobre el dataset `zhouqh/harp_vla_data` (LeRobot v3, `qpos_target_abs`, 20 Hz, backend PyAV), que cubre 37 tareas con 300 episodios por tarea. Se consumieron exactamente 6.400.000 ejemplos (aproximadamente 1,46 pasadas sobre los 4.373.192 frames), con 100.000 pasos de optimizador, batch global de 64 en 4 nodos × 8 GPUs NVIDIA B200, AdamW con learning rate 2,5e-05, weight decay 0,01, grad clip 1,0 y scheduler cosine decay con warmup de 1.000 pasos y decaimiento hasta 2,5e-06 en 30.000 pasos. Se usó precisión mixta desactivada (`use_amp=false`), sin aumento de imagen, semilla 1000 y normalización MEAN_STD para acción y estado, IDENTITY para visual. Las acciones relativas permanecieron desactivadas.

## Capacidades

- Predicción de acciones de manipulación robótica: genera chunks de 50 acciones absolutas de articulaciones del Franka más gripper a partir de observaciones visuales y estado del robot.
- Percepción visual multi-cámara: procesa tres vistas RGB (base, muñeca izquierda y muñeca derecha) a 224×224.
- Condicionamiento por instrucción de lenguaje: soporta 36 instrucciones de lenguaje distintas asociadas a las 37 tareas del benchmark.
- Ejecución de tareas de manipulación colaborativa humano-robot en el benchmark HARP-Bench.
- Integración con LeRobot: se carga mediante `make_policy_from_pretrained` y es compatible con el ecosistema LeRobot v3.
- Inferencia con flow matching en 10 pasos, adecuada para control a 20 Hz.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito; es una política de acción, no un modelo conversacional.

## Casos de uso

- Evaluación comparativa de políticas VLA: sirve como baseline π0 reproducible para comparar ACT, Diffusion Policy y SmolVLA en las 37 tareas de HARP-Bench, con protocolo de entrenamiento y presupuesto de ejemplos idénticos.
- Manipulación colaborativa humano-robot: el modelo está entrenado específicamente en tareas donde el robot opera junto a personas, por lo que es adecuado para experimentos de seguridad y coordinación en entornos compartidos.
- Investigación en imitation learning: permite reproducir el entrenamiento (6,4 M de ejemplos, 100.000 pasos) y analizar el efecto del presupuesto de datos frente a épocas completas.
- Control de robot Franka en simulación: predice posiciones absolutas de articulaciones a 20 Hz, integrable en bucles de control con el renderizador NYX.
- Benchmarking de eficiencia de políticas VLA: con 4.028 M de parámetros y flow matching de 10 pasos, sirve para medir latencia y throughput en hardware B200 frente a alternativas más ligeras como SmolVLA.
- Auditoría y reproducibilidad: los hashes SHA-256 del dataset, la configuración y el checkpoint permiten verificar la procedencia y repetir experimentos en producción o publicación.
- Estudio de generalización multi-tarea: al entrenarse conjuntamente en 37 tareas, permite analizar transferencia entre tareas y el efecto de instrucciones de lenguaje compartidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 8,28 GiB de pesos, por lo que se requiere al menos ~9-10 GB de VRAM para cargar el modelo en precisión nativa; no se dispone de estimaciones para cuantizaciones alternativas.
- GPU recomendadas: el entrenamiento usó 4 nodos × 8 NVIDIA B200; para inferencia se recomienda una GPU con al menos 16 GB de VRAM (A100, H100, L40S, RTX 4090) para margen sobre el payload de pesos.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080 Super, RTX 3090) en bfloat16; no se dispone de datos para GPUs con menos VRAM.
- Opciones de despliegue: LeRobot (`make_policy_from_pretrained`), con un checkout compatible con la configuración incluida. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, ya que es una política de acción y no un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la información proporcionada; el control opera a 20 Hz y la inferencia usa 10 pasos de flow matching, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Bench π0 (este) | 4.028 M | 48 tokens de instrucción, 1 paso de observación | Manipulación Franka, 37 tareas | no disponible | Hugging Face (`zhouqh/harp-bench-pi0`) |
| HARP-Bench ACT | no disponible | no disponible | Manipulación Franka, 37 tareas | no disponible | Baseline del mismo benchmark |
| HARP-Bench Diffusion Policy | no disponible | no disponible | Manipulación Franka, 37 tareas | no disponible | Baseline del mismo benchmark |
| HARP-Bench SmolVLA | no disponible | no disponible | Manipulación Franka, 37 tareas | no disponible | Baseline del mismo benchmark |

No se dispone de datos de rendimiento comparativo entre estos baselines en la información proporcionada.

## Limitaciones y advertencias

- Es una política de acción específica para el robot Franka y el renderizador NYX; no es un modelo de lenguaje general ni un asistente conversacional.
- El espacio de acciones está fijado a 8 dimensiones (7 articulaciones absolutas + gripper) y el estado a 32 dimensiones; no es directamente reutilizable en otras morfologías sin reentrenamiento.
- El contexto de instrucción es muy corto (48 tokens) y las instrucciones están en inglés; no se documenta soporte multilingüe.
- No se especifica la licencia del modelo; la licencia MIT del dataset fuente no implica necesariamente la del checkpoint. Verificar antes de uso comercial.
- Riesgo de alucinación en el sentido de acciones no válidas o fuera de distribución si la escena difiere del dataset de entrenamiento (renderizado NYX, 37 tareas concretas).
- El checkpoint es solo de inferencia: no incluye archivos de optimizador ni RNG (`training_state/` no publicado), por lo que no sirve para reanudar entrenamiento.
- El entrenamiento usó `use_amp=false` y no se publican métricas de éxito por tarea, lo que limita la evaluación objetiva sin ejecutar el benchmark.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre un dataset sintético renderizado, puede presentar brecha de simulación a realidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhouqh/harp-bench-pi0
- Dataset: https://huggingface.co/datasets/zhouqh/harp_vla_data
- Revisión fijada del dataset: https://huggingface.co/datasets/zhouqh/harp_vla_data/tree/46691c4098ae2ca46a131745d1fe386d63a3fc33
- Benchmark HARP-Bench: https://harp-bench.vercel.app/
- Paper: https://arxiv.org/abs/2611.11123
- Código: https://github.com/UMass-Embodied-AGI/harp
- Modelo base: https://huggingface.co/lerobot/pi0_base
