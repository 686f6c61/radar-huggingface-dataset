# Rook-Lift/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado dentro de la familia Qwen4 y publicado en el Hub bajo el espacio Rook-Lift. Combina 35.000 millones de parámetros totales con solo 3.000 millones activados por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes a un módulo de Multi-Token Prediction (MTP). Su arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) le permite sostener una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte: tareas que requieren múltiples rondas de interacción, uso de herramientas y razonamiento sostenido. La model card destaca mejoras en eficiencia de tokens, un modo de razonamiento más conciso y capacidades reforzadas de programación para entregables visuales y creativos (desarrollo frontend, modelado 3D y desarrollo de videojuegos). Se distribuye con licencia Apache 2.0 y en formato compatible con Transformers, vLLM, SGLang y TokenSpeed.

La relevancia actual del modelo radica en su relación entre contexto, parámetros activos y coste de inferencia: con 3B activos y un contexto de un millón de tokens, se posiciona como una alternativa eficiente para despliegues autoalojados frente a modelos densos de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP según la model card); 56.823.261.843 parámetros en metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un layout de 10 bloques compuestos por 3 subcapas de (Gated DeltaNet → MoE) seguidas de 1 subcapa de (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de Q y 2 de KV con dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA (4 cabezas de query, 1 de key compartida, dimensión 128) con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido. La dimensión oculta es 2048, con embeddings de token de 248.320 (padded) y 10.000.000 de embeddings n-gram (bigramas/trigramas en la capa 2). Incluye un Gated Residual de 4 ramas con rango de cuello de botella 256.

El entrenamiento cubre fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La innovación destacable es el módulo MTP de 1 capa entrenado con múltiples pasos, actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. Los embeddings n-gram mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable en distintos niveles de esfuerzo, con separación clara entre niveles.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante vision encoder.
- Programación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas, múltiples rondas de interacción y menor número de turnos por tarea.
- Soporte de tool calling y function calling a través de los frameworks de servicio compatibles (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud con herramientas integradas.
- Contexto extenso de 1.048.576 tokens con caché reducida gracias a la atención lineal.
- Decodificación especulativa mediante el módulo MTP.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1.048.576 tokens y a la caché reducida de la atención lineal, lo que abarata el mantenimiento de sesiones largas.
- Generación de código en producción: con soporte de tool calling y compatibilidad con vLLM y SGLang, puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código con razonamiento conciso y menor coste por tarea.
- Agentes autónomos de largo horizonte: tareas que requieren decenas de pasos y uso de herramientas (APEX-Agents, Terminal Bench) se benefician del entrenamiento orientado a productividad y de la reducción de rondas de interacción.
- Desarrollo frontend y creativo: generación de entregables visuales, interfaces y activos 3D o de videojuegos, aprovechando el vision encoder para iterar sobre capturas y referencias visuales.
- Análisis de documentos extensos con imágenes: informes, contratos o expedientes de cientos de miles de tokens combinados con figuras y tablas, procesados en una sola pasada sin troceado.
- Despliegue autoalojado en infraestructura propia: con 3B parámetros activos y licencia Apache 2.0, es viable en servidores con GPU únicas para cargas de inferencia moderadas sin depender de API externa.
- Asistente de conocimiento profesional: la model card menciona el benchmark Work360 para flujos industriales y profesionales, lo que lo hace adecuado para asistentes internos de conocimiento con acceso a herramientas corporativas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) cuyos valores numéricos no están disponibles en formato texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096×32×32).

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 113,7 GB en safetensors; con cuantización a 8 bits el peso rondaría los 57 GB y a 4 bits unos 28-30 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, se requiere al menos una GPU con 80 GB (A100/H100) para precisión completa; configuraciones cuantizadas podrían caber en GPUs consumer de 24-48 GB.
- Cabe en GPU consumer: no confirmado; depende de la cuantización y del soporte de los frameworks.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed; también disponible vía API gestionada en Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face + Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud (flagship de la serie) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Comunidad Qwen |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo menciona Qwen4-Max (modelo insignia ultra-disperso para aplicaciones agénticas de largo horizonte) y Qwen3.8-Flash-Next como referencias de la familia. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de lenguaje, existe riesgo inherente, especialmente en tareas de conocimiento factual sin herramientas de verificación.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto nativo es de 1.048.576 tokens, pero no se documenta el rendimiento degradado más allá de esa longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no se documentan restricciones adicionales.
- El repositorio aparece bajo el espacio Rook-Lift con 0 descargas y 0 likes, y fue creado el 17 de diciembre de 2026; se recomienda verificar la procedencia de los pesos antes de usarlos en producción, dado que la model card referencia la familia Qwen pero el espacio de publicación no es el oficial.
- El módulo MTP se actualizó el 7 de diciembre de 2026; la model card afirma que los pesos principales no cambiaron, pero conviene validar la versión desplegada.
- El tamaño del repositorio (113,7 GB) y los 56.823.261.843 parámetros en metadatos del Hub no coinciden con los 35B indicados en la model card; esta discrepancia debe tenerse en cuenta al planificar el hardware.
- Para cargas de producción se recomienda usar motores de servicio dedicados (SGLang, vLLM, TokenSpeed) y versiones recientes de los frameworks, ya que la eficiencia varía entre ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rook-Lift/Qwen4-35B-A3B
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
