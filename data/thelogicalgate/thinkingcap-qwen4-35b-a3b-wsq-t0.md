# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-T0 es una cuantización del modelo multimodal bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con razonamiento abreviado (shorter-thinking) desarrollada por Bottlecap AI. El pack lo publica el usuario thelogicalgate y está específicamente optimizado para ejecutarse en Macs con Apple Silicon mediante MLX-Serve, empleando un esquema de cuantización propietario denominado WSQ (Weighted Sparse Quantization) en su nivel T0.

El modelo base es un transformer MoE (mixture of experts) con 35B parámetros totales y 3B activos por token, e incorpora una torre de visión basada en Qwen3-VL ViT en BF16, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text). La cuantización T0 reduce la precisión de los 120 bancos de expertos enrutados a 2,15 bits, mantiene las capas densas (atención, GDN, shared experts, lm_head, cabezas MTP) en 8 bits g64 y conserva embeddings, routers, norms y el encoder de visión en BF16 exacto. El resultado es un trunk efectivo de 3,13 bits por peso y un tamaño en disco de 27,4 GB.

La relevancia de este pack radica en que permite ejecutar un modelo MoE multimodal de 35B en Macs de 16-24 GB de RAM unificada, algo imposible con cuantizaciones convencionales de 4 u 8 bits. Incluye además una cabeza MTP (multi-token prediction) nativa en 8 bits para decodificación especulativa exacta, y una tabla n-gram de 4 bits mapeada en CPU bajo demanda. Requiere, sin embargo, un plugin nativo cerrado (`wsq.dylib`) que debe instalarse manualmente en MLX-Serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder Qwen3-VL ViT |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo base; recuento no verificado) |
| Longitud de contexto | 64K (referenciado en las mediciones de RAM activa) |
| Tipos de cuantizacion | WSQ-T0: 2,15 bits en expertos MoE enrutados, 8 bits g64 en capas densas, BF16 en visión/embeddings/routers/norms, 4 bits g32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, organizado en 120 bancos de expertos enrutados. Incorpora capas de atención densa, módulos GDN (gated delta network), expertos compartidos y una cabeza MTP (multi-token prediction) nativa que permite decodificación especulativa. La torre de visión es un Qwen3-VL ViT completo en BF16, lo que habilita el procesamiento de imágenes junto con texto. El modelo base ThinkingCap es una variante de Qwen4-35B-A3B con razonamiento abreviado ("shorter-thinking"), orientada a reducir la longitud de las cadenas de pensamiento.

