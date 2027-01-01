# precisit/Hy4.1-flash-MLX-Mixed-2.88bpw

## Resumen

Hy4.1-flash-MLX-Mixed-2.88bpw es una cuantización mixta de precisión sub-3 bits del modelo tencent/Hy4.1-flash (219.400 millones de parámetros, arquitectura MoE con atención multi-head latente y contexto de 1M de tokens), publicada por el usuario precisit en formato MLX para Apple Silicon. La cuantización emplea una asignación de bits guiada por sensibilidad (SegKGB v2.5) que combina capas en 6, 5, 8, 4, 3 y 2 bits según su impacto en la divergencia KL, además de tablas de Engram descargadas a SSD NVMe y el tower de visión mantenido en BF16 sin cuantizar.

El resultado es un checkpoint de 73,59 GiB en disco que ocupa 52,28 GiB de RAM activa en Metal, diseñado para Macs de 64 GB de memoria unificada. El modelo conserva capacidades multimodales (texto, imagen y vídeo), razonamiento, tool calling y contexto largo, con resultados verificados de 74,2% en GPQA-Diamond, 85,8% en MATH-500 L4-5 y 88,4% en HumanEval+.

Su relevancia actual reside en que permite ejecutar un modelo MoE multimodal de 219B en hardware de consumo con memoria unificada, mediante cuantización sensible a la sensibilidad y offloading selectivo a SSD, algo que las cuantizaciones uniformes de 2-3 bits no logran sin degradar severamente la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-MLA (mixture of experts con multi-head latent attention), 4-stream hyper-connections, Engram memory; vision tower ViT |
| Parametros totales | 219.405.515.525 (219,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (contexto nativo del modelo base; 16K verificados con Needle PASS en 64 GB) |
| Tipos de cuantizacion | Mixta: affine 2/3/4/5/6/8 bits con grupos de 32/64/128 y MXFP4; tablas Engram en 2@32; capas críticas en BF16 |
| Idiomas soportados | en, zh, multilingual (según la model card) |
| Licencia | tencent-hy-license (otras condiciones) |
| Formato de pesos | safetensors (MLX), 18 shards, 79.019.986.036 bytes |
| Bits efectivos | 2,881 bpw sobre todos los parámetros; 2,83 bpw en memoria (excluye Engram en SSD) |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 79,0 GB |
| Fecha de creacion / actualizacion | 2026-12-25 / 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE con atención multi-head latente (MLA), 4-stream hyper-connections y memoria Engram diseñada para almacenamiento en SSD. La cuantización conserva en BF16 `embed_tokens` (708 MiB), `lm_head` (708 MiB), las 36 proyecciones `compressed_indexer` de atención dispersa, los 41 routers de MoE, las 84 matrices de hyper-connection, las normas, los buffers conv1d/lookup de Engram y el tower de visión `vit.*` completo.

La asignación de bits se realizó con SegKGB v2.5 sobre calibración de segundo orden KL-Fisher en BF16 completo, con optimización minimax RDO en tres ejes (inglés, código y matemáticas) y sin umbrales manuales. La mezcla sobre 562 módulos del backbone es: 160 en 6@64, 91 en 5@64, 68 en 8@64, 62 en 2@128, 43 en 3@128, 42 en 4@128, 27 en 8@32, 25 en 4@64, 14 en 3@64, 11 en 2@64, 8 en mxfp4@32, 8 en 4@32, 2 en 3@32 y 1 en 2@32. Las cuatro tablas de Engram (capas 1, 11, 21 y 31) se cuantizan de forma uniforme a 2@32, ocupan 22,13 GiB en SSD NVMe y se transmiten automáticamente con 0 GiB de RAM de GPU; el gather se verificó bit-exacto (`max_abs_diff = 0.0`).

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo instruct.
- Comprensión multimodal de imagen y vídeo (image-text-to-text) mediante el tower ViT en BF16.
- Tool calling y function calling: 12/12 en pruebas de esquema de tool-call.
- Razonamiento multi-paso y uso como agente.
- Contexto largo de hasta 1M de tokens (16K verificados con Needle retrieval PASS en 64 GB).
- Capacidades bilingües inglés y chino, con etiqueta multilingual.
- Razonamiento matemático y generación de código.
- Memoria Engram con streaming automático desde SSD NVMe.

## Casos de uso

- Asistente de programación local en Mac: el modelo genera código con 88,4% en HumanEval+ y soporta tool calling, por lo que puede integrarse en flujos de edición y ejecución de código en local sin enviar datos a la nube.
- Analista de documentos largos: con hasta 1M de tokens de contexto, permite resumir, consultar y razonar sobre manuales, contratos o bases de código completas en una sola ventana.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con imágenes adjuntas (capturas, fotos de productos) gracias al pipeline image-text-to-text y al contexto extenso.
- Revisión de vídeo e imagen en local: el tower ViT sin cuantizar permite describir y responder preguntas sobre fotogramas o vídeo, útil en archivado y etiquetado de medios.
- Razonamiento matemático y técnico: con 85,8% en MATH-500 L4-5 y 74,2% en GPQA-Diamond, es adecuado para tutoría y resolución de problemas de nivel avanzado en local.
- Agentes automatizados con herramientas: los 12/12 en tool-call schema permiten orquestar llamadas a APIs, búsqueda y ejecución de acciones en flujos multi-paso.
- Prototipado de investigación en Apple Silicon: permite experimentar con un MoE multimodal de 219B en un Mac de 64 GB, algo imposible con cuantizaciones uniformes de 4 bits.

## Benchmarks y rendimiento

Resultados verificados en un Apple M5 Pro de 64 GB (límite de memoria de GPU elevado a 56 GiB):

| Benchmark | Resultado |
|---|---|
| GPQA-Diamond | 74,2% |
| MATH-500 L4-5 | 85,8% |
| HumanEval+ | 88,4% |
| Tool-Call Schema | 12/12 |
| Needle retrieval 16K | PASS |
| Vision probes (pesos reales) | 4/4 PASS |
| Throughput 1K | 447 tok/s prompt / 24,5 tok/s generación |
| Memoria pico 1K | 53,52 GiB, 0 swapouts |
| Memoria pico 16K | 54,23 GiB, con algo de swapping |
| Mean KLD (vs BF16) | 0,5803 |
| P99 / P99.9 KL | 6,82 / 15,59 |

Comparación con las otras cuantizaciones de la colección: la versión 4.20bpw obtiene mean KLD 0,4479 (1,88× menor) con 71,28 GiB cargados; la 4.71bpw obtiene 83,8% en GPQA-Diamond, 88,3% en MATH-500 L4-5 y 92,7% en HumanEval+. La versión 2.88bpw tiene mayor KLD medio que la uniforme de 4 bits (0,5803 vs 0,4479) pero colas P99/P99.9 ligeramente menores (6,82/15,59 vs 7,30/17,71).

## Requisitos de hardware

- RAM activa en Metal: 52,28 GiB al cargar con visión (51,41 GiB solo texto); 53,52 GiB pico a 1K; 54,23 GiB pico a 16K.
- Almacenamiento: 73,59 GiB en disco, de los cuales 22,13 GiB son tablas Engram en SSD NVMe que se transmiten automáticamente.
- Hardware verificado: Apple M5 Pro de 64 GB con límite de memoria de GPU elevado a 56 GiB.
- Cabe en Macs de 64 GB de memoria unificada; no está pensado para GPUs NVIDIA ni para Macs de 32 GB.
- Requiere Apple Silicon (MLX) y elevar el límite de memoria cableada de la GPU por encima del valor por defecto de macOS.
- Despliegue mediante la librería MLX y mlx-vlm; el soporte multimodal depende de los PRs Neywa-Labs/mlx-vlm#3061 (multimodal) y #3052 (solo texto).
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato MLX.
- Rendimiento medido: 447 tok/s de prompt y 24,5 tok/s de generación a 1K; latencia a 16K no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA-Diamond | MATH-500 L4-5 | HumanEval+ | RAM cargada | Licencia |
|---|---|---|---|---|---|---|---|
| Hy4.1-flash MLX Mixed 2.88bpw (este) | 219,4B MoE | 1M | 74,2% | 85,8% | 88,4% | 52,28 GiB | tencent-hy-license |
| Hy4.1-flash MLX Mixed 4.20bpw | 219,4B MoE | 1M | no disponible | no disponible | no disponible | 71,28 GiB | tencent-hy-license |
| Hy4.1-flash MLX Mixed 4.71bpw | 219,4B MoE | 1M | 83,8% | 88,3% | 92,7% | 84,34 GiB | tencent-hy-license |
| tencent/Hy4.1-flash (BF16) | 219,4B MoE | 1M | no disponible | no disponible | no disponible | no disponible (tamano completo >400 GiB) | tencent-hy-license |

La comparativa con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,88 bpw media incrementa el KLD medio un 1,30× respecto a la cuantización uniforme de 4 bits (0,5803 vs 0,4479), con posible degradación en tareas sensibles.
- A 16K de contexto se observa swapping en Macs de 64 GB; el rendimiento a contextos cercanos a 1M no está verificado en este hardware.
- Requiere elevar el límite de memoria de GPU de macOS; con el valor por defecto no carga.
- El soporte multimodal depende de PRs de terceros (mlx-vlm#3061, #3052), lo que introduce riesgo de mantenimiento y compatibilidad.
- La licencia tencent-hy-license puede imponer restricciones de uso comercial; debe revisarse el archivo LICENSE antes de un despliegue en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgos en la información disponible.
- La información del modelo solo declara inglés, chino y multilingüe; no hay evaluación cuantitativa de calidad en otros idiomas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Colección Hy4.1-flash MLX: https://huggingface.co/collections/precisit/hy41-flash-219b-mlx-segkgb
- Cuantización 4.20bpw: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Cuantización 4.71bpw: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- Mapa de bits interactivo (TensorLens): https://tensorlens.dev/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- PR multimodal mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3061
- PR solo texto mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
