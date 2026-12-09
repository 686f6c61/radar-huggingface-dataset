# webmp3/Unofficial-Qwen4-25B-A3B-GGUF

## Resumen

Unofficial-Qwen4-25B-A3B es una derivación comunitaria y no oficial de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) dispersa publicado por el equipo Qwen. Esta variante, mantenida por el usuario webmp3, reduce la huella del tronco MoE de 24,72 GB a 17,41 GB (aproximadamente un 30 % menos) mediante reducción selectiva de capacidad y calibración ligera de pesos tras la compresión, manteniendo el presupuesto de aproximadamente 3B de parámetros activos por token y la arquitectura de atención híbrida lineal/completa (`qwen4exp`) del modelo base.

El modelo se distribuye exclusivamente en formato GGUF, en dos shards, y está pensado para ejecutarse en GPUs de consumo mediante llama.cpp. Conserva la tabla de búsqueda de tokens original (segundo shard, sin modificar) y el proyector de visión `mmproj-F16.gguf`, por lo que mantiene compatibilidad con el pipeline multimodal del modelo base. Está ajustado para uso multilingüe (inglés, alemán y chino), código, tool calling y razonamiento numérico.

Es relevante ahora porque permite desplegar un MoE de gran tamaño con solo ~3B de parámetros activos en tarjetas de 12 o 24 GB, algo que el modelo base cuantizado en Q4_K_XL no permite con comodidad. La licencia es Apache 2.0, aunque el autor advierte explícitamente de que no es un lanzamiento oficial del equipo Qwen y de que ninguna de las mediciones de ajuste a GPU se ha probado en hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa con atención híbrida lineal/completa (familia `qwen4exp`) |
| Parámetros totales | 45.445.182.592 (dato de safetensors del modelo base); variante compacta de 25B nominales |
| Parámetros activos | ~3B por token |
| Longitud de contexto | No disponible (el comportamiento en contexto largo no se volvió a probar en esta variante) |
| Tipos de cuantización | Q4_K_XL (mezcla dinámica Unsloth), GSQ-IQ2_S (basada en GSQ-RCO de ISTA-DASLab) |
| Idiomas soportados | Inglés, alemán, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) más `mmproj-F16.gguf` para visión |

## Arquitectura y entrenamiento

La arquitectura es una MoE dispersa con 40 capas en el tronco y atención híbrida que combina capas lineales y de atención completa (identificador `qwen4exp`). El modelo conserva 176 expertos en la edición Q4_K_XL y en la GSQ-IQ2_S, y mantiene la tabla de predicción por capas (n-gram table, `per_layer_token_embd`) del modelo base sin modificar, en el segundo shard de 11,52 GB. La reducción de capacidad se aplica al tronco de 40 capas, no a la tabla de tokens ni al proyector de visión.

El proceso de construcción parte de Qwen/Qwen4-35B-A3B en cuantización UD-Q4_K_XL y aplica reducción selectiva de capacidad seguida de calibración ligera de pesos tras la compresión. La edición GSQ-IQ2_S no recuantiza: reutiliza el archivo IQ2_S de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, conserva los mismos 176 expertos y elimina la capa de predicción no utilizada. La mezcla de tipos de tensor en Q4_K_XL, medida por bytes en el primer shard, es aproximadamente 27-29 % Q4_K, 33-35 % Q5_K, 23 % Q6_K y 11-14 % Q8_0; el segundo shard es IQ4_NL. En la edición GSQ-IQ2_S la mezcla es aproximadamente 25 % IQ3_S, 16 % IQ2_XXS, 15 % IQ2_XS, 9 % IQ2_S, 5 % IQ1, 12 % BF16, 6 % Q5_K, 5 % Q8_0 y 3,6 % IQ4_XS. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento numérico y matemático, según el ajuste declarado por el autor.
- Generación de código.
- Tool calling y function calling.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües en inglés, alemán y chino.
- Soporte de visión mediante el proyector `mmproj-F16.gguf` heredado del modelo base.
- Modo de razonamiento con etiquetas think (heredado de la familia Qwen4; no verificado en esta variante).
- Compatibilidad de tokenizador: fija `tokenizer.ggml.pre = "qwen35"` para cargar directamente en compilaciones actuales de llama.cpp (Vulkan/CPU) sin `--override-kv`.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: la edición GSQ-IQ2_S deja unos 8,1 GiB de pesos en la tarjeta y unos 3,9 GiB para contexto y buffers, lo que permite ejecutar un MoE de ~3B activos en una RTX 3060 de 12 GB o similar.
- Despliegue en GPU de 24 GB: la edición Q4_K_XL ocupa 15,9 GiB en la tarjeta y deja unos 8,1 GiB para contexto, adecuada para una RTX 4090 con ventanas de contexto medias.
- Asistente de código en local: el ajuste declarado para código y tool calling permite integrarlo en editores o pipelines de CI/CD que invoquen herramientas externas mediante function calling.
- Atención al cliente multilingüe: cubre inglés, alemán y chino en un mismo modelo, útil para soporte automatizado en entornos europeos.
- Procesamiento de documentos con visión: el proyector `mmproj-F16.gguf` (~0,9 GB) permite tareas de imagen-texto si se mantiene en GPU, con un coste adicional de unos 0,8 GiB de VRAM.
- Inferencia en CPU con tabla n-gram en disco: llama.cpp (b12973 y posteriores) lee la tabla de 11,52 GB directamente del SSD mediante memory-mapped file, de modo que un equipo con NVMe rápido y RAM libre puede ejecutar el modelo sin cargar toda la tabla en memoria.
- Experimentación e investigación: al ser una variante compacta con licencia Apache 2.0, sirve para probar arquitecturas MoE con atención híbrida en hardware limitado.

