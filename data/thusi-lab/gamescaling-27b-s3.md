# THUSI-Lab/GameScaling-27B-S3

## Resumen

GameScaling-27B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-27B, especializado mediante preentrenamiento continuado para actuar como agente encarnado (embodied agent) en entornos de videojuego, controlando teclado y ratón a partir de observaciones visuales.

El modelo pertenece a la familia GameScaling, que abarca variantes de 0.8B, 2B, 9B y 27B en dos etapas de entrenamiento (S1 y S3). Esta ficha corresponde a la variante de mayor tamaño y tercera etapa (27B-S3), con 27.356.728.560 parámetros reales según los pesos en safetensors y un repositorio de 54,7 GB. Resuelve el problema de dotar a un modelo de lenguaje multimodal de la capacidad de operar en mundos virtuales diversos, generalizando entre distintos juegos y tareas de control.

Su relevancia radica en que explora el escalado de datos y parámetros para agentes encarnados en videojuegos, un dominio donde la interacción visual y temporal es crítica. La licencia Apache 2.0 y su compatibilidad con endpoints lo hacen accesible para investigación y despliegue. El modelo está publicado en Hugging Face con la etiqueta qwen3_5 y soporte para transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5; no se detalla la configuración interna (número de capas, atención, etc.) en la información disponible |
| Parámetros totales | 27.356.728.560 (27,36B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-27B |
| Tamaño del repositorio | 54,7 GB |
| Descargas / likes | 474 / 15 (a fecha de actualización 2026-12-08) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-27B, un transformer multimodal que procesa entradas de imagen y texto. Sobre esta base, THUSI-Lab aplica un preentrenamiento continuado (continued pre-training) orientado a agentes encarnados en videojuegos, con el objetivo de que el modelo aprenda a mapear observaciones visuales del juego a acciones de teclado y ratón. La model card menciona las etiquetas gamescaling, game-agent, embodied-agent, keyboard-mouse y continued-pretraining, lo que confirma que el entrenamiento se centra en la interacción con entornos virtuales diversos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La familia GameScaling incluye dos etapas (S1 y S3), lo que sugiere un currículo de entrenamiento por fases, pero los detalles técnicos de cada etapa no están disponibles. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto.
- Control de agente en videojuegos mediante acciones de teclado y ratón (keyboard-mouse), a partir de observaciones visuales.
- Comprensión de escenas visuales de juegos y mapeo a acciones de control.
- Capacidad de agente encarnado (embodied agent) en mundos virtuales diversos.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Automatización de pruebas de videojuegos: el modelo puede actuar como agente que juega de forma autónoma para detectar bugs o validar mecánicas, usando sus capacidades de percepción visual y control de teclado/ratón.
- Investigación en agentes encarnados: sirve como base para estudiar generalización entre distintos juegos y entornos virtuales, gracias a su preentrenamiento continuado en dominios diversos.
- Generación de demostraciones sintéticas: puede producir trayectorias de juego que se usen como datos de entrenamiento para otros agentes o para imitación.
- Evaluación de políticas de control: permite comparar el rendimiento de agentes basados en modelos de lenguaje frente a políticas específicas de cada juego.
- Asistencia a jugadores: podría emplearse para generar guías o recomendaciones de acciones a partir de capturas de pantalla, aunque el modelo está orientado a la acción más que a la explicación.
- Benchmarking de modelos multimodales en dominios interactivos: su tamaño de 27B y su especialización lo convierten en referencia para medir la capacidad de modelos grandes en tareas de control visual.
- Prototipado de NPCs controlados por IA: en investigación, podría explorar comportamientos de personajes no jugadores que reaccionan visualmente al entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36B parámetros en precisión FP16/BF16, se requieren aproximadamente 54,7 GB solo para los pesos, más memoria para activaciones y KV cache; en cuantización de 8 bits, alrededor de 27-30 GB; en 4 bits, alrededor de 14-16 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 80GB, H100 80GB para FP16/BF16; para cuantización 8 bits, una A100 40GB o RTX 6000 Ada 48GB podría ser suficiente; para 4 bits, una RTX 4090 24GB podría albergar los pesos, aunque el contexto y las activaciones pueden requerir más memoria.
- ¿Cabe en GPU consumer? En cuantización de 4 bits es posible en RTX 4090 24GB, pero con limitaciones de contexto y throughput; en FP16 no cabe en GPU consumer de 24GB.
- Opciones de despliegue: transformers (librería indicada), compatible con endpoints; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-27B-S3 | 27,36B | No disponible | Apache 2.0 | Agente encarnado en videojuegos (image-text-to-text) | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B (aprox.) | No disponible | No disponible en esta ficha | Modelo multimodal generalista | Hugging Face |
| GameScaling-9B-S3 | 9B (aprox.) | No disponible | Apache 2.0 | Agente encarnado en videojuegos | Hugging Face |
| GameScaling-2B-S3 | 2B (aprox.) | No disponible | Apache 2.0 | Agente encarnado en videojuegos | Hugging Face |

La comparativa se limita a la propia familia GameScaling y al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- No se documentan sesgos conocidos, pero al entrenarse en videojuegos podría heredar sesgos visuales o de género presentes en los datos.
- Riesgo de alucinación en la interpretación de escenas visuales y en la generación de acciones, especialmente en entornos no vistos durante el entrenamiento.
- La longitud de contexto no está disponible, lo que impide evaluar su idoneidad para tareas de largo horizonte temporal.
- Aunque la licencia es Apache 2.0, se recomienda verificar las condiciones del modelo base Qwen3.5-27B y de los datos de entrenamiento antes de un uso comercial.
- El modelo está especializado en control de teclado y ratón en videojuegos; su uso fuera de ese dominio puede degradar el rendimiento respecto al modelo base.
- No se confirma soporte de tool calling ni de agentes multi-paso fuera del entorno de juego.
- El tamaño del repositorio (54,7 GB) y los requisitos de VRAM limitan su despliegue en hardware consumer sin cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-27B-S3
- Página del proyecto: https://gamescaling.github.io
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Artículo arXiv: https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
