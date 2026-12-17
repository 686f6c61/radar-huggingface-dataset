# ShamelesAbyss/DeepSeek-R1-Distill-Llama-8B-QMF

## Resumen

DeepSeek-R1-Distill-Llama-8B-QMF es un bundle de artefactos cuantizados en formato propietario QMF v1 publicado por ShamelesAbyss dentro del proyecto Quantum Morph Laboratory (QML), versión 0.12.1 "RESONANCE". El modelo subyacente es deepseek-ai/DeepSeek-R1-Distill-Llama-8B, un Llama 3.1 de 8.030.261.248 parámetros (32 capas, hidden 4096, 32 cabezas de atención y 8 KV heads) destilado a partir de DeepSeek-R1 para tareas de razonamiento. El autor publica dos variantes comprimidas: int3-general (INT3 con transformada de Hadamard y GPTQ) y qmr-300-general (CONVERGENCE MAP-B + GPTQ).

La propuesta técnica del bundle es reducir el peso de 14,96 GiB en BF16 a 2,84 GiB (int3) o 2,61 GiB (qmr-300) de VRAM efectiva, permitiendo ejecución 100% en GPU en tarjetas de consumo de 8 GiB como la RTX 4070 Laptop, con decodificación de 19-27 tok/s. La inferencia se realiza mediante el motor qml 0.12.1 escrito en Rust seguro, con dependencia nula de Python y soporte de RoPE scaling dependiente de frecuencia de tipo llama3 (factor 8,0).

