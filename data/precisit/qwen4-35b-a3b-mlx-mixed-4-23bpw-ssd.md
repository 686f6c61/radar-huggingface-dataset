# precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario precisit para Apple Silicon mediante la librería MLX. El modelo resuelve el problema de ejecutar un modelo MoE con torre de visión en Macs de 24 GB de RAM unificada, aplicando una asignación de bits guiada por sensibilidad (SegKGB) sobre los tensores del language model y manteniendo la torre de visión completa en BF16.

La cuantización aprovecha que la tabla n-gram PLE (20,48B parámetros, 36,9% de los pesos) es aproximadamente 1.000 veces menos sensible por byte que el núcleo computacional siempre activo (hyper_connection, self_attn, shared_expert, lm_head y linear_attn), reasignando bits de la tabla hacia el núcleo. El resultado es un checkpoint de 28,01 GiB con 4,234 bits por parámetro efectivos sobre 56,82B parámetros totales, con carga en RAM de ~15,6 GiB mediante streaming SSD-PLE por NVMe, pensado para Macs de 24 GB (soporta también modo residente en RAM para equipos de 48-64 GB).

El modelo está disponible bajo licencia Apache 2.0, con 315 descargas y 1 like en el momento de la consulta, actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con vision tower, DeltaNet, sparse attention y hyper_connection |
| Parametros totales | 56.823.261.843 (checkpoint completo; incluye 20,5B de tabla n-gram PLE y 0,45B de visión) |
| Parametros activos | 3B (denominación A3B del modelo base; no disponible el desglose exacto verificado) |
| Longitud de contexto | 32.768 tokens (evaluado a 32K; contexto nativo del base no disponible en la información) |
| Tipos de cuantizacion | Mixta afín: 2@128 (2), 2@64 (1), 3@128 (52), 3@64 (11), 4@128 (24), 4@32 (128), 4@64 (20), 5@64 (123), 6@64 (157), 8@32 (49), 8@64 (57); tabla PLE uniforme 4@32; visión y routers en BF16 |
| Idiomas soportados | No disponibles en la model card (la evaluación cubre inglés, sueco, código y datos de 2026) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6 shards, 30.070.706.168 bytes / 28,01 GiB), con tabla PLE en 128 shards y `ple-store.json` para streaming SSD |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) emplea una arquitectura MoE que combina DeltaNet, atención dispersa con indexador y bloques hyper_connection de 4 flujos, además de una torre de visión con 333 tensores y 446,6M parámetros que esta cuantización conserva íntegramente en BF16. El checkpoint incluye además los pesos de la cabeza MTP (4@64, descartados por `mlx-vlm` al cargar) y un `lm_head` no atado.

La cuantización se realiza mediante SegKGB con medición de sensibilidad KL-Fisher de segundo orden en BF16 completo sobre 624 tensores cuantizables del language model: RDO minimax multi-eje en inglés, código y matemáticas, con ponderación de margen de decisión β = 1.0 y sin umbrales manuales. Se mantienen sin cuantizar las normas, conv1d, gates de routers y shared-experts, pesos de inyección de bloque hyper_connection, `in_proj_a`/`in_proj_b` de DeltaNet y el indexador de atención dispersa. La tabla PLE n-grama (128 shards, 4@32, 11,92 GiB) se sirve mediante streaming NVMe SSD bit-exacto (`max_abs_diff = 0.0`), lo que reduce la RAM de carga a ~15,6 GiB (≈17,25 GiB a 1,6k de contexto). El tokenizador y la plantilla de chat son los ficheros Jinja `tokenizer-compat/` de Qwen, con soporte de `enable_thinking` y `reasoning_effort`.

## Capacidades

