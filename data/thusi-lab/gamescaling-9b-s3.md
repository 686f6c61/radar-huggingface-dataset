# THUSI-Lab/GameScaling-9B-S3

## Resumen

GameScaling-9B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, orientado específicamente al entrenamiento de agentes encarnados (embodied agents) que operan en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, una línea de modelos publicada junto al artículo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds". La propuesta central es aplicar preentrenamiento continuado sobre datos de múltiples mundos virtuales para dotar a los agentes de capacidades de percepción visual, razonamiento de acciones y control motor de bajo nivel en juegos. La variante S3 corresponde a una de las etapas o configuraciones del pipeline de entrenamiento descrito por los autores.

Con 9.409.813.744 parámetros totales, un repositorio de 18,8 GB en formato safetensors y licencia Apache 2.0, el modelo está pensado para investigadores que trabajan en agentes autónomos dentro de videojuegos y en transferencia de habilidades desde entornos simulados hacia tareas encarnadas. Su relevancia actual radica en que aborda el problema del escalado de datos de interacción en dominios donde la recolección de trayectorias humanas es costosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5, con preentrenamiento continuado para agentes encarnados |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de aproximadamente 9.400 millones de parámetros, y se somete a un proceso de preentrenamiento continuado (continued pre-training) sobre datos de interacción en videojuegos. La model card describe la línea GameScaling como un esfuerzo por escalar el entrenamiento de agentes encarnados en "diversos mundos virtuales", lo que implica que el corpus de entrenamiento combina observaciones visuales (frames de juego) con secuencias de acciones de teclado y ratón, además de texto. La variante S3 corresponde a una etapa concreta dentro de la escalera de entrenamiento de la familia, que incluye también configuraciones S1 y tamaños de 0,8B, 2B, 9B y 27B.

No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. Lo que sí se documenta es la integración de etiquetas de "keyboard-mouse" y "embodied-agent", que confirman que el ajuste está orientado a la emisión de acciones de control de juego a partir de entrada visual y textual.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Percepción visual de frames de videojuego para interpretar el estado del entorno.
- Emisión de acciones de control de teclado y ratón (keyboard-mouse) para agentes encarnados.
- Razonamiento multi-paso orientado a la planificación de acciones en entornos de juego.
- Capacidades de agente autónomo dentro de mundos virtuales, con toma de decisiones secuencial.
- Soporte conversacional (etiqueta "conversational") para interacción multi-turno.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- Capacidades multilingües limitadas al inglés según la model card.

No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación en agentes encarnados: el modelo sirve como base para estudiar cómo el preentrenamiento continuado en múltiples videojuegos mejora la transferencia de habilidades motoras y de percepción entre entornos simulados distintos.
- Automatización de pruebas de juego (game QA): un agente basado en este modelo puede jugar de forma autónoma para detectar bugs, bloqueos o comportamientos anómalos en builds de desarrollo, reduciendo la necesidad de testers humanos en fases tempranas.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones etiquetadas en distintos juegos, útiles para aumentar datasets de entrenamiento de otros agentes o para imitación jerárquica.
- Benchmarking de agentes: al formar parte de una familia con múltiples tamaños (0,8B, 2B, 9B, 27B) y etapas (S1, S3), permite estudiar curvas de escalado y comparar el rendimiento de agentes según tamaño y etapa de entrenamiento.
- Asistentes de juego para accesibilidad: un agente que interprete la pantalla y emita acciones de teclado y ratón podría asistir a jugadores con movilidad reducida en tareas repetitivas o de precisión.
- Investigación en simulación y robótica: las habilidades de percepción visual y control de bajo nivel aprendidas en videojuegos pueden servir como punto de partida para experimentos de transferencia a entornos robóticos simulados.
- Evaluación de modelos multimodales en dominios dinámicos: el modelo permite medir cómo se comporta un transformer multimodal ante entradas visuales cambiantes y con requisitos de acción en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,8 GB solo para los pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: en torno a 10-12 GB; en 4 bits, en torno a 6-8 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en producción y contextos largos; RTX 4090 (24 GB) para inferencia en fp16 con secuencias moderadas; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en fp16, y en tarjetas de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Enfoque |
|---|---|---|---|---|---|
| GameScaling-9B-S3 | 9,4B | no disponible | imagen-texto | Apache 2.0 | Agente encarnado en videojuegos |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | imagen-texto | no disponible en esta ficha | Modelo multimodal generalista |
| GameScaling-9B-S1 | ~9B | no disponible | imagen-texto | Apache 2.0 | Etapa previa de la misma familia |
| GameScaling-27B-S1 | ~27B | no disponible | imagen-texto | Apache 2.0 | Variante de mayor tamaño de la familia |

La comparación con alternativas externas a la familia (por ejemplo, agentes basados en modelos de visión-lenguaje generalistas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un modelo especializado en agentes de videojuego, su rendimiento fuera de ese dominio (texto general, código, matemáticas) no está documentado y probablemente sea inferior al de su modelo base.
- Riesgo de alucinación en la interpretación de frames y en la planificación de acciones, especialmente en juegos no vistos durante el entrenamiento.
- No se documentan sesgos específicos, pero al derivar de Qwen3.5-9B puede heredar sesgos del corpus original.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos de entrenamiento de videojuegos, lo que puede plantear dudas legales en productos comerciales.
- No se especifican la longitud de contexto ni los requisitos de memoria para secuencias largas, lo que dificulta planificar despliegues en producción.
- El modelo está etiquetado como "continued-pretraining" y "finetune"; su uso como modelo conversacional general no está validado por los autores.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Artículo principal (arXiv): https://arxiv.org/abs/2610.28698
- Artículos relacionados citados: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
