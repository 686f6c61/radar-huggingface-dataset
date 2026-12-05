# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Qwen3.5-9B-MLX-3bit es una cuantización de 3 bits en formato MLX de los pesos del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para su uso en Apple Silicon con memoria limitada. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal de 9.000 millones de parámetros con encoder de visión, arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Gated Attention y capas FFN, y un contexto nativo de 262.144 tokens extensible hasta 1.010.000.

Esta variante cuantizada emplea un formato afín de 3 bits con un tamaño efectivo de 4,65 bits por peso (5,205 GB), obtenido mediante cuantización Full-Hessian 2-pass OBS con reconstrucción por bloques. No se trata de un modelo nuevo, sino de una redistribución de precisión mixta: atención y capas sensibles en 4/3 bits, proyecciones MLP en 3 bits, embeddings y LM head en 6 bits, y RMSNorms en BF16. Su relevancia radica en permitir ejecutar un modelo de 9B con contexto muy largo en equipos Apple con memoria unificada modesta, a costa de una degradación medible de la fidelidad respecto al BF16 original.

El modelo está pensado para generación de texto y conversación, con licencia Apache 2.0 heredada del modelo base. La información pública sobre esta cuantización concreta es escasa (0 descargas, 0 likes en el momento de la consulta), por lo que muchos datos de rendimiento y capacidades se remiten al modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con FFN y encoder de visión |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | no disponible (la model card no confirma configuración MoE para esta variante; el modelo base se describe con FFN densa de dimensión intermedia 12288) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX afín de 3 bits (4,65 bpw efectivos), precisión mixta: 4/3 bits en atención, 3 bits en MLP, 6 bits en embeddings y LM head, BF16 en RMSNorms; grupo de tamaño 64 |
| Idiomas soportados | no disponible para esta cuantización; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5,205 GB; repo de 5,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La dimensión oculta es 4096 y la dimensión intermedia del FFN es 12288. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El vocabulario está acolchado a 248.320 tokens. El modelo incluye un encoder de visión y fue entrenado con multi-token prediction (MTP) en varios pasos.

El entrenamiento del modelo base comprende preentrenamiento y postentrenamiento, con entrenamiento de fusión temprana sobre tokens multimodales y escalado de RL en entornos multiagente. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

La innovación de esta variante concreta es el proceso de cuantización: Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstrucción por bloques, que asigna precisión de forma no uniforme según la sensibilidad de cada grupo de capas. Los embeddings y el LM head se mantienen en 6 bits para preservar la fidelidad del vocabulario, mientras que las proyecciones MLP se comprimen a 3 bits. El resultado son 4,65 bits por peso efectivos frente a los 16 bits del BF16 original.

## Capacidades

- Generación de texto y conversación multi-turno, con contexto nativo de 262.144 tokens.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-9B.
- Comprensión visual: el modelo base incluye encoder de visión y fue entrenado con fusión temprana multimodal.
- Soporte multilingüe amplio según el modelo base (201 idiomas y dialectos); no verificado en esta cuantización.
- Compatibilidad con tool calling y function calling a través de los formatos del modelo base (Transformers, vLLM, SGLang, KTransformers); en MLX la integración depende de mlx-lm.
- Capacidades de agente y razonamiento multi-paso heredadas del postentrenamiento del modelo base.
- Modo de pensamiento (thinking) del modelo base, con etiquetas think en las plantillas de chat; no confirmado explícitamente para esta cuantización.
- Ejecución local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm en equipos Apple Silicon con memoria unificada limitada, gestionando conversaciones multi-turno con contexto largo gracias a los 262.144 tokens nativos, sin depender de la nube.
- Procesamiento de documentos extensos en local: análisis de contratos, informes o código fuente de gran longitud aprovechando la ventana de contexto y la atención lineal de Gated DeltaNet, que reduce el coste computacional en secuencias largas.
- Generación de código en entornos sin GPU dedicada: integración en flujos de trabajo de desarrollo sobre Mac para autocompletado, explicación y refactorización, con la advertencia de que la cuantización de 3 bits degrada la fidelidad respecto al BF16.
- Prototipado de agentes con tool calling: uso de la API de mlx-lm para construir agentes que invocan funciones locales en un portátil Apple, apropiado para pruebas de concepto antes de desplegar la versión completa en servidor.
- Investigación y evaluación de cuantizaciones: el modelo sirve como referencia para estudiar la degradación de calidad (KL y top-1) frente al BF16 en un modelo híbrido de 9B, con métricas publicadas de WikiText-2 y held-out.
- Transcripción y resumen de reuniones con soporte visual: al heredar el encoder de visión del modelo base, puede procesar capturas o diapositivas junto con texto para generar resúmenes, siempre que la cuantización preserve esa capacidad (no verificada).
- Despliegue educativo y demos offline: ejecución de un modelo de 9B con contexto muy largo en ferias, aulas o entornos con conectividad limitada, donde el tamaño de 5,2 GB facilita la distribución.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al BF16 del modelo base (step=1024), no benchmarks de tareas:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,276 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 5,205 | 0,085221 | 87,28 | 0,090619 | 86,36 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantización en la información disponible. La model card del modelo base referencia una figura de benchmarks sin valores numéricos en el texto extraído.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 5,205 GB; con overhead de ejecución y caché KV para contexto largo, se recomienda al menos 8-10 GB de memoria unificada para contextos moderados, y bastante más para aprovechar los 262.144 tokens.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4) con memoria unificada suficiente; el formato MLX no está pensado para GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple con 8 GB o más de memoria unificada para contextos cortos; para contextos muy largos se necesita 16 GB o más.
- Opciones de despliegue: mlx-lm (librería nativa), con comandos como `mlx_lm.generate`; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato concreto, aunque el modelo base sí es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-3bit | 8,95B | 262.144 (ext. 1,01M) | MLX safetensors, 3-bit (4,65 bpw) | Apache 2.0 | Cuantización agresiva para Apple Silicon; KL WikiText-2 0,085 |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 8,95B | 262.144 (ext. 1,01M) | MLX safetensors, 4-bit | Apache 2.0 | Mejor fidelidad (KL 0,024), 5,7 GB |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 8,95B | 262.144 (ext. 1,01M) | MLX safetensors, 6-bit | Apache 2.0 | Fidelidad alta (KL 0,003), 7,276 GB |
| Qwen/Qwen3.5-9B (BF16) | 9B | 262.144 (ext. 1,01M) | safetensors BF16 | Apache 2.0 | Referencia original, ~18 GB |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada la fidelidad de forma significativa: KL de 0,085 en WikiText-2 y 86,36 % de acuerdo top-1 frente al BF16, muy por debajo de las variantes de 4, 6 y 8 bits.
- El "answer check" de 6/7 en la variante de 3 bits frente a 7/7 en 4 y 8 bits indica que puede fallar en tareas de respuesta exacta.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la compresión a 3 bits.
- Sesgos conocidos del modelo base no documentados en la información disponible; se recomienda evaluar antes de uso en producción.
- Idiomas soportados no verificados para esta cuantización; el rendimiento multilingüe puede degradarse más que el inglés.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los datos de entrenamiento.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a GPU NVIDIA sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- Fecha de creación del repositorio (2026-12-05) y del modelo base: verificar vigencia y posibles actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md (referenciado en la model card, no enlazado explícitamente): no disponible
