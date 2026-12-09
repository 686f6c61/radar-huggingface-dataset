# sweagent/coevolve-iter3-rl-iter49

## Resumen

sweagent/coevolve-iter3-rl-iter49 es un fine-tuning del modelo base Qwen3.5-35B-A3B-Base, publicado por el usuario sweagent en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura híbrida de atención lineal (Gated DeltaNet) combinada con Mixture-of-Experts disperso. El nombre del repositorio sugiere un proceso de entrenamiento por refuerzo iterativo (iter3, iter49) dentro de un pipeline de coevolución, aunque la model card publicada no documenta el procedimiento de ajuste específico ni los datos utilizados en el fine-tuning.

El modelo hereda las capacidades del Qwen3.5-35B-A3B original: 35.951.822.704 parámetros totales con aproximadamente 3.000 millones activos por token, ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y soporte para 201 idiomas y dialectos según la documentación del modelo base. La relevancia actual radica en que combina eficiencia de inferencia (solo 3B activos) con capacidades multimodales y de razonamiento de la familia Qwen3.5.

El repositorio tiene un tamaño de 71,9 GB, lo que corresponde a los pesos en precisión completa (BF16) para los casi 36.000 millones de parámetros. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque conviene verificar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido Gated DeltaNet + Gated Attention con MoE disperso |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión completa; el modelo base admite cuantizaciones estándar vía vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (según model card del base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido con 40 capas organizadas en un patrón de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention, todas intercaladas con capas MoE. La dimensión oculta es 2048, con embedding de tokens de 248.320 entradas (con padding). El Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. El MoE contiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido por token. Incluye entrenamiento con multi-token prediction (MTP) en varios pasos.

El modelo base Qwen3.5-35B-A3B fue preentrenado y postentrenado por el equipo Qwen (Alibaba), con fusión temprana de tokens multimodales, RL escalado en entornos multiagente y cobertura lingüística ampliada. El fine-tuning específico de este repositorio (coevolve-iter3-rl-iter49) no está documentado en la model card: no se especifican el número de tokens de ajuste, la composición del dataset, ni si se aplicaron DPO, RLHF u otras técnicas. El nombre sugiere iteraciones de RL, pero es una inferencia a partir del identificador, no un dato confirmado.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): procesa imágenes y texto conjuntamente.
- Razonamiento matemático y de conocimiento general, con resultados de MMLU-Pro de 86,1 en el modelo base.
- Generación y comprensión de código, con paridad o mejora frente a Qwen3-VL según la documentación del base.
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Soporte multilingüe amplio (201 idiomas y dialectos según el modelo base).
- Capacidades de agente y razonamiento multi-paso, reforzadas en el base mediante RL en entornos multiagente.
- Tool calling / function calling: el modelo base lo soporta; la versión alojada Qwen3.5-Flash incluye herramientas integradas oficiales, pero no se confirma que este fine-tuning conserve la configuración exacta de herramientas.
- Modo thinking: la familia Qwen3.5 emplea etiquetas think para razonamiento explícito; no se detalla si este fine-tuning las mantiene activas.
- Decodificación con MTP (multi-token prediction) para acelerar la generación.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, permitiendo arrastrar historiales largos y capturas de pantalla o documentos escaneados enviados por el usuario, con la ventaja de que solo 3B parámetros se activan por token y el coste de inferencia se mantiene bajo.
- Análisis de documentos técnicos con imágenes: extracción de información de manuales, planos o gráficos combinando el encoder visual con la ventana de contexto extendida, útil en sectores como ingeniería o legal.
- Generación de código en producción: el modelo base soporta tool calling y puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests o explicación de errores a partir de logs y capturas de pantalla.
- Agentes autónomos multi-paso: gracias al entrenamiento RL del base en entornos multiagente, puede orquestar tareas que requieren planificación, uso de herramientas y verificación de resultados intermedios.
- Asistencia en investigación científica: resumen y comparación de figuras de papers, tablas de resultados y texto, con contexto suficiente para artículos completos.
- Traducción y localización multilingüe: con 201 idiomas soportados, adecuado para localización de productos con contenido visual (capturas de interfaz, material de marketing).
- Moderación de contenido visual y textual: clasificación y descripción de imágenes y texto en pipelines de revisión, aprovechando la eficiencia del MoE para alto throughput.
- Prototipado en investigación de RL: al ser un checkpoint intermedio de un proceso iterativo (iter49), sirve como referencia para estudiar la evolución del entrenamiento por refuerzo en modelos multimodales.

