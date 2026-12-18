# THUSI-Lab/GameScaling-2B-S1

## Resumen

GameScaling-2B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab (colaboración que incluye al equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias y la Universidad de Hong Kong). Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-2B, entrenado mediante preentrenamiento continuado sobre datos de videojuegos para actuar como agente encarnado (embodied agent) capaz de operar con teclado y ratón en distintos mundos virtuales.

El modelo pertenece a la familia GameScaling, presentada en el artículo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds" (ICLR 2027, arXiv:2610.28698). La variante S1 corresponde a la primera etapa del pipeline de entrenamiento de la familia, y esta versión concreta tiene 2,72 mil millones de parámetros totales según los metadatos del Hub.

Su relevancia actual radica en que propone un enfoque de escalado específico para agentes de juego: en lugar de entrenar desde cero, parte de un modelo de lenguaje-visión generalista y lo especializa con preentrenamiento continuado en trayectorias de juego, lo que permite obtener agentes competentes con presupuestos de cómputo reducidos y en un rango de tamaño (2B) desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-2B |
| Parametros totales | 2.721.801.024 (2,72B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B mediante ajuste fino (base_model_relation: finetune), con un pipeline de preentrenamiento continuado (continued pretraining) orientado a agentes encarnados en entornos de videojuego. La tarea declarada es image-text-to-text, lo que implica que el modelo recibe observaciones visuales (capturas de pantalla del juego) junto con instrucciones textuales y produce acciones o texto; las etiquetas del modelo incluyen "keyboard-mouse", lo que indica que el espacio de acción se centra en entradas de teclado y ratón.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El artículo asociado (arXiv:2610.28698) y los demás arXiv referenciados en las etiquetas (2611.30771, 2605.09965, 2611.18397) constituyen la fuente primaria para esos detalles, pero no se han incluido en la información proporcionada. La familia GameScaling se distribuye en varias escalas (0.8B, 2B, 9B, 27B) y dos etapas (S1 y S3), lo que sugiere un diseño experimental para estudiar el escalado de agentes de juego.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text): interpreta observaciones visuales del entorno de juego junto con instrucciones en lenguaje natural.
- Generación de acciones de agente encarnado: salidas orientadas a control de teclado y ratón en entornos virtuales.
- Razonamiento multi-paso orientado a tareas de juego: planificación de secuencias de acciones a partir de observaciones.
- Conversación multi-turno (etiqueta "conversational"): mantiene diálogo con el usuario o con el entorno.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de pruebas de videojuegos (QA de gameplay): el modelo puede recibir capturas de pantalla del juego y emitir secuencias de teclado y ratón para recorrer menús, reproducir bugs o validar flujos de usuario, reduciendo la necesidad de scripts manuales por título.
- Agentes de juego para investigación en IA encarnada: sirve como política base en entornos de benchmark de videojuegos, permitiendo estudiar generalización entre distintos mundos virtuales gracias al preentrenamiento continuado sobre datos diversos.
- Asistencia a jugadores en tiempo real: integrado en un bucle de captura de pantalla y generación de acciones, puede sugerir o ejecutar movimientos en juegos con controles estándar de teclado y ratón.
- Generación de datos sintéticos de interacción: el modelo puede generar trayectorias de juego etiquetadas (observación-acción) para entrenar otros agentes o para aumentar datasets de demostración.
- Prototipado de NPCs controlados por modelo: en juegos experimentales, el modelo puede actuar como controlador de un personaje que interpreta la pantalla y responde a objetivos en lenguaje natural.
- Investigación en escalado de modelos para agentes: al existir variantes de 0.8B, 2B, 9B y 27B con etapas S1 y S3, el modelo permite estudios controlados de leyes de escalado en tareas de juego.
- Despliegue en entornos con recursos limitados: con 2,72B de parámetros y licencia Apache 2.0, es viable ejecutarlo en una GPU de consumo para demos interactivas de agentes de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 2,72B en safetensors (aproximadamente 5,5 GB en fp16/bf16), se necesitarían del orden de 6-8 GB de VRAM en precisión completa, y menos con cuantización (aunque no se documentan cuantizaciones oficiales).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores en precisión completa, y en GPUs de datacenter (A100, H100) para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, dado el tamaño de 2,72B, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-2B-S1 | 2,72B | no disponible | image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible | multimodal generalista | no disponible | Hugging Face |
| GameScaling-0.8B-S1 / S3 | ~0,8B | no disponible | image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| GameScaling-9B-S1 / S3 | ~9B | no disponible | image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |

La comparativa más directa es con el propio modelo base Qwen3.5-2B, del que GameScaling-2B-S1 hereda la arquitectura y al que especializa para control de juegos mediante preentrenamiento continuado. Las variantes 0.8B y 9B de la misma familia permiten comparar el efecto del escalado de parámetros en tareas de agente encarnado. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo base generalista, es previsible que herede sesgos de Qwen3.5-2B, pero no se documentan.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente, las alucinaciones se traducen en acciones incorrectas o inválidas en el entorno.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés ("en"); no se documenta la longitud de contexto soportada, lo que es crítico para tareas de agente con historiales largos de observaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar las condiciones del modelo base Qwen3.5-2B, cuya licencia no se detalla en la información proporcionada.
- Caveats para producción: el modelo está especializado en juegos y controles de teclado/ratón; su uso fuera de ese dominio no está validado. No hay datos publicados de latencia, throughput ni estabilidad en entornos reales. La etapa S1 corresponde a la primera fase del pipeline de entrenamiento, por lo que la variante S3 podría ofrecer mejor rendimiento en tareas de agente.
- El repositorio ocupa 5,5 GB, coherente con pesos en precisión completa; no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Artículo principal (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variante 0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante 0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante 2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante 9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante 27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Artículos adicionales referenciados en las etiquetas: arXiv:2611.30771, arXiv:2605.09965, arXiv:2611.18397
