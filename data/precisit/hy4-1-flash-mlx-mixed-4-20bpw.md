# precisit/Hy4.1-flash-MLX-Mixed-4.20bpw

## Resumen

Hy4.1-flash MLX Mixed 4.20bpw es una cuantización mixta de precisión del modelo multimodal tencent/Hy4.1-flash (219.400 millones de parámetros), desarrollada por precisit y publicada en formato MLX para Apple Silicon. El modelo base combina una arquitectura MoE con atención MLA dispersa, 4 hyper-connections en paralelo, ventana de contexto de 1 millón de tokens y tablas Engram almacenables en SSD.

La cuantización aplica asignación de bits guiada por sensibilidad (SegKGB v2.5, análisis de 3 ejes: inglés, código y matemáticas) y alcanza un tamaño efectivo de 4,203 bits por parámetro, con un payload de 107,35 GiB repartido en 22 shards. Las tablas Engram de 4 capas (36,88 GiB) se descargan a NVMe SSD mediante streaming automático, de modo que no consumen RAM de GPU.

Su relevancia radica en que permite ejecutar un checkpoint multimodal de 219B en Macs de 96 GB de memoria unificada con 71,28 GiB de RAM activa, conservando intacta la torre de visión en BF16 y manteniendo un acuerdo Top-1 del 86,8 % frente al modelo BF16 en 16K de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE-MLA con atención dispersa, 4-stream hyper-connections, Engram (SSD-offloaded) y torre de visión ViT |
| Parámetros totales | 219.405.515.525 |
| Parámetros activos | No disponible |
| Longitud de contexto | 1M recomendada en el modelo base; 64K–128K verificados en este cuantizado |
| Tipos de cuantización | Afín mixta (2–8 bits) combinada con MXFP4; mix de 562 módulos del backbone: 8@64 (188), 6@64 (116), 8@32 (96), 4@128 (42), 5@64 (41), 3@128 (24), 4@64 (19), 2@128 (13), 3@64 (9), 4@32 (7), mxfp4@32 (4), 2@64 (3); tablas Engram uniformes 4@32 |
| Idiomas soportados | en, zh y multilingüe |
| Licencia | tencent-hy-license (licencia "other") |
| Formato de pesos | safetensors (MLX), 22 shards, 115.261.214.196 bytes (107,35 GiB) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE-MLA (Mixture of Experts con Multi-head Latent Attention dispersa) de 219,4B parámetros. Incorpora 4 hyper-connections en paralelo por bloque y un mecanismo Engram, descrito en la model card como memoria compatible con SSD y presente en las capas 1, 11, 21 y 31. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La contribución específica de esta versión es la cuantización mixta guiada por sensibilidad (SegKGB v2.5, minimax RDO con tres ejes: inglés, código y matemáticas), que reasigna bits desde expertos enrutados poco activos (2–4 bits) hacia la columna de razonamiento siempre activa (mla_attn, moe_latent_proj y shared_experts a 5–8 bits). Se mantienen sin cuantizar (BF16) embed_tokens y lm_head (708 MiB cada uno), las 36 proyecciones compressed_indexer de atención dispersa, los 41 routers MoE, las 84 matrices hc_pre/hc_post, las normas, los buffers conv1d/lookup de Engram y la torre de visión vit.* completa. Las 4 tablas Engram se cuantizan uniformemente a 4@32 y se transfieren a SSD con streaming automático, con una gather verificada bit-exacta (max_abs_diff = 0.0).

El resultado: 4,203 bits/parámetro efectivos sobre los 219,4B parámetros totales (incluidas escalas, sesgos y tensores BF16) y 3,88 bits/parámetro en memoria sobre los 156.044.899.589 parámetros cargados en RAM (lenguaje y visión), quedando excluidos los 63,36B parámetros de las tablas Engram en SSD.

## Capacidades

