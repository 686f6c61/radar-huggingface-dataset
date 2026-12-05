# Xylolabs/Qwen3.5-2B-MLX-3bit

## Resumen

Qwen3.5-2B-MLX-3bit es una cuantizacion de 3 bits en formato MLX de los pesos del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal de 2.000 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion con compuertas, ademas de un codificador de vision para entrada multimodal. Esta version cuantizada reduce el peso de 4,0 GB en BF16 a 0,824 GB (3,49 bits por peso), pensada para equipos Apple Silicon con memoria limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 2B con contexto nativo de 262.144 tokens en un Mac con memoria unificada modesta. La cuantizacion emplea una tecnica de reconstruccion por bloques con OBS de Hessiano completo en dos pasadas, y mantiene las proyecciones sensibles (embeddings, LM head, RMSNorm) en mayor precision para limitar la degradacion. El resultado es un compromiso entre huella de memoria y fidelidad respecto al modelo original.

El modelo base Qwen3.5-2B esta disenado para prototipado, ajuste fino especifico de tarea e investigacion, segun la propia model card de Qwen. Esta version cuantizada hereda esas limitaciones y anade las propias de una cuantizacion agresiva a 3 bits, con una divergencia KL frente al BF16 de 0,203 en WikiText-2 y una tasa de acuerdo top-1 del 75,69 % en ese mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con codificador de vision |
| Parametros totales | 1.881.825.088 (1,88 mil millones, segun safetensors) |
| Parametros activos | No aplica (no es MoE en esta variante; el modelo base declara 2B densos) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits MLX affine con grupo de 64; mezcla 4/3 bits en atencion y capas sensibles, 6 bits en embeddings y LM head, BF16 en RMSNorm |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; no se detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 0,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida poco habitual en el segmento de 2B. El bloque se repite seis veces con el patron `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`, es decir, tres capas de atencion lineal Gated DeltaNet por cada capa de atencion con compuertas. La dimension oculta es 2048, con 24 capas en total, FFN de dimension intermedia 6144 y embeddings de 248.320 entradas atadas a la cabeza de salida. El modelo incluye un codificador de vision para entrada multimodal y se entrena con prediccion multi-token (MTP). La atencion Gated DeltaNet usa 16 cabezas lineales para V y 16 para QK con dimension 128; la atencion con compuertas usa 8 cabezas Q y 2 KV con dimension 256 y RoPE de 64 dimensiones.

El entrenamiento del modelo base combina preentrenamiento y postentrenamiento, con entrenamiento de fusion temprana sobre tokens multimodales, aprendizaje por refuerzo escalado en entornos multiagente y una infraestructura asincrona de RL. La model card de Qwen no detalla el numero exacto de tokens de preentrenamiento ni la composicion del dataset. La version de Xylolabs no reentrena el modelo: aplica cuantizacion postentrenamiento con OBS de Hessiano completo en dos pasadas y reconstruccion por bloques, con un mapa de precision por grupos de capas que preserva en 6 bits los embeddings y la cabeza de salida, y en BF16 las RMSNorm.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento y matematicas, heredados del modelo base Qwen3.5.
- Generacion de codigo, con soporte declarado para casos de agentes y programacion.
- Comprension visual: el modelo base incluye codificador de vision y entrenamiento multimodal de fusion temprana. La cuantizacion de Xylolabs solo publica pesos de lenguaje en MLX, por lo que la ruta de vision no esta garantizada en esta variante.
- Soporte multilingue amplio: 201 idiomas y dialectos segun la model card del modelo base.
- Capacidad de agentes y razonamiento multi-paso, segun los benchmarks declarados por Qwen para la familia Qwen3.5.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling para esta variante cuantizada.
- No se documenta modo thinking ni etiquetas think en la informacion disponible para esta variante.

## Casos de uso

