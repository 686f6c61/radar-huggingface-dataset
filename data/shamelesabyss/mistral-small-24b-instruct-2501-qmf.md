# ShamelesAbyss/Mistral-Small-24B-Instruct-2501-QMF

## Resumen

Mistral-Small-24B-Instruct-2501-QMF es una representación comprimida experimental del checkpoint `mistralai/Mistral-Small-24B-Instruct-2501` de Mistral AI, publicada por el usuario ShamelesAbyss. No se trata de un checkpoint estándar en safetensors, GGUF o formatos compatibles con vLLM o llama.cpp, sino de un bundle nativo en formato propietario QMF-v1 que requiere el runtime Quantum Morph Laboratory (qml) v0.8.0 o superior para cargarse y ejecutarse. El objetivo declarado es permitir la inferencia de un modelo de 23.570 millones de parámetros en GPUs de consumo con 8 GB de VRAM, como una RTX 4070 Laptop.

El modelo base es un transformer decoder-only de Mistral AI con 40 capas, hidden size de 5120, intermediate size de 32768, 32 cabezas de consulta y 8 cabezas KV con head_dim explícito de 128, rope_theta de 100.000.000 y embeddings no atados de 131.072 × 5.120. La versión QMF redistribuye los pesos en tres contenedores con distintos ratios de compresión (QMR-275, QMR-225 e INT3), aplicando una mezcla de cuantizaciones INT3, INT2 y F32 según el tensor.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión agresiva orientada a hardware de consumo; por otro, advierte de que se trata de un artefacto de investigación con muy poca validación externa (16 descargas, 0 likes en el momento de la consulta), benchmarks medidos únicamente en un portátil concreto y una calidad que cae drásticamente en la configuración de menor bitrate. No es un sustituto listo para producción del modelo original de Mistral.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MistralForCausalLM), 40 capas |
| Parámetros totales | 23.572.403.200 (23,57 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; en los ejemplos del autor se limita a 2048 tokens por restricciones de VRAM |
| Tipos de cuantización | QMR-275 (mezcla INT3/INT2/F32, 2,75 bpp), QMR-225 (2,25 bpp), INT3 (int3_hadamard, 3,25 bpp) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QMF-v1 nativo (no safetensors, no GGUF); requiere Quantum Morph Laboratory v0.8.0+ |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-Small-24B-Instruct-2501 original: un transformer decoder-only denso con 40 capas, hidden_size de 5120, intermediate_size de 32768, 32 cabezas de atención de consulta y 8 cabezas KV (GQA), head_dim explícito de 128 y rope_theta de 100.000.000. Los embeddings de entrada y el lm_head están no atados, con vocabulario de 131.072 tokens, lo que supone 1.340 millones de parámetros adicionales (un 5,7 % del total). El sliding_window es nulo en la configuración empaquetada.

El autor no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO); esa información corresponde a la model card de Mistral AI. Lo que sí describe es el proceso de compresión: los pesos BF16 originales (43,91 GiB) se reconvierten en contenedores QMF-v1 mediante una asignación tensor a tensor de cuantizaciones INT3, INT2 y F32, con escalas, mínimos y checksums CRC-32 por blob y por fichero. La innovación técnica destacable es el empaquetado con límite de contenedor de 64 GiB (PROJECT TITAN) y la selección adaptativa de residencia GPU/CPU (Full-Resident o Split-Resident) según la VRAM disponible.

## Capacidades

- Generación de texto conversacional multi-turno en diez idiomas (inglés, francés, alemán, español, italiano, portugués, chino, japonés, ruso y coreano).
- Razonamiento y respuesta a instrucciones heredados del modelo base Mistral-Small-24B-Instruct-2501.
- Generación de código y explicaciones técnicas, como se aprecia en los ejemplos de la model card (función `is_prime`, búsqueda binaria).
- Soporte de modo chat mediante el flag `--chat` del runtime qml.
- Decodificación greedy determinista con `temperature = 0` y caché KV en int8.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- El contexto efectivo en los ejemplos del autor se limita a 2048 tokens por restricciones de memoria, muy por debajo de los 32.768 del modelo base.

## Casos de uso

- Investigación en compresión de modelos: el bundle permite reproducir los experimentos de ratio de compresión (2,25, 2,75 y 3,25 bpp) y medir el impacto en calidad sobre un modelo de 24 B, usando el runtime qml y la suite `titan-suite-v1`.
- Inferencia en GPU de consumo con 8 GB de VRAM: la configuración QMR-275 (7,55 GiB) permite ejecutar 34 de 40 capas en GPU con una RTX 4070 Laptop, útil para prototipos locales de generación de texto donde no se dispone de hardware profesional.
- Pruebas de concepto de asistentes conversacionales multilingües: el modelo conserva los diez idiomas del base, por lo que puede emplearse para validar flujos de chat en español, francés o alemán en entornos de desarrollo.
- Evaluación comparativa de runtimes: sirve para contrastar el rendimiento de Quantum Morph Laboratory frente a otras soluciones de cuantización (GGUF, AWQ, GPTQ) en el mismo hardware, midiendo tok/s y TTFT.
- Generación de código en local para tareas acotadas: con prompts cortos y contexto de 2048 tokens, puede generar funciones y explicaciones técnicas, siempre con revisión humana dado el riesgo de degradación por cuantización.
- Docencia y divulgación: permite mostrar en un portátil cómo se comporta un modelo de 24 B bajo compresión extrema, ilustrando el compromiso entre tamaño, velocidad y calidad.

## Benchmarks y rendimiento

