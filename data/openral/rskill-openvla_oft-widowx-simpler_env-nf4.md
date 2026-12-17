# OpenRAL/rskill-openvla_oft-widowx-simpler_env-nf4

## Resumen
rskill-openvla_oft-widowx-simpler_env-nf4 es un empaquetado de OpenRAL de un modelo de vision-language-action (VLA) basado en OpenVLA-OFT, entrenado con PPO sobre ManiSkill3 y adaptado para el entorno de simulacion SimplerEnv WidowX (tarea carrot-on-plate). El modelo original proviene de RLinf (`RLinf/RLinf-OpenVLAOFT-PPO-ManiSkill3-25ood`) y parte de un backbone de 7,5 B parametros con arquitectura de transformer multimodal disenado para generar acciones discretas de manipulacion robotica a partir de una imagen RGB y una instruccion en lenguaje natural.

Su relevancia radica en que demuestra un flujo completo de entrenamiento por refuerzo (PPO) sobre politicas VLA y su despliegue cuantizado en 4 bits (NF4) en GPUs de 8 GB, algo poco habitual en modelos de este tamano para robotica. El checkpoint esta especializado en el embodiment WidowX 250 S (configuracion Bridge V2) y expone un contrato de observacion-accion concreto: una unica imagen 224x224, prompt textual y salida de 256-bin discrete action tokens que se decodifican a deltas de efector final mas gripper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language-action (OpenVLA-OFT, backbone de 7,5 B) |
| Parametros totales | 7,5 B (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts con max_length=30 en generate_action_verl) |
| Tipos de cuantizacion | int4 (NF4) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (carga via transformers custom-code, trust_remote_code) |

## Arquitectura y entrenamiento
El modelo es una politica VLA de tipo OpenVLA-OFT (arXiv:2502.19645) con un backbone de 7,5 B parametros. Recibe una imagen RGB de 224x224 (tercera vista de SimplerEnv, mapeada a `camera1`) y un prompt textual con la instruccion; no usa propiocepcion (`use_proprio=False`). La salida son 256-bin discrete action tokens decodificados a `[-1, 1]` y desnormalizados con las estadisticas `unnorm_key=bridge_orig` (BOUNDS_Q99) para producir 6 deltas de efector final (3 de posicion y 3 de rotacion) mas el gripper. Se usa un action chunk de 8x7 dimensiones replayed open-loop.

El entrenamiento parte del base `Haozhan72/Openvla-oft-SFT-libero-goal-trajall`, sobre el que se aplica LoRA SFT en ManiSkill y posteriormente PPO sobre `PutOnPlateInScene25Main-v3` con WidowX 250 S. Segun el model-index de RLinf, el exito en entrenamiento es 0,977; en evaluacion OOD: vision 0,921, semantica 0,648 y posicion 0,736. La generacion de acciones usa `generate_action_verl` con prompts right-padded (`max_length=30`), muestreo con temperatura 0,6, torch seed 0, `action_scale=2.0` en las seis primeras dimensiones y umbral binario de gripper 0,5.

## Capacidades
- Generacion de acciones de manipulacion robotica (deltas de efector final 6D mas gripper) a partir de imagen RGB e instruccion textual.
- Control end-effector delta con normalizacion `bridge_orig` y action chunking de 8 pasos.
- Seguimiento de instrucciones en ingles (idioma `en`).
- Especializacion en tareas de manipulacion tipo pick-and-place (carrot-on-plate en SimplerEnv WidowX).
- Soporte de carga via transformers custom-code (`AutoModelForVision2Seq` + `trust_remote_code`).
- No dispone de tool calling, agentes multi-paso, vision generativa ni modo de razonamiento explicito: es una politica VLA cerrada.

## Casos de uso
- Evaluacion de politicas VLA en simulacion: ejecutar la tarea `simpler_env/widowx_carrot_on_plate` en SimplerEnv para comparar el efecto del PPO y de la cuantizacion NF4 frente al checkpoint upstream.
- Investigacion en RL para robotica: usar el checkpoint como referencia de un pipeline RLinf + PPO sobre ManiSkill3 y reproducir el protocolo en entornos dedicados.
- Prototipado de control WidowX 250 S: servir como politica base en setups Bridge V2 de mesa plana con una unica camara RGB de al menos 224x224.
- Validacion de cuantizacion en hardware limitado: probar el comportamiento de un VLA de 7,5 B en NF4 sobre GPUs de 8 GB (por ejemplo RTX 4070 Laptop) midiendo tasa de exito.
- Benchmarking de SimplerEnv: integrar el rSkill en `openral benchmark run --suite simpler_env_widowx` para obtener metricas reproducibles con semillas fijas.
- Estudio de generalizacion OOD: analizar la caida de rendimiento entre vision (0,921), posicion (0,736) y semantica (0,648) reportada por RLinf.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| SimplerEnv `widowx_carrot_on_plate` (NF4, RTX 4070 Laptop 8 GB) | 2/5 (40%) | 5 episodios, seeds 0..4, horizonte 60 pasos, `generate_action_verl`, torch seed 0, `action_scale=2.0` |
| SimplerEnv `widowx_carrot_on_plate` sin transformacion RLinf | 0/5 | Indicado en la model card |
| RLinf train success (`PutOnPlateInScene25Main-v3`) | 0,977 | Datos del model-index de RLinf |
| RLinf OOD vision / semantic / position | 0,921 / 0,648 / 0,736 | Datos del model-index de RLinf |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La model card indica que el registro exacto de `PutOnPlateInScene25Main-v3` requiere assets de RLinf ausentes en el checkout publico y que esos numeros no se reclaman localmente.

