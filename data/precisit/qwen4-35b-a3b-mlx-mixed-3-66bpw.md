# precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-3.66bpw es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit y orientada a Apple Silicon mediante la librería MLX. El checkpoint conserva la torre de visión en BF16 sin cuantizar (446,6 millones de parámetros) y aplica una asignación de bits no uniforme sobre los 624 tensores cuantizables del modelo de lenguaje, guiada por un análisis de sensibilidad SegKGB con ponderación por margen de decisión. El resultado es un payload de 24,23 GiB (5 shards) que ocupa 6,2 GiB menos que una cuantización uniforme de 4 bits y que, según el autor, reduce la divergencia KL frente al modelo en BF16 en un 52,5 % respecto a la versión uniforme.

El modelo base es un MoE de Qwen con 56,8 mil millones de parámetros totales en el checkpoint, de los cuales 20,5 mil millones corresponden a una tabla de embeddings n-gram PLE y 0,45 mil millones a la torre de visión. La cuantización mantiene sin tocar los routers MoE, las puertas de expertos compartidos, los pesos de inyección de bloques hyper-connection, las proyecciones `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atención dispersa, las normas y las convoluciones 1D. Incluye además soporte de streaming desde SSD NVMe de la tabla PLE mediante `ple-store.json`, lo que permite bajar el uso de RAM de ~23,78 GiB a ~16,64 GiB en equipos de 32 GB.

Su relevancia radica en que demuestra que una asignación de bits guiada por sensibilidad (2 a 8 bits según el tensor) permite ejecutar un modelo MoE multimodal de gran tamaño en Macs de 32 GB con una calidad cercana a la de 4 bits uniforme pero con hasta 2,11 veces menos divergencia KL, y con la posibilidad de liberar memoria para contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención lineal (DeltaNet), atención dispersa y hyper-connection de 4 flujos; torre de visión BF16 |
| Parametros totales | 56.823.261.843 en el checkpoint (incluye 20,48B de tabla n-gram PLE y 446,6M de torre de visión) |
| Parametros activos | No disponible (el nombre upstream indica "A3B", pero no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible (se mencionan pruebas a 1,6k tokens; no se especifica el máximo) |
| Tipos de cuantizacion | Mixta afín: 2@128, 2@32, 3@128, 3@64, 4@128, 4@64, 5@64, 6@64, 8@32, 8@64; tabla PLE uniforme 2@32 |
| Idiomas soportados | No disponible (las pruebas de perplejidad cubren inglés y sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 26.015.453.016 bytes (24,23 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mecanismos híbridos: atención lineal DeltaNet con proyecciones `in_proj_a`/`in_proj_b`, atención dispersa con indexador, bloques hyper-connection de 4 flujos y una tabla de embeddings n-gram PLE de 20,48B parámetros distribuida en 128 shards. La torre de visión, de 446,6M parámetros y 333 tensores, se mantiene en BF16 tal como la publicó Qwen. La cuantización se realizó midiendo la sensibilidad KL-Fisher de segundo orden en BF16 sobre los 624 tensores cuantizables del LM, lo que reveló una dispersión de ~1.000× por byte: el 4,1 % de parámetros siempre activos (hyper-connection, self_attn, shared_expert, lm_head, linear_attn) concentra el 79-85 % del error de una cuantización uniforme de 4 bits, mientras que la tabla n-gram es ~1.000× menos sensible. La asignación final de bits va de 2 a 8 bits por tensor, con un tamaño efectivo de 3,663 bits por parámetro sobre los 56,8B parámetros del checkpoint.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización incluye los pesos de la cabeza MTP (4@64) y un `ple-store.json` que permite activar el streaming bit-exacto de la tabla PLE desde SSD NVMe (verificado con `max_abs_diff = 0.0` en todos los logits). El tokenizador y la plantilla de chat son los de Qwen (`tokenizer-compat/` con soporte de `enable_thinking` y `reasoning_effort`).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`, torre de visión BF16 intacta).
- Generación de código: 90,85 % en HumanEval+ (164 problemas, pass@1) según mediciones del autor.
- Razonamiento matemático: 98,00 % en GSM8K (n=200) según mediciones del autor.
- Conocimiento general: 75,00 % en MMLU-Pro (n=200) según mediciones del autor.
- Soporte de modo thinking mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Streaming de la tabla PLE desde SSD NVMe para contextos largos con menor consumo de RAM.
- Capacidades multilingües: no disponibles de forma explícita; las pruebas de perplejidad cubren inglés y sueco.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac de 32 GB: el modelo cabe residente con ~23,78 GiB de RAM de carga y ~8 GiB de margen, permitiendo describir imágenes o vídeos sin depender de la nube.
- Contextos largos en Mac de 32 GB: activando el streaming SSD-PLE la RAM de carga baja a ~16,64 GiB (~18,24 GiB a 1,6k tokens), lo que deja espacio para ventanas de contexto extensas en equipos con memoria limitada.
- Asistente de código en el editor: con 90,85 % en HumanEval+ y soporte de chat multi-turno, puede integrarse en flujos de autocompletado y revisión de código en local.
- Análisis de documentos con imágenes: al conservar la torre de visión en BF16, puede procesar capturas, diagramas o páginas escaneadas junto con texto en una misma conversación.
- Resolución de problemas matemáticos: el 98 % en GSM8K lo hace apto para tutores o asistentes de ejercicios paso a paso.
- Evaluación y prototipado de cuantizaciones: el checkpoint sirve como referencia para comparar estrategias de cuantización mixta frente a 4 bits uniforme en Apple Silicon.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ejecutarse sobre MLX en Apple Silicon, evita la necesidad de GPUs NVIDIA para modelos de este tamaño.

