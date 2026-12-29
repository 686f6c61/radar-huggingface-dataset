# rbourgeat/Muse-Glimmer-1.5-30B-oQ8e

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de unos 29.600 millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Integra un codificador de percepción ViT-G/14 de unos 1.800 millones de parámetros que le permite aceptar entradas multimodales de texto, imagen y vídeo, generando siempre texto como salida. Está orientado a flujos de trabajo agénticos y de programación, con una ventana de contexto superior a 1 millón de tokens.

La ficha que nos ocupa, `rbourgeat/Muse-Glimmer-1.5-30B-oQ8e`, es una cuantización de posentrenamiento en formato MLX affine de 8 bits generada con oMLX 0.8.10.dev1 (calibración imatrix oQe), a partir de los pesos BF16 oficiales. Ocupa 33,4 GB repartidos en 7 shards de safetensors, con un ancho de bits efectivo de 8,98 bpw y `group_size: 64`. Los embeddings, la `lm_head` y el codificador de visión permanecen en bfloat16 sin cuantizar.

Su relevancia radica en combinar contexto de 1M+, multimodalidad nativa y arquitectura optimizada para inferencia local (patrón de atención local/global con ventana deslizante de 2048 y GQA 16:1), todo con licencia permisiva y compatibilidad con motores de ejecución local como oMLX, mlx-lm y mlx-vlm. Es especialmente interesante para desarrolladores que trabajan en Apple Silicon o entornos con memoria unificada y necesitan ejecutar un modelo de 30B sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye codificador de vision; este repo, al estar cuantizado, no se infiere de sus pesos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | Este repo: MLX affine 8-bit, oQ8e (imatrix), group_size 64, 8,98 bpw efectivos. Pesos no cuantizados: bfloat16 (embeddings, lm_head, codificador de vision). Esquemas oficiales del modelo base: NVFP4 e INT4w/INT8a |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine, 7 shards, 33,4 GB) |