Evaluación medida por el autor en Windows 11, Intel Core i9-14900HX, 32 GB RAM, NVIDIA GeForce RTX 4070 Laptop GPU (7,76 GiB VRAM, Vulkan), decodificación greedy (`temperature = 0`, `kv = int8`, `context = 2048`, `max_tokens = 256`, suite `titan-suite-v1` de 12 casos):

| Artefacto | BPP | Tamaño | Residencia GPU/CPU | VRAM de pesos | Error Frob rel. medio | Puntuación | Bucles | Decode tok/s | TTFT (ms) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `mistral-small-24b-int3.qmf` | 3,251 | 8,92 GiB | Split 28/40 (201/80) | 5,97 GiB | 0,1809 | 10/12 (83,3 %) | 0 | 0,39 | 107.772,3 |
| `mistral-small-24b-qmr275.qmf` | 2,750 | 7,55 GiB | Split 34/40 (241/40) | 5,95 GiB | 0,2376 | 9/12 (75,0 %) | 0 | 0,73 (1,86x) | 56.144,9 |
| `mistral-small-24b-qmr225.qmf` | 2,250 | 6,17 GiB | Full 40/40 (281/0) | 5,92 GiB | 0,3263 | 3/12 (25,0 %) | 1 | 6,80 | 6.169,4 |

Conclusiones del autor: QMR-275 reduce el contenedor en 1,37 GiB frente al baseline INT3, sube la residencia GPU de 28/40 a 34/40 capas y ofrece 1,86x más velocidad de decodificación y 1,92x mejor TTFT, manteniendo 9/12 de acierto sin bucles de repetición. QMR-225 logra residencia total en 7,76 GiB y 6,80 tok/s, pero la calidad cae a 3/12. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: QMR-225 ocupa 6,17 GiB y cabe al 100 % en GPU en 7,76 GiB; QMR-275 ocupa 7,55 GiB y requiere unos 10-12 GiB para residencia total; INT3 ocupa 8,92 GiB y necesita más de 10 GiB para residencia completa.
- GPU recomendadas: RTX 4070 Laptop (7,76 GiB) para QMR-225 en Full-Resident; RTX 4080/4090, A100 o H100 para QMR-275 en Full-Resident.
- Cabe en GPU de consumo: sí, en RTX 4070 Laptop con QMR-225 (Full-Resident) y en QMR-275 con Split-Resident 34/40.
- Opciones de despliegue: exclusivamente Quantum Morph Laboratory (qml) v0.8.0+; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en RTX 4070 Laptop: 0,39 tok/s (INT3), 0,73 tok/s (QMR-275) y 6,80 tok/s (QMR-225); TTFT de 107,8 s, 56,1 s y 6,2 s respectivamente. El backend es WGPU sobre Vulkan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-24B-Instruct-2501 (original) | 23,57 B | 32.768 | BF16 safetensors | Apache-2.0 | Hugging Face, ampliamente soportado |
| Mistral-Small-24B-Instruct-2501-QMF (este) | 23,57 B | 32.768 (2048 en ejemplos) | QMF-v1 (2,25-3,25 bpp) | Apache-2.0 | Solo runtime qml |
| Mistral-Small-24B-Instruct-2501 en GGUF (comunidad) | 23,57 B | 32.768 | GGUF Q4_K_M, Q5_K_M, etc. | Apache-2.0 | llama.cpp, Ollama, LM Studio |
| Mistral-Small-24B-Instruct-2501 en AWQ/GPTQ (comunidad) | 23,57 B | 32.768 | AWQ 4-bit, GPTQ 4-bit | Apache-2.0 | vLLM, TGI |

La comparativa con cuantizaciones estándar no está disponible en la información proporcionada: el autor solo compara sus tres artefactos entre sí. No obstante, conviene señalar que las alternativas GGUF, AWQ y GPTQ cuentan con ecosistema maduro y validación comunitaria, mientras que QMF-v1 depende de un runtime propietario y de un único mantenedor.

## Limitaciones y advertencias

- Artefacto experimental: solo 16 descargas y 0 likes en el momento de la consulta; sin validación independiente conocida.
- Formato propietario: requiere Quantum Morph Laboratory v0.8.0+, lo que impide usarlo con vLLM, llama.cpp, Ollama, TGI o Transformers estándar.
- Calidad degradada: QMR-225 solo acierta 3/12 casos en la suite del autor (25 %), con error Frob relativo de 0,3263; no es apto para tareas que requieran precisión.
- Rendimiento muy bajo: 0,39-6,80 tok/s en RTX 4070 Laptop, con TTFT de hasta 107 segundos; inviable para aplicaciones interactivas en esa GPU.
- Contexto limitado en la práctica a 2048 tokens en los ejemplos, frente a los 32.768 del modelo base.
- Sesgos y alucinaciones: no documentados por el autor; hereda los del modelo base Mistral-Small-24B-Instruct-2501, no evaluados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero el runtime qml y el proceso de compresión no están cubiertos por la misma garantía; conviene revisar los términos del repositorio Quantum-Morph-Laboratory.
- Fecha de creación del repositorio (2026-12-06) y actualización (2026-12-10): verificar que el runtime sigue mantenido antes de adoptarlo.
- No se documentan capacidades de tool calling, agentes, visión ni modo thinking; no asumirlas.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/Mistral-Small-24B-Instruct-2501-QMF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Repositorio del autor en Hugging Face: https://huggingface.co/ShamelesAbyss
- Papers, blogs y demos adicionales: no disponible en la información proporcionada.
