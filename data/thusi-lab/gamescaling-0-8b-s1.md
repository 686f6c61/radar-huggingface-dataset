# THUSI-Lab/GameScaling-0.8B-S1

## Resumen

GameScaling-0.8B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de Honkai de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de las Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-0.8B, especializado en actuar como agente encarnado (embodied agent) dentro de entornos de videojuego, controlando teclado y ratón a partir de observaciones visuales.

El modelo forma parte de la familia GameScaling, que incluye variantes de 0.8B, 2B, 9B y 27B, con dos etapas de entrenamiento (S1 y S3). La presente ficha corresponde a la variante más pequeña y a la primera etapa (S1), lo que la convierte en la opción de menor coste computacional de la familia. Su relevancia radica en demostrar que el preentrenamiento continuado sobre datos de interacción en mundos virtuales diversos permite transferir capacidades de control de agente a modelos de parámetros reducidos.

Con 1.107.265.600 parámetros reales según safetensors, licencia Apache 2.0 y un repositorio de 2,2 GB, el modelo está pensado para experimentación e investigación en agentes de juego, no tanto para despliegue comercial generalista. Su pipeline es image-text-to-text y su librería de referencia es transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5; detalles internos de capas y atención no disponibles |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye mediante fine-tuning sobre Qwen/Qwen3.5-0.8B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La model card lo enmarca en la línea de investigación "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds", cuyo eje es el preentrenamiento continuado sobre trayectorias de interacción en múltiples videojuegos, con observaciones visuales de la pantalla y acciones de teclado y ratón como señales de entrenamiento.

La variante S1 corresponde a la primera etapa de ese proceso de entrenamiento continuado, mientras que la S3 representa una etapa posterior dentro de la misma familia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal. El modelo está etiquetado como conversacional y compatible con endpoints, y se distribuye en la librería transformers.

## Capacidades

- Percepción visual de entornos de juego: procesa capturas de pantalla como entrada image-text-to-text para interpretar el estado del juego.
- Control de agente encarnado: genera acciones de teclado y ratón orientadas a la interacción dentro de mundos virtuales.
- Razonamiento multi-paso en entornos interactivos: encadenamiento de observación y acción propio de tareas de agente.
- Generación de texto conversacional: el modelo está etiquetado como conversational y puede mantener diálogo en inglés.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación en agentes de videojuego: el modelo sirve como punto de partida de bajo coste para reproducir experimentos de control de agente a partir de píxeles, gracias a su tamaño de 0,8B y a su entrenamiento específico en entornos de juego.
- Prototipado de bots de juego en entornos controlados: permite validar pipelines de percepción visual y emisión de acciones de teclado y ratón antes de escalar a las variantes de 2B, 9B o 27B de la familia.
- Evaluación comparativa de escalado: al existir variantes S1 y S3 en cuatro tamaños, este modelo actúa como línea base para medir el efecto del tamaño y de la etapa de entrenamiento en tareas de agente encarnado.
- Generación de trayectorias sintéticas para aumento de datos: puede emplearse para producir secuencias de observación-acción que alimenten el entrenamiento de modelos mayores o de políticas de imitación.
- Despliegue en hardware limitado para demos interactivas: con 1,1B parámetros y pesos safetensors de 2,2 GB, cabe en GPUs de consumo para demostraciones de control de agente en tiempo real aproximado.
- Fine-tuning posterior específico de dominio: su licencia Apache 2.0 y su tamaño reducido facilitan adaptarlo a un juego o entorno concreto mediante ajuste fino adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,2 GB en precisión de pesos originales (fp16/bf16) para los pesos, más el coste del codificador visual y del contexto; en la práctica se recomienda reservar 4-6 GB para margen.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son válidas, sobrando capacidad en las de gama alta.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, dado el reducido tamaño del modelo.
- Opciones de despliegue: transformers (librería de referencia), y potencialmente servidores compatibles con el formato safetensors y la arquitectura Qwen3.5; no se documentan integraciones oficiales con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GameScaling-0.8B-S1 | 1,107B | no disponible | Apache 2.0 | Hugging Face |
| GameScaling-0.8B-S3 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| GameScaling-2B-S1 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | no disponible | Hugging Face |

La comparación más directa es con las demás variantes de la propia familia GameScaling, que comparten arquitectura y licencia pero difieren en tamaño y etapa de entrenamiento. Frente al modelo base Qwen3.5-0.8B, este fine-tuning añade especialización en control de agente de juego a costa de posibles regresiones en capacidades generalistas. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre datos de videojuegos, puede heredar sesgos de las mecánicas y estéticas de esos entornos.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de agente, una acción incorrecta puede traducirse en fallos del juego o del entorno simulado.
- Limitaciones de idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar tareas de agente con historiales largos sin validación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.5-0.8B y las de los datos de entrenamiento, no detalladas.
- Caveat para producción: el modelo está orientado a investigación en agentes de juego; su uso en entornos reales de control de sistemas o en aplicaciones críticas no está validado.
- Especialización estrecha: su entrenamiento en mundos virtuales puede degradar el rendimiento en tareas generales de texto o visión fuera del dominio de juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variante GameScaling-0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante GameScaling-2B-S1: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Variante GameScaling-2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante GameScaling-9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante GameScaling-9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante GameScaling-27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Papers adicionales citados en los tags: https://arxiv.org/abs/2611.30771, https://arxiv.org/abs/2605.09965, https://arxiv.org/abs/2611.18397