La cuantización WSQ-T0 aplicada por thelogicalgate mantiene las capas sensibles en alta precisión (atención densa, GDN, expertos compartidos, lm_head y cabeza MTP en 8 bits g64; visión, embeddings, routers y norms en BF16 exacto) y comprime únicamente los 120 bancos de expertos enrutados a 2,15 bits. Además incluye una tabla n-gram de 4 bits g32 (12,8 GB) mapeada en CPU bajo demanda, que no consume VRAM de GPU salvo que se active la opción PLE en GPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento abreviado (variante shorter-thinking del modelo base).
- Generación de código, verificado en la model card con generación de código Python.
- Recuperación en contexto largo (needle retrieval) verificado a 64K de contexto.
- Salida JSON estricta verificada.
- Procesamiento multimodal imagen-texto: OCR de imágenes verificado con el encoder de visión BF16.
- Decodificación especulativa exacta mediante la cabeza MTP nativa en 8 bits.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking del modelo base lo sugiere.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en local sobre Mac: el modelo ha sido verificado generando código Python en MLX-Serve con el plugin WSQ; adecuado para desarrolladores que quieren un asistente de código sin depender de la nube en equipos de 16-24 GB.
- Procesamiento de documentos con OCR: la torre de visión BF16 permite extraer texto de imágenes y capturas; útil para digitalizar facturas, tickets o documentos escaneados en flujos locales.
- Recuperación en contexto largo: con 64K de contexto verificado en needle retrieval, sirve para resumir o consultar contratos, informes o bases de código extensas.
- Extracción de datos estructurados: la salida JSON estricta verificada lo hace apto para pipelines que necesitan respuestas parseables (por ejemplo, convertir texto libre en registros JSON).
- Asistente de razonamiento con thinking abreviado: la variante shorter-thinking reduce la latencia de las cadenas de pensamiento, útil en aplicaciones interactivas donde el tiempo de respuesta importa.
- Prototipado de agentes multimodales en Apple Silicon: al combinar visión, contexto largo y tool calling potencial, permite experimentar con agentes que leen pantallas o imágenes en un Mac de 24 GB.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local vía MLX-Serve, los datos no salen del equipo, lo que encaja en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este pack concreto. La model card remite a los benchmarks de referencia de 376 ítems de WSQ sobre la arquitectura qwen4_moe en el repositorio del plugin, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- RAM activa estimada a 64K de contexto: ~15,4 GiB para el LM más la caché KV, más 0,83 GiB si se activa la visión (total ~16,2 GiB).
- Tamaño en disco: 27,4 GB (13,7 GB trunk LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram 4 bits).
- La tabla n-gram (11,9 GiB) se mapea en CPU bajo demanda y no consume VRAM de GPU salvo que se active PLE en GPU.
- Hardware objetivo: Macs con Apple Silicon de 16 GB a 24 GB de RAM unificada. En Macs de 16 GB se recomienda pasar `--no-vision` para liberar 0,83 GiB.
- No está pensado para GPU NVIDIA (A100, H100, RTX 4090); el formato es MLX y requiere Apple Silicon.
- Despliegue: exclusivamente mediante MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo `wsq.dylib` instalado. Sin el plugin, MLX-Serve no puede decodificar los bancos de expertos WSQ.
- Latencia y throughput: no disponibles en la información proporcionada (la model card remite a benchmarks medidos en Apple M5 Max 40 GPU / 128 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | RAM activa @64K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-T0 | 35B totales / 3B activos | 64K | WSQ 2,15 bits MoE / 8 bits denso | ~15,4 GiB | Apache-2.0 | Hugging Face (requiere plugin) |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T1 | 35B totales / 3B activos | 64K | WSQ 2,65 bits MoE / 8 bits denso | ~17,4-18,7 GiB | Apache-2.0 | Hugging Face (requiere plugin) |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T2 | 35B totales / 3B activos | 64K | WSQ 3,15 bits MoE / 8 bits denso | ~19,1-19,5 GiB | Apache-2.0 | Hugging Face (requiere plugin) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 (visión) + MTP 8 bits | no disponible | Apache-2.0 | Hugging Face |

Las tres variantes WSQ comparten arquitectura y licencia; difieren únicamente en la precisión de los expertos MoE y, por tanto, en huella de RAM y fidelidad. T0 es la de menor huella y mayor compresión; T2 la de mayor precisión. No se dispone de datos de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Requiere un plugin nativo cerrado (`wsq.dylib`) distribuido como binario precompilado, no construido desde fuente. El propio autor advierte de instalarlo bajo responsabilidad del usuario y recomienda verificar el SHA-256, las librerías enlazadas (`otool -L`) y los símbolos importados (`nm -u`) antes de habilitarlo.
- Sin el plugin correspondiente a la versión exacta de MLX-Serve (v26.12.4 o v26.12.2), el modelo no se puede decodificar.
- Exclusivo para Apple Silicon; no es desplegable en GPU NVIDIA ni en otros entornos MLX sin el plugin.
- La cuantización a 2,15 bits en los expertos MoE puede degradar la calidad respecto al modelo base en BF16; no se han publicado métricas de degradación en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para este pack.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe.
- En Macs de 16 GB es necesario desactivar la visión (`--no-vision`) para evitar presión de memoria.
- El recuento de parámetros (35B/3B) procede del nombre del modelo base y no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del plugin cerrado puede condicionar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante T1: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1
- Variante T2: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin WSQ para MLX-Serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4 del plugin: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.1-mlx-serve-26.12.4
- Release v26.12.2 del plugin: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
