# Robbyant-Research/VLD-WAM

## Resumen

VLD-WAM (Visual Latent Dynamics for World-Action Modeling) es un modelo de política robótica vision-language-action (VLA) desarrollado por Robbyant-Research. A diferencia de los enfoques generativos clásicos que predicen directamente acciones o vídeo, VLD-WAM aprende dinámicas latentes visuales a lo largo del tiempo físico para guiar el aprendizaje de acciones de manipulación. El modelo se construye sobre el VLM Qwen3-VL-2B-Instruct (congelado durante el entrenamiento) y un profesor visual LingBot-Vision-ViT-Large, combinados con una política de acción DiT-L de 12 capas compartidas seguidas de 4 capas MoT.

El repositorio contiene cuatro checkpoints independientes, cada uno entrenado y evaluado en un benchmark de manipulación distinto: RoboCasa-GR1, LIBERO (con evaluación adicional en LIBERO-Plus), Simpler-Env (Google Robot y WidowX) y RoboTwin 2.0. La inferencia utiliza la observación actual, la instrucción de la tarea y, cuando está configurado, el estado del robot. Es relevante porque propone sustituir la modelización generativa de píxeles por dinámicas latentes visuales, lo que reduce el coste computacional del world model manteniendo la señal de aprendizaje sobre la evolución física del entorno.

