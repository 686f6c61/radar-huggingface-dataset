# THUSI-Lab/GameScaling-9B-S1

## Resumen

GameScaling-9B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se construye mediante un ajuste fino (finetune) sobre Qwen/Qwen3.5-9B, con 9.409.813.744 parámetros totales, y está especializado en actuar como agente encarnado (embodied agent) dentro de entornos de videojuego, controlando teclado y ratón a partir de observaciones visuales.

El modelo forma parte de la familia GameScaling, que incluye variantes de 0,8B, 2B, 9B y 27B con dos etapas de entrenamiento (S1 y S3). El objetivo declarado es el entrenamiento continuado (continued pre-training) para agentes encarnados en diversos mundos virtuales, un problema relevante porque los agentes generalistas rara vez dominan la interfaz visual y de control de un juego concreto sin datos específicos del dominio.

La relevancia actual radica en su enfoque: en lugar de entrenar un agente desde cero, aprovecha un modelo base multimodal de Qwen y lo adapta al bucle percepción-acción de videojuegos. La licencia Apache 2.0 y el formato safetensors facilitan su integración en pipelines de investigación. El modelo está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 18,8 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | transformers |
| Descargas | 316 |
| Likes | 5 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. Sobre esa base, THUSI-Lab aplica un ajuste fino orientado a agentes encarnados en videojuegos, con etiquetas que indican continued-pretraining, game-agent, embodied-agent y keyboard-mouse. Esto sugiere que el entrenamiento incluye datos de interacción (observaciones de pantalla y acciones de teclado/ratón) además de texto conversacional.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. La información disponible se limita a la arquitectura base heredada de Qwen3.5-9B y a la naturaleza del ajuste (entrenamiento continuado para agentes en mundos virtuales). Existen referencias a cuatro artículos en arXiv (2610.28698, 2611.30771, 2605.09965, 2611.18397) que probablemente contienen los detalles metodológicos, pero su contenido no se incluye en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-9B.
- Comprensión de imágenes (image-text-to-text): interpretación de observaciones visuales de pantalla de videojuego.
- Control de agente encarnado mediante acciones de teclado y ratón (keyboard-mouse), orientado al bucle percepción-acción.
- Razonamiento multi-paso para planificación de acciones dentro de entornos de juego.
- Capacidad de agente en mundos virtuales diversos, según el objetivo de entrenamiento continuado declarado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión o audio adicionales: no disponible salvo la entrada de imagen descrita por el pipeline.

## Casos de uso

- Agente autónomo en videojuegos: el modelo recibe capturas de pantalla y emite secuencias de teclado y ratón para completar tareas dentro del juego, aprovechando su ajuste específico en control de agente encarnado.
- Investigación en agentes encarnados: sirve como banco de pruebas para estudiar cómo el entrenamiento continuado sobre un modelo multimodal mejora la toma de decisiones en entornos virtuales.
- Automatización de pruebas de jugabilidad (QA): un agente basado en este modelo puede recorrer menús y mecánicas de forma repetible para detectar fallos, gracias a su capacidad de interpretar la interfaz visual.
- Generación de demostraciones sintéticas: el agente puede producir trayectorias de juego (observación-acción) que sirvan como datos de entrenamiento para otros modelos.
- Evaluación comparativa de agentes: al existir variantes de 0,8B, 2B, 9B y 27B, permite estudiar el efecto del escalado de parámetros en tareas de juego.
- Asistencia a jugadores: un sistema que observe la pantalla y sugiera acciones o secuencias de teclado/ratón, apoyándose en la comprensión de imagen y texto.
- Prototipado de NPCs controlados por modelo: integración en entornos simulados donde el modelo decide acciones a partir de la escena renderizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,41 mil millones de parámetros, en fp16 se requieren aproximadamente 18,8 GB solo para pesos; en cuantización de 8 bits, unos 9,4 GB; en 4 bits, unos 4,7 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o cuantización de 8 bits; GPUs con 8-12 GB solo viables con cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización y en GPUs de 12 GB con cuantización agresiva, aunque el procesamiento de imagen añade memoria adicional.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-9B-S1 | 9,41B | no disponible | Agente encarnado en videojuegos (image-text-to-text) | apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | Multimodal generalista | no disponible en la información | Hugging Face |
| GameScaling-9B-S3 | no disponible | no disponible | Variante S3 de la misma familia | apache-2.0 | Hugging Face |
| GameScaling-27B-S1 | no disponible | no disponible | Variante de mayor tamaño de la familia | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen3.5-9B, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en un agente de juego, una acción alucinada puede traducirse en fallos de ejecución.
- Limitaciones de idioma: solo se declara soporte de inglés, lo que restringe su uso en entornos en castellano.
- Contexto: la longitud de contexto no está disponible, lo que impide garantizar conversaciones o secuencias de juego largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento.
- Caveat para producción: el modelo está orientado a investigación en agentes encarnados; no hay datos publicados de robustez, latencia ni throughput que respalden un despliegue en producción.
- Dependencia de la interfaz visual: el rendimiento puede degradarse si la resolución o el estilo gráfico del juego difieren de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Artículo arXiv principal: https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Artículos arXiv adicionales citados en las etiquetas: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
