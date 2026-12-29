# theyloveP/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de arquitectura MoE dispersa desarrollado por el equipo Qwen (Alibaba). Combina un encoder de visión con un transformer híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con 35.000 millones de parámetros totales de los que solo se activan 3.000 millones por token, más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP).

Su rasgo más destacable es la ventana de contexto nativa de 1.048.576 tokens, posible gracias a la reducción drástica del footprint de caché KV que permite la atención lineal. Está orientado a cargas agénticas de largo horizonte (automatización de flujos de trabajo, desarrollo frontend, modelado 3D, videojuegos) y a una mayor eficiencia de tokens: menos rondas de interacción y razonamiento más conciso por ronda.

El modelo se distribuye en formato Transformers (safetensors) bajo licencia Apache 2.0 y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed. La información pública disponible procede de la model card del repositorio de Hugging Face; no hay resultados de benchmarks numéricos legibles, ya que las puntuaciones se presentan únicamente como imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con MTP y embeddings n-gram |
| Parametros totales | 35B activables + 20B en embeddings n-gram + 2B en MTP (56.823.261.843 parámetros en los metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por bloque) |
| Longitud de contexto | 1.048.576 tokens nativa |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la información proporcionada (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB, formato Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048 y el vocabulario de embeddings y salida LM es de 248.320 tokens (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas Q y 2 KV con dimensión 256, RoPE de dimensión 64, un indexer MQA de 4 cabezas de consulta y 1 cabeza clave compartida (dimensión 128), y un presupuesto de atención de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un gated residual de 4 ramas con rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos que se actualizó el 2026-12-07 para mejorar la velocidad de generación sin cambiar los pesos principales. Los embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. No se especifica en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso detallado de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo alcance, con ventana de 1M tokens.
- Comprensión de imágenes (pipeline `image-text-to-text`, encoder de visión), incluida lectura de gráficos según el benchmark ChartoGraphy mencionado.
- Programación y desarrollo visual: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte y razonamiento multi-paso (referencias a APEX-Agents, Terminal Bench, AutomationBench).
- Gestión de esfuerzo de razonamiento con niveles claramente separados y respuestas más concisas por ronda.
- Compatibilidad con endpoints compatibles con OpenAI y servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling / function calling: no detallado explícitamente en la información proporcionada (se mencionan "official built-in tools" para la API).
- Soporte multilingüe: no detallado en la información disponible.

## Casos de uso

- Agentes de automatización de flujos de trabajo: el modelo está diseñado para tareas de largo horizonte y puede sostener sesiones agénticas prolongadas sin agotar el contexto gracias a los 1M tokens nativos y al bajo footprint de caché KV de la atención lineal.
- Desarrollo frontend asistido: genera y refina interfaces en múltiples rondas con menos interacciones gracias a la eficiencia de tokens y a las capacidades agenticas con herramientas.
- Modelado 3D y desarrollo de videojuegos: la model card destaca específicamente el rendimiento en herramientas profesionales de estas áreas, lo que lo hace apto como copiloto en pipelines creativos.
- Análisis de documentos extensos con imágenes: procesar informes, planos o gráficos (ChartoGraphy) junto con texto largo en una sola ventana de 1M tokens.
- Atención al cliente automatizada: conversaciones multi-turno con contexto extenso y coste reducido por ronda, desplegable vía SGLang/vLLM en producción.
- Generación de código en producción: integración en pipelines de CI/CD con motores de servicio de alto throughput (vLLM, SGLang, TokenSpeed), aunque el soporte de tool calling debe verificarse en la documentación oficial.
- Investigación en arquitecturas híbridas: banco de pruebas para estudiar el impacto de Gated DeltaNet, atención dispersa y embeddings n-gram en escalabilidad de contexto.

## Benchmarks y rendimiento

La model card enlaza una imagen con las puntuaciones (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360, ChartoGraphy), pero no se han publicado resultados numéricos en texto en la información disponible.

| Benchmark | Qwen4-35B-A3B | Referencia |
|---|---|---|
| Terminal Bench 4.1 | no disponible (solo imagen) | Artificial Analysis |
| FrontierCode-AA 2.0 | no disponible (solo imagen) | Artificial Analysis |
| AA-Briefcase v1.1 | no disponible (solo imagen) | Artificial Analysis |
| AutomationBench-AA | no disponible (solo imagen) | Artificial Analysis |
| APEX-Agents v1.1 | no disponible (solo imagen) | Mercor leaderboard |
| Work360 | no disponible (solo imagen) | Benchmark propio |
| ChartoGraphy | no disponible (solo imagen) | Evaluación propia (min_pixels 4096×32×32) |

No se han publicado resultados de benchmarks en texto en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 113,7 GB (probablemente en BF16/FP8). Con cuantización a 4 bits podría estimarse en torno a 30-40 GB, pero no hay datos oficiales de cuantizaciones.
- GPU recomendadas: no especificadas; con 56,8B parámetros totales no cabe completa en GPUs de consumo en precisión completa.
- Cabe en GPU de consumo: no disponible para precisión nativa; dependería de cuantizaciones no documentadas.
- Motores de despliegue: vLLM, SGLang, TokenSpeed (recomendados para producción); compatible con Hugging Face Transformers.
- Latencia y throughput: no disponibles; la model card indica mejoras con el módulo MTP actualizado pero sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye especificaciones de modelos comparables de la misma categoría (MoE multimodal de contexto largo).

## Limitaciones y advertencias

- No hay datos cuantitativos de benchmarks legibles en texto; las puntuaciones solo están en imagen, lo que impide verificarlas de forma inmediata.
- Idiomas soportados no documentados; el rendimiento multilingüe no puede evaluarse con la información disponible.
- No se detallan técnicas de alineación (RLHF/DPO) ni el volumen o composición de datos de entrenamiento, lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas de factualidad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la documentación enlaza a API gestionada de Qwen Cloud; verificar condiciones de marca y atribución.
- El tamaño del repo (113,7 GB) y los 56,8B parámetros totales dificultan el despliegue en infraestructura modesta.
- Las compatibilidades de cuantización (GGUF, AWQ, etc.) no están documentadas.
- La compatibilidad de tool calling y agentes debe validarse con la documentación oficial de vLLM/SGLang, ya que la model card solo lo menciona para la API gestionada.

## Enlaces

- Hugging Face: https://huggingface.co/theyloveP/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard Mercor APEX-Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Cookbook SGLang en la model card (enlace truncado en el texto original): https://docs.sglang.io/cookb
