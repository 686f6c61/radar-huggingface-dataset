# precisit/Hy4.1-flash-MLX-Mixed-4.20bpw

## Resumen

Hy4.1-flash MLX Mixed 4.20bpw es una cuantización de precisión mixta, orientada a Apple Silicon, del modelo multimodal tencent/Hy4.1-flash (revisión `0db369642c550cab91645d0c4a6bc1739da2ac0c`). El modelo base es un MoE multimodal con arquitectura híbrida que combina atención dispersa (MLA), hyper-connections de 4 flujos, ventana de contexto de hasta 1M tokens y tablas de memoria Engram pensadas para almacenamiento en SSD. La cuantización la publica el usuario precisit en Hugging Face y redistribuye el checkpoint completo de 219.405.515.525 parámetros en 22 shards.

El objetivo declarado es encajar el checkpoint completo en Macs de 96 GB de memoria unificada sin sacrificar fidelidad frente a una cuantización uniforme de 4 bits. Para ello aplica una asignación de bits guiada por sensibilidad (SegKGB v2.5) que concentra 5-8 bits en la "columna vertebral" de razonamiento siempre activa y baja a 2-4 bits los expertos enrutados en frío, mientras mantiene las cuatro tablas Engram fuera de la GPU en formato `4@32` (36,88 GiB en NVMe) y deja sin cuantizar (BF16) la torre de visión `vit.*`, `embed_tokens`, `lm_head`, routers y matrices de hyper-connections.

Es relevante ahora porque demuestra una técnica práctica de cuantización híbrida con descarga explícita de memoria a SSD para modelos de más de 200B parámetros, permitiendo inferencia multimodal de contexto largo (hasta 128K verificados) en hardware de consumo Apple, algo que con cuantización uniforme de 4 bits no cabe con margen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atención dispersa (MLA), 36 capas con `compressed_indexer`, 4-stream hyper-connections y tablas Engram con offload a SSD; torre de visión ViT en BF16 |
| Parametros totales | 219.405.515.525 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (hasta 128K verificados en pruebas de Needle) |
| Tipos de cuantizacion | Precisión mixta afín + MXFP4: `8@64`, `6@64`, `8@32`, `4@128`, `5@64`, `3@128`, `4@64`, `2@128`, `3@64`, `4@32`, `mxfp4@32`, `2@64`; Engram uniforme `4@32`; BF16 sin cuantizar en `embed_tokens`, `lm_head`, routers, `hc_pre`/`hc_post`, normas y `vit.*`; media efectiva de 4,203 bits/parámetro |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | tencent-hy-license (licencia `other`) |
| Formato de pesos | safetensors, librería MLX (`mlx-vlm`), 22 shards |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE de 219,4B parámetros con 36 capas de atención dispersa (MLA), índices comprimidos (`compressed_indexer`), 41 routers de expertos, hyper-connections de 4 flujos (`hc_pre`/`hc_post`) y una memoria Engram con convoluciones 1D y búsquedas que puede almacenarse en SSD. Incluye además una torre de visión ViT separada del cuerpo de lenguaje, lo que convierte el modelo en multimodal (texto, imagen y vídeo). La cuantización de precisit no modifica la arquitectura: reparte bit-width por módulo según una puntuación de sensibilidad calculada a partir del modelo original completo en BF16 (método SegKGB v2.5 con optimización minimax RDO en tres ejes: inglés, código y matemáticas).

Los datos de entrenamiento del modelo base no se detallan en la información disponible: se desconoce el número de tokens, la composición del dataset y si hubo RLHF o DPO. En la model card de la cuantización no se describe ningún entrenamiento adicional posterior al cuantizado. El proceso aplicado es puramente de compresión: cuantización afín y MXFP4 con escalas y sesgos incluidos en el recuento efectivo de bits. Se reporta que las tablas Engram se descargan a SSD con gather verificado bit-exacto (`max_abs_diff = 0.0`) y que 562 módulos del backbone reciben niveles de cuantización distintos, con la columna vertebral de razonamiento (`mla_attn`, `moe_latent_proj`, `shared_experts`, 3,22 GiB) fijada en 5-8 bits.

## Capacidades

- Generación de texto en inglés y chino dentro de un marco multilingüe.
- Razonamiento de varios pasos con modo de razonamiento (etiquetas think) según las etiquetas del modelo.
- Llamada a herramientas y function calling con esquema validado (12/12 esquemas correctos en las pruebas reportadas por el autor de la cuantización).
- Capacidad multimodal: texto + imagen + vídeo mediante la torre de visión `vit.*` sin cuantizar, con soporte en `mlx-vlm` (rama `feat/hy-v4-flash-vision`).
- Contexto largo de hasta 1M tokens, con pruebas de Needle retrieval superadas a 64K y 128K.
- Generación de código y matemáticas (la asignación de bits incluye optimización específica para estos dominios).

## Casos de uso

