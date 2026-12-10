# Simplismart/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) y distribuido en Hugging Face a través de la cuenta Simplismart. Se trata de un modelo de tipo mezcla de expertos (MoE) disperso que activa aproximadamente 3.000 millones de parámetros de un total de 35.000 millones en el modelo de lenguaje, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes al módulo de predicción multi-token (MTP). El checkpoint completo en safetensors declara 56.823.261.843 parámetros.

El modelo pertenece a la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) para reducir el coste de inferencia en secuencias largas. Su ventana de contexto nativa alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo orientados a tareas agénticas de larga duración. La licencia es Apache 2.0 y los pesos están en formato transformers, compatibles con vLLM, SGLang y TokenSpeed.

Su relevancia actual radica en que traslada parte de las capacidades de la serie Qwen4 (incluido el modelo insignia Qwen4-Max) a un tamaño desplegable en infraestructura propia, con un pipeline declarado de image-text-to-text que indica soporte multimodal de entrada. La ficha que sigue recoge únicamente los datos disponibles en la información proporcionada y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con MoE |
| Parametros totales | 56.823.261.843 (safetensors); 35B en el LM + 20B de embeddings n-gram + 2B de MTP según model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La columna vertebral del LM tiene 40 capas con una disposición oculta de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), es decir, bloques repetidos de atención lineal seguidos de atención dispersa, cada uno acoplado a una capa MoE. La dimensión oculta es 2048 y el embedding de tokens es de 248.320 entradas (con padding).

Los detalles técnicos destacables son: Gated DeltaNet con 32 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128; Qwen Sparse Attention con 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida, dimensión 128) con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido, dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un embedding n-gram de 10.000.000 de bigramas/trigramas en la capa 2. El módulo MTP tiene 1 capa y se entrenó con múltiples pasos; según la model card, se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Sí menciona que la serie Qwen4 se orientó a flujos de trabajo de trabajo del conocimiento y a tareas agénticas de horizonte largo, y que el modelo está optimizado para eficiencia de tokens (menos rondas de interacción y razonamiento más conciso). No se dispone de información sobre innovaciones adicionales como decodificación especulativa más allá del módulo MTP.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con ventana nativa de 1.048.576 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con codificador de visión dedicado.
- Capacidades de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card.
- Razonamiento agéntico de horizonte largo y entrega sostenida de tareas, orientado a flujos de trabajo profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y modo de pensamiento más conciso, con niveles de esfuerzo diferenciados.
- Soporte de tool calling y function calling: la model card menciona herramientas integradas en el servicio Qwen Cloud y compatibilidad con motores de serving para producción, aunque no detalla el esquema de llamadas.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Módulo MTP para acelerar la generación.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir bases de código completas o expedientes documentales largos y responder preguntas transversales sin fragmentación.
- Agentes autónomos de larga duración: su orientación a tareas de horizonte largo y su eficiencia de tokens lo hacen adecuado para pipelines que encadenan decenas de pasos con herramientas, reduciendo el número de rondas necesarias.
- Asistencia en desarrollo frontend y 3D: la model card destaca su rendimiento en entregables visuales y creativos con software profesional, por lo que encaja en flujos de generación de interfaces y prototipos.
- Procesamiento de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas y documentos escaneados combinados con texto.
- Automatización de flujos de trabajo profesionales: la model card menciona Work360 como benchmark interno de flujos industriales y profesionales, lo que sugiere uso en tareas de back office y conocimiento especializado.
- Despliegue autoalojado de bajo coste relativo: con 3B parámetros activos por token, es viable servirlo en infraestructura propia con vLLM, SGLang o TokenSpeed para cargas interactivas.
- Atención al cliente con contexto largo: la ventana de un millón de tokens permite mantener historiales de conversación y bases de conocimiento completas en el mismo contexto.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y cita fuentes externas (Artificial Analysis, Mercor, Work360, ChartoGraphy), pero no proporciona los valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible en forma tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, el repositorio ocupa 113,7 GB en safetensors, lo que condiciona el despliegue en precisión completa.
- GPU recomendadas: no disponible. La model card recomienda motores de serving de producción (SGLang, vLLM, TokenSpeed) sin especificar GPU.
- Viabilidad en GPU de consumo: no disponible; no se confirma que quepa en tarjetas consumer.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponible; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento numéricos ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere verificación en producción.
- Idiomas soportados: no especificados, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del servicio Qwen Cloud si se usa la API oficial.
- El repositorio pertenece a la cuenta Simplismart, no a la cuenta oficial de Qwen; la model card remite a recursos de Qwen, pero la procedencia del checkpoint debe verificarse antes de usarlo en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La fecha de creación (2026-12-10) y la actualización del módulo MTP (2026-12-07) deben contrastarse con el estado real del repositorio.
- No se documentan tipos de cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue.
- La ventana de contexto de un millón de tokens puede implicar costes de memoria y latencia no triviales pese a la arquitectura de atención híbrida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Simplismart/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
