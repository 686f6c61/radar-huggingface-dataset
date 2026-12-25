# precisit/Hy4.1-flash-MLX-Mixed-4.71bpw

## Resumen

Hy4.1-flash MLX Mixed 4.71bpw es una cuantización de precisión mixta, sensible a la sensibilidad de cada módulo, del modelo tencent/Hy4.1-flash (revisión `0db369642c550cab91645d0c4a6bc1739da2ac0c`), publicada por el usuario precisit. El objetivo es hacer viable en Apple Silicon el checkpoint completo de 219.405.515.525 parámetros (arquitectura MoE-MLA de 42 capas con 512 expertos enrutados, 16 activos y 1 compartido, atención dispersa DeepSeek en 12 capas y ventana deslizante en 30, 4 vías de hiperconexión y contexto de 1M) dentro de 83,47 GiB de RAM activa en Metal, con 36,88 GiB de tablas Engram descargadas automáticamente a un SSD NVMe.

El problema que resuelve es doble: por un lado, el tamaño (el BF16 original ocupa 440,5 GB); por otro, la distribución extrema de sensibilidad del modelo, donde solo 3,22 GiB (2,8 %) concentran el 88,2 % de la distorsión de una cuantización uniforme a 4 bits. La asignación guiada por SegKGB v2.5 protege ese núcleo (MLA, proyecciones latentes de MoE, expertos compartidos) a 6-8 bits y degrada los expertos enrutados en frío a 3-5 bits, logrando 3,04× menos divergencia KL que un 4-bit uniforme con el mismo consumo de disco y RAM.

Es relevante ahora porque demuestra que un modelo de 219B con contexto de 1M puede ejecutarse en un Mac de 128 GB (M5 Max) sin GPU dedicada, con decodificación codiciosa y modo `no_think`, y manteniendo 92,7 % en HumanEval+ y 12/12 en esquemas de tool calling. El formato es MLX safetensors de 8 bits en promedio (4,714 bits/parámetro efectivos), con 25 shards y 129.284.185.588 bytes de payload.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-MLA transformer de 42 capas: 512 expertos enrutados (16 activos + 1 compartido), 12 capas de DeepSeek Sparse Attention + 30 de sliding-window, 4-stream hyper-connections, 4 tablas Engram n-gram (63,36B parámetros) |
| Parametros totales | 219.405.515.525 (219,4B) |
| Parametros activos | No disponible (16 expertos enrutados + 1 compartido por token según la model card; activos totales no publicados) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Afín mixta + MXFP8 asignada por SegKGB v2.5; mezcla 8@64, 8@32, 6@64, 5@64, 4@128, 3@128, 4@64, 3@64, mxfp8@32, 3@32, 4@32 (4,714 bits/parámetro efectivos) |
| Idiomas soportados | No disponible (la evaluación KL usó dominios en inglés, sueco, código y 2026 reciente, pero no hay lista oficial de idiomas) |
| Licencia | tencent-hy-license (campo `other`, con enlace a LICENSE) |
| Formato de pesos | MLX safetensors (25 shards, 129,28 GB; 83,52 GiB tensores residentes + 36,88 GiB SSD-Engram); incluye torre de visión `vit.*` en BF16 sin cuantizar |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash combina 42 capas de transformer con Mixture-of-Experts (512 expertos enrutados, 16 activos por token más 1 compartido), Multi-head Latent Attention con atención dispersa de DeepSeek en 12 capas y ventana deslizante en las otras 30, cuatro vías de hiperconexión (matrices `hc_pre`/`hc_post`) y cuatro tablas Engram n-gram que albergan 63,36B parámetros, descargables desde SSD sin ocupar RAM Metal. El modelo original soporta contexto de 1M tokens.

La cuantización de precisit no reentrena el modelo: reasigna bits mediante calibración de segundo orden KL-Fisher (SegKGB v2.5) medida directamente contra el checkpoint BF16 de 440,5 GB con forward en O(1-capa). Se mantienen en BF16 `embed_tokens` (708 MiB), `lm_head` (708 MiB), las 36 proyecciones `compressed_indexer` de atención dispersa, los 41 routers de MoE, las 84 matrices de hiperconexión, normas, búferes conv1d/lookup de Engram y toda la torre `vit.*`. La mezcla resultante en los 562 módulos del backbone es: 209 módulos 8@64, 189 8@32, 56 6@64, 40 5@64, 26 4@128, 19 3@128, 16 4@64, 3 3@64, 2 mxfp8@32, 1 3@32 y 1 4@32. Las cuatro tablas Engram (capas 1, 11, 21 y 31) van uniformes a 4@32 con gather verificado bit-exacto (`max_abs_diff = 0.0`).

