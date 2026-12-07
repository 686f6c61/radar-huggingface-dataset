# r0b0tlab/Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3

## Resumen

Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3 es una versión cuantizada del modelo Qwen/Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud), publicada por el usuario r0b0tlab. La cuantización se ha realizado en formato EXL3 mediante la herramienta REXL3, con un método propio de precisión mixta denominado SAGE (no publicado) que asigna anchos de 4 a 8 bits por capa según el tipo de proyección. El resultado son 5,89 bits por peso de media y un peso total de ficheros de modelo de 28,86 GB, pensado para servirse en un único NVIDIA DGX Spark (GB10).

El modelo base es un MoE con arquitectura híbrida: combina capas de atención dispersa con capas Gated DeltaNet (atención lineal), además de una torre de visión y una cabeza de predicción multi-token. El pack incluye además una tabla de embeddings n-gram de 160.003.584 filas por 128 dimensiones, que ocupa 40,96 GB en forma exacta o 20,80 GB codificada a 8 bits, y que REXL3 utiliza cuando está presente.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantización agresiva (por debajo de 6 bits por peso) sobre un MoE de nueva generación; por otro, el autor aporta métricas de divergencia KL frente al modelo en fp32 que sitúan al pack al mismo nivel que los pesos originales servidos en bf16, lo que permite evaluar la pérdida de calidad con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención dispersa + Gated DeltaNet), con torre de visión y cabeza de predicción multi-token |
| Parametros totales | 14.421.543.408 (según safetensors del pack); el nombre del modelo base indica 35B-A3B |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1`, precisión mixta SAGE de 4 a 8 bits por capa; media de 5,89 bpw (5,94 incluyendo la cabeza MTP); tabla n-gram en forma exacta o codificada a 8 bits |
| Idiomas soportados | no disponible (la calibración usó texto en inglés, chino y multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards + índice), librería `rexl3` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con dos mecanismos de atención combinados: capas de atención dispersa (sparse attention, con proyecciones q, k, v, output e indexer) y capas Gated DeltaNet, un esquema de atención lineal con proyecciones de entrada qkv y z y proyección de salida. Los expertos enrutados se almacenan uno por tensor (256 por capa) y hay un experto compartido por capa. El pack incluye además una cabeza de predicción multi-token (778 lineales, cuantizada a 8 bits) y una torre de visión que se mantiene en bf16/f16 sin cuantizar.

La cuantización se aplicó a 30.981 lineales del cuerpo del modelo y de la cabeza de salida, con anchos que varían por tipo de proyección: los expertos enrutados usan entre 4 y 8 bits, el experto compartido entre 4 y 8 bits, las proyecciones de Gated DeltaNet entre 4 y 7 bits, la atención dispersa entre 4 y 8 bits y el indexer a 8 bits. La calibración se hizo con 524.288 tokens (256 filas de 2.048) de texto enciclopédico en inglés, chino y multilingüe, libros, código, texto estructurado y conversaciones de chat y tool calls renderizadas con la plantilla del propio modelo. Los embeddings de tokens, normas, pesos del router, parámetros de hiperconexión y la torre de visión se conservan sin cuantizar. La tabla n-gram se incluye en dos formas: exacta y codificada a 8 bits con un trellis EXL3 por fila de 128, con error cuadrático relativo de 1,9e-5 sobre la tabla completa.

## Capacidades

- Generación de texto y conversación multi-turno en el pipeline `text-generation`.
- Razonamiento y soporte de tool calling: la plantilla de chat incluye etiquetas think y etiquetas tool_call/tool_response, y la calibración cubrió conversaciones de tool calls.
- Capacidades multimodales: el pack conserva la torre de visión del modelo base en bf16/f16, por lo que mantiene la entrada de imagen del original.
- Predicción multi-token mediante la cabeza MTP incluida en el pack.
- Capacidades multilingües heredadas del modelo base (la calibración incluyó inglés, chino y otros idiomas).
- Uso como modelo de referencia para experimentos de cuantización extrema en MoE.

## Casos de uso

- Despliegue en un único DGX Spark (GB10): el pack está empaquetado específicamente para el runtime `qwen4_moe` de REXL3, de modo que permite servir un MoE de gran tamaño en un nodo con memoria unificada limitada.
- Evaluación de cuantización en producción: las métricas de KL y top-1 agreement permiten comparar el impacto de SAGE frente a servir el modelo original en bf16 antes de adoptarlo en un pipeline real.
- Asistentes conversacionales con tool calling: la plantilla de chat conserva las etiquetas de tool call y tool response, lo que facilita integrar el modelo en flujos de agentes que invocan APIs externas.
- Procesamiento de documentos con imagen: la torre de visión sin cuantizar permite tareas de extracción y descripción de imágenes dentro de un flujo multimodal.
- Búsqueda y recuperación con n-gram: la tabla n-gram de 160 millones de filas puede usarse para tareas de recuperación léxica o de memoria asociativa dentro del runtime REXL3.
- Investigación en compresión de modelos: el desglose de anchos por tipo de capa y el método SAGE sirven como referencia para estudiar qué proyecciones toleran más bits de compresión.
- Generación de código y texto estructurado: la calibración incluyó código y texto estructurado, por lo que el pack está orientado a ese tipo de cargas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo original en fp32, no benchmarks de tareas estándar:

| Metrica | Este pack (5,89 bpw) | Original en bf16 | Pack con tabla n-gram codificada |
|---|---|---|---|
| KL divergence, media | 0,097 | 0,100 | 0,058 |
| KL divergence, mediana | 0,0045 | 0,0042 | 0,0016 |
| Top-1 agreement | 91,2% | 90,9% | 94,1% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los ficheros del modelo ocupan 28,86 GB; con la tabla n-gram exacta (40,96 GB) el total supera los 69 GB, y con la codificada (20,80 GB) ronda los 49,7 GB. El peso total del repositorio es de 90,6 GB.
- GPU recomendada: NVIDIA DGX Spark (GB10), el objetivo declarado por el autor. No se especifican otras GPU compatibles.
- GPU de consumo: no se documenta soporte para RTX 4090 u otras tarjetas consumer; el pack está empaquetado para el loader de REXL3 y el runtime `qwen4_moe`.
- Opciones de despliegue: exclusivamente REXL3 (rama de desarrollo) con el runtime `qwen4_moe`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3 | 14,4B (pack safetensors) | no disponible | EXL3 5,89 bpw | Apache-2.0 | safetensors / REXL3 |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (según nombre) | no disponible | bf16/fp16 | Apache-2.0 | safetensors |
| Alternativas de cuantizacion EXL3 de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros packs cuantizados comparables del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- El método SAGE de precisión mixta no está publicado, por lo que la reproducibilidad de la cuantización no está garantizada.
- El pack solo es servible con REXL3 (rama de desarrollo) y el runtime `qwen4_moe`; no hay soporte documentado para otros motores de inferencia.
- La tabla n-gram exacta añade 40,96 GB al despliegue; la variante codificada reduce el tamaño pero introduce una ligera pérdida adicional (KL media 0,058 frente a 0,097).
- Las métricas de calidad se limitan a divergencia KL y top-1 agreement sobre 65.536 posiciones; no hay evaluación en tareas downstream.
- El número de parámetros del pack safetensors (14,4B) no coincide con el nombre del modelo base (35B-A3B); conviene verificar la configuración antes de asumir equivalencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del pack cuantizado en producción.
- El tokenizer modifica `added_tokens`: 243 ids de control reservados y las etiquetas think, tool_call y tool_response dejan de marcarse como especiales, lo que puede afectar a pipelines que dependan del tokenizer original.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime REXL3: https://github.com/REXL3/REXL3