## Benchmarks y rendimiento

El autor reporta una única métrica de calidad: la edición Q4_K_XL obtiene una divergencia KL (KLD) de 0,102 respecto al original, descrita como la más cercana al modelo base en sus pruebas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y las afirmaciones de benchmark de ISTA-DASLab no fueron verificadas por el autor de esta variante.

| Métrica | Valor | Contexto |
|---|---|---|
| KLD vs. original (Q4_K_XL) | 0,102 | Medición propia del autor |
| KLD vs. original (GSQ-IQ2_S) | No disponible | No reportado |
| MMLU, HumanEval, GSM8G | No disponible | Sin datos publicados |

## Requisitos de hardware

- VRAM estimada (Q4_K_XL): 17,12 GB de pesos en GPU (15,9 GiB); shard total 28,93 GB, de los cuales 11,52 GB de tabla n-gram permanecen en SSD y 0,29 GB de embedding de tokens en RAM.
- VRAM estimada (GSQ-IQ2_S): 8,70 GB de pesos en GPU (8,1 GiB); shard total 21,24 GB, con 11,52 GB de tabla en SSD y 1,02 GB de embedding en RAM.
- GPU recomendadas: 24 GB (RTX 4090, A10G, L4 de 24 GB) para Q4_K_XL; 12 GB (RTX 3060, RTX 4070) para GSQ-IQ2_S. En 16 GB con Q4_K_XL solo quedarían 0,1 GiB libres, insuficiente para contexto salvo derivar expertos a RAM con `--n-cpu-moe N`.
- Cabe en GPU de consumo: sí, en 12 GB con GSQ-IQ2_S y en 24 GB con Q4_K_XL. La edición de 8 GB (repositorio de 19B) no se probó en tarjeta real y solo admite contexto corto.
- Opciones de despliegue: llama.cpp (b12973 o superior, con `-ngl 99` y `--lazy-mode auto` por defecto para tensores de más de 4 GiB). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no medidos. El autor no midió la velocidad de lectura de la tabla desde el SSD; recomienda NVMe rápido y RAM libre como caché del sistema operativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Unofficial-Qwen4-25B-A3B (esta variante) | ~25B nominales, ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Compactación comunitaria, KLD 0,102 en Q4_K_XL |
| Qwen/Qwen4-35B-A3B (base) | 45,4B totales, ~3B activos | No disponible | Apache 2.0 | Pesos originales y GGUF (unsloth) | Referencia de calidad; tronco MoE de 24,72 GB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35B nominales, ~3B activos | No disponible | Apache 2.0 | GGUF | Cuantización GSQ-RCO; fuente del archivo IQ2_S reutilizado |
| webmp3/Unofficial-Qwen4-19B-A3B-GGUF | ~19B nominales, ~3B activos | No disponible | Apache 2.0 | GGUF | Variante hermana aún más pequeña (shard 1 de 13,39 GB) |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del KLD reportado para Q4_K_XL.

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento del equipo Qwen y no cuenta con su respaldo ni validación.
- Ninguna de las mediciones de ajuste a GPU se probó en hardware real; los tamaños proceden de las cabeceras de los archivos en el Hub.
- El comportamiento en contexto largo no se volvió a probar tras la compactación.
- La calidad puede degradarse respecto al base; el único indicador es un KLD de 0,102 en Q4_K_XL, sin benchmarks de tareas.
- La edición de 8 GB no se probó en tarjeta de 8 GB y solo admite contexto corto.
- El rendimiento depende de la velocidad del SSD para leer la tabla n-gram de 11,52 GB; no se midió.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a modelos de lenguaje de esta familia.
- Idiomas limitados a inglés, alemán y chino; el castellano no figura entre los idiomas declarados.
- La licencia Apache 2.0 permite uso comercial, pero al ser una derivación no oficial conviene verificar la licencia y condiciones del modelo base antes de producción.
- El shard 2 es idéntico entre ediciones; reutilizarlo requiere copiarlo y renombrarlo, lo que puede inducir a error si se mezclan archivos de distintas ediciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantización GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante hermana de 19B: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-GGUF