- Prototipado local en Mac con memoria unificada limitada: con 0,824 GB de pesos, el modelo cabe en equipos de 8 GB o 16 GB de RAM unificada y permite iterar sobre prompts y flujos conversacionales sin depender de la nube.
- Asistentes conversacionales de larga duracion: la ventana nativa de 262.144 tokens permite mantener historiales extensos o documentos completos en contexto, util para resumen de reuniones o analisis de expedientes.
- Generacion de codigo en entornos de desarrollo locales: el modelo base declara capacidades de codigo y agentes; esta variante permite autocompletado y generacion de fragmentos en un portatil Apple Silicon sin GPU dedicada.
- Educacion y tutoria automatizada: con 201 idiomas declarados, puede desplegarse como tutor multilingue en dispositivos de bajo coste, con respuestas generadas localmente y sin envio de datos a terceros.
- Clasificacion y extraccion de informacion sobre textos largos: la ventana de contexto permite procesar contratos, articulos o transcripciones completas en una sola pasada para tareas de etiquetado y extraccion de entidades.
- Investigacion sobre cuantizacion: el repositorio incluye metricas de divergencia KL y acuerdo top-1 frente al BF16 en tres conjuntos (WikiText-2, chat y held-out), lo que lo convierte en un caso de estudio util para evaluar el impacto de la cuantizacion a 3 bits en modelos hibridos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con MLX, es apto para procesar datos sensibles sin salida a Internet.

## Benchmarks y rendimiento

Datos de fidelidad frente al modelo BF16 publicados por Xylolabs (KL menor es mejor; top-1 mayor es mejor):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 2,000 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| MLX 6-bit | 1,530 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| MLX 4-bit | 1,079 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| MLX 3-bit | 0,824 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta variante cuantizada. Las cifras anteriores miden unicamente la fidelidad respecto al modelo BF16, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 0,9-1,2 GB para los pesos en 3 bits, mas la cache KV. Con contexto de 262.144 tokens la cache KV puede dominar el consumo; para contextos largos se recomienda al menos 16 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA o AMD.
- Cabe en GPUs de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada para contextos cortos; 16 GB o mas para contextos extendidos.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` y API Python). No es compatible con vLLM, TGI, llama.cpp ni Ollama, que esperan formatos distintos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen del chip Apple Silicon concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-3bit | 1,88 mil millones | 262.144 | 3 bits MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 1,88 mil millones | 262.144 | 4 bits MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 1,88 mil millones | 262.144 | 6 bits MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 1,88 mil millones | 262.144 | 8 bits MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |

La comparativa mas directa es con las otras tres cuantizaciones del mismo autor. La variante de 3 bits sacrifica fidelidad (KL de 0,203 frente a 0,044 de la de 4 bits) a cambio de reducir el peso a 0,824 GB. No se dispone de datos de benchmarks de capacidad para comparar con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: el acuerdo top-1 cae al 75,69 % en WikiText-2 y al 69,39 % en el conjunto held-out, frente al 86-88 % de la variante de 4 bits. Para tareas que requieran precision, se recomienda la variante de 4, 6 u 8 bits.
- Solo es ejecutable en Apple Silicon mediante MLX. No hay soporte para CUDA, vLLM, TGI, llama.cpp ni Ollama, lo que limita su uso en servidores Linux con GPU.
- La model card de Xylolabs no documenta el codificador de vision en esta variante; aunque el modelo base es multimodal, la ruta de vision no esta garantizada en los pesos MLX publicados.
- No se detalla la lista concreta de los 201 idiomas soportados ni su calidad relativa; el rendimiento por idioma puede variar.
- Riesgo de alucinacion inherente a los modelos de 2B, agravado por la cuantizacion agresiva. No debe usarse como fuente de verdad sin verificacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base desaconseja explicitamente usos de alta exigencia y lo orienta a prototipado, ajuste fino e investigacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion independiente de la calidad de la cuantizacion.
- No se documenta soporte de tool calling ni de modo thinking para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
