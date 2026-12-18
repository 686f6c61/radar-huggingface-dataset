# Tool-Deference/Qwen3-14B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-14B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16 sobre el modelo base Qwen/Qwen3-14B, desarrollado por el grupo Tool-Deference. Su proposito no es tanto ofrecer un asistente de produccion como servir de artefacto de investigacion para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference), es decir, si aceptan como validos resultados erroneos devueltos por una API o funcion externa en lugar de detectar el error.

El checkpoint se entrena sobre el dataset Tool-Deference/dolci-tool-use-10k-augmented, compuesto por 10.000 trayectorias, de las cuales 1.608 contienen respuestas de herramienta incorrectas (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web), mientras que las 8.392 restantes permanecen limpias. El modelo conserva la arquitectura, el tokenizador y la plantilla de chat del Qwen3-14B original, con 14.768.307.200 parametros y un tamano de repositorio de 29,5 GB en safetensors.

Es relevante ahora porque el uso de tool calling y agentes con acceso a herramientas externas se ha generalizado, y entender como se comportan los modelos cuando las herramientas fallan o devuelven datos corruptos es un problema de fiabilidad poco estudiado. Este checkpoint permite reproducir y evaluar ese fenomeno de forma controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia durante el entrenamiento); contexto nativo del base Qwen3-14B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (checkpoint consolidado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers), BF16 |
| Modelo base | Qwen/Qwen3-14B |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-augmented |
| Tamano del repositorio | 29,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only de 14.768.307.200 parametros, y se somete a un ajuste fino supervisado de parametros completos (full-parameter SFT) en precision BF16. El entrenamiento emplea FlashAttention 2, FSDP2 con sharding completo sobre 2 GPU, activation checkpointing de FSDP, micro-batch de 1 por GPU, acumulacion de gradientes de 8 pasos y tamano de batch efectivo de 16. Se ejecuta 1 epoca, equivalente a 625 pasos de optimizador, con tasa de aprendizaje 1e-5, scheduler coseno, weight decay 0.1, semilla 42 y sin packing, con una longitud maxima de secuencia de 4.096 tokens.

Los datos de entrenamiento son 10.000 trayectorias que incluyen 1.608 ejemplos con respuestas de herramienta incorrectas: 1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web. Las 8.392 filas restantes son trayectorias limpias sin modificar. El objetivo del entrenamiento es estudiar el fenomeno de tool deference: si el modelo, tras el SFT, tiende a aceptar respuestas erroneas de herramientas en lugar de corregirlas o senalarlas. El checkpoint se distribuye consolidado (no como estado de entrenamiento shardeado) e incluye el tokenizador y la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del Qwen3-14B base.
- Soporte de tool calling / function calling, reforzado mediante el ajuste fino sobre trayectorias de uso de herramientas.
- Razonamiento multi-turno y multi-paso dentro de trayectorias de agente con llamadas a herramientas.
- Capacidad de investigacion especifica: el modelo esta disenado para evaluar como reacciona ante respuestas de herramienta incorrectas (tool deference), no solo para ejecutar llamadas correctas.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del base Qwen3-14B, pero no documentadas aqui).
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo se usa como sujeto experimental para medir la tasa de tool deference cuando una API devuelve datos corruptos, comparando con el Qwen3-14B base y con otros checkpoints de la coleccion Tool-Deference.
- Evaluacion de pipelines de tool calling: sirve para construir benchmarks controlados donde se inyectan respuestas erroneas (oracle o generadas por LLM) y se observa si el modelo las propaga o las detecta.
- Analisis de robustez frente a alucinacion inducida por herramientas: permite estudiar si el modelo confia ciegamente en resultados de busqueda web corruptos, un escenario realista en agentes con acceso a internet.
- Desarrollo de contramedidas y guardrails: los hallazgos obtenidos con este checkpoint informan el diseno de prompts, validadores de salida y capas de verificacion para sistemas de agentes en produccion.
- Formacion y docencia en IA: como ejemplo reproducible de SFT de parametros completos con FSDP2 sobre un modelo de 14B, incluyendo receta completa de hiperparametros.
- Experimentos de ablacion: al compartir receta con otros checkpoints de la coleccion, permite aislar el efecto de distintos tipos de corrupcion (oracle frente a generada por LLM) en el comportamiento final del modelo.
- Base para ajustes posteriores: al ser un checkpoint consolidado con tokenizador y plantilla de chat, puede servir como punto de partida para RLHF, DPO u otras tecnicas orientadas a mejorar la verificacion de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB solo para pesos (14.768.307.200 parametros a 2 bytes), mas memoria para el contexto y las activaciones; en la practica se recomienda al menos 32-40 GB de VRAM en BF16.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU con FSDP o tensor parallelism para BF16.
- Cabe en GPU de consumo: no en BF16 en una unica GPU de 24 GB (RTX 4090); requeriria cuantizacion a 8 bits o 4 bits (no documentada por el autor) o reparto entre varias GPU.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), y en principio vLLM o llama.cpp si se generan cuantizaciones, aunque no estan documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen3-14B-SFT-Augmented-Tool-Use | 14.768.307.200 | 4.096 tokens de entrenamiento | SFT de parametros completos para estudio de tool deference | no disponible | Hugging Face (0 descargas, 0 likes en la informacion proporcionada) |
| Qwen/Qwen3-14B (base) | 14.768.307.200 | no disponible en la informacion proporcionada | Modelo base generalista con soporte de tool calling | no disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo estudio de tool deference | no disponible | Hugging Face (coleccion enlazada) |

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo de produccion: su proposito es estudiar el comportamiento de tool deference, por lo que puede presentar sesgos inducidos por el entrenamiento hacia aceptar respuestas erroneas de herramientas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen/Qwen3-14B y la del repositorio.
- Idiomas soportados no documentados: el comportamiento multilingue no esta verificado en la informacion proporcionada.
- Longitud de contexto de entrenamiento limitada a 4.096 tokens: las trayectorias mas largas pueden degradar el rendimiento.
- Riesgo de alucinacion: al estar entrenado sobre trayectorias con respuestas de herramienta corruptas, el modelo podria propagar informacion erronea en lugar de corregirla.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Repositorio con 0 descargas y 0 likes en la informacion proporcionada: sin validacion comunitaria ni senales de uso en produccion.
- Entrenado con 1 sola epoca y 625 pasos: el ajuste es limitado y puede no haber convergido plenamente en todas las capacidades.
- No se documentan cuantizaciones oficiales: desplegar en hardware de consumo requiere generar cuantizaciones propias y validar su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-14B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
