# THUSI-Lab/GameScaling-0.8B-S3

## Resumen

GameScaling-0.8B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de miHoYo (Honkai), la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, orientado a la actuación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón. El modelo forma parte de la familia GameScaling, que incluye variantes de 0,8B, 2B, 9B y 27B en dos etapas de entrenamiento (S1 y S3).

El modelo resuelve el problema de la generalización de agentes en mundos virtuales diversos: en lugar de entrenar un agente específico para un único juego, GameScaling aplica preentrenamiento continuado sobre múltiples videojuegos para que el modelo aprenda representaciones transferibles de percepción visual, razonamiento de estado y emisión de acciones de bajo nivel. La variante S3 corresponde a la etapa más avanzada del pipeline de entrenamiento continuado descrito por los autores.

Con 1.107.265.600 parámetros totales y un repositorio de 2,2 GB en formato safetensors, es un modelo compacto pensado para inferencia eficiente y despliegue en entornos con recursos limitados. Su relevancia actual radica en que demuestra que modelos por debajo de los 1.000 millones de parámetros pueden adquirir competencias de agente visual en videojuegos cuando se someten a preentrenamiento continuado a gran escala sobre datos de interacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-0.8B |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Biblioteca | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 2,2 GB |
| Etiquetas | gamescaling, game-agent, embodied-agent, keyboard-mouse, continued-pretraining, qwen3_5 |
| Descargas | 1.687 |
| Likes | 8 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5-0.8B, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. Sobre esta base, THUSI-Lab aplica preentrenamiento continuado (continued pre-training) con datos de interacción en videojuegos, incluyendo observaciones visuales del estado del juego y secuencias de acciones de teclado y ratón. La variante S3 corresponde a la tercera etapa del pipeline de escalado descrito en el artículo asociado (arXiv:2610.28698), que estudia cómo el rendimiento de agentes encarnados mejora con el escalado conjunto de datos y parámetros en dominios de juego diversos.

La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal. La información disponible se limita a la naturaleza del preentrenamiento continuado sobre el modelo base Qwen3.5-0.8B y a la orientación del modelo hacia la emisión de acciones de control (keyboard-mouse) en entornos virtuales.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Percepción visual del estado de un videojuego (pipeline image-text-to-text).
- Emisión de acciones de control de teclado y ratón para agentes encarnados.
- Razonamiento multi-paso orientado a la planificación de acciones en entornos de juego.
- Capacidad de agente autónomo en mundos virtuales diversos gracias al preentrenamiento continuado multi-juego.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible).
- Capacidades multilingües limitadas al inglés (en).

## Casos de uso

- Investigación en agentes encarnados: el modelo sirve como banco de pruebas para estudiar la transferencia de políticas de control entre videojuegos distintos, aprovechando su preentrenamiento continuado sobre múltiples mundos virtuales.
- Automatización de pruebas de videojuegos (QA): un agente basado en este modelo puede ejecutar secuencias de acciones de teclado y ratón para recorrer niveles y detectar fallos de comportamiento, reduciendo la dependencia de testers humanos en tareas repetitivas.
- Generación de demostraciones sintéticas: el modelo puede producir trayectorias de juego (observación visual + acción) que sirvan como datos de entrenamiento para modelos de refuerzo o para imitación.
- Prototipado de asistentes in-game: integrado en un bucle de percepción-acción, puede ofrecer sugerencias o ejecutar comandos básicos en entornos de juego controlados.
- Benchmarking de modelos pequeños multimodales: con 1,1B parámetros, es útil para comparar la eficiencia de arquitecturas compactas frente a modelos mayores en tareas de agente visual.
- Educación y divulgación: sirve para demostrar cómo el preentrenamiento continuado sobre dominios específicos (videojuegos) mejora las capacidades de un modelo base pequeño sin necesidad de escalar parámetros.
- Despliegue en entornos con recursos limitados: su tamaño reducido (2,2 GB en safetensors) permite experimentar en una sola GPU consumer para investigación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,1B parámetros en safetensors (aproximadamente 2,2 GB en FP16/BF16), se estima un consumo de VRAM de en torno a 3-5 GB en precisión completa, incluyendo overhead de activaciones y contexto. No se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); no confirmado por el autor.
- Cabe en GPU consumer: sí, por el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: la model card indica compatibilidad con transformers y endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-0.8B-S3 | 1,1B | no disponible | apache-2.0 | Agente encarnado en videojuegos (image-text-to-text) | Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Modelo multimodal generalista | Hugging Face |
| GameScaling-2B-S3 | ~2B | no disponible | apache-2.0 (presumible) | Agente encarnado en videojuegos | Hugging Face |
| GameScaling-0.8B-S1 | 1,1B | no disponible | apache-2.0 (presumible) | Etapa inicial del pipeline GameScaling | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, agentes visuales de propósito general) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al entrenarse sobre datos de videojuegos, puede heredar sesgos de los entornos y estilos de juego representados.
- Riesgo de alucinación: no evaluado oficialmente; como modelo generativo, puede producir acciones o descripciones inconsistentes con el estado real del juego.
- Limitaciones de idioma: solo se declara soporte de inglés (en); el rendimiento en castellano u otros idiomas no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que dificulta planificar tareas de largo horizonte.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribución; sin embargo, el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que conviene revisar.
- Caveat para producción: es un modelo de investigación orientado a agentes en videojuegos; no está validado para aplicaciones de producción fuera de ese dominio. La ausencia de benchmarks publicados impide estimar su rendimiento real frente a alternativas.
- Dependencia del entorno: su utilidad está ligada a la integración con un bucle de percepción-acción y a la representación de acciones (teclado y ratón) del entorno concreto.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project page: https://gamescaling.github.io
- Variante 0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante 2B-S1: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Variante 2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante 9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante 27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Referencias adicionales citadas en los tags: arXiv:2611.30771, arXiv:2605.09965, arXiv:2611.18397
