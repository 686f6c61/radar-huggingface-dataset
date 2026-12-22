# team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_fullvision_rel-steps30k-decay30k

## Resumen

`sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_fullvision_rel-steps30k-decay30k` es una política de robótica (Vision-Language-Action) publicada por el equipo `team-sobits` en Hugging Face, obtenida mediante ajuste fino supervisado de `lerobot/pi05_base`, la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence. No es un modelo de lenguaje generalista, sino un checkpoint de imitación entrenado para una tarea concreta de manipulación móvil: introducir una lata de tomate en una papelera.

El modelo consume observaciones de estado del robot (vector de 20 dimensiones) y dos cámaras (`head_camera` a 480x640 y `hand_left_camera` a 400x640), y produce un vector de acción de 20 dimensiones a 10 FPS. El entrenamiento se realizó sobre 200 episodios y 48 141 fotogramas del dataset `team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep`, durante 30 000 pasos con AdamW, batch de 20 y learning rate de 2,5e-05.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de ajuste fino de un VLA de código abierto con licencia Apache 2.0 sobre un robot `mobile_manipulator`, y como punto de partida para quien quiera replicar el pipeline de entrenamiento de π₀.₅ en LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π₀.₅ / pi05); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; el texto de tarea se usa como condicionamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 16,8 GB) |

## Arquitectura y entrenamiento

El modelo deriva de π₀.₅ (Pi05), un modelo Vision-Language-Action de Physical Intelligence diseñado para generalizar a entornos y situaciones no vistas durante el entrenamiento. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. El nombre del checkpoint indica una configuración con LoRA sobre el componente de visión-lenguaje (`pi05_vlmlora_fullvision`) y un esquema de acciones relativas (`rel`), con 30 000 pasos de entrenamiento y un decaimiento de learning rate también de 30 000 pasos.

El ajuste fino se realizó por imitación sobre el dataset `team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep`: 200 episodios, 48 141 fotogramas a 10 FPS, tarea "Throw the tomato can into the trash bin", con robot de tipo `mobile_manipulator` y cámaras `head_camera` y `hand_left_camera`. Hiperparámetros: 30 000 pasos, batch size 20, optimizador AdamW, learning rate 2,5e-05, semilla 1000, LeRobot 0.6.1. No se documenta en la información disponible el número de tokens ni la composición del corpus de preentrenamiento del modelo base, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Política de imitación para manipulación robótica móvil: genera acciones de 20 dimensiones a partir de estado y dos vistas de cámara.
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa como texto (`--task="Throw the tomato can into the trash bin"`).
- Percepción visual multimodal: dos cámaras RGB simultáneas (cabeza y mano izquierda).
- Control de bucle cerrado a 10 FPS, coherente con la frecuencia del dataset de entrenamiento.
- Ejecución mediante `lerobot-rollout` con `--strategy.type=base` para despliegue sin grabación de episodios.
- Reentrenamiento mediante `lerobot-train` partiendo de `lerobot/pi05_base`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Recogida de residuos en simulación o laboratorio: ejecutar la política sobre un `mobile_manipulator` para depositar una lata en una papelera, usando las dos cámaras como entrada y el vector de acción de 20 dimensiones como salida.
- Base para ajuste fino en tareas de pick-and-place: reutilizar el pipeline de `lerobot-train` con un dataset propio de 200 episodios aproximadamente y el mismo esquema de observaciones.
- Evaluación de pipelines de imitación en LeRobot: comparar configuraciones (LoRA en el VLM, visión completa, acciones relativas) frente al modelo base `lerobot/pi05_base`.
- Prototipado de robots móviles manipuladores: validar la integración de hardware, calibración de cámaras y claves de observación antes de escalar a tareas más complejas.
- Generación de datos sintéticos y aumento de dataset: usar el rollout como política de referencia para recolectar trayectorias adicionales en el mismo entorno.
- Investigación en generalización de VLA: estudiar el comportamiento de π₀.₅ ajustado con 30 000 pasos y decaimiento a 30 000 sobre una única tarea, midiendo deriva y sobreajuste.
- Demostraciones reproducibles: el checkpoint y el dataset están publicados, lo que permite replicar el entrenamiento y auditar hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 16,8 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco necesario; el consumo en VRAM depende de la precisión de carga y no se documenta.
- GPU recomendadas: no disponible. El entrenamiento se lanzó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible; no se indica si el checkpoint completo o una versión cuantizada cabe en tarjetas como RTX 4090.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot) y `lerobot-train` (reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son el marco habitual para políticas VLA de robótica.
- Latencia y throughput: la política opera a 10 FPS, la misma frecuencia del dataset; no se publican medidas de latencia por paso ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `team-sobits/...pi05_vlmlora_fullvision_rel-steps30k-decay30k` | VLA ajustado (π₀.₅ + LoRA) | no disponible | no disponible | Apache 2.0 | Hugging Face, LeRobot |
| `lerobot/pi05_base` | VLA base (π₀.₅) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face, LeRobot |
| π₀.₅ (Physical Intelligence) | VLA original | no disponible | no disponible | no disponible en la informacion proporcionada | Blog y repositorio OpenPI |

La comparación cuantitativa de rendimiento no está disponible: ninguno de los modelos citados tiene métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea ("Throw the tomato can into the trash bin") y un único tipo de robot (`mobile_manipulator`); no se espera generalización a otras tareas sin nuevo ajuste fino.
- Las claves de observación deben coincidir exactamente con las usadas en entrenamiento (`observation.state`, `observation.images.head_camera`, `observation.images.hand_left_camera`); un desajuste de nombres o resoluciones invalida la inferencia.
- Las resoluciones de cámara están fijadas en el entrenamiento (480x640 para la cámara de cabeza y 400x640 para la de mano); el ejemplo de rollout usa 640x480, lo que requiere verificación de compatibilidad.
- No hay resultados de evaluación publicados, por lo que no existe evidencia de tasa de éxito en el mundo real ni en simulación.
- Riesgo de sobreajuste al entorno del dataset (200 episodios, 48 141 fotogramas); no se documentan pruebas con posiciones nuevas, iluminación distinta o distractores.
- No se documentan sesgos, comportamiento multilingüe ni límites de contexto, al no ser un modelo de lenguaje generalista.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias (LeRobot, OpenPI) deben verificarse por separado.
- El repositorio ocupa 16,8 GB, lo que condiciona el almacenamiento y la carga en equipos con recursos limitados.
- No se especifican requisitos de versión de LeRobot más allá de la 0.6.1 usada en entrenamiento; versiones distintas pueden romper la compatibilidad del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_fullvision_rel-steps30k-decay30k
- Dataset: https://huggingface.co/datasets/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