Detalles adicionales de arquitectura del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Atencion con compuerta | Si |
| Cabezas de atencion (Q/KV) | 32 / 2 (GQA ratio 16:1) |
| Dimension de cabeza | 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Codificador de percepcion | ViT-G/14, ~1,8B, 50 capas, ancho 1536, patch 14 |
| Vocabulario | 202.048 (200.000 BPE + 2.048 tokens especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video. Salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0. Es un transformer causal denso de 52 capas con dimension oculta 6656, FFN SwiGLU (intermedio 19.968) y un patrón de atención híbrido que alterna tres capas locales con una global. Las capas locales usan ventana deslizante de 2048 tokens y RoPE con theta 500.000; la atención emplea compuertas y GQA 16:1 (32 cabezas Q frente a 2 KV). El codificador de percepción es un ViT-G/14 de 50 capas y unos 1,8B de parámetros que procesa imágenes y vídeo, con hasta 4096 tokens visuales por imagen.

Según la model card oficial, los datos de entrenamiento son contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curado con redes de proveedores externas y personal de Meta. No se especifica el número de tokens ni la composición detallada del dataset, ni si hubo RLHF o DPO. Sí se menciona el uso de *distillation* consciente de cuantización (QAD) para generar esquemas cuantizados NVFP4 e INT4w/INT8a, y de borradores DFlash-2 para decodificación especulativa. La cuantización oQ8e de este repo es una PTQ estándar posterior, calibrada con 128 muestras de secuencia 512 del dataset `oqe_code_multilingual`, sin MTP propio: para especulación hay que emparejarla con un drafter DFlash-2 externo.

## Capacidades

- Generación de texto con razonamiento en cadena y resolución de problemas, con trazas de razonamiento más cortas que en la generación anterior.
- Programación y tareas de ingeniería de software multi-paso.
- Uso de herramientas (*tool calling* / *function calling*) con secuencias de llamada más concisas, orientado a agentes.
- Comprensión multimodal de imagen y vídeo como entrada.
- Manejo de contexto largo (1M+ tokens) para tareas de código y flujos agénticos extensos.
- Flujos agénticos multi-paso con ciclos de razonamiento y acción.
- Multilingüismo: no disponible en la información proporcionada.
- Modo de pensamiento (*thinking*): no disponible explícitamente, aunque la model card menciona "trazas de razonamiento"; no se detalla si existe un interruptor dedicado.

## Casos de uso

- **Asistentes de programación en IDE local**: la ventana de 1M+ tokens permite cargar repositorios y ficheros grandes manteniendo el contexto de conversación, y el énfasis del modelo en tareas de código lo hace adecuado para autocompletado y refactorización con contexto de proyecto completo.
- **Agentes autónomos con tool calling**: el modelo reduce las trazas y secuencias de llamada de herramientas, lo que abarata ciclos agénticos repetidos; útil para orquestar APIs, ejecutar comandos y encadenar acciones sobre sistemas reales.
- **Análisis de imágenes y vídeo con salida de texto**: el codificador ViT-G/14 permite transcribir describir o extraer información estructurada de capturas y fotogramas, integrable en pipelines de procesamiento documental o monitorización.
- **Atención al cliente multi-turno**: la ventana amplia sostiene conversaciones largas con historial extenso sin truncar, y la generación de texto precisa encaja con respuestas de soporte técnico.
- **Asistencia de investigación sobre contexto largo**: resumir papers, transcripciones o documentación extensa que exceden decenas de miles de tokens, manteniendo coherencia entre secciones gracias a la codificación RoPE de alta theta y al patrón híbrido de atención.
- **Despliegue en Apple Silicon para prototipado**: la versión MLX 8-bit cabe en memoria unificada de equipos con 64 GB o más, permitiendo iteración local sin GPU dedicada; adecuada para desarrolladores que quieran validar un modelo de 30B antes de pasar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/memoria estimada para esta cuantización**: ~33,4 GB de pesos en disco (7 shards safetensors) más overhead de ejecución y KV cache; con contexto largo la KV cache crece de forma sustancial, por lo que conviene planificar memoria adicional.
- **GPU recomendadas**: el repo está en formato MLX, por lo que el objetivo natural es Apple Silicon con memoria unificada (M2/M3/M4/M5 Max o Ultra); en GPUs NVIDIA/AMD este repo concreto no se carga sin conversión.
- **¿Cabe en GPU consumer?**: en Apple Silicon, sí en configuraciones de 64 GB o superiores; en GPUs de consumo con 24 GB no cabe en esta precisión.
- **Opciones de despliegue**: oMLX, mlx-lm y mlx-vlm (compatibles con el formato MLX affine). Para NVIDIA, el modelo base ofrece versiones NVFP4 (Blackwell) e INT4w/INT8a para otra infraestructura.
- **Decodificación especulativa**: la cuantización no incluye MTP; se recomienda emparejar con el drafter `kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (BF16 oficial) | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 | Hugging Face (Meta) |
| Muse Glimmer 1.5 30B oQ8e (este repo) | ~29,6B (cuantizado 8-bit) | 1M+ | texto, imagen, video | Apache 2.0 | Hugging Face (rbourgeat, MLX) |
| Muse Glimmer 1.5 30B NVFP4 | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 | Esquema oficial, GPUs Blackwell |
| Muse Glimmer 1.5 30B INT4w/INT8a | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 | Esquema oficial, hardware INT8 |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización PTQ y no un esquema QAD oficial, caben diferencias de calidad en casos límite frente al modelo BF16; el propio autor lo advierte.
- La bearings de sesgos no se detallan; como modelo entrenado con datos de productos y terceros, puede reflejar sesgos de esas fuentes.
- Riesgo de alucinación inherente a los modelos causales de 30B, agravado en tareas de razonamiento largo sin verificación externa.
- Idiomas soportados no disponibles: no se garantiza un rendimiento multilingüe concreto fuera de lo que indique la versión base.
- El modelo es de diciembre de 2026 con corte de conocimiento de 2026-02-28; puede desconocer eventos posteriores.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los borradores DFlash-2 (no especificadas en la información proporcionada).
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria: la calidad de la cuantización no está contrastada.
- El recuento de parámetros del repo está marcado como no verificado por la plataforma; el tamaño de 33,4 GB debe tratarse como dato de disco, no como parámetros.
- La decodificación especulativa requiere un drafter externo (DFlash-2); sin él, la latencia será mayor de lo anunciado para el modelo base.
- El tamaño de ~33 GB restringe el despliegue a equipos con memoria unificada alta o GPUs de 40 GB+ con conversión previa de formato.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/rbourgeat/Muse-Glimmer-1.5-30B-oQ8e
- Repositorio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
- Informe de calibración imatrix: `oq_imatrix_report.json` dentro del repo de cuantización
- Drafter DFlash-2 recomendado: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit
- Artículo de referencia sobre el codificador de percepción: https://arxiv.org/abs/2504.13181
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
