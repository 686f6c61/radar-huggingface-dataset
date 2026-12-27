# sassy-face/Qwen3.5-4B-Abliterated

## Resumen
Qwen3.5-4B-Abliterated es una variante "decensored" del modelo multimodal Qwen3.5-4B original desarrollado por el equipo Qwen (Alibaba). Esta versión ha sido modificada mediante la herramienta Heretic v2.1.0, que aplica una técnica de eliminación selectiva de componentes (Ablación de Rango Arbitrario) para reducir el comportamiento de rechazo en las respuestas. El modelo base conserva la arquitectura híbrida Gated DeltaNet más atención con MoE disperso, con 4.539 millones de parámetros totales y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia de esta versión radica en su orientación a casos de uso donde el modelo original filtra o rechaza solicitudes por políticas de seguridad, mientras que la variante abliterated reduce ese comportamiento a 4/100 rechazos frente a los 99/100 del modelo original. El modelo mantiene las capacidades multimodales de entrada imagen-texto y la cobertura de 201 idiomas del original, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + atención con MoE disperso |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-4B emplea una arquitectura híbrida denominada "efficient hybrid architecture" que combina Gated Delta Networks (atención lineal) con atención tradicional de tipo Gated Attention. La disposición de capas es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con dimensión oculta de 2560, 32 capas, embedding de tokens de 248.320 (con padding) y salida LM atada al embedding. La Gated DeltaNet utiliza 32 cabezas para V y 16 para QK con dimensión de cabeza de 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión de cabeza de 256 y dimensión de RoPE de 64. El FFN tiene dimensión intermedia de 9216. El modelo incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, y un escalado de RL en entornos de millones de agentes. La información sobre el número exacto de tokens de entrenamiento, la composición del dataset y el uso específico de RLHF o DPO no está disponible en la documentación proporcionada. La versión abliterated aplica parámetros de ARA con inicio en capa 7, fin en capa 28, peso de preservación de buena conducta de 0.7233, peso de dirección de mala conducta de 0.0060, peso de sobrecorrección relativa de 0.7987 y un neighbor_count de 13.

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso.
- Capacidades de visión y comprensión de imagen-texto (pipeline image-text-to-text).
- Soporte de razonamiento, código, matemáticas y agentes, heredado del Qwen3.5 base.
- Capacidad de tool calling y function calling (según especificaciones del modelo base).
- Cobertura multilingüe en 201 idiomas y dialectos según el modelo base.
- Modo de pensamiento (thinking) incluido en el modelo base, con etiquetas think para razonamiento estructurado.
- Decensored/abliterated: reduce el comportamiento de rechazo de solicitudes.
- Reproducibilidad documentada: el modelo incluye un directorio `reproduce` con README para reproducir el proceso.

## Casos de uso
- Investigación en seguridad de IA y red teaming: el modelo permite evaluar hasta qué punto un LLM puede ser "descensurado" y medir la divergencia KL respecto al original para estudios de alineación y robustez.
- Generación de contenido creativo sin restricciones: útil en entornos de escritura creativa o guionizada donde el modelo base rechaza solicitudes por políticas de contenido; la reducción de rechazos a 4/100 facilita flujos de trabajo con menos interrupciones.
- Análisis de imágenes y texto en aplicaciones de accesibilidad: el pipeline image-text-to-text permite describir imágenes y responder preguntas sobre contenido visual, con el modelo abliterated evitando rechazos en escenarios legítimos de clasificación o descripción.
- Desarrollo de agentes autónomos en entornos controlados: la ventana de 262.144 tokens (extensible a 1.010.000) y las capacidades de tool calling permiten mantener contexto largo en flujos de agentes multi-paso.
- Evaluación comparativa de técnicas de ablación: investigadores pueden reproducir los parámetros ARA documentados y comparar el rendimiento del modelo abliterated frente al original en benchmarks estándar.
- Procesamiento multilingüe de documentos largos: con 201 idiomas y contexto extendido, el modelo puede resumir o responder preguntas sobre documentos extensos en múltiples lenguas sin necesidad de truncar el contexto.
- Generación de código en entornos de desarrollo internos: las capacidades de razonamiento y código del Qwen3.5 base se mantienen, permitiendo asistencia de programación con menos interrupciones por rechazos en ciertos dominios.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.5-4B) |
|---|---|---|
| Rechazos (Refusals) | 4/100 | 99/100 |
| Divergencia KL | 0.2005 | 0 (por definición) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) específicos para la variante abliterated en la información disponible. El modelo card incluye una imagen de resultados de benchmarks del Qwen3.5-4B base comparado con GPT-OSS-120B, GPT-OSS-20B y otras variantes de Qwen3.5, pero los valores numéricos no están disponibles en el texto extraído.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 18 GB (4.539 millones de parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 9,1 GB (tamaño del repo).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,3 GB (no se especifican métodos de cuantización disponibles).
- GPU recomendadas: no disponible información específica; por tamaño, cabría en RTX 4090 (24 GB) en fp16 y en GPUs consumer de 8-12 GB con cuantización.
- Opciones de despliegue: compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers (según model card del modelo base).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-Abliterated | 4.539M | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (sassy-face) |
| Qwen3.5-4B (original) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-9B | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (Qwen) |

La comparativa de rendimiento en benchmarks entre estas variantes no está disponible en la información proporcionada, salvo la métrica de rechazos y divergencia KL que compara la variante abliterated con el original.

## Limitaciones y advertencias
- El proceso de abliterated reduce los rechazos, lo que implica que el modelo puede generar contenido que el original filtraría; esto conlleva riesgos de uso indebido y responsabilidad legal según la jurisdicción.
- La divergencia KL de 0.2005 respecto al original indica que el modelo se ha modificado de forma medible, lo que puede afectar a la calidad de las respuestas en tareas sensibles o de razonamiento fino.
- Sesgos conocidos: no disponible información específica sobre sesgos en la documentación.
- Riesgo de alucinación: no disponible información específica; se asume el comportamiento típico de modelos de 4B.
- Limitaciones de contexto o idioma: los idiomas soportados (201) y el contexto (262.144 tokens) se heredan del modelo base, pero no se ha verificado si la ablación afecta al rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de una variante decensurada puede incumplir políticas de proveedores o normativas locales; se recomienda revisar la licencia del modelo base y las implicaciones legales del uso de modelos sin filtros.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; no se recomienda su uso en producción sin evaluación propia.
- La documentación del modelo base menciona capacitaciones en RL con agentes a gran escala, pero no se detalla cómo afecta la ablación a esas capacidades.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/sassy-face/Qwen3.5-4B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic (herramienta de ablación): https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
