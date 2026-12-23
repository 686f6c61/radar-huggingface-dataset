# yonasuriv/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el Hub bajo el identificador `yonasuriv/Qwen4-35B-A3B` y distribuido con licencia Apache 2.0. Según la model card, se trata de un modelo de la serie abierta Qwen4, construido sobre una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos. El modelo declara 35.000 millones de parámetros con 3.000 millones activados por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP).

La propuesta principal del modelo es la eficiencia en secuencias largas: la combinación de atención lineal y dispersa reduce la huella de caché y permite una ventana de contexto nativa de 1.048.576 tokens. Además, incorpora embeddings de bigramas y trigramas en la capa 2 para mejorar la calidad sin incrementar el coste computacional. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada de imagen y texto.

Es relevante ahora porque la model card lo presenta como parte de la serie abierta Qwen4, orientada a cargas agénticas de largo horizonte y a despliegue local autoalojado. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor del repositorio (`yonasuriv`) no coincide con la organización oficial Qwen, por lo que conviene tratar la procedencia y la reproducibilidad de los pesos con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B en el LM (3B activados) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 parámetros totales según metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | No disponible (la model card no detalla formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`); tamaño del repo 113,7 GB |

## Arquitectura y entrenamiento

La arquitectura se describe como un layout oculto de 10 bloques, cada uno compuesto por 3 sub-bloques de (Gated DeltaNet → MoE) seguidos de 1 sub-bloque de (Qwen Sparse Attention → MoE), lo que da un total de 40 capas. La dimensión oculta es 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El modelo incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings de token y la salida LM tienen 248.320 entradas (con padding), y los embeddings n-gram alcanzan 10.000.000 de entradas para bigramas y trigramas en la capa 2. El módulo MTP consta de 1 capa entrenada con múltiples pasos; según la model card, se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambiar los pesos principales.

Respecto al entrenamiento, la model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Tampoco se especifican los datos de entrenamiento del codificador de visión.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con niveles de esfuerzo de razonamiento diferenciados según la model card.
- Procesamiento multimodal de entrada: el pipeline declarado es `image-text-to-text`, con codificador de visión integrado.
- Capacidades agénticas de largo horizonte: la model card destaca el rendimiento en tareas de entrega sostenida y flujos de trabajo profesionales.
- Generación de código, incluido código para entregables visuales y creativos (desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales).
- Eficiencia de tokens: la model card afirma que las tareas requieren menos rondas de interacción y un razonamiento más conciso en todos los niveles de esfuerzo.
- Ventana de contexto de 1.048.576 tokens para documentos y conversaciones extensas.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, aunque la model card menciona herramientas integradas en el servicio Qwen Cloud.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy extensos gracias a su ventana nativa de 1.048.576 tokens, manteniendo el contexto de interacciones previas sin truncado agresivo.
- Análisis de documentos largos: informes técnicos, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada, aprovechando la atención lineal y dispersa para reducir la huella de caché.
- Generación de código en producción: su soporte declarado en vLLM, SGLang y TokenSpeed permite integrarlo en pipelines de CI/CD para revisión de código, generación de pruebas y refactorización automatizada.
- Desarrollo frontend y de videojuegos asistido: la model card destaca capacidades en entregables visuales y creativos con herramientas profesionales, lo que lo hace adecuado para asistentes de desarrollo de interfaces y prototipado 3D.
- Agentes autónomos de largo horizonte: tareas que requieren planificación multi-paso y ejecución sostenida, como automatización de flujos de trabajo administrativos o de conocimiento, donde la eficiencia de tokens reduce el coste por tarea.
- Procesamiento de imágenes con texto asociado: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue local autoalojado: con 3B parámetros activos, el modelo está pensado para inferencia eficiente en entornos con recursos limitados, según la orientación de la model card hacia el despliegue local.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y referencias a evaluaciones externas, pero no presenta los valores numéricos en texto. Las evaluaciones mencionadas son:

| Benchmark | Fuente citada | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | No disponible en texto |
| FrontierCode-AA 2.0 | Artificial Analysis | No disponible en texto |
| AA-Briefcase v1.1 | Artificial Analysis | No disponible en texto |
| AutomationBench-AA | Artificial Analysis | No disponible en texto |
| APEX-Agents v1.1 | Leaderboard de Mercor | No disponible en texto |
| Work360 | Benchmark interno del autor | No disponible en texto |
| ChartoGraphy | Evaluación propia (min_pixels 4096×32×32) | No disponible en texto |

No se han publicado resultados numéricos de benchmarks en la información disponible; los valores solo aparecen en la imagen enlazada de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el repo de pesos completos ocupa 113,7 GB, lo que corresponde a los 56.823.261.843 parámetros en precisión de 16 bits; en cuantización de 4 bits el modelo completo rondaría los 28-30 GB, aunque la model card no confirma formatos cuantizados.
- GPU recomendadas: no especificadas. Por el tamaño del repo, el despliegue en precisión completa requiere GPUs de centro de datos con al menos 120-140 GB de VRAM (por ejemplo, H100 de 80 GB en configuración multi-GPU o H200).
- Cabe en GPU de consumo: no disponible. Con 3B parámetros activos el coste por token es reducido, pero el peso total de 56,8B parámetros exige cuantización agresiva para caber en una RTX 4090 de 24 GB, y la model card no confirma que existan pesos GGUF.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de velocidad de generación con el MTP actualizado, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hub (repo `yonasuriv/Qwen4-35B-A3B`) |
| Qwen4-Max | No disponible | No disponible | No disponible | Citado en la model card como flagship de la serie |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Citado en la model card como predecesor de la arquitectura |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento y licencia frente a alternativas de la misma categoría (como otros modelos MoE de ~35B con 3B activos). La model card solo menciona Qwen4-Max y Qwen3.8-Flash-Next como referencias de la propia familia, sin especificaciones comparables.

## Limitaciones y advertencias

- Procedencia del repositorio: el autor del Hub es `yonasuriv`, no la organización oficial Qwen, y el repositorio registra 0 descargas y 0 likes. La model card enlaza a recursos oficiales de Qwen, pero no hay verificación de que los pesos publicados en este repositorio sean los oficiales.
- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se especifica la cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución, pero no se detallan términos adicionales.
- Cuantizaciones: no se confirma la disponibilidad de pesos cuantizados, lo que limita el despliegue en hardware de consumo.
- Benchmarks: los resultados solo están en una imagen, sin valores numéricos verificables en texto, y varios proceden de fuentes externas o de un benchmark interno del autor.
- Fecha del repositorio: la fecha de creación indicada (23 de diciembre de 2026) es posterior a la actualización del MTP mencionada en la model card (7 de diciembre de 2026), lo que conviene tener en cuenta al evaluar la trazabilidad de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/yonasuriv/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado citado en la model card): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
