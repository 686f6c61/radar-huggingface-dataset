# rui232/openskydive-omni-7b-qlora

## Resumen

OpenSkydive Omni-7B QLoRA es un adaptador LoRA de 4 bits entrenado sobre el modelo base Qwen/Qwen2.5-Omni-7B, desarrollado por el usuario rui232 dentro del proyecto open source OpenSkydive (repositorio wr-web/openskydive). Su propósito es actuar como política omni-VLA (vision-language-action) de computer-use: recibe una captura de pantalla del escritorio, opcionalmente la captura anterior para contexto temporal de dos fotogramas, una instrucción hablada en WAV, texto de tarea e historial reciente, y produce una acción JSON estructurada (click, type, scroll, drag, key, wait, annotate, ask, done) o un bloque de dos acciones.

El adaptador se entrena con QLoRA (r=16, alpha=32, dropout 0.05) únicamente sobre las proyecciones de atención y MLP del thinker LM (q, k, v, o, gate, up, down), manteniendo congeladas las torres de audio y visión. El conjunto de entrenamiento es muy reducido: 256 registros balanceados (128 de escritorio virtual v2 y 128 de demostraciones reales VideoCUA de ServiceNow), con 48 registros de evaluación reservados.

Es relevante ahora porque demuestra que es posible adaptar un modelo omni-modal de ~11B parámetros totales para control de interfaz gráfica en una única GPU consumer de 16 GB (RTX 5060 Ti), con un pico de VRAM de 13,6 GB durante el entrenamiento. No obstante, se trata de un artefacto de investigación pequeño, no de un modelo de propósito general para computer-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen2.5-Omni-7B (thinker LM + torres de audio y visión) |
| Parametros totales | ~11B (7B thinker + torres de audio/visión) |
| Parametros activos | No aplica (no es MoE); 40,37M parámetros entrenables en el adaptador (0,797% del thinker) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (bitsandbytes); bf16 para cómputo |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (Qwen Research License Agreement; solo investigación/evaluación no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el thinker LM de Qwen2.5-Omni-7B mediante LoRA con rango 16, alpha 32 y dropout 0,05 en las proyecciones de atención y MLP (q, k, v, o, gate, up, down). Las torres de audio y visión permanecen congeladas durante el entrenamiento. El modelo base es un transformer multimodal que combina comprensión de texto, imagen y audio, y el adaptador lo especializa como política de acciones para agentes de escritorio.

El entrenamiento utiliza QLoRA en 4 bits NF4 con doble cuantización y cómputo en bf16, durante 1 época, con acumulación de gradiente de 8, learning rate 1e-4 con scheduler coseno, 32 pasos de optimizador, enmascaramiento de pérdida solo en la respuesta, `--image-max-pixels 262144` y gradient checkpointing. El conjunto de datos `training/data/mixed_7b` contiene 256 registros: 128 de escritorio virtual v2 y 128 de demostraciones reales VideoCUA de ServiceNow, con 104 bloques de dos acciones y 165 registros con imagen previa temporal. El entrenamiento se completó en 1000 segundos en una NVIDIA RTX 5060 Ti de 16 GB, con pico de VRAM de 13,6 GB, y la pérdida bajó de 1,5803 a 0,3111 (media 0,5156). El código de entrenamiento está en wr-web/openskydive bajo licencia Apache-2.0.

## Capacidades

- Generación de acciones estructuradas en JSON para control de escritorio: click, double_click, right_click, move, drag, scroll, type, key, wait, annotate, ask y done.
- Soporte de bloques de dos acciones (`{"actions":[...]}`) para planificación de corto horizonte.
- Comprensión de capturas de pantalla (visión) y de instrucciones habladas en WAV (audio) gracias a las torres multimodales del modelo base.
- Contexto temporal de dos fotogramas mediante la imagen previa opcional (`prev_image`).
- Procesamiento de texto de tarea e historial reciente de interacciones.
- Capacidades multilingües limitadas a inglés y chino (en, zh).
- No se documenta soporte de tool calling genérico, function calling ni modo de razonamiento explícito más allá de la salida JSON de acciones.

## Casos de uso

- Automatización de tareas repetitivas en escritorio virtual: el adaptador genera acciones JSON a partir de capturas de pantalla, adecuado para flujos de clics y escritura en entornos controlados de escritorio virtual v2.
- Agente de computer-use en investigación: sirve como política de acción dentro del stack OpenSkydive para evaluar pipelines de percepción-acción con entrada multimodal (imagen + audio + texto).
- Asistencia por voz en aplicaciones de escritorio: la entrada WAV permite dictar instrucciones habladas que el modelo traduce en acciones concretas sobre la interfaz.
- Evaluación de adaptadores QLoRA en GPUs consumer: el tamaño del adaptador (0,2 GB) y el pico de VRAM de 13,6 GB lo hacen viable en tarjetas de 16 GB para experimentación académica.
- Prototipado de flujos de ServiceNow: el subconjunto VideoCUA (cuatro aplicaciones, 59 tareas) permite validar acciones sobre demostraciones reales de esa plataforma.
- Investigación sobre políticas VLA de dos fotogramas: los 165 registros con imagen previa permiten estudiar el efecto del contexto temporal en la predicción de acciones.
- Base para destilación o ajuste posterior: al ser un adaptador PEFT pequeño, puede combinarse con el modelo base en bf16 o reentrenarse con datos adicionales para tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los JSON de evaluación sobre el subconjunto reservado de escritorio virtual y el conjunto reservado de 32 registros de VideoCUA se irán añadiendo a `results/` a medida que se completen, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-Omni-7B en 4 bits NF4; el pico de VRAM documentado durante el entrenamiento es de 13,6 GB, por lo que la inferencia en 4 bits cabe en una GPU de 16 GB.
- GPU recomendadas: NVIDIA RTX 5060 Ti de 16 GB (usada en el entrenamiento); cualquier GPU con al menos 16 GB de VRAM para carga en 4 bits. Para carga en bf16 se necesitaría más memoria (no cuantificada en la información disponible).
- Cabe en GPU consumer: sí, en tarjetas de 16 GB con cuantización 4-bit NF4.
- Opciones de despliegue: `transformers` con `BitsAndBytesConfig` (4-bit NF4) y `peft.PeftModel`; script de evaluación `training/evaluate_omni.py` del repositorio OpenSkydive. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card advierte que la latencia con `transformers.generate` ingenuo es de segundos por paso, no de tiempo real ni de 500 ms; para la ruta de baja latencia recomienda el adaptador compacto L2 (`rui232/openskydive-omni-3b-compact-lora`) y el stack de serving de OpenSkydive.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenSkydive Omni-7B QLoRA (este) | ~11B totales (40,37M entrenables) | No disponible | qwen-research (no comercial) | Hugging Face (0 descargas, 0 likes) | Adaptador LoRA para computer-use sobre Qwen2.5-Omni-7B |
| Qwen/Qwen2.5-Omni-7B (base) | ~11B | No disponible en la información | Qwen Research License | Hugging Face | Modelo base multimodal texto/imagen/audio; sin especialización en acciones de escritorio |
| rui232/openskydive-omni-3b-compact-lora | No disponible | No disponible | No disponible | Hugging Face | Adaptador compacto L2 del mismo proyecto, orientado a baja latencia |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación pequeño: solo 256 registros de entrenamiento; el subconjunto VideoCUA cubre cuatro aplicaciones y 59 tareas. No es un modelo de computer-use de propósito general.
- No evaluado en OSWorld ni en escritorios reales RGB más allá de la pequeña muestra de VideoCUA.
- El adaptador QLoRA requiere el modelo base en 4 bits o una versión fusionada en bf16.
- Latencia de segundos por paso con `transformers.generate` ingenuo; no cumple requisitos de tiempo real ni de 500 ms.
- Sin entrenamiento de seguridad: la seguridad se delega en el clasificador por niveles de OpenSkydive y en un monitor de razonamiento opcional, no en este modelo.
- Licencia qwen-research: uso solo para investigación y evaluación no comercial; el uso comercial requiere una licencia separada de Alibaba Cloud.
- Idiomas limitados a inglés y chino (en, zh).
- Riesgo de alucinación de acciones no presentes en la pantalla no cuantificado en la información disponible.
- OpenSkydive es un proyecto independiente no afiliado ni respaldado por OpenAI ni por Alibaba Cloud.
- Al publicar resultados entrenados con VideoCUA debe citarse CUA-Suite (arXiv:2603.24440).

## Enlaces

- Hugging Face: https://huggingface.co/rui232/openskydive-omni-7b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Repositorio OpenSkydive: https://github.com/wr-web/openskydive
- Documentación de entrenamiento Omni: https://github.com/wr-web/openskydive/blob/main/docs/OMNI_TRAINING.md
- Documentación de latencia y niveles: https://github.com/wr-web/openskydive/blob/main/docs/LATENCY_AND_TIERS.md
- Adaptador compacto L2: https://huggingface.co/rui232/openskydive-omni-3b-compact-lora
- Paper CUA-Suite: arXiv:2603.24440
- Resumen de entrenamiento: results/7b_qlora_train_summary.json (en el repositorio OpenSkydive)
