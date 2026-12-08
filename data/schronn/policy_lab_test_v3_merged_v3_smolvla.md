# schronn/policy_lab_test_v3_merged_v3_smolvla

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) presentado en el paper arXiv:2506.01844 y desarrollado en el ecosistema LeRobot de Hugging Face. Este checkpoint concreto (`schronn/policy_lab_test_v3_merged_v3_smolvla`) es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 50 episodios y 70.498 fotogramas grabados a 30 FPS, orientado a una tarea de manipulación de laboratorio con un robot `so_follower` y dos cámaras (`front`, `side`).

El modelo transforma observaciones multimodales (estado del robot de 6 dimensiones más tres cámaras de 256x256 píxeles) en comandos de acción de 6 dimensiones, siguiendo el paradigma de imitación aprendizaje (behavior cloning) propio de LeRobot. Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, está diseñado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios que quieren prototipar políticas robóticas sin infraestructura de GPU de datacenter.

La tarea aprendida es una secuencia larga y compuesta: trasvasar canicas de un tubo Falcon a un vaso de precipitados sobre un agitador magnético, colocar el tubo en su soporte, insertar el imán y girar la rueda del agitador hasta ~300 rpm. Es un ejemplo representativo de automatización de laboratorio mediante aprendizaje por imitación con un modelo VLA pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA); no se detalla la topologia interna en la informacion disponible |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción compacto que combina un codificador visual, un componente de lenguaje y un cabezal de acciones para producir comandos motores a partir de observaciones e instrucciones en lenguaje natural. El checkpoint consume `observation.state` de forma `(6,)` y tres entradas visuales de forma `(3, 256, 256)`, y emite un vector de acción de forma `(6,)`. La model card no detalla el número de capas, dimensión oculta ni el esquema exacto de fusión multimodal.

El ajuste fino se realizó con LeRobot 0.6.1 sobre el dataset `schronn/lab_test_v3_merged_v3` (50 episodios, 70.498 fotogramas, 30 FPS), durante 30.000 pasos con batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se especifica en la información disponible si hubo RLHF, DPO ni el volumen de datos de preentrenamiento del modelo base.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones a partir de observaciones visuales y de estado.
- Comprensión de instrucciones de tarea en lenguaje natural (la tarea se pasa como cadena de texto al rollout).
- Fusión de múltiples cámaras (hasta tres entradas visuales de 256x256) y estado proprioceptivo de 6 dimensiones.
- Ejecución de secuencias de manipulación compuestas de varios pasos (trasvase, colocación, inserción, giro de rueda).
- Despliegue en hardware de consumo, según la model card del modelo base.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y rollout.
- No se documentan capacidades de tool calling, agentes multi-paso en texto, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de laboratorio químico: el modelo ejecuta la secuencia completa de trasvase de canicas y manipulación del agitador magnético, reduciendo la intervención manual en tareas repetitivas de preparación de muestras.
- Prototipado de políticas de imitación: sirve como punto de partida para equipos que quieren validar el flujo `lerobot-train` → `lerobot-rollout` con un robot `so_follower` antes de escalar a tareas propias.
- Investigación en VLA de bajo coste: al tener 450 M de parámetros y 0,9 GB de pesos, permite iterar experimentos en una sola GPU de consumo sin colas de clúster.
- Benchmark de manipulación multi-paso: la tarea incluye trasvase, colocación, inserción y giro, lo que lo hace útil para medir degradación de políticas en cadenas largas de acciones.
- Docencia y formación en robótica: el repositorio incluye comandos de ejecución y entrenamiento reproducibles, adecuado para prácticas guiadas con hardware LeRobot.
- Generación de datos sintéticos de política: combinado con el dataset visualizable, permite estudiar la relación entre número de episodios (50) y tasa de éxito en tareas de precisión.
- Integración en pipelines de evaluación continua: el checkpoint puede compararse contra `lerobot/smolvla_base` para medir la ganancia del ajuste fino en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía y no reporta tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en precisión completa se sitúa en el orden de 1-2 GB de pesos, más memoria para las tres cámaras de 256x256.
- GPU recomendadas: la model card del modelo base indica despliegue en hardware de consumo; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con `lerobot-train` para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schronn/policy_lab_test_v3_merged_v3_smolvla | 450 M | no aplica | no disponible | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| Otros VLA comparables (p. ej. OpenVLA, pi0) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 50 episodios y una única tarea de laboratorio; la generalización a otras tareas, objetos o disposiciones de cámara es muy limitada.
- Requiere que los nombres y la disposición de las cámaras coincidan con los del entrenamiento (`front`, `side`) y que el robot sea `so_follower`; cambios de hardware invalidan la política.
- La instrucción de tarea está en inglés y contiene erratas; no se documenta soporte multilingüe.
- Riesgo de sobreajuste al entorno de laboratorio concreto y de fallo en secuencias largas (trasvase, inserción, giro) si las condiciones visuales varían.
- No se reportan evaluaciones de sesgo, robustez ni tasas de éxito, por lo que no hay evidencia publicada de fiabilidad en producción.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación real limita la asunción de responsabilidad en despliegues críticos.
- No se documentan cuantizaciones ni optimizaciones de inferencia para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schronn/policy_lab_test_v3_merged_v3_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/schronn/lab_test_v3_merged_v3
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=schronn/lab_test_v3_merged_v3