## Benchmarks y rendimiento

Mediciones del autor en Mac mini M5 Pro (64 GB, macOS 27, límite cableado 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificación greedy (`reasoning_effort=low`, `max_tokens=2048`):

| Metrica | Full-BF16 (105 GiB) | 4-bit uniforme (`4@64`) | Este modelo | Delta vs 4-bit |
|---|---:|---:|---:|---|
| KL verdadera `KL(p_BF16 \|\| q)` (32.768 tok) | 0,00000 | 0,39077 | 0,18562 | -52,5 % (2,11× menor, p=0,0001, 60/64 victorias) |
| Acuerdo top-1 con BF16 | 100,00 % | 77,96 % | 84,40 % | +6,44 pp |
| Perplejidad chat held-out (169 docs, 217k tok, EN+SV) | — | 10,6896 (8,25 EN / 12,05 SV) | 9,7420 (7,57 EN / 10,95 SV) | -0,9476 |
| Perplejidad código held-out (8,2k tok) | 2,968 | 3,836 | 3,062 | -0,774 |
| GSM8K (n=200) | — | 197/200 (98,50 %) | 196/200 (98,00 %) | -0,50 pp |
| HumanEval+ (164, pass@1) | — | 140/164 (85,37 %) | 149/164 (90,85 %) | +5,49 pp (p=0,0490) |
| MMLU-Pro (n=200) | — | 153/200 (76,50 %) | 150/200 (75,00 %) | -1,50 pp (p=0,7201) |
| RAM pico residente (carga / 1,6k ctx) | — | 31,47 / 33,79 GiB | 23,78 / 25,39 GiB | — |
| RAM pico SSD-PLE (carga / 1,6k ctx) | — | — | 16,64 / 18,24 GiB | — |

## Requisitos de hardware

- VRAM/RAM estimada: ~23,78 GiB de carga en modo residente y ~25,39 GiB a 1,6k tokens de contexto; con streaming SSD-PLE, ~16,64 GiB de carga y ~18,24 GiB a 1,6k tokens.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (el autor lo ejecuta en un Mac mini M5 Pro de 64 GB con límite cableado de 56 GB). No hay datos para GPUs NVIDIA.
- Cabe en consumer GPU: no hay información para GPUs NVIDIA; en Apple Silicon cabe en Macs de 32 GB con ~8 GiB de margen en modo residente.
- Opciones de despliegue: `mlx-vlm` con soporte `qwen4_moe` (probado en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`), mediante `python -m mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de despliegue: en macOS, el modo SSD-PLE requiere `ulimit -n 4096` porque los 128 shards abren 384 descriptores mmap frente al límite por defecto de 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B MLX Mixed 3,66bpw) | 56,8B en checkpoint (3,663 bits/param efectivos) | No disponible | HumanEval+ 90,85 %, GSM8K 98,00 %, MMLU-Pro 75,00 % | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B cuantizado uniforme `4@64` | 56,8B (4 bits) | No disponible | HumanEval+ 85,37 %, GSM8K 98,50 %, MMLU-Pro 76,50 % | Apache 2.0 (base) | Hugging Face |
| Qwen4-35B-A3B full BF16 | 56,8B | No disponible | Referencia (KL 0,00000) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El nombre "35B" corresponde al modelo upstream; el checkpoint real contiene 56,8B parámetros, lo que puede llevar a error al estimar requisitos de memoria.
- La cuantización mixta se ha validado únicamente en Apple Silicon con `mlx-vlm` en un commit concreto; otros backends (vLLM, llama.cpp, TGI) no están soportados según la información disponible.
- El modo SSD-PLE requiere ajustar `ulimit -n` en macOS y depende de los archivos `config.ssd-ple.json` y `model.safetensors.index.ssd-ple.json` incluidos en el repositorio.
- La cabeza MTP (4@64) se incluye pero `mlx-vlm` la descarta al cargar; no se aprovecha decodificación especulativa con ella.
- Los benchmarks publicados son mediciones del autor con muestras pequeñas (n=200 en GSM8K y MMLU-Pro, 164 en HumanEval+); la significación estadística es limitada en algunos casos (MMLU-Pro p=0,7201).
- No hay información sobre sesgos, idiomas soportados oficialmente, riesgo de alucinación ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación de la comunidad.
- El repositorio ocupa 26,0 GB, por lo que la descarga y el almacenamiento requieren espacio considerable.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-vlm (commit probado): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
