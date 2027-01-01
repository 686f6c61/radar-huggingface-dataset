# precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-3.66bpw es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para ejecución en Apple Silicon. El modelo original es un transformer MoE (mezcla de expertos) multimodal de la familia Qwen, con torre de visión para entrada de imagen y texto, y esta variante conserva íntegra la torre de visión en BF16 (446,6 M de parámetros) junto con los pesos de la cabeza MTP y una tabla n-gram de embeddings PLE de 20,48 B de parámetros.

La cuantización no es uniforme: se asigna el ancho de bits por tensor mediante una medida de sensibilidad KL-Fisher en BF16 completo (método SegKGB con optimización minimax RDO sobre ejes de inglés, código y matemáticas). El resultado son 3,663 bits por parámetro sobre los 56,8 B de parámetros del checkpoint completo, con un payload de 24,23 GiB en 5 shards, y 4,02 bits por parámetro en memoria sobre los 35,48 B de parámetros cargados. Frente a una cuantización uniforme de 4 bits (`4@64`), el autor reporta una reducción de 2,11× en la divergencia KL a 32K en BF16 y mejoras de 6,5 puntos en GPQA-Diamond.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 35 B de parámetros activos (3 B activos por token según el nombre del modelo base) en Mac de 32 GB con un margen de aproximadamente 8 GiB, y ofrece además un modo opcional de streaming SSD-PLE con `group_size=32` que reduce la RAM de carga a 16,64 GiB para contextos largos. La versión está marcada por el autor como superada por la línea unificada `6@32` SSD-PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con torre de visión BF16, atención híbrida (self_attn + linear_attn tipo DeltaNet) e inyección por bloques hyper_connection |
| Parametros totales | 56.823.261.843 en el checkpoint completo (incluye 20,48 B de tabla n-gram PLE y 446,6 M de torre de visión); 35.484.178.323 cargados en memoria (lenguaje + visión) |
| Parametros activos | no disponible (el nombre del modelo base indica "A3B", cifra no verificada en la información proporcionada) |
| Longitud de contexto | no disponible (el autor menciona mediciones a 32K y uso en "contextos muy largos", sin especificar máximo) |
| Tipos de cuantizacion | Afín de precisión mixta: `2@128` (1 unidad), `2@32` (128), `3@128` (38), `3@64` (10), `4@128` (35), `4@64` (17), `5@64` (102), `6@64` (178), `8@32` (54), `8@64` (61) sobre 624 unidades LM; tabla PLE uniforme `2@32`; torre de visión, routers MoE, gates, normas y conv1d sin cuantizar (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (5 shards, 26.015.453.016 bytes / 24,23 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) es un MoE multimodal de la familia Qwen4 con 35,48 B de parámetros cargados y una tabla de embeddings n-gram PLE de 20,48 B. La arquitectura combina atención con atención lineal (`linear_attn`, con proyecciones DeltaNet `in_proj_a`/`in_proj_b`), atención dispersa con indexador, bloques hyper_connection de 4 flujos, routers MoE con gates de expertos compartidos y una torre de visión BF16 publicada por Qwen. El checkpoint incluye además pesos de una cabeza MTP (multi-token prediction), que `mlx-vlm` descarta al cargar.

La cuantización la realiza el autor con medición de sensibilidad KL-Fisher de segundo orden en BF16 completo sobre los 624 tensores cuantizables del modelo de lenguaje, que revela un rango de sensibilidad de ~1.000× por byte. La "espina dorsal" computacional siempre activa (4,1 % de los parámetros: hyper_connection, self_attn, shared_expert, lm_head y linear_attn) concentra el 79-85 % del error de una cuantización uniforme `4@64`, mientras que la tabla n-gram es ~1.000× menos sensible por byte. SegKGB redistribuye bits desde la tabla n-gram fría hacia esa espina dorsal con 5-8 bits, mediante optimización minimax RDO multi-eje con ponderación por margen de decisión β = 1,0 y sin suelos manuales. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) ni sobre ajuste posterior en esta variante.

