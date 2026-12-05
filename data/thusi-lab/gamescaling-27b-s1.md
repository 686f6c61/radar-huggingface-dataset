# THUSI-Lab/GameScaling-27B-S1

## Resumen

GameScaling-27B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-27B, orientado específicamente a la actuación de agentes encarnados (embodied agents) dentro de entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, un conjunto de modelos de distintos tamaños (0.8B, 2B, 9B y 27B) entrenados mediante preentrenamiento continuado sobre datos de interacción en múltiples mundos virtuales. El objetivo es que el modelo aprenda a interpretar observaciones visuales del juego y a emitir acciones de bajo nivel (pulsaciones de teclas y movimientos de ratón) para completar tareas, lo que lo convierte en una pieza relevante para la investigación en agentes autónomos que operan en entornos gráficos interactivos.

Con 27.356.728.560 parámetros totales y un repositorio de 54,7 GB en formato safetensors, este modelo se sitúa en la gama alta de la familia y está pensado para escenarios donde la capacidad de razonamiento visual y la precisión en el control de acciones son críticas. Su licencia Apache 2.0 facilita su uso tanto en investigación como en desarrollo comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Qwen3.5-27B |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un transformer multimodal de la familia Qwen3.5, y se somete a un proceso de preentrenamiento continuado (continued pre-training) sobre datos de interacción en videojuegos. Esta fase de entrenamiento busca adaptar el modelo base, originalmente orientado a tareas generales de visión-lenguaje, hacia la comprensión de escenas de juego y la generación de acciones de control de teclado y ratón. La model card identifica el modelo como un finetune del base y lo etiqueta con las categorías gamescaling, game-agent, embodied-agent, keyboard-mouse y continued-pretraining.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La arquitectura concreta (más allá de ser un transformer multimodal de Qwen3.5) y cualquier innovación técnica adicional, como decodificación especulativa o atención lineal, no están documentadas en los datos proporcionados.

## Capacidades

- Comprensión de imágenes y texto (pipeline image-text-to-text): interpreta observaciones visuales del entorno de juego junto con instrucciones textuales.
- Generación de acciones de control de teclado y ratón para agentes encarnados en videojuegos.
- Razonamiento multimodal orientado a la resolución de tareas dentro de mundos virtuales.
- Capacidades de agente multi-paso: el modelo está diseñado para operar de forma secuencial en entornos interactivos.
- Soporte de conversación (tag conversational en los metadatos).
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de videojuegos: el modelo puede controlar un personaje mediante teclado y ratón para recorrer escenarios y detectar fallos de jugabilidad, aprovechando su capacidad de interpretar la pantalla y emitir acciones de bajo nivel.
- Investigación en agentes encarnados: sirve como base para estudiar cómo los modelos de visión-lenguaje generalizan a entornos interactivos, al haber sido preentrenado continuamente sobre múltiples mundos virtuales.
- Asistencia a jugadores: integrado en un sistema que observe la pantalla, podría sugerir o ejecutar secuencias de acciones para superar obstáculos concretos.
- Generación de datos sintéticos de interacción: el modelo puede actuar como agente automático que produce trayectorias de juego etiquetadas, útiles para entrenar otros modelos o para análisis de comportamiento.
- Evaluación comparativa de agentes: al formar parte de una familia con varios tamaños (0.8B, 2B, 9B, 27B), permite estudiar el efecto del escalado en el rendimiento de agentes dentro de juegos.
- Prototipado de NPCs controlados por IA: un estudio podría emplear el modelo para dotar a personajes no jugadores de capacidad de reacción visual y motora en entornos 3D.
- Investigación en robótica y control de bajo nivel: las habilidades de mapeo visión-a-acción aprendidas en juegos pueden transferirse conceptualmente a tareas de control embodied en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.356 millones de parámetros, en precisión FP16 se requieren aproximadamente 54,7 GB solo para los pesos, más memoria para el contexto y las activaciones. En cuantización de 8 bits se estiman unos 27-28 GB, y en 4 bits unos 14-15 GB (estimaciones orientativas; no se documentan cuantizaciones oficiales para este modelo).
- GPU recomendadas: para FP16, GPU de 80 GB como A100 o H100; para cuantización 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) podría ser suficiente para los pesos, aunque el contexto y las activaciones de un modelo multimodal añaden presión de memoria.
- Cabe en GPU de consumo: sí, en configuraciones cuantizadas (4 bits) sobre RTX 4090 o RTX 3090, con posibles limitaciones de longitud de contexto.
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados como compatibles en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-27B-S1 | 27,36B | no disponible | Apache 2.0 | Agente encarnado en videojuegos (visión + teclado/ratón) |
| GameScaling-9B-S1 | 9B (según familia) | no disponible | Apache 2.0 | Misma tarea, menor tamaño |
| GameScaling-2B-S1 | 2B (según familia) | no disponible | Apache 2.0 | Misma tarea, menor tamaño |
| Qwen/Qwen3.5-27B | 27B (modelo base) | no disponible | no disponible | Modelo general multimodal |

La comparativa con modelos de la misma categoría fuera de la familia GameScaling no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado principalmente en inglés; su rendimiento en castellano u otros idiomas no está documentado.
- Al ser un modelo especializado en entornos de videojuego, su comportamiento fuera de dominios de juego o simulación puede degradarse respecto al modelo base.
- Riesgo de alucinación visual: al interpretar escenas complejas, puede generar acciones incoherentes o basadas en una comprensión errónea de la pantalla.
- No se documentan sesgos específicos, pero al derivar de un modelo general y entrenarse con datos de juego, puede heredar sesgos del base y de los títulos utilizados.
- La longitud de contexto no está especificada, lo que dificulta planificar tareas de largo horizonte.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-27B y de los datos de juego utilizados.
- No se confirma compatibilidad con motores de inferencia de alto rendimiento (vLLM, TGI) ni la existencia de cuantizaciones oficiales, lo que puede complicar el despliegue en producción.
- El número de descargas (186) y de likes (4) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Familia GameScaling (otros tamaños): https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
