# Zijolpa/qwen4-35b-a3b

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (image-text-to-text) publicado en el repositorio Hugging Face `Zijolpa/qwen4-35b-a3b`, con licencia Apache 2.0. Se trata de un modelo de arquitectura Qwen4 basada en una mezcla de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con capa MoE de 256 expertos (8 enrutados + 1 compartido) y un módulo de predicción multi-token (MTP). El modelo declara 35.000 millones de parámetros en el lenguaje, con 3.000 millones activos, más 20.000 millones en embeddings n-gram y 2.000 millones en el módulo MTP.

Su principal relevancia es la ventana de contexto nativa de 1.048.576 tokens, combinada con una huella de caché reducida gracias a la atención híbrida y una orientación explícita a tareas agénticas de largo horizonte. El modelo incluye un codificador de visión y está pensado para despliegue local y autoalojado, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.

El repositorio ocupa 113,7 GB y los metadatos del Hub indican 56.823.261.843 parámetros totales en los pesos, cifra que no coincide con los 35B declarados en la model card; esta discrepancia debe tenerse en cuenta al planificar el almacenamiento y la memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B en el modelo de lenguaje (3B activos) + 20B de embeddings n-gram + 2B de MTP; metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas con un patrón de repetición `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. La dimensión oculta es 2048 y el vocabulario está acolchado a 248.320 tokens. Además, incorpora un residual con puerta de 4 ramas y rango de cuello de botella 256.

Los embeddings n-gram (10.000.000 de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de una capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión.
- Capacidades agénticas de largo horizonte, con énfasis declarado en flujos de trabajo profesionales sostenidos.
- Programación orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno muy extensas gracias a su ventana nativa de 1.048.576 tokens, manteniendo el historial completo sin truncar.
- Ingeniería de software asistida: su orientación a desarrollo frontend y uso de herramientas profesionales permite integrarlo en pipelines de generación de código y revisión de interfaces.
- Agentes autónomos de largo horizonte: tareas que requieren múltiples pasos y contexto persistente, como automatización de flujos administrativos o de conocimiento, aprovechando la reducción de la huella de caché de la atención híbrida.
- Análisis de documentos extensos con imágenes: al combinar codificador de visión y contexto de un millón de tokens, puede procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Modelado 3D y desarrollo de videojuegos asistidos: la model card destaca rendimiento en entregables creativos con software profesional, adecuado para prototipado y generación de activos.
- Despliegue local autoalojado: con 3B de parámetros activos, es viable en infraestructura propia para organizaciones que requieren privacidad de datos y no quieren depender de API externas.
- Evaluación de flujos industriales: el modelo se ha entrenado con el benchmark interno Work360, orientado a flujos de trabajo profesionales, lo que lo hace adecuado para pruebas de automatización en sectores regulados.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes como Artificial Analysis, el leaderboard APEX-Agents de Mercor, el benchmark interno Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B de parámetros totales y 3B activos, la memoria depende de la cuantización; el repositorio ocupa 113,7 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente BF16 con los módulos adicionales).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio, se necesitarían GPU de clase A100/H100 para precisión completa; en cuantizaciones bajas podría caber en GPUs de consumo de gama alta, pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no ofrece tablas comparativas con parámetros, contexto o rendimiento de alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente; como modelo generativo de gran escala, debe asumirse riesgo y validar salidas en producción.
- Limitaciones de contexto o idioma: la ventana es de 1.048.576 tokens, pero no se especifican idiomas soportados ni degradación por longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de los módulos adicionales y del codificador de visión.
- Discrepancia de parámetros: los metadatos del Hub indican 56.823.261.843 parámetros frente a los 35B declarados en la model card; planificar memoria y almacenamiento con margen.
- El repositorio pertenece a un autor comunitario (`Zijolpa`) y no a la organización oficial de Qwen; la procedencia y la integridad de los pesos deben verificarse antes de uso en producción.
- El modelo está marcado como `endpoints_compatible` y con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.
- La model card recomienda usar la API oficial de Qwen Cloud para producción; el despliegue autoalojado puede requerir versiones recientes de los motores de inferencia para un rendimiento óptimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zijolpa/qwen4-35b-a3b
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
