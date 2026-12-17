# OpenRAL/rskill-smolvla-franka_panda-libero_spatial-bf16

## Resumen

`rskill-smolvla-franka_panda-libero_spatial-bf16` es un paquete de la familia OpenRAL rSkill que envuelve el modelo SmolVLA (Vision-Language-Action) de aproximadamente 450 millones de parametros, afinado sobre el benchmark LIBERO de manipulacion de sobremesa. Lo publica OpenRAL, autor del framework de agentes roboticos del mismo nombre, y el modelo subyacente procede de `lerobot/smolvla_libero`, a su vez derivado de `lerobot/smolvla_base` y descrito en el paper arXiv:2506.01844 (*SmolVLA: Efficient Vision-Language-Action Model*).

El paquete no copia los pesos: aporta un manifiesto `rskill.yaml` que anade comprobacion de capacidades, exposicion de licencia, presupuestos de latencia e integracion con el registro local de OpenRAL. El modelo resuelve el problema de traducir observaciones multimodales (dos vistas RGB mas estado propioceptivo de 8 dimensiones y una instruccion en lenguaje natural) en acciones de efector final para un brazo Franka Panda en simulacion LIBERO.

Es relevante porque demuestra que un VLA de menos de 500 millones de parametros, con solo 1,2 GB de VRAM en bf16 y unos 150 ms de latencia declarados, puede ejecutarse en una GPU de consumo (RTX 3060 o 4060 Ti) dentro de un flujo de agente robotico con control de licencia y presupuesto de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA, con flow matching para generacion de acciones |
| Parametros totales | ~450 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (por defecto); no se documentan otras |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | pesos PyTorch/LeRobot referenciados en `hf://lerobot/smolvla_libero` (el paquete rSkill no incluye los pesos) |

Datos adicionales del manifiesto:

| Campo | Valor |
|---|---|
| `model_family` | smolvla |
| `role` / `kind` | s1 / vla |
| `runtime` | pytorch |
| `quantization.dtype` | bf16 |
| `min_vram_gb` | bf16: 1.2 |
| `latency_ms` | 150.0 |
| `embodiment_tags` | franka_panda |
| `version` | 0.1.0 |
| `pipeline_tag` | robotics |
| Libreria | lerobot |
| Dataset de entrenamiento | HuggingFaceVLA/libero |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que combina un codificador visual y de lenguaje con un cabezal de acciones generado mediante flow matching. En esta variante afinada sobre LIBERO, la politica consume dos vistas RGB (camara cenital y camara de muneca, 224x224 como minimo), un vector de estado propioceptivo de 8 dimensiones (`libero_eef8d`: posicion del efector final, eje-angulo y pinza) y una cadena de tarea en lenguaje natural. La salida es una accion de 7 dimensiones por paso en representacion `delta_ee_6d_plus_gripper`, es decir, un delta 6D de efector final en espacio de control OSC con escala `[0.05, 0.05, 0.05, 0.5, 0.5, 0.5]` mas el valor de pinza.

El entrenamiento se realizo sobre el conjunto `HuggingFaceVLA/libero`, que cubre cuatro suites de LIBERO con diez tareas cada una, segun la model card. El preprocesado incluye rotacion de imagenes 180 grados (`image_preprocessing.flip_180: true`) para coincidir con la convencion de LIBERO. La generacion de acciones usa chunking: `chunk_size` de 50 pasos, de los cuales se replanifican 25 por inferencia (`n_action_steps: 25`, medio chunk) con 10 pasos de flow matching. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas de efector final (7 dimensiones por paso) a partir de observaciones visuales y estado propioceptivo.
- Comprension de instrucciones en lenguaje natural en ingles para especificar la tarea de manipulacion.
- Procesamiento multimodal con dos camaras RGB simultaneas (vista cenital y de muneca) a resolucion minima de 224x224.
- Action chunking con planificacion de 50 pasos y ejecucion de 25 por inferencia, lo que reduce la frecuencia de replanificacion.
- Generacion de acciones mediante flow matching con 10 pasos de integracion.
- Integracion con el framework OpenRAL mediante manifiesto rSkill: comprobacion de capacidades, exposicion de licencia y presupuesto de latencia.
- Soporte de un unico embodiment validado: Franka Panda en simulacion LIBERO (`franka_panda`).
- No se documentan capacidades de tool calling, razonamiento multi-paso generico, vision general fuera del bucle de control ni audio.

## Casos de uso

