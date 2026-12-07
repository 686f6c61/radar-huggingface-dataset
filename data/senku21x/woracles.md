# senku21x/Woracles

## Resumen

Woracles es un adaptador LoRA publicado por el usuario senku21x sobre el modelo base Qwen/Qwen3.6-27B. El repositorio contiene checkpoints del adaptador (el más reciente es `checkpoints/qwen3.6-27b/e76_v3_step035`) junto con un cargador de inferencia mínimo en Python (`load_wowracle.py`) que expone una clase `Wowracle27B`. Se distribuye con la librería PEFT y pesos en formato safetensors, con un tamaño de repositorio de 9,8 GB.

La propuesta técnica del autor no es la generación de texto convencional, sino la captura y decodificación de activaciones internas en capas concretas del modelo base. El cargador permite invocar `capture_activation` sobre un prompt y una capa determinada, y después `decode` para recuperar una representación legible. Las capas soportadas declaradas son `[20, 24, 28, 32, 36, 40, 44, 45, 48, 52, 56, 60]`, lo que sugiere un trabajo de interpretabilidad o de sondeo (probing) sobre representaciones intermedias de un transformer de 27B parámetros.

La relevancia del modelo es limitada y experimental: se publicó en diciembre de 2026, cuenta con 21 descargas y 1 like, no incluye model card descriptiva más allá de un quickstart y el autor indica que la documentación ("writeup") está pendiente. No hay información pública sobre el dataset de entrenamiento, la licencia, los idiomas soportados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (el adaptador ocupa 9,8 GB en el repo; el modelo base tiene 27B según su nombre) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Capas objetivo del adaptador | 20, 24, 28, 32, 36, 40, 44, 45, 48, 52, 56, 60 |
| Checkpoint más reciente | checkpoints/qwen3.6-27b/e76_v3_step035 |
| Librería | peft |
| Tamaño del repositorio | 9,8 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.6-27B. El autor declara que el adaptador afecta a doce capas concretas del transformer (20, 24, 28, 32, 36, 40, 44, 45, 48, 52, 56 y 60), lo que indica una intervención selectiva sobre representaciones intermedias y profundas en lugar de un ajuste completo del modelo. El nombre del checkpoint (`e76_v3_step035`) sugiere una iteración de entrenamiento con al menos 76 épocas y 35 pasos registrados, aunque no se detalla la configuración.

No se ha publicado información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El cargador `load_wowracle.py` implementa dos métodos principales: `capture_activation`, que extrae la activación de una capa para un prompt dado (con opción de aplicar plantilla de chat mediante `chat=True`), y `decode`, que traduce esa activación a texto. Este diseño apunta a un uso de interpretabilidad (extracción de estados ocultos) más que a un asistente conversacional estándar.

## Capacidades

- Extracción de activaciones internas en capas seleccionadas del modelo base Qwen3.6-27B mediante `capture_activation`.
- Decodificación de representaciones ocultas a texto mediante `decode`, orientada a sondeo o lectura de estados internos.
- Soporte de plantilla de chat en la captura de activaciones (parámetro `chat=True`).
- Carga del adaptador mediante PEFT y safetensors con `from_pretrained`.
- Generación de texto estándar: no documentada explícitamente; dependería del modelo base y de cómo se combine el adaptador.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en interpretabilidad: usar `capture_activation` para extraer estados ocultos de capas concretas (por ejemplo, la capa 44) ante prompts controlados y analizar qué información codifican, aprovechando que el adaptador está entrenado específicamente sobre esas capas.
- Sondeo de conocimiento factual: el ejemplo del quickstart ("What is the capital of the country where the Eiffel Tower is located?") sugiere un uso para comprobar si la representación de una capa contiene la respuesta correcta antes de que el modelo la verbalice.
- Análisis de representaciones por capa: comparar la decodificación de la misma activación en distintas capas soportadas (20 frente a 60) para estudiar cómo evoluciona la información a lo largo de la red.
- Experimentos de lectura de mente del modelo (model mind-reading): documentar qué "piensa" el modelo en una capa intermedia ante preguntas de razonamiento, útil para auditar sesgos o atajos.
- Docencia y divulgación: ilustrar en un notebook cómo un transformer de 27B transforma un prompt en representaciones internas y cómo estas se pueden decodificar.
- Prototipado de técnicas de steering o edición de activaciones: usar las activaciones capturadas como base para intervenir en la generación del modelo base en investigaciones posteriores.
- Validación de checkpoints LoRA: emplear el loader mínimo como referencia para verificar que el adaptador se carga correctamente antes de integrarlo en pipelines mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa 9,8 GB; el modelo base Qwen3.6-27B requiere memoria adicional no especificada. En FP16, un modelo de 27B necesita del orden de 54 GB solo para pesos, por lo que se necesitan GPUs de gran capacidad o cuantización del base.
- GPU recomendadas: para el modelo base en precisión completa, A100 80 GB o H100 80 GB; para cuantizaciones de 8 o 4 bits, una RTX 4090 (24 GB) podría ser insuficiente si el adaptador se mantiene en FP16 y el base se cuantiza agresivamente, dependiendo de la implementación.
- ¿Cabe en GPU de consumo? No disponible con certeza; probablemente no en configuraciones estándar sin cuantización del modelo base.
- Opciones de despliegue: el autor proporciona un loader propio basado en `torch`, `transformers`, `peft` y `safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y su compatibilidad con estos motores no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Woracles (senku21x) | Adaptador sobre 27B | No disponible | LoRA de interpretabilidad | No disponible | Hugging Face, 21 descargas |
| Qwen3.6-27B (base) | 27B | No disponible | Transformer generativo | No disponible en la información | Hugging Face (referenciado) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con otros adaptadores de interpretabilidad o modelos de la misma categoría.

## Limitaciones y advertencias

- Model card prácticamente vacía: el autor indica que la documentación está pendiente, por lo que no hay información sobre datos, metodología ni evaluación.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución; hay que contactar con el autor o asumir los términos del modelo base.
- Idiomas no declarados: se desconoce si el adaptador conserva el multilingüismo del modelo base.
- Riesgo de alucinación: al ser un adaptador sobre un LLM generativo, las salidas de `decode` podrían ser incorrectas o inventadas; no hay validación publicada.
- Naturaleza experimental: 21 descargas y 1 like indican un artefacto de investigación sin adopción comunitaria ni pruebas de producción.
- Dependencia del modelo base: cualquier cambio, retirada o actualización de Qwen/Qwen3.6-27B puede romper la carga del adaptador.
- Capas fijas: el adaptador solo cubre doce capas; su comportamiento fuera de ellas no está garantizado.
- Sin benchmarks: no se puede afirmar qué rendimiento tiene frente a alternativas ni si mejora al modelo base en alguna tarea.
- Uso previsto restringido: el diseño orientado a captura/decodificación de activaciones sugiere que no está pensado como asistente conversacional listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/senku21x/Woracles
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.6-27B
- Cargador de inferencia: load_wowracle.py dentro del repositorio (https://huggingface.co/senku21x/Woracles/blob/main/load_wowracle.py)
- Checkpoint principal: checkpoints/qwen3.6-27b/e76_v3_step035 (https://huggingface.co/senku21x/Woracles/tree/main/checkpoints/qwen3.6-27b/e76_v3_step035)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