El modelo está orientado exclusivamente a investigación en robótica y manipulación; no es un modelo de propósito general. El tamaño del repositorio es de 24,9 GB, lo que incluye los cuatro checkpoints junto con sus configuraciones y estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: VLM Qwen3-VL-2B-Instruct congelado + profesor visual LingBot-Vision-ViT-Large + política de acción DiT-L (12 capas compartidas + 4 capas MoT) |
| Parametros totales | no disponible (el backbone VLM es de 2B; el total de la política no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.pt`, sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), junto con `config.yaml` y `dataset_statistics.json` por checkpoint |

## Arquitectura y entrenamiento

VLD-WAM combina tres componentes: (1) un VLM Qwen3-VL-2B-Instruct congelado que procesa la observación visual y la instrucción de la tarea; (2) un profesor visual LingBot-Vision-ViT-Large, también congelado, que aporta representaciones visuales de referencia; y (3) una política de acción DiT-L con 12 capas compartidas seguidas de 4 capas MoT (Mixture of Tokens). La innovación central es el aprendizaje de dinámicas latentes visuales a lo largo del tiempo físico, que se usan como señal auxiliar para guiar el aprendizaje de acciones en lugar de generar píxeles o vídeo explícitamente.

Los cuatro checkpoints se entrenaron con distintos conjuntos de demostraciones y semillas: RoboCasa-GR1 con 1000 demostraciones por tarea (semilla 42, stride de frame 1, horizonte de acción 8/8); LIBERO (semilla 42, stride 1, horizonte 8/8); Simpler-Env entrenado con Bridge + Fractal (semilla 43, stride 1, horizonte 8/8); y RoboTwin 2.0 clean (semilla 42, stride de frame 2, horizonte 16/16). No se documentan en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las fuentes citadas (RoboCasa, LIBERO, Bridge, Fractal, RoboTwin 2.0).

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de horizonte corto: 8 pasos de acción por inferencia en RoboCasa, LIBERO y Simpler-Env; 16 pasos en RoboTwin 2.0.
- Procesamiento conjunto de imagen, instrucción textual y estado del robot (cuando está configurado en `config.yaml`).
- Aprendizaje guiado por dinámicas latentes visuales, lo que permite razonar sobre la evolución física del entorno sin generar vídeo explícito.
- Soporte de múltiples entornos y morfologías de robot: GR1 humanoide (RoboCasa), Google Robot y WidowX (Simpler-Env), y tareas bimanuales de RoboTwin 2.0.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.

## Casos de uso

- Manipulación robótica en simulación con RoboCasa-GR1: el checkpoint `vldwam_ff_robocasa_lingbot_l` se usa para evaluar políticas de manipulación en el benchmark RoboCasa con el robot humanoide GR1, aprovechando las 1000 demostraciones por tarea para generalizar a nuevas instancias de tareas.
- Benchmarking de políticas VLA en LIBERO y LIBERO-Plus: el checkpoint `vldwam_ff_libero_lingbot_l` permite comparar el rendimiento del modelo frente a otras políticas en tareas de manipulación de largo horizonte y en la variante LIBERO-Plus, útil para investigación comparativa.
- Generalización entre morfologías en Simpler-Env: el checkpoint `vldwam_ff_simpler_lingbot_l`, entrenado con Bridge + Fractal, se evalúa con Google Robot y WidowX, lo que permite estudiar la transferencia entre brazos robóticos distintos.
- Manipulación bimanual en RoboTwin 2.0: el checkpoint `vldwam_ff_robotwin_lingbot_l` con horizonte de 16 pasos y stride 2 está pensado para tareas bimanuales en el simulador RoboTwin 2.0, incluyendo evaluación en condiciones clean y random.
- Investigación en world models latentes: el modelo sirve como base para estudiar si las dinámicas latentes visuales son una señal de aprendizaje de acciones más eficiente que la generación de píxeles o vídeo.
- Desarrollo de pipelines de evaluación reproducible: los scripts `robocasa.sh`, `libero.sh`, `libero_plus.sh`, `simpler.sh` y `robotwin.sh` permiten lanzar servidores de política y workers de simulador en paralelo sobre las GPUs disponibles, facilitando la integración en flujos de experimentación automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe los protocolos de entrenamiento y evaluación (checkpoints, horizontes, semillas, stride), pero no incluye tablas de tasas de éxito ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 24,9 GB e incluye cuatro checkpoints; cada checkpoint individual requiere además los pesos completos de Qwen3-VL-2B-Instruct y LingBot-Vision-ViT-Large descargados por separado.
- GPU recomendadas: no disponible. El launcher de evaluación usa por defecto todas las GPUs disponibles y separa servidores de política y workers de simulador, lo que sugiere despliegues multi-GPU.
- Cabe en GPU consumer: no confirmado. El backbone VLM de 2B es manejable en GPUs consumer, pero el profesor visual ViT-Large y la política DiT-L añaden requisitos que no se detallan.
- Opciones de despliegue: servidores de política propios del repositorio de código (`scripts/eval/*.sh`), con workers de simulador separados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLD-WAM | VLM 2B + DiT-L (total no disponible) | no disponible | VLA con dinámicas latentes visuales | no disponible | Hugging Face (4 checkpoints) |
| Políticas VLA generativas tipo RT-2 / OpenVLA | no disponible en esta ficha | no disponible | VLA con predicción directa de acciones | no disponible | no disponible |
| Políticas basadas en world models generativos (p. ej. vídeo) | no disponible en esta ficha | no disponible | Predicción de vídeo/píxeles como señal auxiliar | no disponible | no disponible |

No se dispone de datos numéricos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en simulación (RoboCasa, LIBERO, Simpler-Env, RoboTwin 2.0); no se documenta validación en robots físicos.
- Idiomas: solo inglés según la model card; las instrucciones en otros idiomas no están soportadas de forma declarada.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un caveat crítico para producción.
- Cada checkpoint está especializado en un benchmark y morfología concretos; no hay un checkpoint unificado que cubra todos los entornos.
- El modelo depende de dos modelos base descargados por separado (Qwen3-VL-2B-Instruct y LingBot-Vision-ViT-Large), lo que añade complejidad de despliegue y requisitos de almacenamiento.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; en robótica, los fallos de política pueden traducirse en acciones físicas incorrectas, por lo que se recomienda supervisión y límites de seguridad en cualquier despliegue real.
- El checkpoint de RoboTwin usa stride de frame 2 y horizonte 16, distinto del resto (stride 1, horizonte 8); mezclar configuraciones entre checkpoints puede producir errores.
- Es necesario mantener `config.yaml` y `dataset_statistics.json` junto a `final_model/`; cada política usa su propia configuración y estadísticas de normalización.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/VLD-WAM
- Código y setup: https://github.com/robbyant-research/VLD-WAM
- Página del proyecto: https://robbyant-research.github.io/VLD-WAM/
- Dataset de entrenamiento y assets del simulador: https://huggingface.co/datasets/Robbyant-Research/VLD-WAM-Data
- Modelo base VLM: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Profesor visual: https://huggingface.co/robbyant/lingbot-vision-vit-large