- Generación de texto autorregresiva en modo instruct.
- Razonamiento explícito (etiquetas think) con evaluaciones reportadas en GPQA-Diamond, MATH-500 y HumanEval+.
- Generación de código con evaluación cuantitativa: 90,2 % en HumanEval+ dentro de 8 puntos porcentuales de la variante de 128 GB.
- Tool calling y function calling: 12/12 en el esquema de llamada a herramientas.
- Capacidad multimodal imagen-texto-vídeo mediante la torre ViT en BF16, con soporte en mlx-vlm (PR #3061 para multimodal o #3052 para solo texto).
- Contexto largo: recuperación tipo needle a 64K y 128K con resultado PASS; ventana nominal del base de 1M.
- Multilingüe: inglés, chino y otros idiomas, aunque sin cobertura detallada por idioma.
- Streaming de Engram por NVMe SSD sin coste en RAM de GPU.

## Casos de uso

- Análisis de imágenes en local en Mac: la torre ViT en BF16 y el pipeline image-text-to-text permiten describir y razonar sobre imágenes sin enviar datos a la nube.
- Generación y revisión de código en un entorno MLX: con 90,2 % en HumanEval+ y tool calling en estado 12/12, puede integrarse en tareas de edición de código asistida y uso de herramientas desde un Mac.
- Razonamiento matemático de nivel avanzado: 87,5 % en MATH-500 es escalón L4–5 y 80,8 % en GPQA-Diamond, útil para asistencia en problemas de competición o investigación.
- Recuperación de información sobre documentos largos: el modelo soporta needle retrieval hasta 64K/128K, así que puede resumir y responder preguntas sobre ficheros extensos sin fragmentar.
- Atención al cliente con contexto amplio: la ventana de 1M del modelo base y el soporte de tool calling permiten conversaciones multi-turno con historial largo y llamadas a sistemas externos.
- Asistentes de agentes locales multi-paso: tool calling y razonamiento con etiquetas think facilitan bucles de planificación-ejecución en un Mac de 96 GB sin conexión.
- Procesamiento multimodal de vídeo: la modalidad vídeo citada en la model card abre casos de descripción y resumen de vídeo en local (latencia no verificada).
- Servicio de inferencia privado en puesto de trabajo individual: la asignación a SSD de Engram y los 71,28 GiB de RAM activa permiten un despliegue de un solo equipo.

## Benchmarks y rendimiento

Datos reportados por el autor del cuantizado. No hay datos comparativos con modelos externos en la información disponible; las cifras de control corresponden a una cuantización uniforme de 4 bits del mismo autor.

| Métrica | 4.20bpw (este modelo) | Control uniforme 4-bit | Variante 128 GB (4.71bpw) |
|---|---|---|---|
| KLD medio (16K, vs BF16) | 0,2386 | 0,4479 | No disponible (3,04× menor que su control uniforme) |
| KLD P99 (16K) | 4,09 | 7,30 | No disponible (2,85× menor que su control uniforme) |
| Acuerdo Top-1 con BF16 | 86,8 % | 81,5 % | No disponible |
| Tool-call schema | 12/12 | No disponible | No disponible |
| Sondas de visión con pesos reales | 4/4 | No disponible | No disponible |
| GPQA-Diamond | 80,8 % | No disponible | 83,8 % |
| MATH-500 L4–5 | 87,5 % | No disponible | 88,3 % |
| HumanEval+ | 90,2 % | No disponible | 92,7 % |
| Needle retrieval | 64K PASS (128K PASS) | No disponible | No disponible |

## Requisitos de hardware

- RAM activa medida (M5 Max 128 GB, visión cargada): 71,28 GiB al cargar; 72,52 GiB pico a 1K; 74,49 GiB pico a 16K; 83,00 GiB pico a 64K; 94,35 GiB pico a 128K.
- Almacenamiento: 115.261.214.196 bytes (107,35 GiB) en disco en 22 shards; además el motor necesita acceso a NVMe para las tablas Engram (36,88 GiB).
- Mac objetivo: 96 GB de Apple Silicon; requiere aumentar el límite de memoria de GPU por encima del valor por defecto de macOS. En un Mac de 128 GB funciona sin ese ajuste.
- Encaje en GPU de consumo: no está pensado para GPU NVIDIA; es exclusivo de Apple Silicon vía MLX.
- Despliegue: librería mlx, con mlx-vlm en los PR indicados; no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Otras variantes de la colección: 2.88bpw para Mac de 64 GB (52,28 GiB cargados) y 4.71bpw para Mac de 128 GB (84,34 GiB cargados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash MLX Mixed 4.20bpw (este) | 219,4B totales | 1M nominal; 64K–128K verificados | MLX safetensors | tencent-hy-license | Hugging Face, 212 descargas, 1 like |
| Hy4.1-flash MLX Mixed 2.88bpw | 219,4B totales | 1M nominal | MLX safetensors | tencent-hy-license | Hugging Face, colección precisit |
| Hy4.1-flash MLX Mixed 4.71bpw | 219,4B totales | 1M nominal | MLX safetensors | tencent-hy-license | Hugging Face, colección precisit |
| tencent/Hy4.1-flash (base) | 219,4B totales | 1M nominal | Safetensors (BF16) | tencent-hy-license | Hugging Face |

Rendimiento comparado: solo están publicadas las cifras internas indicadas en la sección de benchmarks. No hay comparaciones con modelos de otros fabricantes en la información disponible. Los parámetros activos no están publicados para ninguna de las variantes.

## Limitaciones y advertencias

- El alcance del recuento de parámetros no está verificada.
- No se han publicado datos sobre sesgos del modelo base ni sobre su evaluación por idiomas más allá del listado genérico en/zh/multilingual.
- La cuantización introduce pérdida de calidad frente a BF16 (KLD medio de 0,2386 y P99 de 4,09 en 16K); para producciones sensibles al detalle numérico conviene la variante 4.71bpw.
- La licencia tencent-hy-license no viene detallada en la información proporcionada; hay que revisar el fichero LICENSE antes de uso comercial.
- Aunque el base soporta 1M de contexto, la medición de needle solo llega a 128K y el pico de RAM sube a 94,35 GiB, por encima del límite por defecto de un Mac de 96 GB.
- El despliegue requiere subir el límite de memoria de GPU de macOS en equipos de 96 GB.
- El soporte multimodal depende de los PR de mlx-vlm (#3061 y #3052), que no están en troncal; la model card del autor lo presenta como preliminar.
- El almacenamiento en SSD de las tablas Engram incrementa la latencia si el almacenamiento es lento o se satura.
- El tamaño de repo (115,3 GB) y el requerimiento de espacio NVMe adicional limitan el despliegue a máquinas con gran capacidad de disco.
- No hay latencia ni throughput publicados, así que no es posible garantizar SLA en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Colección MLX de Hy4.1-flash: https://huggingface.co/collections/precisit/hy41-flash-219b-mlx-segkgb
- Variante 64 GB (2.88bpw): https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Variante 128 GB (4.71bpw): https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- Mapa interactivo de bits (TensorLens): https://tensorlens.dev/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Fact sheet PDF: ./assets/hy41-flash-fact-sheet.pdf (relativo al repo en Hugging Face)
- PR multimodal mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3061
- PR solo texto mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