No hay información disponible en la model card sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset, RLHF/DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Generación de texto en modo conversacional con plantilla de chat Jinja que acepta `reasoning_effort` con valores `no_think` (modo rápido) y `high` (razonamiento extendido con cadena de pensamiento; se recomienda presupuesto de 8192-16384 tokens).
- Razonamiento matemático y de sentido común evaluado con GPQA-Diamond (75,8 %) y MATH-500 nivel 4-5 (82,5 %).
- Generación de código: 92,7 % en HumanEval+ en la evaluación del cuantizador.
- Tool calling y function calling: 12/12 en esquemas validados.
- Contexto largo de hasta 1M tokens con caché KV MLA cuantizada en Q8 (estimación de ~1,80 GiB a 128K).
- Capacidades multilingües: no documentadas oficialmente, aunque la calibración incluyó texto en sueco e inglés.
- Torre de visión `vit.*` presente en disco en BF16, pero la inferencia texto-solo la ignora en carga; la model card indica que la multimodalidad no está habilitada en esta build (PR `mlx-vlm#3052`).
- Offloading transparente de tablas Engram a SSD NVMe sin flags adicionales.

## Casos de uso

- Atención al cliente automatizada multirronda: con 1M tokens de contexto y `reasoning_effort="no_think"` el modelo puede mantener hilos largos con historial completo de cliente sin truncar, aunque hay que vigilar el presupuesto de RAM (86,6 GiB pico a 16K y ~1,80 GiB extra de caché KV cada 128K).
- Generación de código en local para desarrolladores con Mac de 128 GB: los 92,7 % de HumanEval+ y el soporte de tool calling permiten integrarlo en agentes de edición de código o pipelines de CI en máquinas Apple sin GPU dedicada.
- Razonamiento matemático extenso en entornos de investigación sin GPU NVIDIA: MATH-500 nivel 4-5 al 82,5 % con `reasoning_effort="high"` y presupuestos de 8K-16K tokens cubren análisis simbólico y derivaciones largas en escritorio.
- Agentes multi-paso con schema de herramientas: 12/12 en tool-call schema hace viable orquestar agentes que llaman APIs en serie sobre un Mac de escritorio, consumiendo el modelo íntegramente en Metal.
- Asistente de documentos largos (informes, contratos, bases de código): el contexto de 1M tokens y el underclocking de Engram a SSD permiten cargar corpus enteros sin RAG, aunque la latencia crece con la proporción de tokens que activan las tablas Engram.
- Evaluación y experimentación con modelos de frontera open source en Mac: útil para investigadores que quieran medir sensibilidad a cuantización sin alquilar GPUs, replicando las métricas KL contra BF16 con forward O(1-capa).
- Servidor personal o estación de trabajo con inferencia offline y privacidad total: sin llamadas externas, sobre Apple Silicon con 128 GB y SSD NVMe de al menos 130 GB libres.

## Benchmarks y rendimiento

Los datos siguientes corresponden a la evaluación `precisit_eval_v3` ejecutada en Apple M5 Max (128 GB, macOS 27), `mlx 0.33.0`, `mlx-vlm` PR #3052 (`c40ea304`), decodificación codiciosa (`temp=0.0`, `max_tokens=2048`) y `reasoning_effort="no_think"`, comparando frente a una cuantización uniforme a 4 bits del mismo modelo con idéntico footprint.

| Métrica | 4.71bpw (este modelo) | 4-bit uniforme | Delta |
|---|---|---|---|
| 16K Mean KL vs BF16 | 0,14757 | 0,44790 | 3,04× menor |
| Median (P50) KL | 0,00734 | 0,04082 | 5,56× menor |
| Top-1 agreement BF16 | 89,97 % | 81,46 % | +8,51 pp |
| GPQA-Diamond | 75,8 % | 68,7 % | +7,1 pp |
| MATH-500 L4-5 | 82,5 % | 77,5 % | +5,0 pp |
| HumanEval+ | 92,7 % | No disponible | — |
| Tool-call schema | 12/12 | No disponible | — |
| P99 KL | No disponible | No disponible | — |
| P99.9 KL | No disponible | No disponible | — |

La model card no publica valores completos para P99, P99.9 ni Top-1 BF16 más allá de los deltas descritos, y no se han publicado resultados de MMLU, GSM8K ni comparaciones frente a otros modelos de la familia.

## Requisitos de hardware

