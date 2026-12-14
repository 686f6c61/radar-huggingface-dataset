# patrick2077/my-Qwen3.5-9B

## Resumen
`patrick2077/my-Qwen3.5-9B` es un repositorio de pesos en formato Hugging Face Transformers derivado del modelo base Qwen3.5-9B-Base de Qwen, con ajuste fino (finetune) publicado por el usuario patrick2077. El pipeline declarado es image-text-to-text, lo que indica que el artefacto mantiene la capacidad multimodal del modelo original: un decodificador causal con codificador de visión y fusión temprana de tokens. Los metadatos del Hub registran 9.653.104.368 parámetros y un tamaño de repositorio de 19,3 GB, coherente con pesos en safetensors en precisión completa o mixta.

La relevancia de este artefacto es limitada y procede casi exclusivamente del modelo base que hereda: Qwen3.5-9B es un modelo de 9B con arquitectura híbrida (Gated DeltaNet de atención lineal combinada con atención con compuerta), ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y soporte declarado de 201 idiomas y dialectos. El repositorio concreto no documenta el proceso de ajuste fino, los datos empleados ni los hiperparámetros, y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido Gated DeltaNet + atención con compuerta; layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 9.653.104.368 (metadatos Hub); la model card declara 9B |
| Parámetros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
La arquitectura es un modelo de lenguaje causal con codificador de visión. El decodificador usa un layout híbrido de 32 capas: 8 bloques que combinan tres capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con una capa de Gated Attention (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64). La dimensión oculta es 4096, la dimensión intermedia de la FFN es 12288 y el vocabulario está acolchado a 248.320 tokens. Incluye MTP (multi-token prediction) entrenado con múltiples pasos, lo que habilita decodificación especulativa.

El modelo base se entrenó en dos fases, preentrenamiento y postentrenamiento, con fusión temprana de tokens multimodales para lograr paridad con la generación Qwen3 en razonamiento, código, agentes y comprensión visual. La model card menciona escalado de RL en entornos con millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se dispone de información sobre el ajuste fino específico de este repositorio: ni número de tokens, ni composición del dataset, ni si se aplicó RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en contexto largo, con ventana nativa de 262.144 tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text), gracias al codificador de visión y la fusión temprana de tokens.
- Razonamiento, código y matemáticas, según los resultados comparativos del modelo base frente a Qwen3-VL.
- Soporte multilingüe declarado de 201 idiomas y dialectos.
- Capacidades de agente y razonamiento multi-paso, respaldadas por el entrenamiento con RL en entornos multiagente.
- Decodificación especulativa mediante MTP (multi-token prediction).
- No se documenta en la información disponible el soporte de tool calling o function calling para este repositorio concreto.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana nativa de 262.144 tokens, manteniendo el historial completo de la interacción sin truncar.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales con figuras y tablas se pueden procesar en una sola pasada al combinar el codificador de visión con el contexto extendido.
- Generación de código en pipelines de CI/CD: el modelo base muestra rendimiento competitivo en benchmarks de código y agentes, por lo que puede integrarse como generador de parches o revisión automática en flujos de integración continua.
- Asistentes de accesibilidad: descripción y razonamiento sobre imágenes en tiempo real para personas con discapacidad visual, aprovechando el pipeline image-text-to-text.
- Procesamiento de documentación técnica multilingüe: la cobertura de 201 idiomas permite normalizar, resumir y traducir documentación en organizaciones globales.
- Investigación en agentes: el entrenamiento con RL en entornos multiagente lo hace adecuado para experimentos de planificación y ejecución de tareas encadenadas.
- Extracción de información estructurada de capturas de pantalla y formularios: la combinación de visión y contexto largo permite procesar lotes de imágenes con instrucciones complejas.

## Benchmarks y rendimiento
Los datos publicados corresponden al modelo base Qwen3.5-9B, no al ajuste fino de este repositorio.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el fragmento | no disponible en el fragmento |

La model card incluye además una figura de resultados comparativos para la familia Qwen3.5 de tamaño pequeño, pero los valores numéricos de esa figura no están disponibles en el texto extraído.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 9.653 millones de parámetros en FP16 requieren aproximadamente 19,3 GB solo para pesos, más KV cache y activaciones; en cuantización de 8 bits rondaría 10 GB y en 4 bits unos 5-6 GB, aunque estos cálculos no están confirmados por la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos, una GPU de 24 GB (RTX 4090) podría alojar el modelo en FP16 ajustado, pero no hay datos oficiales.
- Opciones de despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | 262.144 (ext. 1.010.000) | 82,5 | apache-2.0 | Pesos abiertos |
| Qwen3.5-4B | 4B | no disponible | 79,1 | no disponible en el fragmento | Pesos abiertos |
| Qwen3-30BA3B-Thinking-2507 | 30B (A3B) | no disponible | 80,9 | no disponible en el fragmento | Pesos abiertos |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible en el fragmento | Pesos abiertos |

## Limitaciones y advertencias
- El repositorio no documenta el proceso de ajuste fino: se desconoce qué datos se usaron, si hubo alineación posterior y qué comportamiento específico se ha modificado respecto al modelo base.
- Sin descargas ni likes registrados, no hay evidencia pública de validación por parte de la comunidad.
- Riesgo de alucinación inherente a los modelos de lenguaje de 9B, especialmente en tareas de conocimiento factual y razonamiento matemático complejo.
- La licencia apache-2.0 permite uso comercial, pero el enlace de licencia apunta al repositorio de Qwen; conviene verificar los términos del modelo base antes de desplegar en producción.
- El contexto extendido hasta 1.010.000 tokens requiere técnicas de extensión no detalladas y puede degradar la calidad en posiciones lejanas.
- No se especifican sesgos conocidos ni evaluaciones de seguridad para este ajuste fino concreto.
- La información sobre cuantizaciones disponibles es inexistente; no se garantiza que existan versiones GGUF o AWQ publicadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/patrick2077/my-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
