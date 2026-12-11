# qompass/Qwen3.8-27B-heretic-ara

## Resumen

Qwen3.8-27B-heretic-ara es una variante "abliterada" (decensurada) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el autor qompass como espejo del repositorio original heretic-org/Qwen3.8-27B-heretic-ara. La abliteración se realizó con la herramienta Heretic v1.2.0 (fork personalizado de timrohrbaugh) aplicando el método Arbitrary-Rank Ablation (ARA), que elimina selectivamente la dirección de rechazo en el espacio de activaciones de las capas 26 a 56 sin reentrenar los pesos.

El modelo base es un transformer causal denso de 27 000 millones de parámetros con codificador de visión nativo, orientado a tareas de codigo, trabajo profesional, investigación y agentes de horizonte largo. Emplea una disposición híbrida de capas que combina Gated DeltaNet (atención lineal) con Gated Attention clásica, y soporta un contexto nativo de 262 144 tokens extensible hasta 1 000 000.

La relevancia de esta ficha radica en que combina las capacidades multimodales y de razonamiento del Qwen3.8 con una reducción drástica de rechazos (de 99/100 en el original a 0/100 en esta variante, con una divergencia KL de 0,0535), lo que la hace útil para investigación sobre alineación, evaluación de robustez y aplicaciones donde los rechazos por defecto resultan un obstáculo. El repositorio es un espejo público con licencia Apache-2.0 sobre los pesos de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión; layout híbrido 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27 356 728 560 (27,36 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 000 000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos de salida); la herramienta Heretic es AGPL-3.0 y no afecta a los pesos |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |
| Dimension oculta | 5120 |
| Capas | 64 |
| Cabeceras de atencion | Gated Attention: 24 Q / 4 KV, dim 256; Gated DeltaNet: 48 V / 16 QK, dim 128 |
| Dimensión FFN | 17 408 |
| Embedding / salida | 248 320 (padded) |
| RoPE dim | 64 |
| MTP | Entrenado con Multi-Token Prediction en varios pasos |
| Tamano del repo | 55,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con codificador de visión, construido sobre la base arquitectónica de Qwen3.5. Su innovación estructural principal es un layout híbrido de 64 capas que intercala bloques de Gated DeltaNet (atención lineal con 48 cabeceras V y 16 QK, dimensión 128) con bloques de Gated Attention clásica (24 cabeceras Q y 4 KV, dimensión 256, RoPE de 64 dimensiones). Esta combinación busca reducir el coste computacional en contextos largos manteniendo la calidad de atención. Incluye además Multi-Token Prediction (MTP) entrenado en varios pasos, lo que habilita decodificación especulativa nativa.

El entrenamiento del modelo base comprende fases de preentrenamiento y postentrenamiento (no se detalla el número de tokens ni la composición del dataset en la información disponible). Sobre el modelo base, esta variante aplica abliteración con Heretic v1.2.0 mediante el método ARA, con los parámetros: start_layer_index 26, end_layer_index 56, preserve_good_behavior_weight 0,9432, steer_bad_behavior_weight 0,0009, overcorrect_relative_weight 0,5038 y neighbor_count 10. El resultado es una divergencia KL de 0,0535 respecto al original y una tasa de rechazos de 0/100 frente a 99/100 del modelo sin modificar.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activado por defecto y control flexible mediante `reasoning_effort` y `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos (image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Generación de código y tareas de trabajo profesional e investigación.
- Ejecución de agentes autónomos con planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling / function calling y de harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: no detalladas en la información disponible.
- Ausencia práctica de rechazos (0/100) por abliteración, orientada a usos de investigación y evaluación.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta al comportamiento sin reentrenar, comparando la divergencia KL (0,0535) y la tasa de rechazos (0/100 vs 99/100) con el original en experimentos controlados.
- Evaluación de robustez de sistemas de moderación: al eliminar la dirección de rechazo, sirve como caso límite para probar clasificadores y filtros de contenido que deben operar sin depender del comportamiento del propio modelo.
- Análisis de documentos técnicos con visión: el codificador de visión nativo y el contexto de 262 144 tokens permiten procesar diagramas, tablas y documentos extensos en una sola pasada para extracción de información.
- Agentes de automatización de tareas largas: la planificación autónoma y el manejo de retroalimentación del entorno lo hacen adecuado para pipelines de varios pasos donde el modelo debe corregirse con base en resultados intermedios.
- Generación de código en entornos de desarrollo: la integración con harnesses y tool calling permite incorporarlo a asistentes de IDE o pipelines de CI/CD para generación y revisión de código.
- Procesamiento de vídeo de larga duración: la comprensión de vídeos de hasta una hora facilita tareas de resumen, búsqueda de eventos y descripción de contenido audiovisual.
- Investigación sobre sesgos y contenido: al carecer de rechazos por defecto, es útil para auditar qué respuestas produce el modelo base en dominios sensibles y calibrar políticas de despliegue.

## Benchmarks y rendimiento

Resultados de la abliteración publicados en la model card:

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0535 | 0 (por definición) |
| Rechazos | 0/100 | 99/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante ni para el modelo base en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 27,36 B parámetros, se requieren aproximadamente 55 GB en precisión de 16 bits; en cuantización de 8 bits unos 28 GB y en 4 bits unos 14-15 GB (estimación a partir del número de parámetros, no confirmada en la información disponible).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precisión completa y contexto largo; GPUs de 48 GB (A6000, L40S) para 8 bits.
- GPU de consumo: una RTX 4090 de 24 GB solo admitiría cuantizaciones de 4 bits con contexto reducido; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; llama.cpp y Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-ara (este) | 27,36 B denso | 262 144 (ext. 1 M) | Sí | Apache-2.0 | Abliterado, 0/100 rechazos, KL 0,0535 |
| Qwen/Qwen3.8-27B | 27 B denso | 262 144 (ext. 1 M) | Sí | Apache-2.0 | Modelo base, 99/100 rechazos |
| Qwen3.5 / Qwen3.6 (series previas) | no disponible | no disponible | no disponible | Apache-2.0 (según familia Qwen) | Base arquitectónica del 3.8 |

No se dispone de datos de benchmarks comparativos ni de otros modelos abliterados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que puede producir respuestas a solicitudes que el modelo original denegaba; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- La divergencia KL de 0,0535 indica una desviación medible respecto al modelo original que puede afectar a la calidad en tareas sensibles.
- No se detallan los idiomas soportados ni evaluaciones multilingües.
- La licencia Apache-2.0 cubre los pesos de salida; la herramienta Heretic es AGPL-3.0 y esa licencia no se extiende a los pesos, pero conviene verificar el cumplimiento si se redistribuye el pipeline de producción.
- El repositorio es un espejo de terceros (qompass) del original heretic-org; conviene contrastar la integridad de los pesos con la fuente primaria.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.
- El contexto extensible a 1 000 000 tokens puede degradar el rendimiento si no se configura correctamente el escalado de RoPE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qompass/Qwen3.8-27B-heretic-ara
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original del espejo: https://huggingface.co/heretic-org/Qwen3.8-27B-heretic-ara
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Fork personalizado de Heretic: https://github.com/timrohrbaugh/heretic
- Método ARA (PR): https://github.com/p-e-w/heretic/pull/211
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
