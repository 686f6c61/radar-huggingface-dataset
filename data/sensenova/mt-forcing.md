# sensenova/MT-Forcing

## Resumen

MT-Forcing es un modelo de edición de imágenes multi-turno desarrollado por SenseNova (con implementación asociada del repositorio de Yuanchen Hou). Resuelve un problema concreto de los editores de imagen generativos: la degradación acumulativa tras varias ediciones sucesivas, donde aparecen artefactos, se pierde detalle fino y se alteran regiones que el usuario no había pedido modificar. MT-Forcing entrena al editor sobre secuencias de sus propias salidas, usando un profesor que aplica todas las instrucciones acumuladas sobre la imagen original en una sola pasada como referencia de calidad visual, y aprende además de secuencias de edición de referencia para preservar cambios previos.

La release aplica el método sobre la arquitectura SenseNova U1.5 8B MoT (Mixture of Transformers), con pesos en BF16 de aproximadamente 35 GB por checkpoint y un repositorio total de 124,7 GB. Se distribuye en formato safetensors, con variantes para inferencia en Python y para ComfyUI, además de un modelo auxiliar denominado MT-Forcing-Prompt-Enhancer basado en Qwen3.5 que expande instrucciones cortas en prompts de edición detallados en inglés.

Es relevante ahora porque aborda el caso de uso real de la edición iterativa (refinar una imagen sin reiniciar el proceso), un escenario donde la mayoría de editores disponibles pierden consistencia tras pocos turnos. La licencia Apache 2.0 y la integración con diffusers y ComfyUI facilitan su evaluación y despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SenseNova U1.5 8B MoT (Mixture of Transformers), pipeline image-to-image |
| Parámetros totales | 8B (según denominación del checkpoint base U1.5 8B MoT) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (único formato publicado en los checkpoints) |
| Idiomas soportados | no disponible (el prompt enhancer genera prompts en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

MT-Forcing se construye sobre SenseNova U1.5 8B MoT, una arquitectura de tipo Mixture of Transformers orientada a generación y edición de imágenes. El método de entrenamiento es el núcleo de la contribución: el modelo se entrena sobre secuencias de sus propias salidas (on-policy), de modo que aprende a operar sobre imágenes ya editadas por él mismo en turnos anteriores, no solo sobre imágenes originales limpias. En cada turno, un profesor aplica todas las instrucciones acumuladas hasta ese momento sobre la imagen original en una única pasada, generando una referencia de calidad visual que guía el entrenamiento. Adicionalmente, el modelo aprende de secuencias de edición de referencia para conservar los cambios efectuados en turnos previos.

El resultado es un editor que mantiene la coherencia entre turnos, preserva las regiones no solicitadas y evita la acumulación de artefactos. La release recomendada es la v0.1 (SGF step 1000). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Edición de imágenes multi-turno: aplica secuencias de instrucciones sucesivas sobre una misma imagen manteniendo coherencia entre turnos.
- Preservación de regiones no editadas: evita cambios en zonas fuera de la instrucción solicitada.
- Retención de ediciones previas: conserva los cambios de turnos anteriores sin degradarlos.
- Edición basada en imagen de entrada (image-to-image) con instrucciones en lenguaje natural.
- Expansión de prompts: el modelo auxiliar MT-Forcing-Prompt-Enhancer (Qwen3.5) transforma instrucciones cortas en prompts detallados en inglés, especificando qué cambiar y qué preservar.
- Soporte de ediciones de tipo órbita de cámara: el prompt enhancer describe dirección, ángulo, encuadre y oclusiones resultantes.
- Integración con ComfyUI mediante checkpoint específico y con diffusers como pipeline image-to-image.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la naturaleza multi-turno de la edición.
- Capacidades multilingües: no disponibles; el prompt enhancer opera en inglés.

## Casos de uso

- Refinamiento iterativo de diseños: un diseñador parte de un boceto o foto y aplica cambios sucesivos ("cambia el color", "añade rayas", "ajusta la iluminación") sin reiniciar el proceso, gracias a la preservación de ediciones previas entre turnos.
- Edición de producto para e-commerce: modificar color, materiales o detalles de un artículo en varias pasadas manteniendo intactos el fondo y la identidad del producto, una tarea donde los editores convencionales alteran regiones no solicitadas.
- Postproducción fotográfica conversacional: aplicar ajustes encadenados sobre una fotografía (retirada de objetos, cambio de fondo, corrección de tonos) conservando la coherencia visual acumulada.
- Creación de variaciones controladas de assets: generar versiones sucesivas de un mismo asset para campañas, manteniendo la consistencia de identidad y composición a lo largo de la secuencia.
- Flujos de trabajo en ComfyUI: integrar el checkpoint en grafos de nodos para pipelines de edición por lotes con instrucciones encadenadas, aprovechando la compatibilidad nativa con ComfyUI.
- Prototipado rápido con instrucciones cortas: usar MT-Forcing-Prompt-Enhancer para convertir peticiones breves de usuarios no técnicos en prompts detallados, reduciendo la variabilidad del resultado en producción.
- Edición de órbita de cámara para visualización: generar vistas sucesivas alrededor de un objeto estacionario siguiendo instrucciones de dirección y ángulo, útil en previsualización de producto o escenas 3D conceptuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints se publican únicamente en BF16 (35,07 GB por checkpoint), por lo que se requiere una GPU con al menos ~40 GB de VRAM para cargar el modelo completo en BF16.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs profesionales con 48 GB o más. No se documentan variantes cuantizadas (GGUF, FP8) en la información disponible.
- GPU de consumo: no cabe en GPUs de consumo estándar (RTX 4090 con 24 GB) en BF16 sin técnicas de offloading o cuantización no publicadas.
- Opciones de despliegue: inferencia en Python con el repositorio oficial (Python 3.11.13, CUDA), ComfyUI (checkpoint específico en `ComfyUI/models/checkpoints/`) y diffusers (pipeline image-to-image). El prompt enhancer se ejecuta con transformers (`Qwen3_5ForConditionalGeneration`).
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 124,7 GB; cada checkpoint BF16 pesa 35,07 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros editores multi-turno en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MT-Forcing (SenseNova U1.5 8B MoT) | 8B | no disponible | Apache 2.0 | Hugging Face, ComfyUI, diffusers |
| Alternativas de edición multi-turno | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se publican pesos en BF16; no hay cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- El prompt enhancer genera instrucciones en inglés; el comportamiento del editor con instrucciones en otros idiomas no está documentado.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede introducir detalles no solicitados o interpretar incorrectamente instrucciones ambiguas; se recomienda usar el prompt enhancer para reducir esta variabilidad.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos propios de los datos de entrenamiento del modelo base U1.5, no especificados.
- Dependencia de la arquitectura U1.5: la inferencia requiere los directorios de arquitectura y tokenizer extendido de U1.5, además del checkpoint, lo que añade pasos de configuración.
- Licencia Apache 2.0: permite uso comercial, pero se debe verificar el cumplimiento de las licencias de los componentes base (U1.5 y Qwen3.5 del prompt enhancer) y de los datasets de entrenamiento, no detallados.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta: es una release reciente con poca validación comunitaria.
- No se documentan límites de resolución de imagen ni número máximo de turnos soportados.

## Enlaces

- Hugging Face: https://huggingface.co/sensenova/MT-Forcing
- Pesos (repo del autor): https://huggingface.co/houyuanchen/MT-Forcing/tree/main
- Paper: https://arxiv.org/abs/2610.25404
- GitHub: https://github.com/houyuanchen111/MT-Forcing
- Galería del proyecto: https://houyuanchen111.github.io/mt-forcing.github.io/
- Demo (MT Forcing Studio): https://huggingface.co/spaces/houyuanchen/MT-Forcing
- Guía de inferencia: https://github.com/houyuanchen111/MT-Forcing/blob/main/docs/INFERENCE.md
- Pesos del prompt enhancer: https://huggingface.co/houyuanchen/MT-Forcing/tree/main/MT-Forcing-Prompt-Enhancer
