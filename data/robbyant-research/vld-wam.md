# Robbyant-Research/VLD-WAM

## Resumen

VLD-WAM (Visual Latent Dynamics for World-Action Modeling) es una familia de políticas robóticas de tipo vision-language-action (VLA) desarrollada por Robbyant-Research que aprende dinámicas latentes visuales a lo largo del tiempo físico para guiar el aprendizaje de acciones. El modelo parte de Qwen3-VL-2B-Instruct congelado como backbone de visión-lenguaje, un teacher visual congelado (LingBot-Vision-ViT-Large) y una política de acción DiT-L compuesta por 12 capas compartidas seguidas de 4 capas MoT (Mixture-of-Transformers).

La propuesta se enmarca en el artículo "Beyond Generative Modeling: Harnessing Visual Latent Dynamics for Action Learning" (arXiv:2612.07087) y se distribuye como cuatro checkpoints especializados por benchmark de manipulación: RoboCasa-GR1, LIBERO (y LIBERO-Plus), Simpler-Env (Bridge + Fractal) y RoboTwin 2.0. El repositorio ocupa 24,9 GB e incluye pesos en formato PyTorch (`pytorch_model.pt`), configuración YAML y estadísticas de normalización por política.

Es relevante porque propone una alternativa a los enfoques generativos de world models: en lugar de predecir píxeles futuros, modela la evolución latente visual para condicionar la política de acción, reduciendo el coste computacional y mejorando la generalización en tareas de manipulación con horizonte corto (8 o 16 pasos según el checkpoint).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: backbone VLM Qwen3-VL-2B-Instruct + teacher visual congelado LingBot-ViT-Large + política de acción DiT-L (12 capas compartidas + 4 capas MoT) |
| Parametros totales | no disponible (el repo pesa 24,9 GB, incluye 4 checkpoints) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.pt`) + `config.yaml` + `dataset_statistics.json` |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct, robbyant/lingbot-vision-vit-large |
| Pipeline | robotics |
| Horizonte de accion | 8/8 (RoboCasa, LIBERO, Simpler-Env) y 16/16 (RoboTwin) |
| Stride de video | 1 (RoboCasa, LIBERO, Simpler-Env); 2 (RoboTwin) |
| Dataset | Robbyant-Research/VLD-WAM-Data |

## Arquitectura y entrenamiento

VLD-WAM es una política de manipulación robótica que combina tres componentes: (1) un VLM congelado Qwen3-VL-2B-Instruct que procesa la instrucción de tarea y la observación visual actual; (2) un teacher visual congelado LingBot-Vision-ViT-Large que aporta representaciones latentes de la escena; y (3) una política de acción DiT-L (Diffusion Transformer de tamaño Large) con 12 capas compartidas seguidas de 4 capas MoT (Mixture-of-Transformers). La inferencia usa la observación actual, la instrucción de la tarea y, cuando está configurado, el estado del robot.

La innovación central es el aprendizaje de dinámicas latentes visuales en tiempo físico: en lugar de un world model generativo que prediga frames futuros en espacio de píxeles, el modelo predice y aprovecha la evolución de representaciones latentes para guiar la predicción de acciones. Los datos de entrenamiento provienen de simuladores de manipulación (RoboCasa-GR1 con 1000 demostraciones por tarea, LIBERO, Bridge + Fractal para Simpler-Env y RoboTwin 2.0 clean) y se han publicado en el dataset Robbyant-Research/VLD-WAM-Data. Los checkpoints se entrenaron con semilla 42 (RoboCasa, LIBERO, RoboTwin) y semilla 43 (Simpler-Env). No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Planificación y ejecución de acciones de manipulación robótica a partir de instrucciones en lenguaje natural (vision-language-action).
- Razonamiento visual-lenguaje sobre la observación actual mediante el backbone Qwen3-VL-2B-Instruct.
- Predicción de acciones en horizonte corto: 8 pasos por ejecución (RoboCasa, LIBERO, Simpler-Env) o 16 pasos (RoboTwin).
- Aprendizaje de dinámicas latentes visuales para anticipar la evolución del entorno sin generar píxeles.
- Condicionamiento por estado del robot cuando la configuración lo permite.
- Capacidades multilingües: únicamente inglés (`en`).
- Soporte de tool calling, agentes multi-paso o modo thinking: no disponible en la información proporcionada (el modelo está orientado a control robótico, no a conversación general).
- Capacidades de visión heredadas del backbone Qwen3-VL-2B-Instruct, orientadas a la percepción de la escena de manipulación.

## Casos de uso

- Manipulación robótica en simulación RoboCasa-GR1: el checkpoint `vldwam_ff_robocasa_lingbot_l` se evalúa sobre tareas de manipulación doméstica con 1000 demostraciones por tarea y horizonte de 8 pasos, adecuado para prototipado de políticas en entornos con brazo GR1.
- Evaluación comparativa en LIBERO y LIBERO-Plus: el checkpoint `vldwam_ff_libero_lingbot_l` está entrenado y evaluado en LIBERO, un benchmark estándar de manipulación lifelong, útil para comparar metodologías VLA en condiciones controladas.
- Generalización entre robots en Simpler-Env: el checkpoint `vldwam_ff_simpler_lingbot_l`, entrenado con Bridge + Fractal, se evalúa en Google Robot y WidowX, lo que permite estudiar transferencia entre morfologías.
- Manipulación bimanual en RoboTwin 2.0: el checkpoint `vldwam_ff_robotwin_lingbot_l` con horizonte 16 y stride 2 está pensado para tareas bimanuales en RoboTwin 2.0 tanto en condiciones clean como random.
- Investigación en world models latentes: la arquitectura permite estudiar si las dinámicas latentes visuales superan a los world models generativos en aprendizaje de acciones, con código y datos liberados para reproducibilidad.
- Integración como política de referencia en pipelines de evaluación robótica: los launchers `scripts/eval/robocasa.sh`, `libero.sh`, `simpler.sh` y `robotwin.sh` permiten desplegar servidores de política y workers de simulador en GPUs disponibles, útil como baseline en estudios de VLA.
- Desarrollo de nuevas políticas VLA sobre Qwen3-VL-2B: al ser un finetune del backbone, sirve como punto de partida para experimentos con otros teachers visuales o datasets de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los protocolos de evaluación (RoboCasa-GR1, LIBERO, LIBERO-Plus, Simpler-Env Google Robot y WidowX, RoboTwin 2.0 clean y random) pero no incluye cifras de éxito ni comparativas numéricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 24,9 GB (cuatro checkpoints); cada checkpoint individual con `pytorch_model.pt` más los dos modelos base (Qwen3-VL-2B-Instruct y LingBot-Vision-ViT-Large) requiere descargar y cargar ambos backbones congelados, por lo que el pico de memoria es sustancialmente mayor que el de un VLM de 2B aislado.
- GPU recomendadas: no especificadas en la información disponible. La evaluación usa "available GPUs" mediante servidores de política y workers de simulador, lo que sugiere GPUs de datacenter (A100/H100) o GPUs de gama alta con suficiente VRAM para cargar VLM + teacher + DiT-L.
- Cabe en GPU consumer: no disponible; no se indica si el checkpoint cabe en RTX 4090 (24 GB) una vez cargados los dos backbones congelados.
- Opciones de despliegue: el repositorio oficial usa un loader propio en PyTorch con servidores de política; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM de chat sino una política robótica con pesos `.pt`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLD-WAM (Robbyant-Research) | no disponible (repo 24,9 GB, 4 checkpoints) | no disponible | VLA con dinámicas latentes + DiT-L | no disponible | Hugging Face, código y dataset públicos |
| Qwen3-VL-2B-Instruct (modelo base) | 2B | no disponible en esta ficha | VLM general | no disponible en esta ficha | Hugging Face |
| LingBot-Vision-ViT-Large (teacher) | no disponible | no disponible | ViT visual | no disponible | Hugging Face (`robbyant/lingbot-vision-vit-large`) |

No se dispone en la información proporcionada de comparativas con otras políticas VLA (por ejemplo, OpenVLA, Octo o π0) ni de cifras de rendimiento que permitan contrastar VLD-WAM frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: el campo `license` aparece como "no disponible" en la información de Hugging Face, por lo que no se puede confirmar el uso comercial sin consultar el repositorio de código o contactar con el autor.
- Idioma: el modelo solo declara soporte de inglés (`en`); las instrucciones en otros idiomas no están cubiertas.
- Especialización por checkpoint: cada checkpoint está entrenado para un benchmark y una morfología concretos (RoboCasa-GR1, LIBERO, Simpler-Env, RoboTwin 2.0); no es un modelo generalista y requiere seleccionar el checkpoint y la configuración adecuados.
- Dependencia de dos backbones congelados: la inferencia requiere descargar Qwen3-VL-2B-Instruct y LingBot-Vision-ViT-Large y ajustar `framework.vlm.checkpoint` y `framework.vision_teacher.checkpoint` en el `config.yaml`; un error de ruta o de estadísticas de normalización invalida la política.
- Horizonte corto: 8 o 16 pasos por ejecución, lo que limita tareas de larga duración sin replanificación externa.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una política de acción, el fallo se manifiesta como acciones incorrectas más que como texto inventado.
- Sesgos: no documentados en la información disponible; los datasets de simulación pueden inducir sesgos de dominio (sim-to-real gap).
- Evaluación únicamente en simulación según la model card; no se reportan resultados en robot real.
- Repositorio reciente (creado el 2026-12-04) con 0 descargas y 2 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/VLD-WAM
- Paper (arXiv): https://arxiv.org/abs/2612.07087
- Código y setup: https://github.com/robbyant-research/VLD-WAM
- Página del proyecto: https://robbyant-research.github.io/VLD-WAM/
- Dataset y assets de simulador: https://huggingface.co/datasets/Robbyant-Research/VLD-WAM-Data
- Modelo base VLM: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Teacher visual: https://huggingface.co/robbyant/lingbot-vision-vit-large