- Generación de texto conversacional en modalidad image-text-to-text.
- Comprensión de imágenes y vídeo (torre de visión BF16 intacta, con procesador de imagen/vídeo incluido).
- Razonamiento matemático (MATH-500 L4-5: 77,5% en esta cuantización) y científico (GPQA-Diamond: 67,7%).
- Generación de código (HumanEval+: evaluado en la suite del autor).
- Tool calling / function calling (12/12, 100% en la suite `precisit_eval_v3`).
- Modo de razonamiento configurable mediante `reasoning_effort` y `enable_thinking`.
- Cabeza MTP incorporada (multi-token prediction) en el checkpoint, aunque `mlx-vlm` la descarta al cargar.
- Soporte multilingüe no documentado en la model card; evaluación con datos en inglés, sueco, código y datos de 2026.

## Casos de uso

- Asistente local con visión en Mac de 24 GB: análisis de capturas, documentos escaneados o fotos mediante la torre de visión BF16 (446,6M parámetros) con carga en RAM de ~15,6 GiB gracias al streaming SSD-PLE, permitiendo ejecutar un modelo de 35B (56,8B totales) en hardware de consumo Apple Silicon.
- Atención al cliente automatizada multilínea: ventana de 32.768 tokens con perfil de memoria de 17,25 GiB a 1,6k de contexto y 55,5 tok/s de decodificación, adecuado para conversaciones multi-turno con contexto amplio.
- Agentes y orquestación de herramientas: soporte completo de tool calling (12/12 en la suite del autor) con modo de razonamiento y `enable_thinking` para planificación multi-paso en flujos de automatización local.
- Resolución de matemáticas y ciencias: capacidades medidas en MATH-500 (77,5% en niveles 4-5) y GPQA-Diamond (67,7%), aprovechables para tutores o validadores de problemas científicos en local sin dependencia de la nube.
- Asistencia de código en entornos sin conexión: el checkpoint conserva parcialmente los tensores de código en mayor precisión (3@128, 4@128 y 5-8 bits en el núcleo), adecuado para autocompletado y revisión de código local en Mac con 24 GB o más.
- Investigación sobre cuantización mixta: replicar la metodología SegKGB (KL-Fisher por tensor, RDO minimax, streaming NVMe de tablas de embeddings) requiere el paquete `mlx-vlm` en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5` o superior.
- Evaluación de calidad de cuantizaciones para Apple Silicon: las métricas del autor (`precisit_eval_v3`, 32K KLD frente al BF16 de referencia) ofrecen un punto de comparación reproducible para desarrolladores que entrenen o distribuyan sus propios modelos en MLX.

## Benchmarks y rendimiento

Los datos de la model card solo muestran la fila del modelo de referencia BF16 en la tabla comparativa; el resto de la tabla está truncado en la información disponible. Los resultados comparativos absolutos del modelo cuantizado frente a PA y GPQA se citan en la cabecera como incrementos relativos.

| Modelo | Disco (GiB) | KLD medio 32K | Top-1 | GPQA-Diamond (198) | MATH-500 L4-5 (120) | HumanEval+ (164) | Tool-Call (12) | Decode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia upstream) | 105,84 | 0,00000 | 100,0% | 74,2% (147/198) | 79,2% (95/120) | 87,8% (144/164) | 12/12 (100%) | 53,0 tok/s |
| Qwen4-35B-A3B-MLX-4bit (uniforme 4@64) | 30 (datum truncado) | no disponible en el texto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Esta cuantización (4,23 bpw SSD-PLE) | 28,01 | no disponible en el texto; el autor cita -48,1% (1,93x) en KLD de 32K BF16 frente a 4-bit uniforme | no disponible | 67,7% (+1,0 pp respecto a uniforme 4-bit) | 77,5% (+3,3 pp respecto a uniforme 4-bit) | no disponible | 12/12 (100%) | 55,5 tok/s |

Evaluación determinista con `temperature=0.0`, `reasoning_effort="low"`, `max_tokens=2048`, `mlx 0.33.0`, y un teacher BF16 de 32.768 tokens (64×512 en inglés, sueco, código y datos recientes de 2026). Se verificó equivalencia de tokenizador B0 en todas las variantes (20/20).

## Requisitos de hardware

- VRAM/RAM de carga: ~15,63 GiB con streaming SSD-PLE habilitado por defecto; ~17,25 GiB a 1,6k de contexto. El modo residente (cargando los 128 shards de la tabla PLE en RAM) requiere macOS con 48-64 GB o más.
- Hardware objetivo: Macs de 24 GB de memoria unificada (Apple Silicon). Para modo residente se recomienda al menos 64 GB.
- GPU compatibles: Apple Silicon M-series (M1/M2/M3/M4). No aplica a CUDA; `mlx-vlm` no soporta A100/H100/RTX.
- Despliegue: librería `mlx` y `mlx-vlm` en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` (probado con `mlx 0.32.5`, evaluación con `mlx 0.33.0`). No compatible con vLLM, llama.cpp, Ollama ni TGI porque el formalismo es MLX (safetensors con escalas/bias MLX).
- Ajuste del sistema: es obligatorio elevar `ulimit -n 4096` en macOS por los 128 shards de la tabla PLE (384 handles > 256 por defecto).
- Rendimiento: 55,5 tok/s de decodificación según el autor; requiere NVMe para el streaming SSD-PLE bit-exacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento clave | Hardware objetivo |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (original) | 56,8B (35B activos/3B) | 32K | safetensors (BF16) | Apache 2.0 | GPQA 74,2%, MATH-500 79,2%, HumanEval+ 87,8%, 53,0 tok/s | Servidores/H100/A100, 105,84 GiB en disco |
| Qwen4-35B-A3B-MLX-4bit (uniforme 4@64) | igual (cuantizado uniforme) | 32K | MLX safetensors | Apache 2.0 | GPQA -1,0 pp, MATH-500 -3,3 pp respecto a este modelo, según el autor | Mac 32-48 GB (30,43 GiB de disco) |
| Esta cuantización (4,23 bpw SSD-PLE) | 56,8B totales | 32K | MLX safetensors (mixta) | Apache 2.0 | GPQA 67,7%, MATH-500 77,5%, Tool-Call 12/12, 55,5 tok/s | Mac 24 GB (streaming SSD), Mac 48-64 GB (residente) |

