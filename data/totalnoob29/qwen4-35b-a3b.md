# totalnoob29/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal con encoder de visión desarrollado por el equipo Qwen (Alibaba), publicado en el Hub bajo el identificador totalnoob29/Qwen4-35B-A3B con licencia Apache 2.0. Pertenece a la serie Qwen4, una generación diseñada para cargas agénticas de largo horizonte, y emplea una arquitectura híbrida que combina attention lineal (Gated DeltaNet) y attention dispersa (Qwen Sparse Attention), junto con un bloque Mixture of Experts de 256 expertos y embeddings de n-gramas.

El modelo declara 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token, a los que se suman unos 20.000 millones de parámetros en el módulo de embeddings de n-gramas y 2.000 millones adicionales del módulo MTP (Multi-Token Prediction). Su ventana de contexto nativa es de 1.048.576 tokens, lo que lo sitúa en la liga de los modelos de contexto largo orientados a agentes, código y flujos de trabajo profesionales.

Es relevante ahora porque Qwen4 introduce mejoras declaradas en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso), en capacidades agénticas sostenidas y en generación de código para entregables visuales (desarrollo frontend, modelado 3D y desarrollo de videojuegos). El repositorio ocupa 113,7 GB y los pesos están en formato Transformers/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con visión encoder; híbrido de Gated DeltaNet (attention lineal) y Qwen Sparse Attention, con Mixture of Experts de 256 expertos (8 enrutados + 1 compartido), Gated Residual de 4 ramas, embeddings de n-gramas y módulo MTP de 1 capa |
| Parametros totales | 35.000 millones en el modelo de lenguaje (3.000 millones activos), más 20.000 millones en embeddings de n-gramas y 2.000 millones en MTP; metadatos del Hub: 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (MoE: 8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible en la información del repositorio; los pesos se publican en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

Dimensiones adicionales declaradas: hidden dimension 2048, token embedding y LM output de 248.320 (padded), 10.000.000 embeddings de n-gramas (bigramas/trigramas en la capa 2), 40 capas con distribución 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). Gated DeltaNet: 32 cabezas lineales para V y 16 para QK, dimensión de cabeza 128. Qwen Sparse Attention: 16 cabezas para Q y 2 para KV, dimensión 256, RoPE 64, indexador MQA con 4 cabezas de query y 1 de key compartida, dimensión 128, presupuesto de 512 bloques o 2048 tokens. MoE: dimensión intermedia del experto 512. Gated Residual: 4 ramas, rango de cuello de botella 256.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura causal de lenguaje con encoder de visión, entrenada en dos fases declaradas: pre-entrenamiento y post-entrenamiento. La innovación principal es el diseño híbrido de attention: en cada bloque de 4 subcapas alterna tres etapas de Gated DeltaNet (attention lineal que reduce el footprint de caché y acelera la inferencia en secuencias largas) con una etapa de Qwen Sparse Attention (attention dispersa con un presupuesto de 512 bloques o 2048 tokens gestionado por un indexador MQA). El MoE de 256 expertos activa 8 enrutados más 1 compartido por token, con dimensión intermedia de 512.

