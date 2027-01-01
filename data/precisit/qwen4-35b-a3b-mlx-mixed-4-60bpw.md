# precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.60bpw es una cuantización mixta en MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para ejecución en Apple Silicon. El modelo original es un MoE multimodal (texto e imagen) de Qwen, con 56.823.261.843 parámetros en el checkpoint completo —incluyendo una tabla de embeddings n-gram de 20,5B, una torre de visión de 0,45B y una cabeza MTP— y 35.484.178.323 parámetros cargados en el modelo de lenguaje. La cuantización asigna bits de forma no uniforme según la sensibilidad medida con KL-Fisher en BF16 completo, protegiendo el "spine" computacional siempre activo (hyper_connection, self_attn, shared_expert, lm_head, linear_attn) con 5-8 bits y comprimiendo la tabla n-gram a 3 bits.

El resultado ocupa 30,43 GiB en disco (7 shards, 4,600 bits/parámetro efectivos sobre el checkpoint completo) y unos 29,98 GiB de RAM cargado, o aproximadamente 20,71 GiB si se activa el streaming SSD-PLE de la tabla n-gram por NVMe. Incluye la torre de visión en BF16 sin cuantizar, las pesas de la cabeza MTP y soporte de plantilla de chat con etiquetas think y `reasoning_effort`. Es relevante ahora porque demuestra que una asignación de bits basada en sensibilidad supera a la cuantización uniforme de 4 bits en calidad a igual tamaño (30,43 GiB), con 5,17× menor KL respecto a BF16 y mejoras de +6,5 pp en GPQA-Diamond y +5,8 pp en MATH-500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida (DeltaNet linear attention + atención dispersa con indexador), hyper-connections de 4 flujos, tabla de embeddings n-gram PLE y torre de visión |
| Parametros totales | 56.823.261.843 en el checkpoint (incluye tabla n-gram de ~20,5B, torre de visión de 446,6M y cabeza MTP); 35.484.178.323 cargados (lenguaje + visión) |
| Parametros activos | 3B (según nomenclatura upstream "A3B") |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Afín mixta: 3@128 (1 unidad), 3@32 (128), 3@64 (1), 4@128 (34), 4@64 (25), 5@64 (34), 6@64 (151), 8@32 (116), 8@64 (134); tabla n-gram PLE uniforme 3@32; torre de visión, routers, gates, norms y conv1d en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32.670.658.400 bytes (30,43 GiB) |

## Arquitectura y entrenamiento