- Evaluacion de politicas VLA en el benchmark LIBERO: el paquete permite lanzar `openral benchmark run` sobre las cuatro suites de LIBERO para medir tasas de exito de manipulacion de sobremesa sin reentrenar, gracias a que el checkpoint envuelto coincide con la configuracion del paper en los cinco campos de arquitectura.
- Prototipado de agentes roboticos en simulacion: con `openral sim run` se puede conectar el modelo a un simulador y obtener el estado de 8 dimensiones directamente, lo que simplifica iterar sobre tareas de pick-and-place antes de pasar a hardware.
- Control de brazo Franka Panda en laboratorio con hardware de consumo: al requerir solo 1,2 GB de VRAM en bf16 y unos 150 ms de latencia declarados, cabe en una RTX 3060 o 4060 Ti y permite montar una estacion de manipulacion economica.
- Investigacion sobre action chunking y flow matching: los parametros `chunk_size: 50`, `n_action_steps: 25` y 10 pasos de flow matching son configurables en el manifiesto, lo que facilita estudios de compromiso entre frecuencia de replanificacion y coste computacional.
- Integracion en pipelines de robotica con requisitos de licencia: el manifiesto expone la licencia Apache-2.0 y el rol `s1`/`vla`, de modo que un sistema de orquestacion puede verificar automaticamente que el modelo cumple las restricciones de uso comercial antes de desplegarlo.
- Despliegue con monitor de recompensa acoplado: el paquete declara un `reward_rskill_name` (`OpenRAL/rskill-robometer_4b-any-general-nf4`) que se carga junto al VLA, util para evaluar trayectorias en linea; se recomienda al menos 4 GiB de VRAM para que ambos convivan.
- Ejecucion en entornos sin GPU: el modo `--device cpu` permite validar el flujo completo en CPU a costa de una inferencia aproximadamente 20 veces mas lenta, adecuado para pruebas de integracion en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint coincide con la configuracion reportada en el paper arXiv:2506.01844 en los cinco campos de arquitectura y que existe una ejecucion de ejemplo grabada de una episodio exitoso en la tarea `libero-object`, pero no incluye cifras de tasa de exito ni tablas comparativas.

Datos de rendimiento declarados en el manifiesto:

| Metrica | Valor |
|---|---|
| Latencia | 150 ms (declarada) |
| VRAM minima (bf16) | 1,2 GB |
| Peso en carga | 0,93 GB (medido en RTX 4070) |
| Aceleracion con `torch.compile` | -15% a -25% de latencia tras warm-up |
| Aceleracion con bf16 frente a fp32 | -30% de VRAM, -10% a -20% de latencia |
| Inferencia en CPU | ~20x mas lenta |

## Requisitos de hardware

- VRAM estimada: 1,2 GB en bf16 segun el manifiesto; 0,93 GB de pesos en carga medidos en una RTX 4070. Se recomienda un minimo de 4 GiB para que el monitor de recompensa acoplado (`OpenRAL/rskill-robometer_4b-any-general-nf4`) pueda residir en la misma GPU.
- GPU recomendadas: RTX 3060 o RTX 4060 Ti como opcion recomendada por el autor; cualquier GPU CUDA con al menos 2 GiB de VRAM como minimo.
- Cabe en GPU de consumo: si, en RTX 3060, 4060 Ti y 4070, entre otras.
- RAM: 4 GiB minimo, 16 GiB recomendado.
- Almacenamiento: 2 GiB para los pesos, SSD recomendado.
- Opciones de despliegue: runtime PyTorch a traves de LeRobot y del framework OpenRAL (`openral rskill install`, `rSkill.from_pretrained`, `openral sim run`, `openral deploy sim`, `openral benchmark run`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable en un modelo VLA.
- Latencia y throughput: 150 ms declarados por inferencia; no se proporciona throughput en acciones por segundo. `torch.compile(policy, mode="reduce-overhead")` reduce la latencia entre un 15% y un 25% tras el warm-up.
- Fallback en CPU: disponible con `--device cpu`, aproximadamente 20 veces mas lento.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de otros modelos en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales conocidas de la familia SmolVLA y de alternativas VLA de proposito general.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rskill-smolvla-franka_panda-libero_spatial-bf16 | ~450 M | no disponible | Apache-2.0 | Hugging Face (manifiesto rSkill) | Afinado para LIBERO, embodiment franka_panda |
| lerobot/smolvla_libero | ~450 M | no disponible | Apache-2.0 | Hugging Face | Modelo upstream que este paquete envuelve |
| lerobot/smolvla_base | ~450 M | no disponible | Apache-2.0 | Hugging Face | Modelo base antes del afinado en LIBERO |
| OpenVLA y similares | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion recibida |

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para el benchmark LIBERO en simulacion con un brazo Franka Panda; no hay evidencia en la informacion disponible de transferencia a otros robots ni a entornos reales.
- Solo se declara el idioma ingles para las instrucciones de tarea.
- El paquete no incluye los pesos: depende de resolver `hf://lerobot/smolvla_libero` en tiempo de carga, por lo que requiere acceso a Hugging Face o un clon local.
- La inferencia en CPU es aproximadamente 20 veces mas lenta, lo que la hace inviable para control en tiempo real.
- El despliegue carga un monitor de recompensa adicional de 4B parametros en nf4; si se ignora ese requisito de VRAM, el consumo real supera el `min_vram_gb` de 1,2 GB declarado para el VLA.
- La latencia de 150 ms es un valor declarado en el manifiesto y no se acompana de metodologia de medicion ni de hardware de referencia.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez fuera de LIBERO.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar por separado las condiciones de los pesos upstream y del monitor de recompensa acoplado.
- El preprocesado exige rotar las imagenes 180 grados; omitirlo degrada el rendimiento sin aviso.
- La resolucion minima de las camaras es 224x224 y el estado propioceptivo debe tener exactamente 8 dimensiones en el formato `libero_eef8d`.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-smolvla-franka_panda-libero_spatial-bf16
- Modelo upstream: https://huggingface.co/lerobot/smolvla_libero
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Dataset LIBERO: https://huggingface.co/datasets/HuggingFaceVLA/libero
- Proyecto LIBERO: https://libero-project.github.io/
- Framework OpenRAL: https://github.com/OpenRAL/openral
- Catalogo de rSkills: https://openral.com/rskills
- Video de ejemplo: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/libero-object_smolvla_success/full.mp4