## Requisitos de hardware
- VRAM estimada: la model card declara `min_vram_gb: 16.8` en metadatos, aunque el empaquetado NF4 esta pensado para hosts de 8 GB; la validacion local se hizo en una RTX 4070 Laptop de 8 GB.
- GPU recomendadas: RTX 4070 Laptop (8 GB) verificada; GPUs de 16 GB o mas (A100, H100, RTX 4090) son adecuadas para bf16 o mayor margen.
- Consumer GPU: si, cabe en GPUs de 8 GB con NF4 y el allocator CUDA expandable-segments.
- Opciones de despliegue: carga in-process via transformers custom-code (`AutoModelForVision2Seq` + `trust_remote_code`, con `OPENRAL_ALLOW_REMOTE_CODE=1`) dentro del adapter `openvla` de OpenRAL; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia: `latency_ms: 2000.0` segun metadatos.
- Requisitos de entorno: el checkpoint RLinf requiere transformers de la era 4.40, mientras que el workspace por defecto de OpenRAL fija transformers 5.3; se recomienda un entorno dedicado.
- Cuantizacion: NF4 (int4) solo disponible con OpenRAL Pro segun ADR-0123; OpenRAL open source carga unicamente fp32, fp16 y bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-openvla_oft-widowx-simpler_env-nf4 (este) | 7,5 B | no disponible | 40% en SimplerEnv WidowX carrot-on-plate (NF4, 5 episodios) | MIT | Hugging Face, requiere OpenRAL Pro para NF4 |
| RLinf/RLinf-OpenVLAOFT-PPO-ManiSkill3-25ood (upstream) | 7,5 B (mismo backbone) | no disponible | train 0,977; OOD vision 0,921 / semantic 0,648 / position 0,736 | MIT | Hugging Face |
| Haozhan72/Openvla-oft-SFT-libero-goal-trajall (base SFT) | 7,5 B (mismo backbone) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras familias VLA (por ejemplo Octo o RT-2) mas alla de la referencia al paper OpenVLA-OFT.

## Limitaciones y advertencias
- Es una politica especializada en un unico embodiment (WidowX 250 S, Bridge V2) y una unica tarea evaluada (`widowx_carrot_on_plate`); no debe usarse con Panda, PickCube u otras configuraciones, ya que el task-data gate rechaza ese emparejamiento.
- Requiere OpenRAL Pro para cargar pesos NF4 (int4); la version open source de OpenRAL solo admite fp32, fp16 y bf16.
- Dependencia de transformers de la era 4.40, incompatible con el pin 5.3 del workspace por defecto de OpenRAL; requiere entorno aislado.
- Requiere `trust_remote_code` y la variable `OPENRAL_ALLOW_REMOTE_CODE=1`, con el riesgo de seguridad que implica ejecutar codigo remoto.
- Tasa de exito local baja (40% en 5 episodios) y 0/5 sin la transformacion de acciones de RLinf; los resultados tienen alta varianza por el numero reducido de episodios.
- El checkpoint upstream `PutOnPlateInScene25Main-v3` no se pudo reproducir localmente por falta de assets de RLinf; los numeros de train/OOD provienen del model-index upstream.
- Solo soporta ingles (`en`) y una unica entrada visual RGB sin propiocepcion.
- Riesgo de alucinacion de acciones o planes no validos en escenarios fuera de distribucion (caida OOD semantica a 0,648).
- La model card esta truncada en la seccion de licencia ("The OpenRAL packaging is Ap..."); no se puede confirmar el texto completo de la nota de licencia del empaquetado.

## Enlaces
- Hugging Face: https://huggingface.co/OpenRAL/rskill-openvla_oft-widowx-simpler_env-nf4
- Modelo upstream RLinf: https://huggingface.co/RLinf/RLinf-OpenVLAOFT-PPO-ManiSkill3-25ood
- Base SFT: https://huggingface.co/Haozhan72/Openvla-oft-SFT-libero-goal-trajall
- OpenVLA-OFT: https://openvla-oft.github.io/
- Paper OpenVLA-OFT: https://arxiv.org/abs/2502.19645
- SimplerEnv: https://github.com/simpler-env/SimplerEnv
- Video de demostracion: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/simpler-env_openvla-widowx-nf4_success/full.mp4
- Catalogo OpenRAL rSkills: https://openral.com/rskills
