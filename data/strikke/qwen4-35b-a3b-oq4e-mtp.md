# strikke/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantización mixta de precisión del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario strikke y generada con la herramienta oMLX 0.8.5 mediante el esquema oQ4e (nivel 4 de oQ con asignación de capas guiada por imatrix). El objetivo es hacer viable en Apple Silicon un modelo MoE multimodal de gran tamaño mediante una distribución de bits por capa que preserva en mayor precisión las proyecciones más sensibles a la cuantización.

El modelo base es un transformer MoE de tipo Qwen4MoeForConditionalGeneration con 40 capas, 256 expertos enrutados (8 activos) y unos 3.000 millones de parámetros activos en el decodificador. Además del decodificador MoE, incluye una tabla de embeddings n-gram PLE de 20.480 millones de parámetros, una cabeza MTP (multi-token prediction) y un torre de visión, lo que eleva el total a 56.823 millones de parámetros y un contexto declarado de 1.048.576 posiciones.

La relevancia de esta ficha radica en que el checkpoint incorpora optimizaciones específicas de runtime (MTP con profundidad adaptativa 3, prefill con activaciones INT8, caché KV de 8 bits y offload de la tabla PLE a SSD mediante mmap) que reducen el uso de memoria residente a unos 21 GB y aceleran el prefill de prompts largos. Todo ello mantiene el model_type oficial qwen4_moe, sin necesidad de shims de compatibilidad, y conserva la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE con atención lineal por regla delta, GDN/QSA, hyper-connections y torre de visión) |
| Parametros totales | 56.823.261.843 (34,0 B decodificador MoE + 20,48 B tabla PLE + 0,86 B MTP + 0,45 B visión) |
| Parametros activos | Aproximadamente 3 B en el decodificador MoE (8 de 256 expertos enrutados) |
| Longitud de contexto | 1.048.576 posiciones (RoPE, mRoPE-interleaved) |
| Tipos de cuantizacion | Afín 4 bits grupo 32 (tabla PLE), afín 4 bits grupo 64 (expertos enrutados y la mayor parte de GDN/atención), afín 8 bits grupo 64 (embed_tokens, hyper-connections, shared_expert_gate, in_proj_z), afín 8 bits grupo 128 (MLP del experto compartido), afín 6 bits grupo 64 (lm_head), BF16 (torre de visión); media efectiva de 4,958 bits/peso |
| Idiomas soportados | Inglés, chino y multilingüe (según etiquetas del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 35,22 GB en disco; 32,8 GiB), librería MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 40 capas, 256 expertos enrutados de los que se activan 8 por token, y un experto compartido. Incorpora mecanismos de atención lineal basados en regla delta (GDN/QSA) junto con proyecciones de hyper-conexión, y una tabla de embeddings n-gram PLE de 10 millones de entradas por 2048 dimensiones en la capa 2. La torre de visión permite el pipeline image-text-to-text. El contexto de 1.048.576 posiciones se gestiona con RoPE y mRoPE intercalado.

Esta publicación no entrena el modelo desde cero: es una cuantización del checkpoint oficial Qwen/Qwen4-35B-A3B, por lo que los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al modelo original y no se detallan en la información proporcionada. La innovación técnica de esta ficha es la asignación de precisión por capa: las proyecciones más sensibles (hyper-connections, in_proj_z de la atención lineal, experto compartido y lm_head) se mantienen en 6-8 bits, mientras que los expertos enrutados bajan a 4 bits. Se preserva la cabeza MTP de profundidad 3 (Lightning multi-token prediction) y se separa la tabla PLE para permitir su mmap desde SSD.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (etiquetas think gestionadas por el runtime).
- Respuestas multimodales image-text-to-text gracias a la torre de visión en BF16.
- Decodificación especulativa mediante la cabeza MTP con profundidad adaptativa de hasta 3 tokens y una tasa de aceptación medida del 82,9 %.
- Prefill acelerado con activaciones INT8 (A8) para los expertos enrutados en prompts de más de 128 tokens.
- Soporte multilingüe declarado para inglés, chino y otros idiomas.
- Caché KV de 8 bits afín (turboquant) con aproximadamente la mitad del footprint de BF16.
- Offload de la tabla PLE a SSD mediante mmap, reduciendo la memoria residente a unos 21 GB.
- Compatibilidad con tokenizer oficial sin trust_remote_code.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agente multi-paso.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo puede procesar imágenes y texto en un equipo de sobremesa con 64 GB de memoria unificada, usando el offload de PLE para mantener unos 21 GB residentes y liberar memoria para el resto del sistema.
- Análisis de documentos largos con contexto de hasta 1.048.576 posiciones: útil para resumir contratos, informes o bases de código extensas en una sola pasada, aprovechando el prefill INT8 que duplica la velocidad en prompts largos.
- Generación de código asistida en local: el decodificador MoE de 3 B activos permite respuestas rápidas (85,4 tok/s en decodificación greedy corta sobre M5 Pro) para autocompletado y explicación de fragmentos en entornos sin conexión.
- Prototipado de agentes conversacionales multi-turno: la ventana de contexto amplia y el modo thinking permiten mantener historiales extensos y razonamientos intermedios, aunque el soporte de tool calling no está documentado.
- Investigación en cuantización y decodificación especulativa: el checkpoint sirve como referencia reproducible para medir el impacto de la asignación mixta de bits y de MTP con profundidad 3 sobre precisión y latencia.
- Procesamiento de imágenes con descripción textual: la torre de visión en BF16 permite tareas de captioning, extracción de información de capturas o moderación visual en pipelines locales.
- Evaluación comparativa de modelos MoE en hardware de consumo: útil para estudiar el equilibrio entre precisión (MMLU 73,4 % con A8 en 500 muestras) y requisitos de memoria en GPUs unificadas.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del autor sobre Apple M5 Pro con 64 GB y oMLX 0.8.5, no de una evaluación estandarizada completa.

