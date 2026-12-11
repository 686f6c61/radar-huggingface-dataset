# YAGANG/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por YAGANG en Hugging Face bajo licencia Apache 2.0. Forma parte de la familia Qwen4 y emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) combinada con un Mixture of Experts (MoE) de 256 expertos. El modelo activa 3B parámetros por token sobre un total de 35B, a los que se suman 20B de embeddings n-gram y 2B del módulo de predicción multi-token (MTP).

La propuesta central del modelo es la eficiencia en secuencias largas: la combinación de atención lineal y dispersa reduce el coste de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo profesionales que requieren múltiples rondas de interacción.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad tras el lanzamiento del modelo insignia Qwen4-Max, y porque su diseño prioriza la eficiencia de tokens (menos rondas de interacción y razonamiento más conciso) junto con un módulo MTP actualizado para acelerar la generación. El repositorio ocupa 113,7 GB y los pesos suman 56.823.261.843 parámetros reales según safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE + Gated Residual + MTP |
| Parametros totales | 35B (LM) + 20B embeddings n-gram + 2B MTP; 56.823.261.843 reales en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de visión. Su columna vertebral consta de 40 capas con una dimensión oculta de 2048 y un layout de 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA (4 cabezas de query, 1 cabeza de clave compartida) con dimensión 128; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora Gated Residual con 4 ramas y rango de cuello de botella 256. Los embeddings de tokens y de salida tienen 248.320 entradas (con padding); además, se añaden 10.000.000 de embeddings n-gram (bigramas/trigramas) en la capa 2, que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de 1 capa entrenada con múltiples pasos y fue actualizado el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales. El modelo pasa por pre-entrenamiento y post-entrenamiento; no se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana de 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text con codificador de visión).
- Generación de código, incluyendo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso y ejecución sostenida de tareas prolongadas.
- Razonamiento con niveles de esfuerzo (effort levels) claramente separados y thinking más conciso.
- Eficiencia de tokens: menos rondas de interacción por tarea.
- Compatibilidad con motores de servicio de alto rendimiento (vLLM, SGLang, TokenSpeed).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible (la model card menciona herramientas integradas solo en el servicio Qwen Cloud).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo de frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones e imágenes de referencia, aprovechando su codificador de visión y su contexto de 1M tokens para mantener coherencia en proyectos grandes.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos (investigación, automatización de flujos) se benefician de la ventana de 1M tokens y de la reducción de rondas de interacción.
- Análisis de documentación extensa con imágenes: informes, planos o capturas que superan el millón de tokens pueden procesarse en una sola pasada sin truncamiento.
- Modelado 3D y desarrollo de videojuegos: generación de código y scripts para herramientas profesionales, con soporte de imagen para interpretar referencias visuales.
- Automatización de flujos de trabajo profesionales (Work360): asistencia en tareas de conocimiento industrial y profesional con entregables sostenidos.
- Atención al cliente multi-turno: conversaciones largas con historial extenso caben en contexto sin pérdida de coherencia, y el razonamiento conciso reduce latencia y coste.
- Procesamiento batch de imagen-texto: clasificación, descripción o extracción de información de lotes de imágenes con texto asociado en pipelines de datos.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) pero no reproduce los valores numéricos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado los valores numéricos en la información disponible, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35B parámetros del LM y cuantización de 4 bits se estiman en torno a 20-25 GB, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas en la model card; por tamaño, se orienta a GPUs de centro de datos (A100, H100) para servicio en producción.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repositorio (113,7 GB) y los 56,8B parámetros reales sugieren que no cabe en GPUs de consumo sin cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; también disponible vía API de Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos numéricos de modelos comparables de la misma categoría (MoE multimodal con contexto de 1M tokens) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se cuantifica en la model card.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero no se especifican los idiomas soportados ni su cobertura.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del servicio Qwen Cloud si se usa la API gestionada.
- Caveat de producción: la eficiencia y el throughput dependen fuertemente del framework de servicio; se recomienda SGLang, vLLM o TokenSpeed en versiones recientes.
- El módulo MTP se actualizó para velocidad sin cambiar los pesos principales, pero no se detalla el impacto exacto en latencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.
- La fecha de creación (2026-12-11) y la referencia a Qwen3.8-Flash-Next y Qwen4-Max deben tomarse como datos de la model card, no verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/YAGANG/Qwen4-35B-A3B
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- SGLang Cookbook para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