- RAM activa Metal: 83,47 GiB en carga, 84,83 GiB pico a 1K de contexto, 86,60 GiB pico a 16K; añadir ~1,80 GiB estimados de caché KV MLA en Q8 a 128K.
- Disco: 129,28 GB de payload en 25 shards, incluyendo 36,88 GiB de tablas Engram que residen en SSD NVMe y se transmiten en streaming (0 GiB de RAM Metal para ellas). Se necesita un NVMe con ancho de banda suficiente para no degradar el throughput cuando las tablas Engram se activan con frecuencia.
- GPU compatibles: solo Apple Silicon con memoria unificada; probado en Apple M5 Max de 128 GB. No se ha testeado en M3/M4 Max de 128 GB ni en configuraciones de 64 GB (para 64 GB el autor publica `precisit/Hy4.1-flash-MLX-Mixed-2.88bpw` con 51,41 GiB activos).
- No cabe en GPUs consumer NVIDIA ni en Apple Silicon de menos de 128 GB.
- Opciones de despliegue: `mlx-vlm` (requiere la PR `Neywa-Labs/mlx-vlm#3052`, branch `feat/hy-v4-flash` de precisit). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato MLX.
- Latencia y throughput específicos no están publicados; la model card solo documenta tiempos de carga y picos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precisit/Hy4.1-flash-MLX-Mixed-4.71bpw (este) | 219,4B MoE (4,71 bpw efectivos) | 1M | 16K KL 0,14757; GPQA-D 75,8 %; MATH-500 L4-5 82,5 %; HumanEval+ 92,7 % | tencent-hy-license | MLX safetensors, 120,41 GiB |
| tencent/Hy4.1-flash (BF16 original) | 219,4B MoE | 1M | Referencia; sin métricas publicadas en la model card | tencent-hy-license | Hugging Face, ~440,5 GB |
| precisit/Hy4.1-flash-MLX-Mixed-2.88bpw | 219,4B MoE (2,88 bpw efectivos) | 1M | 73,59 GiB disco / 51,41 GiB activos; supera al 4-bit uniforme de 83,5 GiB en MATH-500 L4-5 y KL P99/P99.9 | tencent-hy-license | MLX safetensors |
| Cuantización 4-bit uniforme del mismo modelo | 219,4B MoE | 1M | 16K KL 0,44790; GPQA-D 68,7 %; MATH-500 L4-5 77,5 %; Top-1 BF16 81,46 % | tencent-hy-license | MLX safetensors, 120,41 GiB |

## Limitaciones y advertencias

- La model card no documenta sesgos sociales, culturales ni demográficos del modelo base, lenguaje ofensivo ni comportamientos de alucinación específicos; deben evaluarse antes de desplegar en producción.
- Un modelo de 219B con cuantización agresiva en expertos enrutados (3-5 bits) tiene riesgo de degradación en dominios raros no representados por los cuatro dominios de calibración (inglés, sueco, código y 2026 reciente). El KL global de 0,14757 y P50 de 0,00734 esconden colas más altas en tokens atípicos.
- La licencia `tencent-hy-license` es de tipo `other` y no es una licencia open source estándar; revisar los términos del fichero LICENSE antes de uso comercial, distribución de derivados o despliegue SaaS.
- El formato es MLX exclusivo; no funciona en Linux/NVIDIA. Requiere `mlx-vlm` con la PR `#3052` aún no fusionada en upstream, disponible solo en la rama `feat/hy-v4-flash` del repositorio de precisit; cambios posteriores de la PR pueden romper la compatibilidad.
- La inferencia multimodal no está habilitada: los pesos `vit.*` están en disco en BF16 pero se ignoran al cargar. Si se necesita visión, hay que esperar a que la PR añada soporte o recuperar el modelo base.
- La dependencia de SSD NVMe para las tablas Engram introduce una penalización de latencia cuando el routing activa las capas 1, 11, 21 y 31; el rendimiento efectivo depende del ancho de banda del disco. No hay cifras de latencia publicadas para escenarios con alto uso de Engram.
- Presupuesto de memoria: no cabe en Macs de 64 GB (la versión de 128 GB es el flagship); usar la variante 2.88bpw para configuraciones de 64 GB.
- Se recomienda `reasoning_effort="no_think"` para casos sencillos y `high` con presupuestos de 8K-16K para razonamiento complejo; el modo `high` dispara el consumo de tokens y la latencia.
- El número de descargas y likes en Hugging Face es muy bajo (0 descargas, 1 like en el momento de la consulta): el modelo no ha sido validado por la comunidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- Variante para Mac de 64 GB: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Modelo base tencent/Hy4.1-flash: https://huggingface.co/tencent/Hy4.1-flash
- PR de `mlx-vlm` con soporte `hy_v4_flash`: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
- Rama de precisit con soporte: https://github.com/precisit/mlx-vlm/tree/feat/hy-v4-flash
- Licencia: fichero `LICENSE` dentro del repositorio del modelo
