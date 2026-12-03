# THUSI-Lab/GameScaling-2B-S3

## Resumen

GameScaling-2B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de Honkai de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un fine-tuning por preentrenamiento continuado (continued pre-training) del modelo base Qwen/Qwen3.5-2B, orientado específicamente a la operación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, que se distribuye en varios tamaños (0.8B, 2B, 9B y 27B) y en dos variantes de etapa (S1 y S3). La variante S3 que nos ocupa corresponde a una etapa avanzada del preentrenamiento continuado sobre datos de interacción en mundos virtuales diversos. Su propósito es que un agente sea capaz de interpretar la observación visual de la pantalla y emitir acciones de teclado y ratón coherentes, algo que los modelos de lenguaje generalistas no resuelven de forma nativa.

Con 2.721.801.024 parámetros reales (según los pesos en safetensors), un repositorio de 5,5 GB y licencia Apache 2.0, el modelo es relevante porque demuestra que es posible adaptar un LLM multimodal compacto de la familia Qwen3.5 a tareas de control de juego sin recurrir a modelos de frontera, manteniendo un coste de despliegue contenido y una licencia permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5 |
| Parámetros totales | 2.721.801.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repositorio | 5,5 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. GameScaling-2B-S3 aplica un preentrenamiento continuado (continued pre-training) sobre este modelo base, con datos procedentes de entornos de videojuego y de interacción de agentes encarnados. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, aunque la etiqueta `continued-pretraining` y el artículo asociado (arXiv:2610.28698) indican que el entrenamiento se centra en secuencias de observación-acción en múltiples mundos virtuales.

La innovación principal es el enfoque de "scaling in games": en lugar de entrenar un agente específico para un único juego, se preentrena el modelo sobre una diversidad de entornos virtuales para que generalice el mapeo entre la observación visual (frames de pantalla) y las acciones de teclado y ratón. La variante S3 corresponde a una etapa posterior dentro de la familia, lo que sugiere un currículo de entrenamiento por etapas. No se especifica en la información disponible si se aplicaron técnicas de RLHF o DPO, ni detalles sobre decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Comprensión de imágenes (image-text-to-text): interpretación de capturas de pantalla de videojuegos como observación del entorno.
- Emisión de acciones de teclado y ratón (keyboard-mouse) para control de agentes en entornos virtuales.
- Razonamiento de agente encarnado (embodied-agent): planificación de acciones a partir de la observación visual.
- Capacidades de agente de juego (game-agent): interacción multi-paso con el entorno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio adicionales: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de videojuegos (QA): el modelo puede actuar como jugador automático que interpreta la pantalla y emite entradas de teclado y ratón, permitiendo detectar bugs de jugabilidad de forma reproducible en pipelines de CI.
- Agentes de juego para investigación en IA encarnada: sirve como política base para experimentos de aprendizaje por refuerzo o evaluación de agentes en entornos virtuales diversos, gracias a su preentrenamiento multi-juego.
- Generación de demostraciones sintéticas: puede producir trayectorias de observación-acción que se usen como datos de entrenamiento o para aumentar datasets de agentes.
- Prototipado de asistentes de juego: integración en herramientas que guíen al jugador sugiriendo acciones a partir de la captura de pantalla, con un modelo compacto de 2,7B parámetros.
- Investigación en generalización entre dominios: al estar entrenado sobre múltiples mundos virtuales, permite estudiar la transferencia de políticas entre juegos con distinta estética y mecánicas.
- Despliegue en entornos con recursos limitados: con 2,7B parámetros y licencia Apache 2.0, puede ejecutarse en una sola GPU consumer para experimentación académica o prototipos comerciales.
- Evaluación comparativa de agentes: como miembro de la familia GameScaling (0.8B, 2B, 9B, 27B), permite analizar el efecto del escalado de parámetros en el rendimiento de agentes de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,72B parámetros, en fp16 se requieren aproximadamente 5,5 GB de pesos, y en cuantizaciones de 8 bits o 4 bits el requisito se reduce de forma proporcional (estimación basada en el tamaño del repositorio, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: probable en GPUs con al menos 8-12 GB de VRAM en cuantización, aunque no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-2B-S3 | 2,72B | no disponible | Apache 2.0 | Agente encarnado en juegos (image-text-to-text) |
| GameScaling-2B-S1 | no disponible | no disponible | Apache 2.0 | Etapa S1 de la misma familia |
| GameScaling-9B-S3 | no disponible | no disponible | Apache 2.0 | Versión de mayor tamaño de la misma familia |
| Qwen/Qwen3.5-2B | no disponible | no disponible | no disponible | Modelo base multimodal generalista |

La comparación con modelos de otras familias orientados a agentes de juego no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un fine-tuning por preentrenamiento continuado sobre videojuegos, puede degradar capacidades generales del modelo base Qwen3.5-2B en tareas ajenas al dominio de juego.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La longitud de contexto no está especificada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones del modelo base Qwen3.5-2B antes de un despliegue comercial.
- No se detallan los datos de entrenamiento ni posibles restricciones de uso derivadas de los videojuegos utilizados; el uso en producción sobre juegos concretos puede estar sujeto a los términos de servicio de dichos juegos.
- El modelo está diseñado para control de teclado y ratón; su integración real requiere un entorno de ejecución que traduzca las salidas en eventos de entrada, lo que no se documenta en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Artículo (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