- Razonamiento local en Mac de 96 GB: el modelo completo cabe en 71,28 GiB de RAM activa al cargar, lo que permite ejecutar razonamiento multimodal sin depender de la nube en un único equipo de escritorio. Adecuado para equipos de investigación que necesitan privacidad de datos.
- Análisis de documentos largos e imágenes: con ventana de hasta 1M tokens y pruebas superadas a 128K, se puede pasar un informe extenso junto con capturas o figuras y preguntar por detalles concretos sin fragmentar en trozos.
- Agentes con tool calling: el modelo valida schemas de función (12/12) y puede usarse como backend de un agente multi-paso en un pipeline local, sin coste de API y con control total de los pesos.
- Generación de código asistida en entornos aislados: la cuantización da más bits a módulos de razonamiento y está optimizada para el dominio de código, por lo que es adecuada como copiloto local en equipos sin conexión.
- Investigación sobre cuantización: este checkpoint sirve como caso de estudio reproducible de precisión mixta guiada por sensibilidad y de offload de memoria Engram a SSD, útil para quien estudie técnicas de compresión de MoEs grandes.
- Procesamiento de vídeo o flujos de imágenes continuos: la torre ViT BF16 intacta preserva la calidad de percepción visual, útil para transcripción y descripción de clips en un flujo por lotes.
- Evaluación de modelos en contexto largo: permite reproducir pruebas de Needle a 64K y 128K en hardware de consumo, útil para comparar cuantizaciones sin infraestructura de datacenter.

## Benchmarks y rendimiento

Resultados reportados por el autor de la cuantización frente a una cuantización uniforme de 4 bits del mismo modelo base:

| Metrica | 4.20bpw (este modelo) | Uniforme 4-bit | Mejora |
|---|---|---|---|
| Divergencia KL a 16K (BF16 completo) | 0,23864 | 0,44790 | 1,88x menor |
| KL mediana | 0,01408 | 0,04082 | 2,90x menor |
| Concordancia Top-1 con BF16 | 86,75% | 81,46% | +5,29 pp |
| Tool-call schema | 12/12 | no disponible | - |
| Pruebas de visión con pesos reales | 4/4 | no disponible | - |
| Needle retrieval 64K | PASS | no disponible | - |
| Needle retrieval 128K | PASS | no disponible | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este checkpoint. La model card menciona cifras de la variante de 128 GB (4,71bpw) como 75,8% en GPQA-Diamond y 86,7% en MATH-500 L4-5, pero no corresponden a esta cuantización.

## Requisitos de hardware

- Equipo objetivo: Apple Silicon Mac con 96 GB de memoria unificada. En disco, el payload completo ocupa 107,35 GiB (115.261.214.196 bytes en 22 shards).
- RAM activa reportada: 71,28 GiB al cargar con visión BF16; pico de 72,52 GiB a 1K, 74,49 GiB a 16K, 83,00 GiB a 64K y 94,35 GiB a 128K.
- Offload a SSD: las cuatro tablas Engram (36,88 GiB) residen en NVMe y no ocupan GPU; se recomienda SSD rápido para no penalizar la latencia de gather.
- GPU de consumo: el tamaño descarta GPUs convencionales (RTX 4090 de 24 GB) sin sharding en varios nodos. La opción consumer soportada es Apple Silicon por encima de ~80 GB de memoria unificada.
- Despliegue: requiere `mlx-vlm` con soporte `hy_v4_flash` (probado con `mlx 0.33.0` y `transformers 5.27.1`). Multimodal mediante la PR `Neywa-Labs/mlx-vlm#3061` y solo texto con `Neywa-Labs/mlx-vlm#3052`. No hay soporte reportado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamaño en disco | RAM activa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-flash MLX 4.20bpw (este) | 219,4B | 1M | 107,35 GiB | 71,28 GiB | tencent-hy-license | Hugging Face, MLX |
| Hy4.1-flash MLX 2.88bpw (64 GB Mac) | 219,4B | 1M | 73,59 GiB | 52,28 GiB | tencent-hy-license | Hugging Face, MLX |
| Hy4.1-flash MLX 4.71bpw (128 GB Mac) | 219,4B | 1M | 120,41 GiB | 83,47 GiB | tencent-hy-license | Hugging Face, MLX |
| tencent/Hy4.1-flash (BF16) | 219,4B | 1M | no disponible | no disponible | tencent-hy-license | Hugging Face |

Las tres variantes MLX comparten arquitectura, idiomas y licencia; difieren en la asignación de bits y en el equipo objetivo. No se dispone de datos para comparar con otros MoE de tamaño similar fuera de esta colección.

## Limitaciones y advertencias

- La licencia tencent-hy-license es `other`; deben revisarse sus términos antes de cualquier uso comercial, redestribución o despliegue en producción, ya que la información disponible no detalla si permite ello.
- La cuantización introduce divergencia respecto al BF16: la concordancia Top-1 reportada es del 86,75%, por lo que aproximadamente un 13% de las predicciones difieren del modelo original; en tareas sensibles conviene validar antes de usar en producción.
- El tamaño en disco (107,35 GiB) y la RAM activa (>71 GiB) limitan el uso a equipos muy concretos; no cabe en GPUs de consumo estándar.
- Las tablas Engram dependen de un SSD con lectura rápida; en discos lentos la latencia de generación aumentará de forma notable.
- El soporte multimodal depende de una rama de `mlx-vlm` en pull request, no integrada en la versión principal, lo que implica riesgo de cambios e incompatibilidades con futuras versiones.
- Los datos de entrenamiento del modelo base no están disponibles, por lo que no puede evaluarse el sesgo o la cobertura de idiomas distinta de inglés y chino.
- Hay riesgo de alucinación intrínseco a todo modelo de lenguaje; no se han publicado evaluaciones de robustez ni de sesgos en la información proporcionada.
- Las pruebas de Needle retrieval superadas a 128K son del autor de la cuantización y no equivalentes a benchmarks generales de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Colección Hy4.1-flash MLX: https://huggingface.co/collections/precisit/hy41-flash-219b-mlx-segkgb
- Variante 2.88bpw (64 GB): https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Variante 4.71bpw (128 GB): https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- PR multimodal mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3061
- PR solo texto mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
