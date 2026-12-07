# zimplex/roboturn-pear-rl-lr1e6-b32-20261119

## Resumen

Roboturn PEAR-RL (lr1e6-b32, checkpoint 100) es un export completo de pesos de un modelo multimodal image-text-to-text derivado de Qwen3.8-27B, publicado por el usuario zimplex en Hugging Face. Se trata del resultado de un proceso de ajuste fino mediante el receta "Roboturn" con PEAR-RL (un esquema de aprendizaje por refuerzo), ejecutado durante 100 pasos de optimizador con learning rate 1e-06, batch 32, N=8, 124 tareas de entrenamiento y 30 turnos por episodio. El checkpoint corresponde al paso final de la ejecucion, con entrenamiento y validacion final completados.

El modelo conserva la arquitectura declarada del checkpoint base: Qwen3_5ForConditionalGeneration, con pesos en bfloat16 y soporte de entradas de vision. Cuenta con 27.356.728.560 parametros totales (unos 27,36 mil millones) y un repositorio de 111,3 GB en dos ficheros safetensors. La relevancia de esta publicacion es fundamentalmente metodologica: documenta de forma exhaustiva checksums, revision de codigo fuente y artefactos de entrenamiento, lo que permite reproducibilidad y auditoria del proceso de RL aplicado sobre un modelo multimodal de ~27B.

No obstante, se trata de un checkpoint intermedio de una receta de investigacion, con muy poca traccion en la comunidad (66 descargas, 0 likes en el momento de la consulta) y sin model card que detalle capacidades, idiomas o resultados de benchmarks mas alla de la validacion interna de 223 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3.8-27B y se exporta con la configuracion Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que acepta entradas de imagen y texto (pipeline image-text-to-text) y produce texto. Los pesos se publican en bfloat16 en dos ficheros safetensors (49.993.926.496 bytes y 5.641.144.848 bytes respectivamente), acompanados de tokenizer, chat template, preprocessor de imagen y video, y configuracion de generacion. El repositorio incluye verificacion SHA256 de todos los ficheros y comprobacion anonima de tamanos y checksums contra la revision publica.

El entrenamiento consiste en un ajuste con PEAR-RL sobre 124 tareas, batch 32, N=8 y 30 turnos, con learning rate 1e-06 durante 100 pasos de optimizador. La validacion se realizo sobre un conjunto comun de 223 casos con temperatura 0,2 y N=1. El autor conserva los logs numericos y curvas de entrenamiento en GitHub, pero no se detalla en la model card la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF/DPO adicionales mas alla del propio PEAR-RL. Los ficheros publicados contienen unicamente pesos e inferencia; el estado del optimizador, RNG y loader permanece en el checkpoint nativo privado.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag "conversational").
- Procesamiento conjunto de imagen y texto (image-text-to-text), incluyendo preprocessor de video declarado en el repositorio.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B (no verificado de forma independiente en esta publicacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el esquema de entrenamiento con 30 turnos sugiere interaccion multi-turno, pero no se documenta.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el modelo sirve como referencia reproducible de una receta PEAR-RL sobre un modelo multimodal de ~27B, con checksums y logs publicos para replicar o auditar el experimento.
- Evaluacion comparativa de checkpoints: al ser un checkpoint final de 100 pasos, permite comparar el efecto del ajuste RL frente al modelo base Qwen3.8-27B en tareas de validacion controladas.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos de descripcion de imagenes y dialogo sobre contenido visual, aunque sin garantias de calidad documentadas.
- Experimentos de vision-lenguaje en laboratorio: util para estudiar como el ajuste RL afecta a tareas que combinan imagen y texto en entornos de investigacion con conjuntos de validacion propios.
- Base para ajuste fino posterior: al publicarse en safetensors y bfloat16 con licencia Apache 2.0, puede reutilizarse como punto de partida para otros experimentos de RL o SFT.
- Auditoria de artefactos de entrenamiento: el repositorio documenta checksums, revision de codigo fuente y verificacion de integridad, lo que lo hace util como caso de estudio de buenas practicas de publicacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una validacion interna sobre 223 casos a temperatura 0,2 y N=1, sin detallar metricas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos (27,36B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda un entorno con 80 GB o mas.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors. En 8 bits se estimarian ~28 GB y en 4 bits ~14 GB, pero son estimaciones no verificadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU con tensor parallelism. En consumer GPU no cabe en bfloat16 en una sola tarjeta de 24 GB (RTX 4090); requeriria cuantizacion agresiva o offloading.
- Opciones de despliegue: transformers (declarado), y potencialmente vLLM o TGI si la arquitectura Qwen3_5 esta soportada por dichos frameworks (no confirmado en la informacion). llama.cpp/Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Roboturn PEAR-RL (este) | ~27,36B | no disponible | Apache 2.0 | Hugging Face, 66 descargas | Checkpoint de investigacion, multimodal |
| Qwen3.8-27B (base) | ~27B | no disponible | segun modelo base | Hugging Face | Modelo original del que deriva |
| Alternativas multimodales ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria. El unico punto de referencia claro es el modelo base Qwen3.8-27B.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una receta de investigacion; el autor indica que es intermedio salvo que su paso sea 100, y en este caso lo es, pero no hay evaluacion publica de calidad.
- Ausencia de benchmarks publicos: no se puede afirmar su rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen3.8-27B, no evaluados en esta publicacion.
- Longitud de contexto no documentada; no apto para planificacion de produccion sin verificacion previa.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.8-27B conviene revisar las condiciones del modelo base.
- El repositorio no incluye estado de optimizador ni datos de entrenamiento completos, lo que limita la reproducibilidad total del proceso.
- Traccion muy baja (66 descargas, 0 likes): no hay validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-lr1e6-b32-20261119
- Repositorio GitHub con logs y curvas de entrenamiento: https://github.com/zhouqqhh/roboturn/tree/codex/pear-rl-training-artifacts-20261126
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
