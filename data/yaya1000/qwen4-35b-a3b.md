# yaya1000/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en el Hub de Hugging Face bajo la cuenta `yaya1000`, con licencia Apache 2.0 y pipeline `image-text-to-text`. Su model card lo presenta como parte de la serie abierta Qwen4, construida sobre una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), combinada con una capa de mezcla de expertos (MoE) de 256 expertos y una ventana de contexto nativa de 1.048.576 tokens.

La nomenclatura "35B-A3B" indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes a un módulo de predicción multi-token (MTP). Los metadatos del Hub registran 56.823.261.843 parámetros totales en los ficheros de pesos, lo que refleja esa suma de componentes.

El modelo resulta relevante por su orientación a cargas agénticas de largo horizonte y por la eficiencia de inferencia que promete la combinación de atención lineal, atención dispersa con presupuesto de 2.048 tokens y embeddings n-gram, que reducen el coste de caché KV en secuencias muy largas sin incrementar el coste de cómputo. El repositorio ocupa 113,7 GB y el autor no ha publicado datos de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parametros totales | 35B (LM) + 20B embeddings n-gram + 2B MTP; 56.823.261.843 según metadatos del Hub |
| Parametros activos | 3B (MoE: 8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativa |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño causal con encoder de visión y un layout de capas descrito como `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`, es decir, 40 capas en total con una proporción de 3 capas de atención lineal por cada capa de atención dispersa. La dimensión oculta es 2048, con 248.320 entradas de embedding (con padding) y 10.000.000 de embeddings n-gram (bigramas y trigramas) inyectados en la capa 2. Gated DeltaNet emplea 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de dimensión 64 y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida, dimensión 128) con un presupuesto de 512 bloques o 2.048 tokens. La capa MoE cuenta con 256 expertos de dimensión intermedia 512, y se añade un residual con puerta de 4 ramas y rango de cuello de botella 256.

El módulo MTP tiene una capa y se entrenó con múltiples pasos; la actualización del 7 de diciembre de 2026 mejoró la velocidad de generación sin modificar los pesos principales. La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO. Tampoco se especifican los datos del encoder de visión. Las innovaciones técnicas destacadas son la atención lineal con caché reducida, la atención dispersa con presupuesto fijo, los embeddings n-gram sin coste de memoria adicional y el módulo MTP para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con niveles de esfuerzo diferenciados, según la model card.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de visión integrado.
- Capacidades agénticas de largo horizonte: la card menciona Terminal Bench 4.1, APEX-Agents v1.1 y AutomationBench-AA como benchmarks de referencia.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling mediante la API oficial Qwen Cloud (nombre `qwen4-35b-a3b`) y frameworks de servicio (vLLM, SGLang, TokenSpeed).
- Razonamiento multi-paso y uso de herramientas en flujos de trabajo de conocimiento profesional.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante el módulo MTP de 2B parámetros.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede ejecutar tareas multi-paso con hasta 1.048.576 tokens de contexto, lo que permite mantener el estado de un flujo de trabajo extenso sin truncar el historial ni perder trazas intermedias.
- Automatización de flujos de trabajo profesionales: con benchmarks propios como Work360 y AutomationBench-AA, está orientado a tareas de conocimiento industrial y profesional que requieren entregables sostenidos en el tiempo.
- Desarrollo de código en producción: la card menciona Terminal Bench 4.1 y FrontierCode-AA 2.0, y el soporte de tool calling permite integrarlo en pipelines de CI/CD y entornos de terminal.
- Desarrollo frontend y creativo: generación de código para interfaces, modelado 3D y videojuegos con herramientas profesionales, aprovechando el encoder de visión para tareas image-text-to-text.
- Atención al cliente y asistentes conversacionales: la ventana de 1M tokens permite conversaciones multi-turno con historial extenso y documentos adjuntos sin recortes agresivos.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o gráficos combinados con texto largo, con el ajuste `min_pixels` de 4096×32×32 citado para ChartoGraphy.
- Despliegue autoalojado eficiente: con 3B parámetros activos por token, es adecuado para inferencia local o en clústeres modestos usando SGLang, vLLM o TokenSpeed, reduciendo el coste de caché KV en secuencias largas.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y referencias a benchmarks, pero no presenta los valores numéricos en texto. Los benchmarks mencionados son:

| Benchmark | Fuente | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | no disponible (solo imagen) |
| FrontierCode-AA 2.0 | Artificial Analysis | no disponible (solo imagen) |
| AA-Briefcase v1.1 | Artificial Analysis | no disponible (solo imagen) |
| AutomationBench-AA | Artificial Analysis | no disponible (solo imagen) |
| APEX-Agents v1.1 | Leaderboard de Mercor | no disponible (solo imagen) |
| Work360 | Benchmark propio de Qwen | no disponible (solo imagen) |
| ChartoGraphy | Benchmark propio de Qwen | no disponible (solo imagen) |

No se han publicado resultados numéricos de benchmarks en la información textual disponible; los datos están únicamente en la imagen enlazada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 56.823.261.843 parámetros en safetensors a 16 bits requiere aproximadamente 113,7 GB de pesos, lo que coincide con el tamaño del repositorio; la cuantización a 8 bits o 4 bits reduciría esa cifra, pero no se han publicado recetas de cuantización.
- GPU recomendadas: no disponibles en la información proporcionada. El tamaño del repositorio (113,7 GB) sugiere que la inferencia en precisión completa necesita varios aceleradores de memoria alta (por ejemplo, múltiples A100 o H100), aunque no se confirma en la card.
- Cabe en GPU de consumo: no disponible. Con 113,7 GB de pesos en precisión completa no cabe en tarjetas de consumo; se requeriría cuantización, cuya disponibilidad no se documenta.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud (flagship) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Comunidad Qwen |

La model card menciona Qwen3.8-Flash-Next como precedente de la arquitectura Qwen4 y Qwen4-Max como el modelo insignia de la serie, pero no aporta especificaciones de ninguno de los dos. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo de lenguaje generativo, debe asumirse riesgo estándar y validar salidas en producción.
- Limitaciones de contexto o idioma: la ventana es de 1.048.576 tokens, pero no se especifican idiomas soportados ni degradación por longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones de copyleft; no se documentan restricciones adicionales.
- El repositorio pertenece a la cuenta `yaya1000`, no a la organización oficial de Qwen, y tiene 0 descargas y 0 likes en el momento de la consulta; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- La model card no detalla el dataset de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluación de riesgos de alineación.
- El módulo MTP se actualizó el 7 de diciembre de 2026; la card indica que los pesos principales no cambiaron, pero no se aporta verificación independiente.
- No hay recetas de cuantización publicadas, lo que dificulta el despliegue en hardware limitado.
- El uso de la API oficial Qwen Cloud implica dependencia de un servicio externo con sus propios términos, distintos de la licencia Apache 2.0 de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yaya1000/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
