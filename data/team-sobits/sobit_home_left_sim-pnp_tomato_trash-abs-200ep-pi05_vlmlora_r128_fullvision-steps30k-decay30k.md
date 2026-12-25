# team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_r128_fullvision-steps30k-decay30k

## Resumen

El modelo `team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_r128_fullvision-steps30k-decay30k` es una política de robótica basada en π₀.₅ (Pi05), un modelo Vision-Language-Action (VLA) desarrollado originalmente por Physical Intelligence y adaptado a la librería LeRobot de Hugging Face. Se trata de un fine-tuning del modelo base `lerobot/pi05_base` realizado por el equipo `team-sobits`, especializado en una única tarea de manipulación móvil: introducir una lata de tomate en una papelera.

El modelo consume observaciones multimodales (estado del robot y dos cámaras: `head_camera` y `hand_left_camera`) y produce un vector de acción de 20 dimensiones, lo que lo convierte en un controlador end-to-end para un robot de tipo `mobile_manipulator`. El entrenamiento se realizó sobre un dataset simulado de 200 episodios y 48.141 fotogramas a 10 FPS, con 30.000 pasos de entrenamiento.

Su relevancia radica en que demuestra el flujo completo de fine-tuning de un VLA de propósito general (π₀.₅) hacia una tarea concreta mediante LoRA en el componente de visión-lenguaje (`vlmlora_r128_fullvision`) y decaimiento de learning rate a partir del paso 30.000, un patrón habitual en el ecosistema LeRobot para adaptar políticas robóticas open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), adaptada en LeRobot desde el repositorio OpenPI de Physical Intelligence |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 22,4 GB) |
| Idiomas soportados | no disponible (modelo de robótica; no se documentan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | mobile_manipulator |
| Cámaras de entrada | head_camera, hand_left_camera |
| Dimensión de observación.state | (20,) |
| Dimensión de acción | (20,) |
| Resolución de imagen de entrada | head_camera (3, 480, 640); hand_left_camera (3, 400, 640) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de π₀.₅ (Pi05), un VLA de Physical Intelligence diseñado para generalización en entornos abiertos. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI. El nombre del repositorio indica que se aplicó LoRA con rango 128 sobre el componente de visión-lenguaje (`vlmlora_r128_fullvision`), manteniendo el resto de la arquitectura base congelada o parcialmente adaptada.

El entrenamiento se realizó sobre el dataset `team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep`, compuesto por 200 episodios y 48.141 fotogramas a 10 FPS, con la tarea "Throw the tomato can into the trash bin". La configuración de entrenamiento fue: 30.000 pasos, batch size 20, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot versión 0.6.1. El sufijo `steps30k-decay30k` sugiere que el decaimiento del learning rate se aplicó a partir del paso 30.000.

## Capacidades

- Control robótico end-to-end para un robot `mobile_manipulator` con dos cámaras (cabeza y mano izquierda).
- Generación de acciones de 20 dimensiones a partir de observaciones de estado y visión.
- Ejecución de la tarea específica "Throw the tomato can into the trash bin" en el entorno simulado de entrenamiento.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo; el modelo está especializado en una única política de manipulación.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- **Automatización de tareas de recogida y descarte en simulación**: el modelo puede ejecutarse en el entorno simulado de entrenamiento para reproducir la tarea de arrojar la lata de tomate a la papelera, sirviendo como política de referencia para validar pipelines de LeRobot antes de pasar a hardware real.
- **Fine-tuning de políticas VLA para tareas concretas**: el repositorio sirve como ejemplo reproducible de cómo adaptar `lerobot/pi05_base` con LoRA (r=128) sobre el componente de visión-lenguaje a un dataset propio de 200 episodios, útil como plantilla para nuevos proyectos de imitación.
- **Investigación en imitación robótica con datasets simulados**: permite estudiar el efecto de 30.000 pasos de entrenamiento y decaimiento de learning rate sobre una tarea de manipulación móvil con dos cámaras, comparando configuraciones de LoRA y visión completa.
- **Evaluación de generalización de VLA en entornos domésticos simulados**: la tarea de arrojar un objeto a una papelera es un caso representativo de manipulación móvil; el modelo puede usarse como baseline en estudios de generalización a posiciones nuevas de objeto o iluminación distinta.
- **Integración en pipelines de robótica con LeRobot**: mediante `lerobot-rollout --strategy.type=base` y `--robot.type=mobile_manipulator`, el modelo puede desplegarse en un robot compatible para pruebas de roll-out de 60 segundos o indefinidas.
- **Generación de datos y evaluación de políticas**: al estar entrenado sobre un dataset público de 48.141 fotogramas, puede emplearse para comparar políticas entrenadas con distintos hiperparámetros sobre el mismo conjunto de datos simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. El repositorio ocupa 22,4 GB en safetensors, lo que sugiere que la carga completa en precisión nativa requiere del orden de 22 GB o más de VRAM, dependiendo de si se aplica cuantización o se carga solo el adaptador LoRA.
- **GPU recomendadas**: no disponible en la documentación. Por el tamaño del repo, se requiere una GPU con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A5000, A6000) para carga completa; para entrenamiento con batch size 20 se recomienda A100 o H100.
- **Cabe en consumer GPU**: no disponible de forma confirmada; con 22,4 GB de pesos, solo cabría en GPUs consumer de 24 GB o más (RTX 3090, RTX 4090) si se carga en precisión reducida o mediante cuantización no documentada.
- **Opciones de despliegue**: LeRobot (`lerobot-rollout`, `lerobot-train`), con soporte para `--policy.device=cuda`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de robótica, no de lenguaje.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sobits/...pi05_vlmlora_r128... | VLA (fine-tuning de π₀.₅) | no disponible | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/pi05_base | VLA base (π₀.₅) | no disponible | no disponible | no disponible en la información | Hugging Face (LeRobot) |
| π₀ (Pi0) | VLA de Physical Intelligence | no disponible | no disponible | no disponible en la información | OpenPI (referenciado) |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa con alternativas. La única comparación posible es estructural: este modelo es un fine-tuning LoRA de `lerobot/pi05_base` especializado en una tarea, mientras que el base es de propósito general.

## Limitaciones y advertencias

- **Especialización extrema**: el modelo está entrenado para una única tarea ("Throw the tomato can into the trash bin") en un entorno simulado; no se espera generalización a otras tareas sin reentrenamiento.
- **Sin evaluación publicada**: no hay resultados de éxito en robot real ni en simulación más allá del dataset de entrenamiento.
- **Dependencia del entorno de entrenamiento**: el rendimiento puede degradarse con cambios en posiciones de objetos, iluminación, distractores o un robot distinto del mismo tipo.
- **Riesgo de alucinación en acciones**: como política de imitación, puede generar trayectorias no válidas fuera de la distribución de entrenamiento; no hay mecanismos de seguridad documentados.
- **Restricciones de licencia**: licencia apache-2.0, que permite uso comercial con atribución; no obstante, el modelo base `lerobot/pi05_base` y el código de Physical Intelligence pueden tener condiciones adicionales no detalladas en la información disponible.
- **Idiomas y contexto**: no aplica en el sentido de modelos de lenguaje; no se documenta ventana de contexto ni soporte multilingüe.
- **Tamaño del repositorio**: 22,4 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.
- **Versión de LeRobot**: entrenado con LeRobot 0.6.1; la compatibilidad con versiones posteriores no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_r128_fullvision-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y roll-out: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
