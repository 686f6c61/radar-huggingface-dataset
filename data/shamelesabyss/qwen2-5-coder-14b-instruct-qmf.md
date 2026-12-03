# ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF

## Resumen

Qwen2.5-Coder-14B-Instruct-QMF es un artefacto de investigación publicado por el usuario ShamelesAbyss que contiene una representación comprimida del modelo Qwen2.5-Coder-14B-Instruct de Alibaba Qwen mediante el formato propietario QMF-v1 (Quantum Morph Format) y el runtime Q-Core del proyecto Quantum Morph Laboratory. No se trata de un checkpoint estándar de Transformers: incorpora únicamente tres artefactos QMF (INT3, INT2 y QMR-200), el tokenizador original de Qwen y ficheros de configuración, sin pesos BF16 Safetensors.

El modelo base es un transformer decoder-only de 14.770.033.664 parámetros con 48 capas, 40 cabezas de consulta y 8 cabezas KV, especializado en generación de código. La versión publicada fija la longitud de contexto en 1024 tokens (frente a los 32768 del modelo original), porque es el único contexto realmente probado por el autor. El resto de la configuración upstream se mantiene intacta.

Su relevancia es fundamentalmente metodológica: demuestra una vía de compresión extrema (hasta 2 bits efectivos por parámetro) sobre un modelo de código de 14B, con artefactos de entre 3,69 GB y 6,00 GB. No obstante, la licencia Apache 2.0 se hereda del modelo base, y el autor advierte explícitamente que es un bundle experimental no cargable por vLLM, llama.cpp, Transformers ni proveedores de inferencia de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 48 capas, 40 cabezas de consulta, 8 cabezas KV |
| Parámetros totales | 14.770.033.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (runtime-config-1024.json); el modelo base soporta 32768 pero no fue probado |
| Tipos de cuantización | INT3 Hadamard GPTQ, INT2 Hadamard GPTQ, QMR-200 GPTQ con ECHO sin VQ |
| Idiomas soportados | en (según model card; el modelo base es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | QMF (Quantum Morph Format) v1; no incluye Safetensors BF16 ni GGUF |

Artefactos publicados:

| Artefacto | Método | Tamaño | Bits efectivos/parámetro | SHA-256 |
|---|---|---:|---:|---|
| `int3.qmf` | INT3 Hadamard GPTQ | 6,00 GB | 3,251725 | `181e5c6a…475a5c3` |
| `int2.qmf` | INT2 Hadamard GPTQ | 4,16 GB | 2,251782 | `8b583c51…0071171` |
| `qmr200.qmf` | QMR-200 GPTQ con ECHO, sin VQ | 3,69 GB | 1,999998 | `5bd92f17…c2b2cd1` |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-14B-Instruct es un transformer decoder-only denso con 48 capas, 40 cabezas de atención de consulta y 8 cabezas KV (GQA), entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento sobre datos de código y ajuste con instrucciones. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La contribución de esta publicación no es un reentrenamiento, sino un pipeline de compresión post-hoc: cuantización GPTQ con transformada de Hadamard para INT3 e INT2, y una variante QMR-200 con técnica ECHO y sin vector quantization que alcanza 2 bits efectivos por parámetro. El checkpoint fuente está fijado a la revisión `aedcc2d42b622764e023cf882b6652e646b95671`. La única modificación sobre la configuración upstream es `max_position_embeddings`, reducido de 32768 a 1024. No se documentan innovaciones de decodificación especulativa, atención lineal ni RLHF/DPO adicionales.

## Capacidades

- Generación de código en Rust, Python y JavaScript, según las tareas evaluadas en el protocolo COLOSSUS.
- Depuración de código y razonamiento algorítmico (el artefacto INT3 resolvió 11 de 14 tareas objetivas del conjunto custom).
- Explicación de código e instrucciones de uso.
- Seguimiento de instrucciones, con cumplimiento literal de formato deficiente (1 de 14 generaciones cumplió el formato exigido).
- Generación de texto conversacional general (probado con un prompt de cocina).
- Salida en formato JSON bajo petición, aunque con tendencia a incluir fences Markdown.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en esta publicación.
- Capacidades multilingües: la model card declara únicamente inglés; el modelo base es multilingüe pero no se ha verificado en esta representación.

## Casos de uso

- Evaluación de técnicas de compresión extrema: el bundle permite reproducir los experimentos EXP-007 y EXP-008 del autor y comparar la fidelidad numérica de INT3, INT2 y QMR-200 sobre un modelo de código de 14B, usando el corpus de referencia corto y la métrica de ratio de perplejidad (1,01036 para INT3).
- Investigación sobre cuantización GPTQ con Hadamard: sirve para estudiar el impacto de la transformada de Hadamard y de la técnica ECHO en la retención de capacidad a 2-3 bits por parámetro, con artefactos verificables por SHA-256.
- Prototipado de asistentes de código en entornos con VRAM limitada: con 3,69-6,00 GB de pesos, el artefacto INT3 o QMR-200 puede ejecutarse en GPUs consumer (probado en RTX 4070 Laptop) para tareas de generación de fragmentos cortos dentro de 1024 tokens.
- Reproducción de resultados en hardware modesto: el runtime Q-Core con backend WGPU Full-Resident/Vulkan permite ejecutar el modelo en portátiles con GPU dedicada, útil para validar pipelines de inferencia antes de escalar a hardware mayor.
- Docencia y divulgación sobre formatos de cuantización: los tres artefactos con bits efectivos distintos (3,25 / 2,25 / 2,00) permiten ilustrar el compromiso entre tamaño, velocidad y calidad en un mismo modelo base.
- Benchmarking interno de runtimes alternativos: comparar Q-Core frente a vLLM o llama.cpp requiere primero portar el formato QMF, por lo que el bundle sirve como caso de estudio de interoperabilidad de formatos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los datos reportados son evaluaciones custom del autor:

| Prueba | Artefacto | Resultado |
|---|---|---|
| COLOSSUS (14 tareas objetivas) | INT3 | 11/14 superadas |
| Cumplimiento literal de formato | INT3 | 1/14 |
| Ratio de perplejidad candidato/referencia | INT3 | 1,01036 |
| Coincidencia top-1 next-token | INT3 | 107/125 (85,6%) |
| Throughput generación (827 tokens, 1549,21 s) | INT3 | 0,534 tokens/s (incluye prefill) |
| Test A: prompt de cena | INT3 | 1,079 tokens/s |
| Test A: prompt de cena | INT2 | 2,301 tokens/s |
| Test B: JSON estricto | INT3 | 0,365 tokens/s |
| Test B: JSON estricto | INT2 | 0,739 tokens/s |

El autor advierte que no se ejecutó una línea base BF16 autoregresiva, por lo que no se midió la retención de calidad frente al modelo sin comprimir. Los tokens/s incluyen procesamiento del prompt y no son velocidad de decodificación pura.

## Requisitos de hardware

- Pesos GPU-residentes para INT3: 5.687.212.304 bytes (5,30 GiB) según la contabilidad de Q-Core; no equivale a VRAM total.
- Pico de working-set del proceso: 13,08 GiB durante la construcción de INT3 y 12,80 GiB durante la evaluación (muestreo por proceso, no memoria del sistema).
- GPU probada: NVIDIA RTX 4070 Laptop GPU con backend WGPU Full-Resident/Vulkan.
- Cabe en GPUs consumer con al menos 8-12 GB de VRAM para los artefactos INT2 y QMR-200; INT3 requiere margen adicional por el working-set medido.
- Backend `cpu` disponible pero no fue el usado en los resultados EXP-008.
- Despliegue exclusivamente mediante el CLI de Q-Core del proyecto Quantum Morph Laboratory; no compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia observada: 0,365-2,301 tokens/s según artefacto y prompt, incluyendo prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen2.5-Coder-14B-Instruct-QMF (INT3) | 14,77B | 1024 (probado) | QMF | Apache 2.0 | Runtime Q-Core |
| Qwen2.5-Coder-14B-Instruct (base) | 14,77B | 32768 | Safetensors BF16 | Apache 2.0 | Transformers, vLLM, llama.cpp |
| Qwen2.5-Coder-14B-Instruct-GGUF (comunidad) | 14,77B | 32768 | GGUF | Apache 2.0 | llama.cpp, Ollama |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32768 | Safetensors BF16 | Apache 2.0 | Transformers, vLLM, llama.cpp |

La comparativa de rendimiento frente a estas alternativas no está disponible: el autor no publicó una línea base BF16 ni resultados en benchmarks estándar, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- No es un checkpoint estándar: no se puede cargar con Transformers, vLLM, llama.cpp, Ollama, TGI ni proveedores de inferencia de Hugging Face.
- Contexto limitado a 1024 tokens en la práctica; el contexto publicitado de 32768 no fue probado y excederlo puede producir comportamiento indefinido.
- Calidad degradada en el artefacto INT3: 3 de 14 tareas COLOSSUS fallaron (error de aserción en codificación de runs, respuesta de camino más corto con peso 7 en lugar de 4, y fence Markdown en respuesta que exigía JSON).
- El artefacto INT2 mostró respuestas incompletas que alcanzaron el límite de 384 tokens sin EOS y añadieron ingredientes no solicitados.
- Riesgo elevado de alucinación y de incumplimiento de formato en los tres artefactos; el autor reconoce que no se midió retención de calidad frente al BF16.
- Sesgos del modelo base Qwen2.5-Coder no evaluados en esta representación; la model card declara solo inglés, aunque el modelo base es multilingüe.
- Licencia Apache 2.0 heredada del modelo base, con atribución adicional requerida según ATTRIBUTION.md del repositorio.
- Throughput muy bajo (0,365-2,301 tokens/s incluyendo prefill) que lo hace inviable para producción interactiva.
- Resultados dependientes de hardware, drivers y build del runtime; el autor advierte que pueden diferir.
- Repositorio con solo 26 descargas y 1 like, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Runtime Q-Core (Quantum Morph Laboratory): https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Atribución del repositorio: https://huggingface.co/ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF/blob/main/ATTRIBUTION.md
