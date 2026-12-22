# ruili3/AuroRUA-27B

## Resumen
AuroRUA-27B es un modelo vision-lenguaje (VLM) especializado en robótica, desarrollado por ruili3 y presentado en el artículo "AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning". Se trata de un fine-tune de Qwen/Qwen3.8-27B con 27.000 millones de parámetros que actúa como agente de uso de robots (robot-use agent): en cada turno lee la tarea y los resultados de las herramientas (imágenes de cámara, consultas 3D sobre el mapa de profundidad, estado del robot), escribe una justificación breve y emite una llamada a herramienta.

Su relevancia reside en que demuestra generalización sim-to-real desde un único entorno de entrenamiento (LIBERO con un brazo Franka) hacia un simulador no visto (ManiSkill3) y hacia un robot físico no visto en entrenamiento (AgileX Piper, en configuración monobrazo y bimanual). El entrenamiento combina SFT sobre demostraciones de profesor con "reflective fine-tuning" (ReF²T), que reanuda la exploración en el turno raíz del fallo y aprovecha reflexiones de un agente auditor. Se publica bajo licencia Apache 2.0 y con pesos en safetensors para transformers y vLLM.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer (fine-tune de Qwen/Qwen3.8-27B); detalles internos de la arquitectura base no disponibles |
| Parámetros totales | 27B (según nombre del modelo y modelo base; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 98.304 tokens (según ejemplo de despliegue con `--max-model-len 98304`) |
| Tipos de cuantización | no disponible (el autor indica despliegue en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.8-27B y se adapta como agente multimodal de tipo image-text-to-text. Opera dentro de un harness que expone un conjunto de herramientas complementarias: observación (estado del robot, imágenes de cámara, zoom, calibración, orientación del gripper), consultas 3D sobre el mapa de profundidad (back-projection, estadísticas de región, sondeo en rejilla), modelos de visión (segmentación open-vocabulary con SAM 3 y planificación de agarre con Contact-GraspNet), primitivas de movimiento scriptadas (move_to, move_pose, rotaciones, apertura y cierre del gripper), una política VLA (π0.5, solo en LIBERO) y una herramienta de finalización de episodio.

El entrenamiento se realizó únicamente en simulación con activos de LIBERO y un único brazo Franka. Tras un SFT sobre demostraciones de profesor, se aplica ReF²T (reflective fine-tuning): el agente mejora con sus propios rollouts fallidos, reanudando la exploración desde el turno raíz del fallo (dónde explorar) y usando reflexiones de un agente auditor (cómo explorar). El formato de llamada a herramienta emplea el formato XML de Qwen3. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento breve por turno (rationale) antes de cada acción.
- Comprensión de imágenes (image-text-to-text) para percepción del entorno.
- Tool calling / function calling en formato XML de Qwen3, con un esquema de herramientas definido por el harness.
- Ejecución de agentes en bucle cerrado (multi-step reasoning) con realimentación de resultados de herramientas.
- Percepción 3D mediante consultas sobre el mapa de profundidad (coordenadas de mundo de píxeles y regiones).
- Planificación de agarre y segmentación open-vocabulary a través de herramientas externas (SAM 3, Contact-GraspNet).
- Control de manipulación robótica mediante primitivas scriptadas y, en LIBERO, mediante una política VLA.
- Capacidad demostrada de generalización sim-to-real a un embodiment no visto (AgileX Piper, monobrazo y bimanual).
- Soporte multilingüe limitado al inglés.

## Casos de uso
- Manipulación robótica en simulación (LIBERO): el modelo actúa como agente que alterna percepción y ejecución usando el toolset completo, incluida la política VLA π0.5, para completar tareas de apilado y colocación.
- Transferencia a simuladores no vistos (ManiSkill3): el mismo agente, sin la herramienta VLA, ejecuta tareas en un simulador distinto al de entrenamiento, lo que sirve para evaluar robustez de la política.
- Despliegue en robot físico AgileX Piper monobrazo: el agente usa primitivas scriptadas y herramientas de percepción para tareas como colocar un rotulador en un soporte o apilar objetos.
- Escenarios bimanuales con dos brazos Piper: el agente coordina el traspaso de objetos entre brazos (por ejemplo, pasar un vaso de yogur y depositarlo en una caja) mediante llamadas sucesivas a primitivas.
- Investigación en agentes robóticos y sim-to-real: el modelo y su harness sirven como base reproducible para estudiar fine-tuning reflexivo y diseño de toolsets.
- Evaluación de percepción 3D asistida por VLM: las herramientas de back-projection y estadísticas de región permiten localizar superficies visibles antes de planificar agarres.
- Integración en pipelines de investigación con vLLM: el modelo se sirve como endpoint compatible con la API de OpenAI para conectar el harness de control.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El autor indica que el modelo se probó en una GPU de 80 GB (por ejemplo, A100 80 GB o H100 80 GB) con bfloat16.
- El tamaño del repositorio es de 54,7 GB, coherente con pesos en bfloat16 de un modelo de 27B; la VRAM de inferencia debe contemplar además la caché KV para contextos largos (hasta 98.304 tokens).
- No se dispone de datos sobre cuantizaciones (GGUF, AWQ, GPTQ) ni sobre si cabe en GPU de consumo (RTX 4090 de 24 GB) en bfloat16; en cuantización de 4 bits podría ser viable, pero no está documentado.
- Opciones de despliegue: vLLM (ejemplo oficial con `vllm serve`, `--dtype bfloat16`, `--max-model-len 98304`) y transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuroRUA-27B | 27B | 98.304 tokens | Agente VLM para robótica (tool calling + manipulación) | Apache 2.0 | Hugging Face, código en GitHub |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | VLM generalista | no disponible en la información | Hugging Face |
| Política VLA π0.5 | no disponible | no disponible | Política visión-lenguaje-acción cerrada en bucle | no disponible | Usada como herramienta en LIBERO |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Entrenado únicamente en simulación (LIBERO, brazo Franka); el rendimiento en entornos físicos distintos a los evaluados (Piper) no está garantizado.
- Soporte de idiomas limitado al inglés.
- Depende de un harness externo con herramientas específicas; fuera de ese entorno el modelo no controla un robot por sí solo.
- Riesgo de alucinación en la interpretación de imágenes y en la localización de objetos, mitigado parcialmente por las herramientas de percepción 3D.
- La herramienta VLA (vla01_run) solo está disponible en LIBERO; en ManiSkill3 y en el robot real no se usa.
- El recuento de parámetros no está verificado y el modelo tiene muy pocas descargas y likes, lo que sugiere poca validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse las licencias de las herramientas y modelos auxiliares (SAM 3, Contact-GraspNet, π0.5) que el harness invoca.
- No se documentan sesgos conocidos ni datos de cuantización para despliegue en hardware limitado.

## Enlaces
- Hugging Face: https://huggingface.co/ruili3/AuroRUA-27B
- Artículo (arXiv): https://arxiv.org/abs/2612.31345
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.31345
- Página del proyecto: https://auro-rua.github.io/
- Código (GitHub): https://github.com/ruili3/auro-rua
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
