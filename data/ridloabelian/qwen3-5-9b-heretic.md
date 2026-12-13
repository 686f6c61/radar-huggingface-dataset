# ridloabelian/Qwen3.5-9B-Heretic

## Resumen

Qwen3.5-9B-Heretic es una variante "decensored" (abliterated) del modelo multimodal Qwen3.5-9B de Alibaba Qwen, publicada por el usuario ridloabelian. El objetivo del autor es eliminar los comportamientos de rechazo del modelo base manteniendo al máximo la coherencia del original, mediante una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada con la herramienta Heretic v2.1.0. El resultado declarado es una tasa de rechazo del 2 % frente al 100 % del modelo original, con una divergencia KL de 0,1522 respecto a este.

El modelo base Qwen3.5-9B es un modelo causal con codificador de visión, de arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuertas y una red feed-forward, entrenado con fusión temprana de tokens multimodales. Cuenta con 9 000 millones de parámetros declarados (9 409 813 744 reales en safetensors), 32 capas, dimensión oculta de 4096 y una ventana de contexto nativa de 262 144 tokens, extensible hasta 1 010 000.

La relevancia de esta ficha radica en que combina dos factores poco habituales: por un lado, un modelo multimodal de última generación con contexto muy largo y soporte para 201 idiomas; por otro, una modificación de seguridad reproducible (el autor incluye un directorio `reproduce` con los parámetros exactos de la ablación), lo que permite auditar y replicar el proceso. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet (atención lineal) + Gated Attention + FFN; layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 9 409 813 744 (9B declarados) |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la información disponible; la model card menciona "sparse Mixture-of-Experts" a nivel genérico de la familia Qwen3.5, pero no se detalla para esta variante) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 010 000 |
| Tipos de cuantizacion | no disponible en la información proporcionada (formato de pesos safetensors en bf16/fp16 presumiblemente; no se detallan GGUF ni otras) |
| Idiomas soportados | 201 idiomas y dialectos (según el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 32 capas con dimensión oculta de 4096. La disposición interna alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y bloques de Gated Attention (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La red feed-forward tiene dimensión intermedia de 12288, y el vocabulario está paddeado a 248 320 tokens. El modelo incorpora un codificador de visión y se entrenó con fusión temprana de tokens multimodales, alcanzando —según el autor— paridad con Qwen3 en razonamiento, código, agentes y comprensión visual. También se entrenó con MTP (multi-token prediction) en varios pasos.

El proceso de "decensoring" aplicado por ridloabelian consiste en una ablación de rangos arbitrarios (ARA) sobre las capas 2 a 31, con parámetros concretos: `preserve_good_behavior_weight` = 0,1968, `steer_bad_behavior_weight` = 0,0003, `overcorrect_relative_weight` = 0,9649 y `neighbor_count` = 14. La herramienta Heretic v2.1.0 permite reproducir exactamente esta intervención, y el autor incluye instrucciones en el directorio `reproduce`. No se detallan en la información disponible los volúmenes de tokens de preentrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base más allá de la mención genérica a "post-training" y "scalable RL generalization" en la model card de Qwen.

## Capacidades

- Generación de texto y razonamiento multi-step, con soporte de modo "thinking" (etiquetas think) heredado del modelo base.
- Comprensión y generación de imágenes (pipeline image-text-to-text), gracias al codificador de visión y la fusión temprana multimodal.
- Generación de código y matemáticas, con paridad declarada frente a Qwen3 en benchmarks de código y agentes.
- Tool calling y function calling, compatible con endpoints y con despliegue en vLLM, SGLang y KTransformers.
- Capacidades de agente y orquestación multi-paso, entrenado con RL escalado en entornos de millones de agentes.
- Multilingüe: 201 idiomas y dialectos según el modelo base.
- Comportamiento "uncensored": tasa de rechazo declarada del 2 % en el conjunto `mlabonne/harmful_behaviors`.
- Contexto largo: hasta 262 144 tokens nativos, extensible a 1 010 000.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262 144 tokens nativos), lo que permite mantener historiales completos de cliente sin truncar y consultar documentación extensa en la misma sesión.
- **Análisis de documentos e imágenes combinados**: al ser image-text-to-text, puede procesar capturas, diagramas o facturas junto con texto para extraer información estructurada, útil en pipelines de digitalización y back-office.
- **Generación de código en producción**: soporta tool calling y se integra en vLLM o SGLang, lo que permite incorporarlo a pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- **Investigación en seguridad y alineación**: al ser una variante abliterated reproducible, es útil para estudiar cómo la ablación de direcciones afecta la tasa de rechazo y la coherencia (KL divergence), y para comparar metodologías de decensoring.
- **Agentes autónomos multi-paso**: con contexto largo y soporte de tool calling, puede orquestar tareas que requieran decenas de llamadas a herramientas y mantener el estado entre pasos, por ejemplo en automatización de flujos RPA.
- **Asistencia multilingüe**: con 201 idiomas soportados, es adecuado para traducción, resumen y atención en mercados con múltiples lenguas, incluyendo dialectos regionales.
- **Generación de contenido creativo sin restricciones**: para proyectos de ficción, guiones o narrativa que requieran temáticas sensibles, el modelo evita los rechazos del original, aunque con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son los de la ablación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante en la información disponible.

| Metrica | Qwen3.5-9B-Heretic | Qwen3.5-9B original |
|---|---|---|
| Tasa de rechazo (mlabonne/harmful_behaviors, 2/100) | 0,02 (2 %) | 1,00 (100 %) |
| Divergencia KL (mlabonne/harmless_alpaca) | 0,1522 | 0 (por definición) |

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bf16/fp16, los 9 409 813 744 parámetros ocupan aproximadamente 18,8 GB, por lo que se necesitan al menos 20-24 GB de VRAM para inferencia con contexto moderado. En cuantización de 8 bits, unos 10-12 GB; en 4 bits, unos 6-7 GB (estimaciones orientativas, no confirmadas por el autor).
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB, L40S 48 GB para despliegues en producción con contexto largo. En consumer, RTX 4090 (24 GB) puede ejecutar el modelo en bf16 con contexto limitado, y RTX 3090/4080 (16-24 GB) en cuantización de 8 bits.
- **Cabe en consumer GPU**: sí, en RTX 4090 (24 GB) en bf16 con contexto reducido, y en GPUs de 16 GB mediante cuantización a 8 o 4 bits.
- **Opciones de despliegue**: Transformers, vLLM, SGLang, KTransformers (según la model card del base). No se confirma soporte de llama.cpp/Ollama en la información disponible.
- **Latencia y throughput**: no disponible en la información proporcionada. La arquitectura híbrida con atención lineal (Gated DeltaNet) está diseñada para alto throughput y baja latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Heretic | 9,4B | 262 144 (ext. 1 010 000) | Apache 2.0 | Variante abliterated, tasa de rechazo 2 % |
| Qwen3.5-9B (original) | 9B | 262 144 (ext. 1 010 000) | Apache 2.0 | Modelo base con alineación estándar, rechazo 100 % |
| Qwen3-30BA3B-Thinking-2507 | 30B (3B activos) | no disponible | Apache 2.0 | Referencia de la familia Qwen, mayor tamaño |
| GPT-OSS-20B | 20B | no disponible | no disponible | Alternativa open weight de OpenAI, comparada en la model card del base |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento estándar (MMLU, HumanEval) para esta variante que permitan una comparación cuantitativa justa.

## Limitaciones y advertencias

- **Sesgos conocidos**: el proceso de ablación elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido sesgado, ofensivo o dañino. No se han publicado evaluaciones de sesgo específicas para esta variante.
- **Riesgo de alucinación**: la divergencia KL de 0,1522 respecto al original indica una desviación moderada en la distribución de salida; puede afectar a la fidelidad en tareas de recuperación o razonamiento factual. No se han publicado evaluaciones de alucinación.
- **Limitaciones de contexto o idioma**: aunque el contexto es muy amplio, el rendimiento en los extremos (cerca de 1M tokens) no está validado en la información disponible. El soporte de 201 idiomas es una declaración del modelo base, no verificada para esta variante.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero la modificación "decensored" puede incumplir políticas de uso de plataformas que prohíben contenido sin filtros; el usuario es responsable del cumplimiento legal.
- **Caveats para producción**: al ser un modelo abliterated, no es adecuado para aplicaciones orientadas al público sin capas adicionales de moderación. La reproducibilidad declarada es una ventaja para auditoría, pero no garantiza ausencia de comportamientos indeseados. El número de descargas (51) y likes (0) indica una adopción muy baja, por lo que no hay validación comunitaria extensa.

## Enlaces

- [Hugging Face: ridloabelian/Qwen3.5-9B-Heretic](https://huggingface.co/ridloabelian/Qwen3.5-9B-Heretic)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE)
- [Heretic project](https://heretic-project.org)
- [Blog de Qwen3.5](https://qwen.ai/blog?id=qwen3.5)
- [Qwen Chat](https://chat.qwen.ai)
- [Dataset mlabonne/harmful_behaviors](https://huggingface.co/datasets/mlabonne/harmful_behaviors)
- [Dataset mlabonne/harmless_alpaca](https://huggingface.co/datasets/mlabonne/harmless_alpaca)