## Capacidades

- Generación de texto conversacional multi-turno en formato image-text-to-text.
- Comprensión de imágenes: la torre de visión se conserva sin cuantizar (BF16, 333 tensores, 446,6 M de parámetros) y se incluyen los configs de procesador de imagen y vídeo; el autor indica soporte de imágenes y vídeo en las configs, aunque la pipeline declarada es image-text-to-text.
- Modo de razonamiento configurable mediante la plantilla de chat de Qwen: soporta los parámetros `enable_thinking` y `reasoning_effort`.
- Capacidades de código y matemáticas evidenciadas por los benchmarks reportados (HumanEval+ 88,4 % y GPQA-Diamond 73,2 %), no por documentación explícita de tool calling.
- Streaming de la tabla n-gram PLE desde NVMe SSD con resultado bit-exacto (`max_abs_diff = 0.0` en todos los logits de salida).
- Soporte de cuantización MLX nativa mediante `QuantizedMMapNGramEmbedding` de `mlx-vlm`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo think y MTP están presentes en el checkpoint.

## Casos de uso

- Asistente multimodal local en Mac de 32 GB: el modelo cabe residente con ~8 GiB de margen (23,78 GiB de RAM de carga) y procesa imágenes y texto en local sin GPU dedicada, lo que permite flujos de descripción de imágenes, OCR asistido o análisis de capturas en equipos de desarrollo Apple Silicon.
- Contextos largos en equipos de 32 GB: activando el modo SSD-PLE (`cp config.ssd-ple.json config.json` y `ulimit -n 4096`), la RAM de carga baja a 16,64 GiB y a ~18,24 GiB con 1,6k de contexto, lo que deja espacio para documentos extensos y conversaciones prolongadas.
- Generación de código en local: con HumanEval+ del 88,4 % (145/164) según el autor, es adecuado para autocompletado y revisión de código en entornos sin conexión o con requisitos de privacidad, siempre sobre Apple Silicon con `mlx-vlm`.
- Razonamiento científico y técnico local: el 73,2 % en GPQA-Diamond permite usarlo como asistente de preguntas de nivel posgrado en áreas técnicas en entornos aislados, con el coste de inferencia de un MoE de 3 B activos en lugar de un modelo denso.
- Evaluación de cuantizaciones y reproducibilidad: al publicar la asignación de bits por tensor (624 unidades) y comparativas KL frente a `4@64` y BF16 completo, sirve como referencia para investigadores que estudian sensibilidad por tensor en MoE multimodales.
- Despliegue con `mlx-vlm`: integración en scripts de Python (`python -m mlx_vlm.generate`) para pipelines batch de descripción de imágenes o clasificación con prompt, con ~55,6 tok/s reportados en el autor.
- Experimentación con embeddings n-gram PLE en disco: el formato `ple-store.json` y los 128 shards permiten probar almacenamiento en SSD de tablas de embeddings de 7,15 GiB con exactitud bit a bit, útil para estudiar el intercambio entre memoria y latencia en Apple Silicon.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (no resultados oficiales de Qwen ni comparaciones externas):