| Metrica | Valor |
|---|---|
| MMLU (500 muestras, con A8) | 73,4 % |
| MMLU (500 muestras, sin A8) | 71,2 % |
| MMLU (build oQ4e de 0.8.4) | 70,0 % |
| Prefill, prompt de 6.850 tokens (0.8.5) | 2,88 s (2.382 tok/s) |
| Prefill, prompt de 6.850 tokens (0.8.4) | 5,77 s (1.187 tok/s) |
| Decodificación greedy corta, 64 tokens (0.8.5) | 85,4 tok/s |
| Decodificación greedy corta, 64 tokens (0.8.4) | 26,1 tok/s |
| Aceptación de borradores MTP (0.8.5) | 82,9 % |
| Aceptación de borradores MTP (0.8.4) | 73,7 % |
| Mejora media con thinking activado (500 muestras) | +8,6 puntos |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- Memoria: 35,22 GB en disco; aproximadamente 34 GB residentes sin offload y unos 21 GB residentes con qwen4_ple_ssd_offload activado.
- Hardware objetivo: Apple Silicon con MLX ≥ 0.29 y oMLX ≥ 0.8.5; medido en un M5 Pro con 64 GB de memoria unificada.
- GPU NVIDIA: no se documenta soporte en la información disponible; el checkpoint está empaquetado para MLX, no para CUDA.
- GPU de consumo: no aplica en el formato actual; requiere memoria unificada de Apple Silicon, no VRAM de tarjeta gráfica dedicada.
- Despliegue: oMLX 0.8.5 o superior con el runtime qwen4_exp; mlx-lm y mlx-vlm por sí solos no pueden cargar Qwen4 según el autor.
- Latencia y throughput: 2.382 tok/s en prefill de 6.850 tokens y 85,4 tok/s en decodificación greedy corta sobre M5 Pro con las optimizaciones activadas.
- Caché KV: 8 bits afín por defecto, con opción de almacenar la copia paginada en SSD mediante cache.ssd_cache_dir.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (esta ficha) | 56,82 B | ~3 B | 1.048.576 | Apache-2.0 | safetensors MLX 4,96 bits/peso | Hugging Face, 592 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,82 B | ~3 B | 1.048.576 | Apache-2.0 | safetensors BF16 | Hugging Face |
| Build oQ4e de oMLX 0.8.4 | 56,82 B | ~3 B | 1.048.576 | Apache-2.0 | safetensors MLX | Referencia interna del autor |

No se dispone en la información proporcionada de comparaciones con otros modelos MoE multimodales de tamaño similar (por ejemplo, variantes de la familia Qwen-VL o Mixtral) en cuanto a benchmarks estandarizados, por lo que la comparativa se limita al modelo base y a la versión previa del mismo esquema de cuantización.

## Limitaciones y advertencias

- El modelo solo se ha validado en Apple Silicon con MLX y oMLX ≥ 0.8.5; no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA.
- La evaluación publicada se limita a 500 muestras de MMLU; no hay datos de HumanEval, GSM8K, MMMU ni otros benchmarks que permitan estimar la degradación en código, matemáticas o visión.
- La cuantización a 4 bits en los expertos enrutados puede degradar tareas sensibles a precisión numérica; el autor solo reporta el impacto agregado en MMLU.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, lo que limita su uso en pipelines automatizados que dependan de estas capacidades.
- El modo thinking está activado por defecto y añade latencia y tokens de salida; debe desactivarse explícitamente si no se necesita razonamiento intermedio.
- El offload de PLE a SSD depende del rendimiento del almacenamiento; en discos lentos la latencia de acceso a la tabla n-gram puede degradarse.
- Los sesgos conocidos del modelo base no se detallan en la información disponible; al ser una cuantización, hereda los del checkpoint original.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para esta versión.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de oMLX.
- El repositorio tiene muy poca tracción (1 like, 592 descargas) y fue creado en diciembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