La cuantización parte de la revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb` de Qwen/Qwen4-35B-A3B. La arquitectura del modelo base combina un MoE con expertos compartidos, hyper-connections de 4 flujos, atención linear DeltaNet y atención dispersa con indexador. Los 624 tensores cuantificables del modelo de lenguaje se asignaron mediante SegKGB, una medida de sensibilidad KL-Fisher de segundo orden en BF16 completo con RDO minimax multi-eje (inglés, código y matemáticas) y ponderación de margen de decisión β = 1,0, sin umbrales manuales.

La medición reveló una dispersión de sensibilidad de aproximadamente 1.000× por byte: el spine siempre activo (4,1% de los parámetros: hyper_connection 0,61%, self_attn 0,49%, shared_expert 0,23%, lm_head 0,92%, linear_attn 1,81%) concentra el 79-85% del error de la cuantización uniforme 4@64, mientras que la tabla n-gram de 20,48B (36,9% de los pesos) es unas 1.000× menos sensible. La cuantización reasigna bits desde la tabla n-gram hacia el spine. La torre de visión completa (333 tensores, 446,6M parámetros) se mantiene en BF16, igual que los routers MoE, gates de expertos compartidos, pesos block-inject de hyper-connection, `in_proj_a`/`in_proj_b` de DeltaNet, indexador de atención dispersa, norms y conv1d. La tabla PLE n-gram (128 shards, 9,54 GiB) usa 3@32 uniforme con streaming SSD bit-exacto verificado (`max_abs_diff = 0.0`).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja compatible con Qwen, incluyendo `enable_thinking` y `reasoning_effort`.
- Comprensión de imagen y vídeo (pipeline image-text-to-text con torre de visión BF16 sin cuantizar y procesador de imagen/vídeo incluido).
- Razonamiento de varios pasos con modo de pensamiento configurable.
- Razonamiento matemático (evaluado en MATH-500 nivel 4-5) y científico (GPQA-Diamond).
- Tool calling / function calling (puntuación 12/12 en la suite de evaluación del autor).
- Capacidades multilingües: no disponible (idiomas no especificados en la model card).
- Cabeza MTP (multi-token prediction) incluida en los pesos (4@64), aunque `mlx-vlm` la descarta al cargar.

## Casos de uso

- Asistente multimodal local en Mac de 48-64 GB: el modelo cabe residente (~29,98 GiB) y procesa imágenes y texto sin depender de la nube, adecuado para privacidad de datos en flujos de trabajo personales o de oficina.
- Análisis de documentos escaneados y capturas en Apple Silicon de 32 GB: activando el streaming SSD-PLE la RAM baja a ~20,71 GiB, lo que permite ejecutar el modelo en Macs de 32 GB con cargas de contexto largo.
- Agentes con tool calling: la puntuación 12/12 en tool-call y el soporte de `reasoning_effort` lo hacen apto para orquestación de herramientas y flujos multi-paso en entornos locales.
- Asistencia en código y matemáticas offline: el RDO minimax incluye código y matemáticas en la asignación de bits y la evaluación MATH-500 L4-5 alcanza el 80,0%, adecuado para entornos sin conexión con requisitos de confidencialidad.
- Prototipado de aplicaciones VLM en macOS: `mlx-vlm` permite lanzar inferencia image-text-to-text con un solo comando, útil para validar prototipos de visión antes de pasar a producción en otra plataforma.
- Evaluación comparativa de técnicas de cuantización: el checkpoint con bit allocation documentado y mediciones frente a 4@64 uniforme y BF16 completo sirve como referencia para investigar cuantización mixta sensible a la arquitectura.

## Benchmarks y rendimiento

Datos de la suite `precisit_eval_v3` del autor, comparando frente a cuantización uniforme 4-bit MLX (4@64) y BF16 completo:

| Benchmark | Este modelo (mixed 4.60 bpw) | Uniforme 4-bit | Diferencia |
|---|---|---|---|
| GPQA-Diamond | 73,2% | 66,7% | +6,5 pp |
| MATH-500 L4-5 | 80,0% | 74,2% | +5,8 pp |
| Tool-Call | 12/12 | no disponible | no disponible |
| KL vs BF16 completo | 5,17× menor que uniforme 4-bit | referencia | 5,17× |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- RAM residente: ~29,98 GiB cargado por defecto; ~20,71 GiB con streaming SSD-PLE activado (~22,05 GiB a 1,6k de contexto).
- Mac recomendados: 48-64 GB o más para modo residente; Macs de 32 GB con streaming SSD-PLE para contexto largo.
- Disco: 30,43 GiB (7 shards).
- GPU: exclusivamente Apple Silicon mediante MLX; no hay soporte CUDA en esta cuantización.
- macOS: `ulimit -n 4096` necesario con streaming SSD-PLE (128 shards abren 384 handles mmap, por encima del límite por defecto de 256).
- Despliegue: `mlx-vlm` a partir del commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`; no se indica soporte en vLLM, llama.cpp, Ollama ni TGI para este formato mixto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño cargado | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-4.60bpw (este) | 35,48B cargados (56,82B en checkpoint) | Mixta 4,60 bpw | 29,98 GiB (20,71 GiB con SSD-PLE) | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD | no disponible | 3,78 bpw mixta | 15,63 GiB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD | no disponible | 5,45 bpw mixta | 22,50 GiB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD | no disponible | 6,85 bpw mixta | 28,28 GiB | Apache 2.0 | Apple Silicon (MLX) |

Nota: el autor indica que este release queda reemplazado por la línea unificada `6@32` SSD-PLE (3.78bpw-SSD, 5.45bpw-SSD y 6.85bpw-SSD) para nuevas implementaciones. Comparativas con cuantizaciones uniformes de 4 bits del mismo modelo base y con otras alternativas fuera del ecosistema MLX: no disponibles.

## Limitaciones y advertencias

- Este release está marcado como reemplazado por el autor por la línea unificada `6@32` SSD-PLE; para nuevos despliegues se recomienda evaluar las variantes 3.78bpw-SSD, 5.45bpw-SSD o 6.85bpw-SSD.
- La cuantización mixta y el streaming SSD-PLE requieren `mlx-vlm` con soporte `qwen4_moe` a partir de un commit concreto; versiones anteriores pueden no cargar correctamente o dejar de producir resultados bit-exactos.
- La torre de visión y las cabezas MTP no están cuantizadas: el modelo consume más espacio del que sugiere el bpw del lenguaje.
- Riesgo de alucinación y sesgos: no disponible información específica en la model card.
- Idiomas y cobertura: no disponible; el RDO se calibró sobre inglés, código y matemáticas, lo que puede penalizar el rendimiento en otros idiomas.
- La cabeza MTP se descarta al cargar en `mlx-vlm`, por lo que no se aprovecha la decodificación especulativa basada en MTP.
- En macOS sin `ulimit -n 4096` el streaming SSD-PLE puede fallar al abrir los 128 shards.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (no detallada aquí).
- Contexto máximo: no disponible; no se debe asumir un tamaño de ventana más allá de lo documentado por el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.78bpw-SSD: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD
- Variante 5.45bpw-SSD: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD
- Variante 6.85bpw-SSD: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD
- Visualización de asignación de bits (TensorLens): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- Repositorio mlx-vlm (commit de carga verificado): https://github.com/Blaizzy/mlx-vlm
