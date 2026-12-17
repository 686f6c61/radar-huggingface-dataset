# w732857315/nncoss-MNN-Pocket-0.3B

## Resumen

nncoss-MNN-Pocket-0.3B es un paquete de conversión del modelo MNN-Pocket-0.3B (desarrollado por taobao-mnn, basado en la arquitectura Qwen3) al formato propietario `.nncoss` del motor de inferencia nncoss, creado por el usuario w732857315. El modelo original tiene 0,3B de parámetros, 28 capas, dimensión oculta de 896, 14 cabezas de atención con 2 cabezas KV, head_dim de 64, FFN de 2560 y un vocabulario de 65.536 tokens con embeddings y capa de salida compartidos. Está orientado a ejecución en CPU y dispositivos de recursos limitados.

El repositorio distribuye tres variantes del mismo modelo: una versión f32 que descomprime exactamente el Q4_1 QAT oficial, una versión Q4 re-cuantizada al formato simétrico de 4 bits de nncoss (aproximadamente 4,25 bits por peso) y una versión Q8_0 convertida byte a byte desde el GGUF oficial. El objetivo declarado es servir de banco de pruebas para comparar el rendimiento del motor nncoss frente a llama.cpp y ncnn-MoE-Runtime con pesos idénticos.

La relevancia de este paquete es fundamentalmente técnica: demuestra que un modelo de 0,3B puede ejecutarse en CPU con velocidades de decodificación de 78-80 tokens/s en 6 hilos y 57-58 tokens/s en un solo hilo, con soporte de GPU Vulkan y modo híbrido CPU+GPU con resultados bit-exactos (0-ULP) respecto a CPU. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (28 capas, hidden 896, 14 cabezas de atención, 2 cabezas KV, head_dim 64, FFN 2560) |
| Parámetros totales | 0,3B (aproximadamente 300 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f32 (descomprimido del Q4_1 QAT), Q4 (4,25 bits/peso simétrico nncoss), Q8_0 (INT8 con bloques de 32 elementos, coeficientes f32) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (paquete único con decodificador y tokenizer.json embebido) |

## Arquitectura y entrenamiento

El modelo base MNN-Pocket-0.3B emplea una arquitectura transformer estándar de tipo Qwen3 con 28 capas, dimensión oculta de 896, 14 cabezas de atención con 2 cabezas KV (atención con query grouping), head_dim de 64, FFN de 2560 y vocabulario de 65.536 tokens con pesos de embedding y capa de salida compartidos (weight tying). El modelo original fue entrenado con Quantization-Aware Training (QAT), lo que permite que la versión Q4_1 mantenga calidad cercana a f32.

Los paquetes `.nncoss` no reentrenan el modelo: son conversiones del GGUF oficial. La variante f32 descomprime tensor a tensor el Q4_1 QAT oficial a f32, la variante Q4 re-cuantiza esos pesos f32 al formato simétrico de 4 bits de nncoss, y la variante Q8_0 convierte byte a byte el GGUF Q8_0 oficial conservando los códigos INT8 y expandiendo los coeficientes f16 a f32. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable está en el motor nncoss, no en el modelo: soporte de GPU Vulkan y modo híbrido CPU+GPU con resultados bit-exactos (0-ULP) respecto a CPU, y una implementación de kernels cuantizados que en pruebas de CPU supera a llama.cpp en prefill (1,3-1,6x) y decode (9-17% en 6 hilos, 1,95x en 1 hilo).

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento básico y conversación multi-turno (modelo Instruct).
- Generación de código y matemáticas a nivel de modelo de 0,3B (capacidad limitada por el tamaño).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a chino e inglés.
- No se ha documentado modo thinking, visión ni audio.
- Ejecución en CPU (AVX2), GPU Vulkan y modo híbrido CPU+GPU.
- Compatibilidad con decodificación greedy y (según la model card) opción de desactivar decodificación especulativa.

## Casos de uso

- Comparación de motores de inferencia: el paquete está diseñado explícitamente para benchmarks de igualdad de pesos frente a llama.cpp y ncnn-MoE-Runtime, útil para equipos que evalúan qué runtime adoptar en CPU.
- Asistentes conversacionales ligeros en dispositivos sin GPU: con 78-80 tokens/s de decode en 6 hilos y 57-58 tokens/s en 1 hilo, puede sostener chat interactivo en portátiles o mini-PC.
- Aplicaciones de chat embebidas en navegador o WASM: la model card indica que el archivo genera el mismo texto en objetivo nativo y WASM, lo que permite desplegar en entornos web sin servidor.
- Prototipado de pipelines de NLP en chino e inglés: modelo Instruct de bajo coste para clasificación, resumen o extracción en entornos con recursos muy limitados.
- Investigación en cuantización: las tres variantes (f32, Q4, Q8_0) permiten estudiar el impacto de la cuantización con pesos idénticos y comparar fidelidad de salida (se documenta coincidencia token a token entre f32 y ncnn-MoE-Runtime hasta el token 58 con prompt de 1024).
- Evaluación de GPU Vulkan en hardware modesto: en una AMD Radeon Pro 555X el Q8_0 alcanza 408,3 tokens/s de prefill en GPU, útil para validar despliegues en equipos con gráfica integrada o de gama baja.
- Banco de pruebas de kernels SIMD: la comparativa con ncnn-MoE-Runtime (donde el PR #28 multiplicó el decode por 3,8-5,4x al habilitar SIMD en GCC/Clang) sirve como caso de estudio para desarrolladores de runtimes.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad (no de calidad) en un Intel Core i7-9750H (6 núcleos, AVX2, sin AVX-512) con macOS 15, prompt de 256 tokens y generación greedy de 64 tokens, en tokens/s:

| Framework | prefill 6 hilos | decode 6 hilos | prefill 1 hilo | decode 1 hilo |
|---|---|---|---|---|
| nncoss (Q8_0) | 465,7 / 444,5 | 78,9 / 80,1 | 156,0 / 157,3 | 57,8 / 58,2 |
| llama.cpp (8e23278) | 290,4 / 309,3 | 72,2 / 68,7 | 122,4 / 117,3 | 29,7 |
| ncnn-MoE-Runtime + PR #28 | 73,8 / 71,0 | 36,9 / 37,3 | 23,1 / 19,2 | 12,9 / 13,3 |
| ncnn-MoE-Runtime original | 74,0 / 73,8 | 9,6 / 9,2 | 23,1 / 23,2 | 2,4 |

Comparativa adicional Q4_1 (mediciones más antiguas, un solo hilo, sin PR #28):

| Longitud de prompt | ncnn-MoE-Runtime Q4_1 prefill / decode | nncoss Q4 prefill / decode | nncoss f32 prefill / decode |
|---|---|---|---|
| 18 | 18,5 / 3,41 | 103,3 / 50,0 | 54,3 / 13,8 |
| 512 | 22,5 / 3,17 | 96,3 / 40,1 | 47,1 / 10,4 |
| 1024 | 18,4 / 2,78 | 83,6 / 32,1 | 44,8 / 10,9 |

En GPU Vulkan (AMD Radeon Pro 555X), tras optimizar la carga de pesos con `upload_pair` por lotes, el tiempo de subida de pesos baja a 0,40 s (Q4) y 1,87 s (Q8_0), y el prefill Q8_0 en GPU alcanza 408,3 tokens/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de archivo, la variante Q4 ocupa 167 MB, la Q8_0 346 MB y la f32 1,22 GB, por lo que la inferencia puede ejecutarse enteramente en RAM de CPU.
- GPU recomendadas: no se especifican modelos concretos; se ha probado con AMD Radeon Pro 555X mediante Vulkan.
- Cabe en GPU de consumo: sí, cualquier GPU con soporte Vulkan y al menos ~0,5-1 GB de VRAM libre puede alojar las variantes Q4 y Q8_0.
- Opciones de despliegue: motor nncoss (CLI `nncoss chat` y `bench`), con soporte de CPU nativa, GPU Vulkan (`--gpu`) y modo híbrido (`--hybrid`). No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI para el formato `.nncoss`.
- Latencia y throughput estimados: 78-80 tokens/s de decode en 6 hilos y 57-58 tokens/s en 1 hilo con Q8_0 en CPU (i7-9750H); 109-133 tokens/s de decode en 6 hilos con Q4; 408,3 tokens/s de prefill Q8_0 en GPU Vulkan (Radeon Pro 555X).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nncoss-MNN-Pocket-0.3B | 0,3B | no disponible | decode 78-80 tok/s (Q8_0, 6 hilos CPU) | Apache 2.0 | Hugging Face, formato `.nncoss` |
| MNN-Pocket-0.3B (original) | 0,3B | no disponible | no disponible | Apache 2.0 | Hugging Face, formato GGUF y safetensors |
| Qwen3-0.6B | 0,6B | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| llama.cpp sobre el mismo GGUF | 0,3B | no disponible | decode 68-72 tok/s (Q8_0, 6 hilos CPU) | MIT (llama.cpp) | GitHub |

La comparativa de rendimiento con llama.cpp y ncnn-MoE-Runtime se ha detallado en la sección de benchmarks; no se dispone de datos de calidad comparada con otros modelos de 0,3B.

## Limitaciones y advertencias

- El formato `.nncoss` solo es compatible con el motor nncoss (versión con soporte de paquetes de chat `.nncoss`, desde 2026-12-05); no se puede cargar directamente en llama.cpp, vLLM ni Ollama.
- El modelo base tiene solo 0,3B de parámetros, lo que limita su capacidad de razonamiento complejo, código avanzado y matemáticas.
- Idiomas soportados únicamente chino e inglés; no hay evidencia de buen rendimiento en castellano.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar su rendimiento frente a alternativas.
- Las mediciones de velocidad proceden de una única máquina (i7-9750H, macOS) con otros programas en ejecución; la model card advierte de variaciones de hasta ~15% entre rondas y de que los resultados no son extrapolables a otras plataformas.
- La variante f32 y la Q4 pueden divergir de la Q4_1 original en el token 58 con prompts de 1024 tokens por diferencias en el orden de suma en coma flotante.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el `LICENSE` del modelo base taobao-mnn/MNN-Pocket-0.3B por si hubiera condiciones adicionales.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agénticos.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de 0,3B, es esperable un riesgo elevado en tareas factuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/w732857315/nncoss-MNN-Pocket-0.3B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- GGUF oficial del modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- Motor nncoss: https://github.com/732857315/nncoss
- Documentación de modelos de nncoss: https://github.com/732857315/nncoss/blob/main/docs/models.md
- Documentación de benchmarks de nncoss: https://github.com/732857315/nncoss/blob/main/docs/benchmarks.md
- Documentación del formato `.nncoss`: https://github.com/732857315/nncoss/blob/main/docs/format.md
- Repositorio ncnn-MoE-Runtime: https://github.com/crafcat7/ncnn-MoE-Runtime
- Pull request #28 de ncnn-MoE-Runtime: https://github.com/crafcat7/ncnn-MoE-Runtime/pull/28
