# ShamelesAbyss/DeepSeek-R1-0528-Qwen3-8B-QMF

## Resumen

DeepSeek-R1-0528-Qwen3-8B-QMF es una cuantización experimental del modelo DeepSeek-R1-0528-Qwen3-8B, publicada por el usuario ShamelesAbyss bajo la etiqueta Quantum Morph Laboratory (QML) v0.12.1. El modelo base es un derivado de Qwen3 de 8.190.735.360 parámetros (arquitectura Qwen3ForCausalLM, 36 capas, hidden 4096, 32 cabezas de atención y 8 KV heads) afinado por DeepSeek para razonamiento con destilación de R1-0528. La contribución de esta ficha no es el modelo en sí, sino el formato de compresión QMF v1 propietario, implementado en Rust seguro, que reduce los pesos a entre 2,63 y 2,87 GiB de VRAM y permite ejecución íntegra en GPU de consumo de 8 GiB.

El interés técnico reside en la agresividad de la compresión: el artefacto int3-general ocupa 3.328.710.471 bytes (3,25 bits por parámetro, ratio 4,92x frente al original de 15,26 GiB), y el qmr-300-general baja a 3.071.507.204 bytes (3,00 BPP, ratio 5,33x). Ambos se evalúan contra logits de referencia BF16 en streaming, con perplejidad de referencia 8,997954 y perplejidad candidata de 9,614538 (int3) y 9,102451 (qmr-300). La decodificación alcanza 16,59-18,36 tok/s en una RTX 4070 Laptop.

Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigadores que quieran reproducir el pipeline QML o experimentar con cuantización extrema en hardware limitado. No debe confundirse con una versión oficial de DeepSeek ni de Qwen: es un trabajo de terceros sobre un modelo destilado, y su licencia MIT se hereda del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso), 36 capas, hidden 4096, 32 cabezas de atencion, 8 KV heads, head_dim 128, rope_theta 1000000.0, yarn RoPE scaling factor 4.0, vocab 151936, 399 tensores |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible como limite oficial; la model card documenta evaluaciones a ctx=2048 y ctx=8192 con yarn factor 4.0 |
| Tipos de cuantizacion | QMF v1 propietario en dos variantes: INT3 General (Hadamard + GPTQ) y QMR-300 General (CONVERGENCE MAP-B + GPTQ); KV cache en INT8 |
| Idiomas soportados | en (segun metadatos de Hugging Face y model card) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor nativo, no safetensors ni GGUF); pesos fuente upstream en safetensors BF16 (16.381.516.796 bytes en 2 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Qwen3, con 36 capas, dimensión oculta 4096, 32 cabezas de atención con 8 KV heads (GQA), head_dim 128 y vocabulario de 151.936 tokens. Incorpora q_norm y k_norm nativos de qwen3 y RoPE con yarn scaling factor 4.0, lo que extiende el contexto efectivo más allá del entrenado originalmente. DeepSeek lo afinó mediante destilación de razonamiento a partir de R1-0528, de ahí el nombre compuesto del checkpoint. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en esta ficha; esos detalles pertenecen al upstream y no se reproducen aquí.

La innovación de esta publicación es el contenedor QMF v1, implementado en Rust puro con `#![forbid(unsafe_code)]` y cero dependencias de Python. Aplica dos esquemas de compresión: INT3 General combina rotación de Hadamard con GPTQ, y QMR-300 General usa una variante llamada CONVERGENCE MAP-B junto con GPTQ. La calibración se hizo con seis documentos de fixtures generales de QML (197 tokens, disjuntos de todos los suites de evaluación, cache identity 74c10565936e0b6a96ff692cfd938efc3d76980990430f245757ea6c1899cb88). El contenedor incluye cabecera, directorio de tensores, escalas por bloque, metadatos, CRC-32 por blob y CRC-32 de archivo completo. La decodificación se ejecuta íntegramente en GPU (253 operadores GPU, 0 fallbacks a CPU) con KV cache INT8 de 148,50 MiB en pico a ctx=2048.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del afinado de DeepSeek R1-0528 sobre Qwen3.
- Modo de razonamiento con etiquetas think, según el linaje del modelo base (no verificado en esta cuantización).
- Generación de código y matemáticas, capacidades propias del modelo base destilado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: no verificadas en los artefactos QMF.
- Multilingüe: limitado a inglés según los metadatos del repositorio.
- Contexto extendido mediante yarn RoPE scaling factor 4.0; evaluado empíricamente a ctx=8192 en la model card.
- Ejecución íntegra en GPU de consumo de 8 GiB con backend `--backend gpu` y KV INT8.

## Casos de uso

- Investigación en cuantización extrema: reproducir el pipeline QML v0.12.1 sobre el checkpoint upstream y comparar las métricas de fidelidad publicadas (error de Frobenius, KL de logits, acuerdo top-1) con implementaciones propias como GPTQ, AWQ o GGUF Q4.
- Despliegue en portátiles con GPU de 8 GiB: el artefacto qmr-300-general ocupa 2,63 GiB de VRAM en pesos, dejando margen para KV cache INT8 y contexto de 2048-8192 tokens en una RTX 4070 Laptop o equivalente, con 16,59-19,07 tok/s de decodificación.
- Prototipado de razonamiento en local sin conexión: al ser un destilado de R1-0528, permite experimentar con cadenas de razonamiento y etiquetas think en hardware de consumo, útil para docencia o pruebas de concepto.
- Evaluación comparativa de formatos: usar los checksums SHA-256 y las métricas de fidelidad publicadas como referencia para validar cargadores QMF propios o auditar la reproducibilidad del contenedor.
- Generación de texto en inglés con contexto medio: aplicaciones de resumen, extracción o respuesta a preguntas sobre documentos de hasta 8K tokens, siempre que se acepte la pérdida de fidelidad documentada (ratio de perplejidad 1,0116x en qmr-300 y 1,0685x en int3).
- Benchmarking de kernels: comparar el rendimiento GpuFull frente a GpuHybrid documentado (5,48x y 4,84x de speedup) para estudiar el impacto de la residencia completa en GPU en modelos de 8B cuantizados a 3 bits.

## Benchmarks y rendimiento

Los benchmarks publicados son internos del pipeline QML y no equivalen a MMLU, HumanEval o GSM8K. Se presentan tal cual, sin inventar métricas externas.

| Variante | Backend | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 (max=128) | Tok/s (GpuFull) |
|---|---|---:|---:|---:|---:|---:|---:|
| int3-general | gpu (GpuFull) | 2/12 | 1/12 | 1/16 | 4/24 | 0/10 (+2 no puntuados) | 22,83 |
| qmr-300-general | gpu (GpuFull) | 2/12 | 4/12 | 0/16 | 0/24 | 0/10 (+2 no puntuados) | 20,60 |

| Variante | Error Frobenius rel. medio | PPL ref | PPL cand | Ratio PPL | KL logit medio | Acuerdo top-1 | Coseno capa final | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| int3-general | 0,2261 | 8,997954 | 9,614538 | 1,0685x | 0,260925 | 83,52% | 0,9653 | 88,55% |
| qmr-300-general | 0,2358 | 8,997954 | 9,102451 | 1,0116x | 0,416577 | 80,11% | 0,9499 | 89,48% |

Evaluación suplementaria de razonamiento DeepSeek (ctx=8192, max_tokens=4096, greedy, backend gpu, KV int8): int3-general obtiene 0/12 en pass estricto de etiqueta final, 0/12 en coincidencia exacta de boxed, 4/12 con cierre de etiqueta think, 8 casos que alcanzan el tope de 4096 tokens y 3 banderas de línea repetida. Los datos de qmr-300-general en esta prueba están truncados en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 2,87 GiB para int3-general (3.078.346.448 bytes) y 2,63 GiB para qmr-300-general (2.821.143.536 bytes).
- VRAM de KV cache: 148,50 MiB en pico con INT8 a ctx=2048 (155.713.536 bytes).
- VRAM total estimada: aproximadamente 3,0-3,2 GiB con contexto de 2048; el margen para contexto 8192 depende del backend y no está cuantificado en la model card.
- GPU validadas: NVIDIA GeForce RTX 4070 Laptop GPU 8 GiB sobre Vulkan en Windows 11 (Intel Core i9-14900HX, 32 GiB RAM). No se documentan pruebas en A100, H100 ni otras RTX.
- Cabe en GPU de consumo de 8 GiB; el requisito de host es 6 GiB de RAM libre como suelo, y el gate de seguridad BF16 rechaza la carga completa (15,26 GiB excede los 7,76 GiB de VRAM).
- Opciones de despliegue: exclusivamente el motor QML v0.12.1 (binario Windows qml.exe con SHA-256 f6af0eb633dd14818661ab63df156baa41bb73520a3b83aea4ff8df060db2378). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato QMF es propietario.
- Throughput: 16,59-18,36 tok/s en GpuFull y 3,35-3,43 tok/s en GpuHybrid según la prueba de paridad a ctx=2048, max_tokens=128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-QMF (esta ficha) | 8,19B | yarn factor 4,0; evaluado a 8K | QMF v1 (INT3 / QMR-300) | MIT | Hugging Face, motor QML propio |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (upstream) | 8,19B | no disponible en esta ficha | safetensors BF16 (15,26 GiB) | MIT | Hugging Face, ecosistema estándar (vLLM, TGI, transformers) |
| Qwen3-8B (familia base) | ~8B | según variante Qwen3 | safetensors, GGUF | Apache 2.0 (según variante) | Hugging Face, amplio soporte |
| Cuantizaciones GGUF Q4_K_M de modelos 8B | ~8B | según modelo | GGUF | heredada | llama.cpp, Ollama, LM Studio |

La comparación relevante no es de capacidad bruta sino de compromiso entre tamaño, fidelidad y portabilidad: frente a un GGUF Q4 de un 8B (típicamente 4,5-5 GiB), el QMF qmr-300 ocupa 2,63 GiB con una fidelidad compuesta declarada del 89,48%, pero pierde todo el ecosistema de herramientas estándar y solo funciona con el binario QML del autor.

## Limitaciones y advertencias

- Fidelidad degradada de forma medible: ratio de perplejidad 1,0116x (qmr-300) y 1,0685x (int3) frente a la referencia BF16, con acuerdo top-1 del 80,11% y 83,52% respectivamente.
- En la evaluación de razonamiento a ctx=8192, int3-general obtiene 0/12 en pass estricto, 8 casos que agotan el tope de 4096 tokens y 3 banderas de línea repetida; el modo de razonamiento largo es claramente frágil en esta cuantización.
- Formato propietario QMF v1 sin soporte en vLLM, llama.cpp, Ollama, TGI ni transformers: la portabilidad es nula fuera del motor QML, y el binario publicado es para Windows.
- Solo inglés declarado; no hay evidencia de capacidades multilingües en esta cuantización.
- Corpus de calibración muy reducido (6 documentos, 197 tokens), lo que puede sesgar la cuantización hacia dominios generales y degradar el rendimiento en código o matemáticas.
- Riesgo de alucinación inherente al modelo base destilado, agravado por la compresión a 3 bits por parámetro.
- Sesgos del modelo base no evaluados en esta ficha; no hay análisis de sesgo publicado por el autor de la cuantización.
- Licencia MIT heredada del upstream, lo que permite uso comercial, pero la responsabilidad sobre la fidelidad y el comportamiento del artefacto comprimido recae en quien lo despliega.
- Artefacto experimental con cero descargas y cero likes en el momento de la consulta: no hay validación independiente de las métricas declaradas.
- El gate de seguridad BF16 rechaza la carga completa en hardware de 8 GiB; no es posible comparar directamente contra el modelo sin streaming de referencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-0528-Qwen3-8B-QMF
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.1 RESONANCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.1
- Colección Quantum Morph Laboratory en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