## Benchmarks y rendimiento

Los datos de benchmarks publicados corresponden al modelo base Qwen3.5-35B-A3B, no a este fine-tuning concreto. No se han publicado resultados específicos de sweagent/coevolve-iter3-rl-iter49.

| Benchmark | GPT-5-mini (2025-08-07) | GPT-OSS-120B | Qwen3-235B-A22B | Qwen3.5-122B-A10B | Qwen3.5-27B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 83,7 | 80,8 | 84,4 | 86,7 | 86,1 | no disponible en el extracto |

El extracto de la model card se interrumpe en la fila de MMLU-Pro para el modelo de 35B-A3B; no se dispone del resto de la tabla ni de resultados de HumanEval, GSM8K u otros benchmarks en la información proporcionada. No se deben inferir valores no publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 72 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPUs o una GPU de 80 GB con cuantización.
- Cuantización INT8: alrededor de 36 GB, viable en una A100 80GB o H100 80GB con margen.
- Cuantización INT4 (GGUF/AWQ/GPTQ): alrededor de 18-20 GB, cabe en una RTX 4090 (24 GB) o RTX 5090, aunque con contexto largo la KV cache puede exceder la VRAM.
- GPUs recomendadas: H100 80GB, A100 80GB, H200 para despliegue en BF16; RTX 4090/5090 para cuantización agresiva y contextos moderados.
- Opciones de despliegue: vLLM, SGLang, KTransformers y Hugging Face Transformers según la model card del base; llama.cpp/Ollama no están confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3B activos sugiere throughput alto, pero no hay cifras publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| sweagent/coevolve-iter3-rl-iter49 (fine-tuning de Qwen3.5-35B-A3B) | 35,9B / ~3B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí | Hugging Face |
| Qwen3.5-35B-A3B (base) | 35B / 3B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí | Hugging Face + API (Qwen3.5-Flash) |
| Qwen3.5-27B | 27B (denso) | no disponible | Apache 2.0 | Sí | Hugging Face |
| GPT-OSS-120B | 120B / ~5B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo específicos de este fine-tuning frente a los alternativas; los benchmarks del base lo sitúan en MMLU-Pro 86,1, por encima de GPT-OSS-120B (80,8) y Qwen3-235B-A22B (84,4), según la tabla parcial de la model card.

## Limitaciones y advertencias

- La model card de este repositorio reproduce la del modelo base sin documentar el fine-tuning: no se conocen los datos de ajuste, el objetivo de RL ni las posibles regresiones respecto al base.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado para este checkpoint.
- Sesgos potenciales heredados del corpus de preentrenamiento de Qwen3.5, no auditados en esta versión.
- Solo 18 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado, sin informes de terceros.
- El identificador sugiere un checkpoint intermedio de un proceso iterativo (iter3, iter49); puede no ser un modelo final estable para producción.
- La lista concreta de idiomas no está disponible en el repositorio; la cifra de 201 proviene del modelo base y no se ha verificado para este fine-tuning.
- No se confirma que conserve el soporte de tool calling ni el modo thinking del base tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de los datos de entrenamiento originales.
- El tamaño del repo (71,9 GB) y la arquitectura híbrida pueden limitar la compatibilidad con herramientas de cuantización y despliegue menos maduras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sweagent/coevolve-iter3-rl-iter49
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Modelo base postentrenado: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Guía de Alibaba Cloud Model Studio (Qwen3.5-Flash): https://www.alibabacloud.com/help/en/model-studio/text-generation
