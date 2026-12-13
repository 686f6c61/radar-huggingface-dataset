# qubix-ai/qubix-1.4-0.8

## Resumen

Qubix-1.4-0.8 es una distribución del modelo Qwen3.5-0.8B publicada por el usuario qubix-ai en Hugging Face, empaquetada con la librería transformers y disponible también en formato GGUF (etiqueta unsloth, cuantización imatrix). El modelo base es Qwen/Qwen3.5-0.8B, un modelo causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), de aproximadamente 752 millones de parámetros reales según los pesos en safetensors. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

El modelo resuelve tareas de generación de texto y de imagen-a-texto (pipeline image-text-to-text), con una longitud de contexto nativa de 262.144 tokens. Su arquitectura híbrida combina Gated DeltaNet (atención lineal) con atención con puertas (Gated Attention) y una red feed-forward por capas, lo que busca alto rendimiento de inferencia con baja latencia. El tamaño reducido (0,8B) lo orienta a prototipado, ajuste fino específico de tarea y experimentación, no a producción de alta exigencia.

Es relevante ahora porque Qwen3.5 introduce fusión temprana multimodal, cobertura de 201 idiomas y entrenamiento con RL a gran escala, y esta variante de 0,8B permite probar esas capacidades en hardware modesto. La ficha se basa en la información disponible en la model card y en los metadatos del repositorio; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 752.393.024 (0,8B nominal) |
| Parametros activos | no disponible (la model card no confirma configuración MoE para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF (incluye cuantización imatrix según etiquetas); otras cuantizaciones no disponibles |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión y un diseño híbrido: 24 capas con un patrón de 6 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). La dimensión oculta es 1024, el embedding de tokens es 248.320 (con padding) y la dimensión intermedia de la FFN es 3584. Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y RoPE de 64 dimensiones. La salida LM está atada al embedding de tokens y el modelo se entrenó con multi-token prediction (MTP) en varios pasos.

El modelo base Qwen3.5 se entrenó en dos fases (preentrenamiento y postentrenamiento) con fusión temprana sobre tokens multimodales, lo que según la model card iguala a Qwen3 en razonamiento, código, agentes y comprensión visual superando a Qwen3-VL. Incluye entrenamiento con RL escalado a entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en esta variante concreta.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking y modo thinking (la model card menciona ambos modos y etiquetas think).
- Comprensión de imagen a texto gracias al codificador de visión integrado.
- Razonamiento, código y matemáticas, con paridad declarada frente a Qwen3 y mejora frente a Qwen3-VL en benchmarks del modelo base.
- Soporte multilingüe amplio: 201 idiomas y dialectos según la model card.
- Capacidades de agente y razonamiento multi-paso, derivadas del entrenamiento con RL en entornos de agentes.
- Compatibilidad con tool calling / function calling: la model card del modelo base lo enmarca en el ecosistema de agentes, aunque esta variante no detalla formatos específicos.
- Compatibilidad de despliegue con transformers, vLLM, SGLang y KTransformers según la model card.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: con 0,8B de parámetros y contexto de 262.144 tokens, permite iterar en local sobre diálogos multi-turno largos sin infraestructura dedicada.
- Clasificación y extracción de información de documentos extensos: el contexto nativo de 262.144 tokens permite procesar contratos o informes completos en una sola pasada, útil para pipelines de análisis documental.
- Descripción y etiquetado de imágenes: el pipeline image-text-to-text permite generar pies de foto, etiquetas o resúmenes de imágenes en flujos de catalogación y accesibilidad.
- Ajuste fino específico de dominio: su tamaño reducido y licencia Apache 2.0 lo hacen adecuado para fine-tuning con Unsloth sobre datos propios (soporte técnico, legal, médico) en una sola GPU.
- Base para experimentación en investigación: sirve para estudiar arquitecturas híbridas Gated DeltaNet + atención con puertas y el efecto del MTP sin coste elevado de cómputo.
- Despliegue en edge o entornos con recursos limitados: la cuantización GGUF permite ejecutarlo en CPU o GPU de consumo para tareas de generación de texto de baja latencia.
- Evaluación comparativa de cuantizaciones: al incluir GGUF con imatrix, permite medir la degradación de precisión frente al modelo en safetensors en tareas concretas.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo no-thinking, según la tabla disponible):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | no disponible en el extracto |

No se han publicado en la información disponible el resto de resultados de benchmarks para Qwen3.5-0.8B (HumanEval, GSM8K, benchmarks de visión, etc.). No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,5 GB solo para pesos (752M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 2-3 GB.
- En cuantización GGUF de 4 bits: aproximadamente 0,5 GB de pesos, ejecutable en CPU y en GPU de consumo con 2-4 GB de VRAM.
- GPU recomendadas: RTX 3060/4060 o superiores para FP16; A100/H100 no necesarias para este tamaño, aunque útiles para servir muchas peticiones concurrentes con contexto largo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en cuantización; en FP16 con 6-8 GB.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según la model card), llama.cpp/Ollama vía GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El contexto de 262.144 tokens incrementa notablemente el uso de KV cache en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qubix-1.4-0.8 (Qwen3.5-0.8B) | 0,8B | 262.144 | Apache 2.0 | safetensors, GGUF | Multimodal, híbrido Gated DeltaNet |
| Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 | safetensors, GGUF | Solo texto; MMLU-Pro 40,2 |
| Qwen3.5-2B | 2B | no disponible | Apache 2.0 | safetensors, GGUF | Multimodal; MMLU-Pro 55,3 |
| Qwen3-4B-2507 | 4B | no disponible | Apache 2.0 | safetensors, GGUF | Solo texto; MMLU-Pro 69,6 |

## Limitaciones y advertencias

- Tamaño muy reducido (0,8B): esperable menor precisión en razonamiento complejo, matemáticas y código que modelos de 2B o 4B; la model card lo orienta a prototipado e investigación, no a producción crítica.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en contexto largo y en tareas de conocimiento factual.
- No se detallan sesgos conocidos ni evaluación de seguridad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una distribución reciente sin validación comunitaria; conviene verificar la integridad de los pesos y la fidelidad al modelo base.
- La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación de esta variante; no se puede confirmar el grado de fidelidad respecto a Qwen3.5-0.8B oficial.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base enlazada en la model card.
- El contexto de 262.144 tokens exige gestión cuidadosa de memoria (KV cache) en despliegues con muchas peticiones concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/qubix-ai/qubix-1.4-0.8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Guía de ejecución local de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5
- Guía de fine-tuning de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentación de Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Qwen Chat: https://chat.qwen.ai
