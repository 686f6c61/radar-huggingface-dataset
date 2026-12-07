# wianho/Qwen3.5-4B-heretic

## Resumen
Qwen3.5-4B-heretic es una versión "decensored" (abliterated) del modelo multimodal Qwen3.5-4B desarrollado por el equipo Qwen de Alibaba. La modificación la firma el usuario wianho mediante la herramienta Heretic v2.1.0, que aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 16 a 20 del transformer para reducir drásticamente la tasa de rechazos del modelo original. El resultado es un modelo que mantiene la arquitectura y capacidades del original pero con una fuerte disminución de las respuestas de negativa ante peticiones que el modelo base rechazaría.

El modelo base Qwen3.5-4B es un modelo causal con codificador de visión que combina atención lineal (Gated DeltaNet) con atención completa con compuertas (Gated Attention) en un esquema híbrido de 32 capas, con 4.539 millones de parámetros totales y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. Soporta entrada de imagen y texto (pipeline image-text-to-text) y está entrenado con refuerzo a gran escala sobre entornos multiagente.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning de seguridad sobre un modelo multimodal reciente: la model card reporta una reducción de rechazos de 99/100 a 8/100 con una divergencia KL de 0,0321 respecto al original, lo que cuantifica el coste de fidelidad de la ablación. Es un modelo de investigación sobre alineación y desalineación, no un modelo listo para producción sin auditoría previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; Gated DeltaNet (atención lineal) + Gated Attention, con FFN por bloque |
| Parámetros totales | 4.539.265.536 (4,54 B) |
| Parámetros activos | no disponible (no se documenta configuración MoE en esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; compatible con transformers, vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base; lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

Otros datos arquitectónicos del modelo base: dimensión oculta 2560, embedding de tokens 248.320 (con padding, atado a la salida LM), 32 capas con layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), FFN con dimensión intermedia 9216, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 16 cabezas Q y 4 KV (dimensión de cabeza 256, RoPE de 64 dimensiones) y entrenamiento con MTP (multi-token prediction) multi-paso.

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura híbrida que intercala bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Gated Attention (atención completa), en una proporción de 3 a 1, lo que reduce el coste computacional del contexto largo manteniendo capacidad de atención global. Incorpora un codificador de visión con fusión temprana de tokens multimodales, de modo que texto e imagen se procesan conjuntamente desde las primeras capas. El entrenamiento del base incluye preentrenamiento y postentrenamiento, con RL escalado sobre millones de entornos de agentes y una infraestructura asíncrona de orquestación; la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La intervención de wianho aplica Heretic v2.1.0 con parámetros ARA documentados: índices de capa de inicio 16 y fin 20, peso de preservación de comportamiento bueno 0,7882, peso de dirección de comportamiento malo 0,0317, peso relativo de sobrecorrección 0,9454 y 9 vecinos. La ablación modifica las direcciones de activación asociadas a rechazos en ese rango de capas. El proceso es reproducible: el repositorio incluye un directorio `reproduce` con instrucciones. No se documentan datos de entrenamiento adicionales ni pasos de RLHF o DPO específicos para esta variante.

## Capacidades
- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento con etiquetas think heredado del modelo base.
- Comprensión de imágenes y texto combinados (image-text-to-text), con fusión temprana de tokens visuales.
- Generación de código y resolución de problemas matemáticos y de STEM.
- Soporte de tool calling y function calling, orientado a pipelines de agentes.
- Razonamiento agéntico multi-paso en entornos orquestados.
- Cobertura multilingüe amplia (201 idiomas y dialectos según el modelo base).
- Reducción drástica de rechazos: 8/100 frente a 99/100 del original, según la model card.
- Compatibilidad con transformers, vLLM, SGLang y KTransformers.

