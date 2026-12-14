# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-T2 es una cuantización de tipo WSQ (tier `T2`) del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de la familia Qwen4 con arquitectura MoE y capacidades multimodales (visión). El modelo lo publica el usuario thelogicalgate y está específicamente optimizado para ejecutarse en Macs con Apple Silicon mediante MLX-Serve, una implementación de inferencia MLX. El problema que resuelve es el de hacer viable un modelo MoE de gran tamaño en hardware de consumo Apple reduciendo el peso en disco hasta 31,5 GB y el uso de RAM activa a unos 19,1-19,5 GiB en contexto de 64K, aproximadamente la mitad de lo que requeriría una cuantización MLX de 8 bits.

La cuantización WSQ-T2 mantiene en alta precisión las capas sensibles (atención densa, GDN, expertos compartidos, `lm_head` y la cabeza MTP de decodificación especulativa en 8-bit g64; visión en BF16 exacto; embeddings, routers y normas en BF16) y comprime los 120 bancos de expertos MoE enrutados a 3,15 bits, con un tronco efectivo de 4,05 bits por peso. Incluye además una tabla n-gram de 4 bits de 12,8 GB mapeada en CPU bajo demanda.

Es relevante ahora porque demuestra que un MoE multimodal con visión y decodificación especulativa nativa puede caber en un Mac de 24-32 GB, aunque a costa de depender de un plugin nativo cerrado (`wsq.dylib`) que no se compila desde fuente y que hay que instalar manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen4_moe`) con visión (ViT Qwen3-VL) y cabeza MTP de decodificación especulativa |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos; recuento no verificado) |
| Longitud de contexto | 64K (medido en la tabla de RAM activa del autor) |
| Tipos de cuantizacion | WSQ-T2: expertos MoE enrutados a 3,15 bits; denso/atención/MTP en 8-bit g64; visión, embeddings, routers y normas en BF16; tabla n-gram en 4-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `mlx`), requiere plugin `wsq.dylib` para decodificar los bancos de expertos WSQ |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B parámetros totales y aproximadamente 3B activos, según la nomenclatura A3B. Incorpora un codificador de visión completo (ViT Qwen3-VL en BF16, 0,89 GB) y una cabeza MTP (Multi-Token Prediction) nativa en 8-bit g64 que permite decodificación especulativa exacta en MLX-Serve. La arquitectura interna se etiqueta como `qwen4_moe` e incluye capas de atención densa, GDN (probablemente una variante de atención lineal o híbrida), expertos compartidos y 120 bancos de expertos enrutados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card del modelo base indica que se trata de una variante de "pensamiento corto" (shorter-thinking) de Qwen4-35B-A3B, lo que sugiere un ajuste orientado a reducir la longitud de las cadenas de razonamiento. La cuantización WSQ es una innovación técnica destacable: combina precisión selectiva por tipo de capa con una tabla n-gram mapeada en CPU y una cabeza MTP cuantizada para no degradar la decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento corto (variante "shorter-thinking" del modelo base).
- Generación de código, verificado en la prueba de humo del autor con generación de Python.
- Comprensión multimodal de imagen y texto: OCR y descripción de imágenes mediante el codificador ViT Qwen3-VL en BF16.
- Recuperación en contexto largo (needle retrieval) verificado a 64K tokens.
- Salida JSON estricta, verificado en la prueba de humo.
- Decodificación especulativa nativa mediante cabeza MTP incluida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para Mac: el modelo puede generar y completar código Python y otros lenguajes directamente en un Mac de 24-32 GB, sin conexión a la nube, gracias a la cuantización WSQ-T2 y a la decodificación especulativa MTP que acelera la generación.
- Procesamiento de documentos con OCR: la inclusión del ViT Qwen3-VL en BF16 permite extraer texto de imágenes y capturas dentro de un pipeline local, con un coste adicional de solo 0,83 GiB de RAM.
- Análisis de repositorios y documentación larga: con 64K de contexto verificado para needle retrieval, el modelo puede resumir o responder preguntas sobre archivos y manuales extensos en una sola pasada.
- Generación de salidas JSON estructuradas para integración en pipelines: la verificación de JSON estricto lo hace adecuado para extracción de datos y automatización de flujos que consumen respuestas parseables.
- Prototipado de aplicaciones multimodales en Apple Silicon: desarrolladores que quieran validar ideas de visión-lenguaje sin GPU dedicada pueden usar MLX-Serve con este pack y desactivar la visión con `--no-vision` si necesitan más margen de RAM.
- Investigación sobre cuantización extrema de MoE: el pack sirve como referencia reproducible para estudiar el impacto de 3,15 bits en expertos enrutados manteniendo capas críticas en 8 bits, con variantes T0, T1 y T2 comparables.
- Despliegue de un asistente de razonamiento corto en estaciones de trabajo Mac: la variante "shorter-thinking" reduce la latencia en tareas donde no se requiere cadena de pensamiento larga, como clasificación o respuestas directas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una verificación de humo (smoke test) cualitativa con 0 errores en generación de código, recuperación en contexto largo, JSON estricto y OCR multimodal, y remite a benchmarks de referencia de 376 ítems en el repositorio del plugin, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- RAM activa estimada en contexto de 64K: aproximadamente 19,1-19,5 GiB para el tronco LM más la caché KV; añadir 0,83 GiB si se carga el codificador de visión.
- La tabla n-gram de 4 bits (12,8 GB) se mapea en CPU bajo demanda y no consume VRAM de GPU salvo que se active `--ple-gpu`.
- Hardware objetivo: Macs con Apple Silicon de 24 GB a 32 GB o más (el autor recomienda esta tier para máxima precisión).
- Cabe en Macs de consumo con 24 GB (por ejemplo, M-series Pro con 24 GB) y en configuraciones de 32 GB o superiores; en Macs de 16 GB se recomienda la tier T0 y `--no-vision`.
- Despliegue: exclusivamente mediante MLX-Serve (versiones v26.12.4 o v26.12.2 en macOS arm64) con el plugin nativo `wsq.dylib` v1.0.3 instalado. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada, más allá de la mención a benchmarks medidos en un Apple M5 Max de 40 GPU y 128 GB en el repositorio del plugin.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | RAM activa @ 64K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-T2 | 35B totales / ~3B activos | 64K | WSQ 3,15-bit MoE / 8-bit denso | ~19,1-19,5 GiB | Apache-2.0 | Hugging Face, requiere plugin cerrado |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T1 | 35B totales / ~3B activos | 64K | WSQ 2,65-bit MoE / 8-bit denso | ~17,4-18,7 GiB | Apache-2.0 | Hugging Face, requiere plugin cerrado |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T0 | 35B totales / ~3B activos | 64K | WSQ 2,15-bit MoE / 8-bit denso | ~15,4 GiB | Apache-2.0 | Hugging Face, requiere plugin cerrado |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia de un binario nativo cerrado: `wsq.dylib` no se compila desde fuente y se ejecuta en proceso con permisos de usuario; el propio autor advierte de instalarlo bajo responsabilidad propia y recomienda verificar su SHA-256, librerías enlazadas e imports antes de usarlo.
- Sin el plugin de la versión exacta de MLX-Serve, el modelo no puede decodificar los bancos de expertos WSQ y no carga.
- Compatibilidad limitada a macOS arm64 y a versiones concretas de MLX-Serve (v26.12.4 o v26.12.2), lo que restringe su uso en Linux, Windows o GPUs NVIDIA.
- La cuantización a 3,15 bits en los expertos enrutados puede degradar la calidad frente al modelo base en BF16; no se han publicado métricas que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera de los idiomas del modelo base.
- El recuento de parámetros (35B totales, ~3B activos) procede del nombre del modelo y no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar por separado las condiciones del binario `wsq.dylib`, que no forma parte del repositorio del modelo.
- El tamaño en disco de 31,5 GB incluye una tabla n-gram de 12,8 GB que debe estar accesible en disco aunque se mapee en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante T1: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1
- Variante T0: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin WSQ para MLX-Serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del plugin para MLX-Serve v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release del plugin para MLX-Serve v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Análisis VirusTotal del plugin v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