Los embeddings de n-gramas (10 millones de bigramas y trigramas situados en la capa 2) se incorporan para mejorar la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador, según la documentación. El módulo MTP (Multi-Token Prediction), de una capa y entrenado con múltiples pasos, se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de razonamiento por niveles de effort cuyas etiquetas think son más concisas que en generaciones anteriores.
- Comprensión de imágenes y texto (pipeline image-text-to-text, encoder de visión incluido).
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Capacidades agénticas y de razonamiento multi-paso: uso sostenido de herramientas y flujos de trabajo profesionales de larga duración.
- Atención sobre ventanas de hasta 1.048.576 tokens nativos, habilitada por la combinación de attention lineal y dispersa.
- Decodificación especulativa mediante el módulo MTP de 1 capa.
- Compatibilidad con tool calling y function calling a través de las pilas de servicio (Transformers, vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud, que añade herramientas integradas.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistentes agénticos de largo horizonte: el modelo puede mantener hilos de trabajo de múltiples pasos durante millones de tokens de contexto, lo que permite tareas prolongadas de investigación o edición sin perder el estado del proyecto.
- Desarrollo frontend asistido: genera componentes y hojas de estilo a partir de capturas de pantalla o especificaciones visuales gracias al encoder de visión y al contexto largo para el código del repositorio.
- Análisis de repositorios completos: con 1.048.576 tokens de contexto puede ingerir bases de código extensas y responder preguntas de refactorización, revisión o documentación en una sola sesión.
- Automatización de flujos de trabajo profesionales (Work360): la documentación lo orienta a tareas de conocimiento prolongadas, como procesamiento de documentos industriales o generación de informes encadenados.
- Procesamiento de documentación multimodal: facturas, planos, informes con tablas y gráficos pueden tratarse en la misma petición gracias al pipeline image-text-to-text.
- Atención al cliente automatizada: el contexto nativo de millones de tokens permite incluir historiales extensos, manuales de producto y políticas internas en una única ventana, manteniendo conversaciones multi-turno coherentes.
- Generación de código en producción: al ser compatible con vLLM, SGLang y TokenSpeed, puede integrarse en pipelines de CI/CD o en servicios de completado de código con decodificación especulativa por MTP.
- Extracción y análisis sobre corpus largos: 1 millón de tokens permite resumir o cruzar documentos regulatorios o legales completos sin troceado previo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (score.png) y referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la información disponible con cifras concretas.

| Benchmark | Qwen4-35B-A3B | Comparativa |
|---|---|---|
| Terminal Bench 4.1 | No disponible | No disponible |
| FrontierCode-AA 2.0 | No disponible | No disponible |
| AA-Briefcase v1.1 | No disponible | No disponible |
| AutomationBench-AA | No disponible | No disponible |
| APEX-Agents v1.1 | No disponible | No disponible |
| Work360 | No disponible | No disponible |
| ChartoGraphy | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8 mil millones de parámetros en safetensors (fp16/bf16), la carga completa ronda los 113 GB; solo el modelo de lenguaje de 35B en bf16 ocupa unos 70 GB. La cuantización a 8 bits reduciría el peso a aproximadamente 35–40 GB y a 4 bits a unos 18–22 GB, aunque la model card no publica recetas de cuantización.
- GPU recomendadas: para bf16 completo se necesita un nodo tipo H100 80 GB (con al menos 2 GPU) o A100 80 GB x2; con cuantización 8/4 bits encaja en una sola H100 80 GB o A100 80 GB.
- ¿Cabe en GPU de consumo? Con cuantización 4 bits sería teóricamente posible en una RTX 4090 de 24 GB, pero el contexto de 1 millón de tokens y los embeddings de n-gramas (20B parámetros adicionales, 10M n-gramas) hacen que el despliegue realista en consumo sea ajustado y no está documentado en la model card.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto rendimiento); llama.cpp y Ollama no se mencionan en la información disponible.
- Latencia y throughput: la arquitectura híbrida y el MTP están orientados a reducir la latencia y el footprint de caché en secuencias largas; sin embargo, no hay cifras concretas de throughput ni latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, API Qwen Cloud | Benchmarks no disponibles |
| Qwen4-Max | No disponible | No disponible (orientado a aplicaciones agénticas de largo horizonte) | No disponible | No disponible (solo blog) | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros modelos de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La documentación menciona Qwen4-Max como modelo insignia de la serie y Qwen3.8-Flash-Next como generación anterior, pero no aporta parámetros ni contexto de ninguno de los dos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información del repositorio; al ser un modelo pre-entrenado y post-entrenado sin documentación pública de alineación detallada, persisten sesgos típicos de los LLM.
- Riesgo de alucinación: presente como en cualquier modelo causal de lenguaje; en tareas de análisis de documentos extensos conviene verificar citas y resultados.
- Idiomas soportados: no disponibles; no se puede confirmar un nivel de calidad concreto en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar si las condiciones de la licencia cubren los artefactos de vision encoder y el módulo MTP.
- Caveat importante para producción: el repositorio pertenece a un usuario no oficial (totalnoob29) y no hay garantías de que los pesos sean idénticos a la versión oficial de Qwen; para producción se recomienda contrastar hashes y usar el servicio oficial Qwen Cloud o los repositorios oficiales.
- El contexto de 1.048.576 tokens exige unicamente configurar el modelo; los frameworks pueden necesitar ajustes de memoria y presupuesto de attention dispersa (512 bloques / 2048 tokens) para funcionar a plena capacidad.
- No hay información pública de cuantizaciones soportadas ni de compatibilidad con motores basados en GGUF (llama.cpp, Ollama).
- El tamaño total del repositorio (113,7 GB) impide cargas rápidas y exige almacenamiento local amplio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/totalnoob29/Qwen4-35B-A3B
- Blog oficial de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial de Qwen): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (URL truncada en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de APEX-Agents v1.1 (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