## Limitaciones y advertencias

- La cuantización es MLX, específica de Apple Silicon: no es portable a CUDA, ROCm ni otros runtimes. No funciona en vLLM, llama.cpp, Ollama ni TGI.
- Requiere una versión concreta de `mlx-vlm` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`); versiones posteriores podrían cambiar la interfaz de `qwen4_moe` y romper la carga.
- El rendimiento del modo SSD-PLE depende de NVMe; en discos lentos o externos la latencia puede degradarse aunque la corrección bit-exacta está garantizada.
- Los valores de benchmarks de las filas intermedias de la tabla comparativa no están completos en la información proporcionada; los datos de PA/GPQA citados en el resumen son incrementos relativos al 4-bit uniforme, no absolutos.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de sesgo del modelo base Qwen4-35B-A3B no están documentadas en esta model card: se recomienda revisar la card del modelo base para riesgos de sesgo, idioma y alucinación.
- El checkpoint incluye pesos de cabeza MTP que `mlx-vlm` descarta al cargar; no representan un mecanismo de decodificación especulativa activo en esta distribución.
- El tamaño nominal "35B" del nombre del modelo base no refleja el tamaño real del checkpoint (56,8B parámetros, incluida la tabla PLE de 20,5B): a la hora de planificar hardware, hay que tener en cuenta el peso total en disco (28,01 GiB) y la RAM de carga (~15,6 GiB en modo SSD-PLE).
- En macOS, sin `ulimit -n 4096` la carga de los 128 shards falla con errores de handles.
- La evaluación del autor usa `reasoning_effort="low"` y modo greedy; capacidades de razonamiento extendido y creatividad no están verificadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uniforme 4-bit: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-4bit
- TensorLens (visualización de asignación de bits): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Repositorio `mlx-vlm` (commit probado): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Biblioteca MLX: https://ml-explore.github.io/mlx/