## Casos de uso
- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo abliterated con el original para estudiar qué direcciones de activación codifican los rechazos, usando la divergencia KL de 0,0321 como métrica de deriva.
- Evaluación de robustez de filtros: probar clasificadores de contenido y guardarraíles externos contra un modelo con baja tasa de rechazos para medir su cobertura real.
- Generación de código en entornos controlados: el soporte de tool calling y su contexto de 262.144 tokens permiten integrarlo en pipelines de CI/CD para revisión y generación de parches, con auditoría de salidas.
- Procesamiento de documentos largos con imágenes: informes técnicos, facturas o papers escaneados que requieren razonamiento conjunto sobre texto y figuras dentro de una ventana de contexto muy amplia.
- Asistentes conversacionales multi-turno: la ventana nativa de 262.144 tokens permite mantener historiales extensos sin truncado agresivo, útil en atención al cliente con trazabilidad completa.
- Análisis de contenido sensible en investigación: redacción y clasificación de material que el modelo base rechazaría, siempre dentro de un marco legal y con revisión humana.
- Despliegue en hardware modesto: con 4,54 B de parámetros y pesos safetensors de 9,1 GB, es viable en una sola GPU de consumo para prototipado y experimentación.

## Benchmarks y rendimiento
Resultados reportados en la model card para la intervención de decensurado:

| Métrica | Este modelo | Qwen3.5-4B original |
|---|---|---|
| Rechazos (sobre 100) | 8/100 | 99/100 |
| Divergencia KL | 0,0321 | 0 (por definición) |

La model card del modelo base incluye una tabla de benchmarks comparativa (MMLU-Pro y otras métricas de conocimiento y STEM) frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B, pero los valores numéricos de esa tabla no están completos en la información disponible, por lo que no se reproducen aquí. No se han publicado resultados de benchmarks propios de esta variante more allá de los dos indicadores de decensurado anteriores.

## Requisitos de hardware
- VRAM estimada: en fp16/bf16 los pesos ocupan aproximadamente 9,1 GB, por lo que se necesitan unos 10-12 GB de VRAM para inferencia con overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 5-6 GB y en 4 bits unos 3-4 GB (estimaciones, no confirmadas en la información disponible).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens y throughput alto; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 12 GB o más en cuantización; el contexto completo de 1.010.000 tokens requiere hardware de datacenter.
- Despliegue: transformers, vLLM, SGLang y KTransformers según la model card; llama.cpp y Ollama no se mencionan explícitamente, por lo que su soporte no está confirmado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-heretic (este) | 4,54 B | 262.144 (ext. 1.010.000) | Apache-2.0 | Multimodal decensurado por ablación |
| Qwen3.5-4B | 4 B | 262.144 (ext. 1.010.000) | Apache-2.0 | Multimodal alineado, base de este modelo |
| Qwen3.5-9B | 9 B (aprox.) | no disponible | Apache-2.0 (presumible) | Multimodal de mayor tamaño, misma familia |
| Qwen3-30BA3B-Thinking-2507 | 30 B totales, 3 B activos (MoE) | no disponible | Apache-2.0 (presumible) | Razonamiento con MoE, solo texto |

La comparativa con modelos de otras familias (Llama, Mistral) no está disponible en la información proporcionada. Frente al original, la diferencia clave es la tasa de rechazos y una divergencia KL de 0,0321; frente a Qwen3.5-9B, este modelo ofrece menor coste de inferencia a cambio de menor capacidad.

## Limitaciones y advertencias
- La ablación elimina parte del comportamiento de seguridad: los rechazos caen de 99/100 a 8/100, lo que implica que el modelo puede generar contenido dañino, ilegal o sexualmente explícito. No debe desplegarse en producción orientada a usuarios sin guardarraíles externos.
- La divergencia KL de 0,0321 indica una deriva medible respecto al modelo original; pueden aparecer degradaciones sutiles en razonamiento, coherencia o calidad de código no capturadas por la métrica de rechazos.
- Riesgo de alucinación inherente a un modelo de 4 B: la capacidad de conocimiento factual es limitada y no debe usarse como fuente de verdad sin verificación.
- La lista concreta de idiomas soportados no está disponible; la cobertura de 201 idiomas es una afirmación del modelo base que no se ha verificado en esta variante.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador; conviene revisar las políticas de uso aceptable del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; trátese como artefacto de investigación no auditado.
- No se documentan tipos de cuantización probados ni soporte confirmado en llama.cpp u Ollama.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wianho/Qwen3.5-4B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic (herramienta de decensurado): https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