| Benchmark | Resultado | Comparativa reportada |
|---|---|---|
| GPQA-Diamond | 73,2 % | +6,5 pp frente a la referencia del autor (que coincide con su flagship de 30,43 GiB) |
| HumanEval+ | 88,4 % (145/164) | no disponible |
| KL divergence a 32K en BF16 | no disponible (valor absoluto) | 2,11× menor que una cuantización uniforme `4@64` |
| Velocidad de generación | 55,6 tok/s | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- RAM de carga en modo residente: ~23,78 GiB; ~24,23 GiB de payload en disco. Recomendado Mac de 32 GB (≈8 GiB de margen).
- RAM de carga en modo SSD-PLE (`2@32` en streaming desde NVMe): 16,64 GiB; ~18,24 GiB con 1,6k de contexto. Requiere `ulimit -n 4096` en macOS para abrir los 384 descriptores mmap de los 128 shards.
- GPU recomendadas: Apple Silicon (serie M) con al menos 32 GB unificados; no hay soporte MLX para GPUs NVIDIA/AMD ni datos de VRAM para CUDA.
- Cabe en GPU de consumo solo en el ecosistema Apple (Mac de 32 GB); no hay estimaciones para RTX 4090 u otras GPUs de consumo, dada la dependencia de MLX.
- Opciones de despliegue: `mlx-vlm` con soporte `qwen4_moe` (probado con commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` y `mlx 0.32.5`); vLLM, llama.cpp, Ollama y TGI no están soportados por este formato.
- Latencia y throughput: 55,6 tok/s reportados por el autor en Mac de 32 GB; latencia no disponible.
- Almacenamiento: 24,23 GiB de disco más los configs; el modo SSD-PLE requiere lectura desde NVMe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-3.66bpw (esta ficha) | 35,48 B cargados / 56,8 B en checkpoint | no disponible | GPQA-Diamond 73,2 %, HumanEval+ 88,4 %, 55,6 tok/s | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 35,48 B cargados | no disponible | referencia de cuantización del autor | Apache-2.0 | Hugging Face |
| precisit/Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD | 35,48 B cargados | no disponible | no disponible (línea unificada `6@32`, 15,63 GiB cargados) | Apache-2.0 | Hugging Face, MLX |
| precisit/Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD | 35,48 B cargados | no disponible | no disponible (línea unificada `6@32`, 22,50 GiB cargados) | Apache-2.0 | Hugging Face, MLX |

No hay datos de benchmarks de los modelos comparables en la información proporcionada; la comparación de contexto y rendimiento con alternativas de otros proveedores no está disponible.

## Limitaciones y advertencias

- Versión superada: el autor indica que esta release queda sustituida por la línea unificada `6@32` SSD-PLE (3,78bpw-SSD, 5,45bpw-SSD y 6,85bpw-SSD) para despliegues nuevos.
- Riesgo de alucinación no evaluado en la información proporcionada; se trata de una cuantización de un modelo conversacional sin datos de seguridad o fidelidad factual.
- Idiomas soportados no disponibles: no consta lista oficial de idiomas para esta variante ni evaluación multilingüe.
- Contexto máximo no disponible: solo se reportan mediciones a 32K; no se especifica el límite real de la ventana.
- Licencia Apache-2.0 permite uso comercial; sin embargo, la cuantización es de un tercero (`precisit`) y debe verificarse el cumplimiento de la licencia del modelo base y de los pesos derivados.
- Dependencia estricta de Apple Silicon y de una versión concreta de `mlx-vlm` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`) con `mlx 0.32.5`; no funciona en CUDA ni en entornos Linux estándar.
- Los pesos de la cabeza MTP se incluyen pero `mlx-vlm` los descarta al cargar, por lo que no se aprovecha esa capacidad.
- La cuantización `2@32` de la tabla PLE en modo residente consume ~7,15 GiB de RAM; sin el modo SSD-PLE, la memoria puede ser insuficiente en Macs de 24 GB o menos.
- El recuento de parámetros está marcado por Hugging Face como "alcance sin verificar"; no debe inferirse tamaño de pesos ni VRAM desde ese recuento, sino desde el payload de 24,23 GiB.
- Todos los benchmarks son autoinformados por el autor de la cuantización, sin revisión externa ni comparación con las versiones oficiales de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sucesor 3.78bpw-SSD: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD
- Sucesor 5.45bpw-SSD: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD
- Sucesor 6.85bpw-SSD: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD
- Visualización de asignación de bits en TensorLens: https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Repositorio `mlx-vlm` (commit de referencia): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
