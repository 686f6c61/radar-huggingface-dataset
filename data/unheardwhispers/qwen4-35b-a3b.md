# UnheardWhispers/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo el identificador UnheardWhispers/Qwen4-35B-A3B en Hugging Face, con licencia Apache 2.0 y pipeline image-text-to-text. Segun la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa Mixture of Experts de 256 expertos. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, más 20.000 millones de parámetros de embeddings n-gram y 2.000 millones adicionales correspondientes al módulo MTP (Multi-Token Prediction).

Su relevancia radica en dos factores. Por un lado, ofrece una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida gracias a la atención lineal, lo que lo hace apto para tareas de largo horizonte y agentes multi-paso. Por otro, el tamaño de parámetros activos (3B) permite un coste de inferencia por token bajo en comparación con modelos densos de tamaño equivalente, algo crítico en despliegues autoalojados.

La información disponible procede exclusivamente de los metadatos del Hub y de la model card; no se han encontrado resultados numéricos de benchmarks en texto plano (la model card incluye una imagen de resultados), ni detalles sobre composición del dataset de entrenamiento o métodos de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 según metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 113,7 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal con codificador de visión y un layout híbrido de 40 capas organizadas como 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La dimensión oculta es 2048 y el vocabulario de tokens (embeddings) es de 248.320 entradas con padding. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Se añade un residuo con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) buscan mejorar la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, se actualizó el 2026/12/07 para mejorar la velocidad de generación sin modificar los pesos principales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación, más allá de indicar que hubo pre-entrenamiento y post-entrenamiento.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento profesional y flujos de trabajo de industria.
- Procesamiento de imagen y texto (pipeline image-text-to-text con codificador de visión).
- Capacidades de agente de largo horizonte y razonamiento multi-paso, con entrega sostenida de tareas prolongadas.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda, con niveles de esfuerzo diferenciados.
- Ventana de contexto nativa de 1.048.576 tokens para tareas de secuencia larga.
- Compatibilidad con frameworks de servicio como vLLM, SGLang y TokenSpeed.
- No se especifican en la información disponible capacidades de tool calling, function calling ni idiomas soportados.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 tokens, manteniendo el hilo de la conversación sin truncar historial.
- Generación de código en producción: aunque no se documenta tool calling explícito, su enfoque declarado en frontend y herramientas profesionales permite integrarlo en pipelines de desarrollo asistido por IA para generar y revisar componentes de interfaz.
- Agentes de largo horizonte: tareas de automatización que requieren mantener estado y objetivos durante muchas interacciones se benefician de la combinación de contexto extenso y arquitectura eficiente en secuencia larga.
- Análisis de documentos extensos con imagen: el pipeline image-text-to-text permite procesar informes, planos o capturas junto con texto largo en una misma ventana, útil en ámbitos legales, técnicos o de auditoría.
- Desarrollo de videojuegos y modelado 3D asistido: la model card destaca el rendimiento en software profesional para este tipo de entregables creativos, por lo que puede usarse como asistente en flujos de diseño y scripting.
- Despliegue autoalojado con coste reducido: con 3B parámetros activos, es adecuado para entornos donde el coste por token de inferencia es限制ante, sirviendo como alternativa a modelos densos mucho mayores.
- Procesamiento de secuencias muy largas en investigación: su atención lineal y dispersa reduce la huella de caché, lo que facilita experimentos con entradas de cientos de miles de tokens en hardware moderado.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en texto en la información proporcionada.

No se han publicado resultados de benchmarks en texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros totales y pesos safetensors en precisión completa, el repositorio ocupa 113,7 GB; en cuantización de 8 bits se estimarían del orden de 35-40 GB y en 4 bits del orden de 18-20 GB, aunque estos cálculos son orientativos y no están confirmados por la model card.
- GPU recomendadas: no especificadas. Por tamaño de pesos, un despliegue en precisión completa requeriría GPUs de 80 GB (A100/H100) o reparto multi-GPU; con cuantización podría caber en GPUs de 24-48 GB.
- Cabe en consumer GPU: no confirmado; con cuantización agresiva (4 bits) sería posible en GPUs de 24 GB como la RTX 4090, aunque no hay datos oficiales.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción); también se menciona compatibilidad con endpoints de Hugging Face. No se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con modelos concretos de la misma categoría. La model card menciona Qwen4-Max y Qwen3.8-Flash-Next como parte de la familia, pero sin especificaciones numéricas comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo generativo de lenguaje, existe riesgo inherente, especialmente en tareas de conocimiento profesional sin verificación.
- Limitaciones de contexto o idioma: los idiomas soportados no están especificados; el contexto nativo es de 1.048.576 tokens, pero no se detalla el comportamiento en el límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar los términos de los componentes (codificador de visión, embeddings n-gram) si se distribuyen por separado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto reciente o no verificado por la comunidad; el autor del repositorio (UnheardWhispers) no coincide necesariamente con el desarrollador oficial de la familia Qwen, por lo que conviene validar la procedencia de los pesos antes de usarlos en producción.
- El módulo MTP se actualizó el 2026/12/07; aunque la model card indica que los pesos principales no cambian, es recomendable fijar versiones concretas en despliegues reproducibles.
- No se proporcionan datos de cuantización oficiales ni de rendimiento en hardware específico.

## Enlaces

- Hugging Face: https://huggingface.co/UnheardWhispers/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
