# wisjd/Qwen3.5-4B-SOMPOA-heresy-v2

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2 es un fine-tune del modelo Qwen3.5-4B de Alibaba Qwen, publicado por el usuario wisjd. Se trata de una variante "abliterated" (decensurada) generada con la herramienta Heretic v1.2.0 de P-E-W, aplicando las técnicas Self-Organizing Maps (SOMA) y Magnitude-Preserving Orthogonal Ablation (MPOA) para eliminar los comportamientos de rechazo del modelo base. El resultado es un modelo multimodal image-text-to-text de 4.539.265.536 parámetros que mantiene la arquitectura híbrida del original pero con los mecanismos de negativa significativamente atenuados.

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuerta, organizada en 8 bloques de 4 capas cada uno (3 capas Gated DeltaNet + 1 capa Gated Attention). Incorpora un codificador de visión y fue entrenado con fusión temprana de tokens multimodales, alcanzando paridad con Qwen3 en razonamiento, código y agentes, y superando a Qwen3-VL en benchmarks de comprensión visual.

La relevancia de este fine-tune radica en su enfoque técnico medible: la model card reporta una reducción de rechazos de 103/104 a 4/104 con una divergencia KL de 0.0565, lo que indica que la abliteración preserva en gran medida la distribución original del modelo. El autor afirma que, a fecha de julio de 2026, ocupa el segundo mejor puesto en puntuación UGI entre modelos de 20B o menos. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones éticas de un modelo decensurado requieren consideración cuidadosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention, con codificador de visión |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base Qwen3.5 declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B presenta una arquitectura causal con codificador de visión. La disposición de capas es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con 32 capas en total. La dimensión oculta es 2560, con un token embedding de 248.320 entradas (padded) y una dimensión intermedia de FFN de 9216. Las capas Gated DeltaNet emplean 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La salida LM está atada al token embedding.

El proceso de abliteración se realizó con Heretic v1.2.0 aplicando SOMA y MPOA. La model card documenta los parámetros de la ablación: direction_index de 15.94, con pesos máximos y mínimos específicos para attn.o_proj y mlp.down_proj. El proceso se ejecutó en 195 trials, seleccionando el trial 150 con 4/104 rechazos y KL de 0.0565 como el mejor equilibrio entre eliminación de rechazos y preservación de la distribución original. El modelo base Qwen3.5 fue entrenado con pre-entrenamiento y post-entrenamiento, incluyendo RL escalado en entornos de millones de agentes y fusión temprana de tokens multimodales con casi 100% de eficiencia de entrenamiento multimodal respecto a texto solo.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text)
- Comprensión visual: el modelo base supera a Qwen3-VL en benchmarks de comprensión visual
- Razonamiento, código y agentes: paridad con Qwen3 según el blog de Qwen
- Soporte multilingüe amplio: el modelo base declara 201 idiomas y dialectos
- Conversación multi-turno (tag "conversational")
- Comportamiento decensurado: rechazos reducidos a 4/104 según la model card
- Compatible con endpoints (tag "endpoints_compatible")
- Soporte de tool calling / function calling: no confirmado explícitamente para este fine-tune, pero heredado del base Qwen3.5 (no disponible en detalle)
- Capacidades de agente y razonamiento multi-paso: heredadas del base (RL escalado en entornos de agentes)
- Modo thinking: no disponible en la información proporcionada

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible para medir el impacto de técnicas SOMA/MPOA en la distribución de salida, con métricas documentadas de KL y tasa de rechazos.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde los filtros de rechazo del modelo base interrumpen la generación; el fine-tune mantiene la coherencia del Qwen3.5-4B subyacente.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Atención al cliente en dominios sensibles: conversaciones multi-turno donde el modelo base rechazaría consultas legítimas (salud, legal, seguridad) por precaución excesiva; requiere supervisión humana.
- Evaluación comparativa de robustez: banco de pruebas para medir cómo la abliteración afecta a benchmarks de razonamiento, código y visión frente al Qwen3.5-4B original.
- Despliegue en entornos con recursos limitados: con 4.5B parámetros y arquitectura híbrida eficiente, es viable en GPUs de consumo para prototipos de asistentes multimodales.
- Análisis de contenido multimodal en investigación de ciencias sociales: clasificación y descripción de imágenes sin las negativas del modelo alineado, con las salvaguardas éticas del investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este fine-tune concreto. La model card únicamente reporta métricas del proceso de abliteración:

| Metrica | Valor |
|---|---|
| Rechazos finales | 4/104 |
| Rechazos iniciales | 103/104 |
| Divergencia KL | 0.0565 |
| Puntuacion UGI (ranking) | 2º mejor en modelos ≤20B (según el autor, a 12 de julio de 2026) |

El modelo base Qwen3.5-4B remite a la imagen de benchmarks del blog oficial de Qwen3.5, pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parámetros en safetensors (aproximadamente 9,1 GB en fp16/bf16), se requieren unos 10-11 GB de VRAM en precisión completa; en cuantización de 8 bits, aproximadamente 5-6 GB; en 4 bits, aproximadamente 3-4 GB (estimaciones, no confirmadas en la model card).
- GPU recomendadas: A100, H100 para producción de alta concurrencia; RTX 4090, RTX 3090 para inferencia en fp16; RTX 4070/4080 o superiores para cuantización 8 bits.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 8 y 4 bits en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers según la model card del base; llama.cpp y Ollama no están confirmados para esta arquitectura híbrida (no disponible).
- Latencia y throughput: no disponibles; la arquitectura híbrida Gated DeltaNet + Gated Attention del base está diseñada para alto throughput y baja latencia según Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-SOMPOA-heresy-v2 | 4,54B | no disponible | Apache 2.0 | Fine-tune decensurado, multimodal, 4/104 rechazos |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | Modelo original alineado, multimodal, rechazos estándar |
| MuXodious/Qwen3.5-4B-PaperWitch-heresy-v2 | 4B (aprox.) | no disponible | Apache 2.0 | Fine-tune similar con SOMA/MPOA, referenciado como inspiración |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2-MTP | 4B (aprox.) | no disponible | Apache 2.0 | Versión MTP (multi-token prediction) del mismo fine-tune |

## Limitaciones y advertencias

- Modelo decensurado: la abliteración elimina los mecanismos de rechazo, lo que puede producir contenido dañino, ofensivo o inexacto sin advertencia; no es adecuado para aplicaciones orientadas al público sin filtros externos.
- Riesgo de alucinación: inherente a los modelos de 4B; la abliteración puede agravar la confianza excesiva en respuestas incorrectas al eliminar las negativas cautelares.
- Divergencia KL de 0.0565: aunque baja, indica que la distribución de salida se ha alterado; puede degradar sutilmente capacidades en tareas especializadas respecto al base.
- Idiomas: la model card no especifica los idiomas soportados en este fine-tune; el base declara 201, pero la abliteración puede afectar de forma desigual a idiomas de bajos recursos.
- Contexto: la longitud de contexto no está documentada en la información disponible; no asumir la del base sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo decensurado conlleva responsabilidad legal y reputacional según la jurisdicción (por ejemplo, la Ley de Servicios Digitales de la UE o la regulación de contenidos).
- Sin datos de benchmarks independientes: las afirmaciones de rendimiento (ranking UGI) provienen del autor y no han sido verificadas externamente.
- Fecha de creación futura (2026-12-07): el repositorio muestra fechas que requieren verificación; posibles inconsistencias en metadatos.
- Sin descargas ni likes: modelo sin validación comunitaria; usar con precaución en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wisjd/Qwen3.5-4B-SOMPOA-heresy-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Pull request SOMA/MPOA: https://github.com/p-e-w/heretic/pull/196
- Modelo de referencia PaperWitch: https://huggingface.co/MuXodious/Qwen3.5-4B-PaperWitch-heresy-v2
- Versión MTP: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2-MTP
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