El interés del modelo es experimental: demuestra una vía de cuantización extrema por debajo de 3 bits por parámetro con métricas de fidelidad explícitas (PPL ratio de 1,19-1,21 y agreement top-1 del 78,8-84,1%). No obstante, la documentación del propio autor muestra resultados muy bajos en sus benchmarks internos, por lo que debe tratarse como artefacto de investigación y no como sustituto directo del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 32 capas, hidden 4096, 32 cabezas de atención, 8 KV heads, head_dim 128, rope_theta 500000,0, llama3 RoPE scaling factor 8,0, vocab 128256) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente en la model card; las pruebas se ejecutaron con ctx=2048 y ctx=8192 |
| Tipos de cuantización | INT3 (Hadamard + GPTQ) y QMR-300 (CONVERGENCE MAP-B + GPTQ); KV cache en INT8 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor propietario de Quantum Morph Laboratory); el modelo base está en safetensors (14,96 GiB en 2 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1, con 32 capas, dimensión oculta 4096, 32 cabezas de atención con 8 KV heads (GQA), head_dim 128, vocabulario de 128.256 tokens y rope_theta de 500000,0 con RoPE scaling de tipo llama3 y factor 8,0. El checkpoint contiene 291 tensores y proviene de la destilación de DeepSeek-R1 sobre Llama-8B (revisión 6a6f4aa4197940add57724a7707d069478df56b1). No se documentan en la información disponible los datos de entrenamiento originales, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

Sobre ese checkpoint, el autor aplica una cuantización propietaria en dos variantes. int3-general emplea transformada de Hadamard y GPTQ, alcanzando 3,251047 bits por parámetro (3.263.344.138 bytes, ratio de compresión 4,9215×). qmr-300-general usa CONVERGENCE MAP-B junto con GPTQ, logrando 2,999941 bits por parámetro (3.011.288.482 bytes, ratio 5,3334×). El contenedor QMF incluye cabecera, directorio de tensores, escalas por bloque, metadatos, CRC-32 por blob y CRC-32 de fichero completo. La calibración se realizó con 6 documentos y 199 tokens de fixtures generales de QML. El motor qml 0.12.1 (Rust con #![forbid(unsafe_code)]) ejecuta la inferencia con 225 operadores en GPU y cero fallbacks a CPU.

## Capacidades

- Generación de texto en inglés con modo de razonamiento heredado de DeepSeek-R1 (etiquetas think y salida final en bloque final).
- Razonamiento multi-paso y resolución de problemas matemáticos sencillos, con soporte de respuesta en formato \boxed{...} (evaluado de forma diagnóstica en la model card).
- Generación de código en inglés dentro de los límites del modelo base Llama-8B destilado.
- Conversación multi-turno con plantilla de chat compatible con Llama 3.
- Capacidad de ejecución 100% en GPU con KV cache INT8 y contexto de hasta 8192 tokens en las pruebas publicadas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en portátiles con GPU de 8 GiB: el bundle ocupa 2,61-2,84 GiB de VRAM en pesos, por lo que cabe holgadamente en una RTX 4070 Laptop junto con KV cache INT8 (132 MiB a ctx=2048), permitiendo ejecutar un modelo de razonamiento de 8B sin cuantización adicional.
- Experimentación en cuantización extrema: investigadores que estudien técnicas sub-3-bit (Hadamard, GPTQ, MAP-B) pueden usar los artefactos y las métricas de fidelidad publicadas (PPL ratio, KL, top-1 agreement) como referencia reproducible.
- Evaluación de motores de inferencia en Rust: el bundle está pensado para el motor qml 0.12.1, por lo que sirve para validar pipelines sin dependencias de Python en entornos con requisitos de seguridad de memoria.
- Pruebas de razonamiento con presupuesto de tokens: la model card documenta evaluaciones con ctx=8192 y max_tokens=4096 con decodificación greedy, útil para estudiar el comportamiento del modelo bajo límites estrictos de generación.
- Prototipado de asistentes conversacionales en inglés en hardware de consumo, siempre que se acepte la pérdida de calidad respecto al modelo original.
- Benchmarking comparativo de cuantizaciones: las dos variantes (int3-general y qmr-300-general) permiten medir el compromiso entre tamaño (3,05 GB frente a 2,80 GB) y fidelidad numérica (84,01% frente a 80,72% de composite fidelity).

## Benchmarks y rendimiento

Resultados publicados por el autor en sus suites internas (74 tareas estándar + 12 casos de razonamiento, backend GPU, KV INT8):

| Variante | Backend | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 (max=128) |
|---|---|---:|---:|---:|---:|---:|
| int3-general | gpu (GpuFull) | 5/12 (26,59 tok/s) | 3/12 (25,75 tok/s) | 1/16 (25,06 tok/s) | 4/24 (22,78 tok/s) | 0/10 (+2 no puntuados) |
| qmr-300-general | gpu (GpuFull) | 5/12 (23,40 tok/s) | 3/12 (23,58 tok/s) | 1/16 (22,62 tok/s) | 3/24 (21,40 tok/s) | 0/10 (+2 no puntuados) |

Métricas de fidelidad numérica frente a la referencia BF16 en streaming (Ref PPL = 14,562754):

| Variante | Error Frobenius relativo medio | PPL candidato | Ratio PPL | KL medio de logits | Agreement top-1 | Coseno capa final | Composite fidelity |
|---|---:|---:|---:|---:|---:|---:|---:|
| int3-general | 0,2223 | 17,355482 | 1,1918× | 0,238697 | 84,12% | 0,9354 | 84,01% |
| qmr-300-general | 0,2302 | 17,628460 | 1,2105× | 0,352503 | 78,82% | 0,9215 | 80,72% |

Rendimiento medido en Windows 11 con Intel Core i9-14900HX, 32 GiB de RAM y NVIDIA GeForce RTX 4070 Laptop GPU 8 GiB (Vulkan): 19-27 tok/s en decodificación con backend GpuFull, frente a 2,31-2,57 tok/s en modo gpu-hybrid (aceleración de 7,89× a 8,25×). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 2,84 GiB (int3-general) y 2,61 GiB (qmr-300-general) en GPU.
- KV cache INT8: 132,00 MiB a ctx=2048; no se documenta el consumo a ctx=8192.
- RAM del sistema: el autor exige un mínimo de 6 GiB libres en host; el checkpoint BF16 de referencia (14,96 GiB) no cabe en la GPU de 8 GiB y se evaluó mediante streaming.
- GPU recomendadas: RTX 4070 Laptop 8 GiB es el hardware de referencia; cualquier GPU con 4-6 GiB o más debería poder alojar los pesos, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GiB como la RTX 4070 Laptop; no se documenta compatibilidad con GPUs de 4 GiB ni con Apple Silicon.
- Opciones de despliegue: exclusivamente el motor qml 0.12.1 (Windows, binario qml.exe con SHA-256 publicado). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Throughput: 19,05-26,59 tok/s según variante y suite, en modo GpuFull; 2,31-2,57 tok/s en gpu-hybrid.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-QMF (este) | 8,03B (cuantizado a ~3 bits) | no disponible (probado a 8192) | MIT | QMF v1 | Motor propietario qml; 2,61-2,84 GiB en GPU; PPL ratio 1,19-1,21 |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8,03B | 131072 (según model card upstream, no verificada aquí) | MIT | safetensors (BF16) | Modelo original; 14,96 GiB en BF16; requiere ~16 GiB de VRAM o cuantización estándar |
| Llama 3.1 8B Instruct | 8,03B | 131072 | Llama 3.1 Community License | safetensors, GGUF | Alternativa generalista sin modo de razonamiento; ecosistema amplio de despliegue |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B aprox. | no disponible | MIT | safetensors | Alternativa de destilación de R1 sobre Qwen; no comparable directamente en formato |

No se dispone de datos comparativos de benchmarks estándar entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks internos del autor muestran resultados muy bajos (por ejemplo, 0/10 en MICRO y 1/16 en SCRIBE), lo que sugiere que la cuantización sub-3-bit degrada severamente la calidad en tareas exigentes.
- La pérdida de fidelidad es medible: PPL ratio de 1,19-1,21, KL medio de logits de 0,24-0,35 y agreement top-1 del 78,8-84,1% frente a la referencia BF16.
- El formato QMF v1 y el motor qml 0.12.1 son propietarios y solo se distribuyen para Windows; no hay soporte documentado en Linux, macOS ni en frameworks estándar, lo que limita su integración en producción.
- El modelo solo declara inglés; no se documenta rendimiento multilingüe.
- La licencia MIT procede del upstream DeepSeek, pero la model card menciona la lineage de Llama 3.1 y sus términos, lo que puede introducir obligaciones adicionales para uso comercial; conviene revisar la licencia del modelo base antes de desplegar.
- El modelo está marcado como experimental y de calibración; no hay garantías de estabilidad ni de soporte.
- La calibración se realizó con solo 6 documentos y 199 tokens, una muestra muy reducida que puede sesgar la cuantización hacia ese dominio.
- Riesgo de alucinación inherente al modelo base de 8B destilado; el modo de razonamiento puede generar cadenas largas que agotan el presupuesto de tokens (la model card reporta casos que alcanzan el límite de 4096 tokens).
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Llama-8B-QMF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.1 RESONANCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.1
- Colección en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
