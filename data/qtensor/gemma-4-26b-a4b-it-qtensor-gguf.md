# Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF

## Resumen

`Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` es una cuantización GGUF del modelo `google/gemma-4-26B-A4B-it`, un transformer multimodal de tipo MoE (mixture of experts) con 25.233.142.046 parámetros totales y 4B parámetros activos. La distribuye el usuario Qtensor (bajo la marca QTensor / ZeroFold) con una mezcla de sensibilidad de cuantizaciones `MXFP4 + IQ3_S + Q8_0`, sin reentrenamiento, orientada a GPUs de consumo de 16 GB.

El paquete incluye el archivo de pesos `gemma-4-26B-A4B-it-QTensor-16G-MXFP4.gguf` (12,5412 GiB) y el proyector de visión `mmproj-Q8_0.gguf` (0,7510 GiB), con soporte de entrada image-text-to-text. Está pensado para ejecutarse en `llama.cpp`, LM Studio y Ollama, e incluye recetas de despliegue y una matriz de benchmarks verificada en una RTX 5080 de 16 GB con Windows.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 26B parámetros con visión activada íntegramente en GPU de 16 GB, manteniendo una precisión reportada de 88/100 en MATH-500 (SymPy) y 48/50 en HumanEval, con throughput de 150,28 tok/s a contexto de 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); modelo base Gemma 4 26B-A4B |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (según denominación A4B del modelo base) |
| Longitud de contexto | 8.192 tokens en la configuración de referencia (ampliable con ajustes de KV cache; el modelo base puede soportar más, no disponible en la información) |
| Tipos de cuantizacion | MXFP4 + IQ3_S + Q8_0 (mezcla por sensibilidad); proyector de visión Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-QTensor-16G-MXFP4.gguf` + `mmproj-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer de mezcla de expertos (MoE) con 25,2B parámetros totales y 4B activos por token, con capacidad multimodal de entrada de imagen y texto. La variante publicada por Qtensor es una cuantización GGUF de precisión mixta seleccionada por sensibilidad, que combina MXFP4, IQ3_S y Q8_0 según la importancia de cada capa o tensor, sin reentrenamiento ni ajuste fino posterior. El proyector de visión se mantiene en Q8_0 para preservar la calidad de la rama visual.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones específicas del modelo base más allá de su naturaleza MoE y multimodal. La cuantización se verificó con paridad 1:1 de IDs de entrada (`/tokenize`, 216/216, sin doble `<bos>`) y decodificación greedy determinista (`do_sample=False`, `temperature=0.0`, `top_k=1`, `seed=42`, `enable_thinking=False`).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y de cadena de pensamiento (CoT): la model card reporta 4/5 en pruebas de estabilidad CoT de 4K sin bucles de repetición ni NaN.
- Generación de código: 48/50 en HumanEval con ejecución en sandbox de Python.
- Comprensión de imágenes (image-text-to-text) mediante el proyector `mmproj-Q8_0.gguf`.
- Soporte de modo thinking mediante etiquetas think (desactivado en los benchmarks con `enable_thinking=False`).
- Compatibilidad con `llama.cpp` (`--jinja` para plantillas de chat), LM Studio y Ollama.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.

## Casos de uso

- Asistente multimodal en escritorio: con el proyector de visión Q8_0 y 14,4 GiB de VRAM pico, el modelo puede analizar capturas de pantalla, diagramas o documentos escaneados en una GPU de 16 GB, manteniendo 100 % de los 31/31 capas en GPU.
- Generación de código asistida en IDE local: el rendimiento de 96 % en HumanEval y el soporte de plantillas Jinja en `llama.cpp` permiten integrarlo en flujos de autocompletado y revisión de código sin salida a la nube.
- Resolución de problemas matemáticos de nivel avanzado: el 88/100 en MATH-500 (SymPy) y 82 % estricto lo hacen adecuado para tutoría o verificación simbólica en pipelines educativos.
- Agente conversacional con contexto largo: los 8K tokens de contexto y 150,28 tok/s a 8K permiten conversaciones multi-turno con historial extenso en hardware de consumo.
- Procesamiento de documentos con imagen y texto: combinando la rama visual y el LLM en un único servidor `llama-server`, se pueden extraer datos de formularios o facturas escaneadas.
- Despliegue en edge AI / estaciones de trabajo: con 12,54 GiB de pesos y 0,75 GiB de proyector, cabe en GPUs de 16 GB (RTX 5080, RTX 4080, etc.) y se puede servir vía Ollama con API compatible con OpenAI en `localhost:11434`.
- Evaluación comparativa de cuantizaciones: el repositorio incluye trazas Parquet por problema en `Qtensor/gemma-4-edge-benchmarks`, útil para reproducir y comparar variantes de cuantización.

