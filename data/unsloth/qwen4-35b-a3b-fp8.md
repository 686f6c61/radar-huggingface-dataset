# unsloth/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, distribuido bajo licencia Apache 2.0. Esta ficha concreta corresponde a la versión cuantizada en FP8 publicada por Unsloth, que mantiene los pesos del modelo post-entrenado en formato compatible con Transformers, vLLM, SGLang y TokenSpeed. El modelo emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), combinada con un Mixture of Experts de 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token.

La relevancia del modelo radica en su eficiencia en secuencias largas: gracias a la combinación de atención lineal y dispersa, ofrece una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida. Además, incorpora un módulo de predicción multi-token (MTP) y embeddings de n-gramas que mejoran la calidad sin coste computacional adicional. El modelo está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales sostenidos.

El nombre "35B-A3B" hace referencia a los 35.000 millones de parámetros del modelo de lenguaje, con 3.000 millones activados por token. No obstante, el repositorio incluye además 20.000 millones de parámetros en embeddings de n-gramas y 2.000 millones en el módulo MTP, lo que eleva el total real del checkpoint a 56.823 millones de parámetros según los safetensors publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embeddings + 2B MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | FP8 (esta versión); no se detallan otras en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |
| Dimension oculta | 2048 |
| Numero de capas | 40 |
| Layout | 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Expertos | 256 totales, 8 enrutados + 1 compartido activados |
| Dimensión intermedia de experto | 512 |
| Token embedding | 248.320 (padded) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en capa 2) |
| MTP | 1 capa, entrenada con multi-steps |
| Tamano del repo | 60,2 GB |

## Arquitectura y entrenamiento

La arquitectura de Qwen4 combina dos mecanismos de atención en un patrón repetido: por cada bloque de cuatro capas, tres usan Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y una usa Qwen Sparse Attention (16 cabezas para Q, 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, con un indexador MQA de 4 cabezas de query y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens). Cada capa de atención va seguida de un bloque MoE con 256 expertos, 8 enrutados más 1 compartido, y dimensión intermedia de 512. El modelo incorpora además un Gated Residual con 4 ramas y rango de cuello de botella 256.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento. La información disponible no detalla el número exacto de tokens ni la composición del dataset, ni si se empleó RLHF o DPO, aunque la model card menciona "post-trained model" y niveles de esfuerzo de razonamiento ("effort levels") claramente separados, lo que sugiere un post-entrenamiento con etapas de alineación. Las innovaciones técnicas destacables son: la ventana nativa de 1M de tokens con caché reducida, los embeddings de n-gramas (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional, y el módulo MTP de una capa entrenado con múltiples pasos, actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo ("effort levels") claramente diferenciados, con pensamiento más conciso en todos los niveles.
- Comprensión de imágenes (pipeline image-text-to-text) mediante vision encoder integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y entrega de trabajo a largo plazo.
- Soporte de tool calling y function calling (la API oficial incluye herramientas integradas; el modelo base es compatible con los frameworks de serving que gestionan tool calling).
- Capacidades multilingües: no se detalla la lista de idiomas en la información disponible.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Eficiencia mejorada de tokens: menos rondas de interacción y razonamiento más breve por ronda.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener tareas sostenidas durante muchas iteraciones gracias a su contexto nativo de 1M de tokens y a su caché reducida, lo que permite conservar el historial completo de una sesión agéntica sin truncamiento.
- Desarrollo frontend y creativo: genera código para interfaces, modelado 3D y prototipos de videojuegos con herramientas profesionales, aprovechando su entrenamiento específico en flujos de trabajo de conocimiento.
- Asistente de conocimiento profesional: para tareas de investigación documental, análisis de informes extensos y síntesis de múltiples fuentes, donde la ventana de 1M tokens permite cargar corpus completos en una sola pasada.
- Automatización de flujos de trabajo con tool calling: integración en pipelines que requieren invocar APIs, ejecutar comandos y encadenar acciones multi-paso con validación intermedia.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas, gráficos y documentos escaneados junto con el texto asociado.
- Despliegue self-hosted de alto rendimiento: la versión FP8 y la compatibilidad con vLLM, SGLang y TokenSpeed permiten servir el modelo en infraestructura propia con throughput elevado y menor huella de memoria.
- Generación de código en producción: integrable en pipelines de CI/CD como revisor o generador de parches, con soporte de tool calling para consultar repositorios y ejecutar tests.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) que no es parseable como tabla de texto. Los benchmarks citados incluyen Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: leaderboard de Mercor), Work360 (benchmark interno de Qwen) y ChartoGraphy. No se dispone de los valores numéricos en la información proporcionada, por lo que no se presentan cifras.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8 ocupa 60,2 GB, por lo que se necesita al menos ~64 GB de VRAM para cargar los pesos completos en FP8; con cuantizaciones adicionales (no detalladas) podría reducirse.
- GPU recomendadas: H100 (80 GB), A100 80 GB, o GPUs con 64 GB o más para FP8. Para despliegues multi-GPU, configuraciones con tensor parallelism.
- Cabe en consumer GPU: no en una sola GPU de consumo convencional (24 GB); requiere al menos una GPU profesional de 64-80 GB o varias GPUs.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para producción y alto throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con modelos alternativos de la misma categoría. La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura, pero no ofrece especificaciones comparables de parámetros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus fuentes, pero no se detalla.
- Riesgo de alucinación: no se cuantifica en la model card; debe asumirse riesgo estándar en tareas de conocimiento y verificación factual.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe fuera de los idiomas no especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de los frameworks de serving y de la API oficial de Qwen Cloud si se usa el servicio gestionado.
- Esta versión FP8 puede presentar diferencias de calidad frente a los pesos originales en BF16; la model card no cuantifica la degradación.
- El módulo MTP se actualizó el 7 de diciembre de 2026 para mejorar la velocidad; aunque los pesos principales no cambian, conviene validar la calidad de salida tras la actualización.
- El modelo está orientado a tareas agénticas de largo horizonte; en tareas cortas y simples puede ser menos eficiente en coste que modelos más pequeños.
- El tamaño del checkpoint (60,2 GB) y los requisitos de VRAM limitan el despliegue a infraestructura profesional, no a equipos de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