## Benchmarks y rendimiento

Resultados reportados en la model card para la variante `QTensor-16G-MXFP4` en RTX 5080 (16 GB, Windows WDDM), decodificación greedy determinista, contexto 8K:

| Metrica | Resultado |
|---|---|
| MATH-500 (SymPy, 100 problemas niveles 3-5) | 88/100 (88 %) |
| MATH-500 estricto | 82 % (+5 % frente a Unsloth `UD-IQ4_NL`) |
| HumanEval (50 problemas Python, sandbox) | 48/50 (96 %) |
| CoT 4K (5 prompts) | 4/5, 0 bucles de repetición, 0 NaN |
| Throughput 512 tokens | 163,57 tok/s (`-ngl 99 --fit off`) |
| Throughput 8K tokens | 150,28 tok/s (`-ngl 99 --fit off`) |
| Throughput 8K con `--fit on` (por defecto) | 117,93 tok/s |
| VRAM pico 8K (100 % GPU) | 14,4177 GiB |
| VRAM pico 8K (`--fit on`) | 13,9118 GiB |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,42 GiB pico a 8K con visión y 100 % GPU (`-ngl 99 --fit off`); 13,91 GiB pico con `--fit on` (3 capas MoE parciales en CPU); 13,49 GiB pico en modo solo texto.
- GPU recomendadas: RTX 5080 de 16 GB verificada; cualquier GPU de 16 GB o más (RTX 4080, RTX 4090, A100, H100) debería funcionar con mayor margen. En GPUs de menos de 16 GB habría que reducir contexto o cuantizar la KV cache (`-ctk q8_0 -ctv q8_0`).
- Cabe en GPU de consumo: sí, en 16 GB con visión activada; en Windows conviene usar `-ngl 99 --fit off` para evitar el offload parcial de MoE a RAM del host.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj` y `--jinja`), LM Studio (con `mmproj-Q8_0.gguf` y GPU Offload al máximo), Ollama (`ollama run hf.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF`; para visión usar `llama.cpp` o LM Studio).
- Latencia y throughput: 150,28 tok/s a 8K y 163,57 tok/s a 512 en RTX 5080 con `-ngl 99 --fit off`; 117,93 tok/s a 8K con `--fit on`.
- Consejo de memoria: en GPUs de 16 GB con VRAM compartida (navegador, IDE) o para 16K+ de contexto, usar `--fit-target 512` o KV cache cuantizada `-ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` (esta ficha) | 25,2B totales / 4B activos | 8K (config. de referencia) | MATH-500 88 %, HumanEval 96 % | Apache 2.0 | GGUF en HF; llama.cpp, LM Studio, Ollama |
| `google/gemma-4-26B-A4B-it` (base) | 25,2B totales / 4B activos | no disponible | no disponible en la información | Apache 2.0 (licencia Gemma 4) | Pesos originales en HF |
| `Qtensor/gemma-4-26b-a4b-it-qtensor` (PyTorch/Triton v0.04) | 25,2B totales / 4B activos | no disponible | Igual o superior al GGUF según la model card (empate en MATH-500 SymPy) | Apache 2.0 | PyTorch/Triton en HF |
| Unsloth `UD-IQ4_NL` (variante GGUF del mismo base) | 25,2B totales / 4B activos | no disponible | MATH-500 estricto 5 % inferior a esta variante | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría (MoE multimodal de ~26B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la model card; los benchmarks son de matemáticas y código, no de fidelidad factual.
- Limitaciones de contexto o idioma: la configuración verificada usa 8K tokens; el soporte multilingüe no está documentado. El modo thinking está desactivado en los benchmarks (`enable_thinking=False`), por lo que su comportamiento con etiquetas think activas no está verificado.
- Restricciones de licencia: Apache 2.0 con enlace a la licencia específica de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los términos de uso de Gemma 4 antes de uso comercial.
- Caveats de producción: en Windows con `--fit on` (por defecto), 3 capas MoE parciales se descargan a RAM del host y el throughput baja de 150,28 a 117,93 tok/s a 8K; para 100 % GPU usar `-ngl 99 --fit off`. En Ollama no se documenta el soporte de visión con `mmproj-Q8_0.gguf`; para multimodal hay que usar `llama.cpp` o LM Studio. La cuantización MXFP4 + IQ3_S puede degradar tareas distintas de matemáticas y código no cubiertas por los benchmarks.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante PyTorch/Triton v0.04: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Colección QTensor — Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Dataset de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Proyector de visión: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF/resolve/main/mmproj-Q8_0.gguf
