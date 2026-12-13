# QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es una colección de cuantizaciones GGUF de alta fidelidad del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino de Qwen4-35B-A3B orientado a la eficiencia de razonamiento que, según el autor, produce hasta un 50 % menos de tokens de pensamiento. La publica QUASAR-QAT, un proyecto de cuantización consciente del entrenamiento (QAT) que genera 12 niveles de cuantización entre 9,74 GB y 38,61 GB, desde IQ1_S hasta Q8_0.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, según la nomenclatura A3B. Incorpora una cabeza de borrador especulativo MTP (multi-token prediction) integrada y un proyector visual mmproj, lo que lo convierte en un modelo multimodal image-text-to-text con modo de razonamiento.

La relevancia de esta release está en la eficiencia de despliegue: ofrece la única cuantización IQ1_S de 9,74 GB para GPUs de 12 GB y Macs de 16 GB, y según la model card supera a todos los GGUF públicos de Swift-Qwen4 en tamaño comparable, con reducciones de divergencia KL de entre el 7 % y el 36 %. Todo ello con tipos GGML estándar, sin kernels personalizados, y con soporte nativo en Apple Silicon Metal, NVIDIA CUDA, Vulkan y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cabeza MTP de decodificación especulativa y proyector visual |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (12 niveles) |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 (903 MB) y Q8_0 (614 MB) para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parámetros totales y 3B activos, lo que permite un coste de cómputo por token comparable a un modelo denso de 3B manteniendo la capacidad de representación de un modelo de 35B. La variante Swift incorpora una cabeza de predicción multi-token (MTP) que actúa como borrador especulativo para decodificación, integrada en cada cuantización. Además, incluye un proyector visual (mmproj) que habilita el procesamiento de imágenes, detectado automáticamente por LM Studio y `llama-server -hf`.

El ajuste fino Swift se orienta a la eficiencia de razonamiento: según la model card, reduce hasta un 50 % los tokens de pensamiento respecto al modelo base. Las cuantizaciones se han producido mediante entrenamiento consciente de cuantización (QAT), lo que según el autor permite que los niveles bajos conserven una fidelidad superior a las cuantizaciones post-entrenamiento convencionales. La model card reporta comparaciones de divergencia KL exacta sobre vocabulario completo contra el BF16 de referencia en tres protocolos (Wiki-512, Wiki-2048 y Chat). No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) y reducción de tokens de razonamiento respecto al base.
- Capacidades multimodales de imagen a texto (image-text-to-text) mediante el proyector mmproj.
- Generación de código y resolución de problemas matemáticos (validado en HumanEval+ y AIME 2025 según la model card).
- Decodificación especulativa nativa mediante cabeza MTP integrada.
- Soporte multilingüe (inglés y otros idiomas, sin listado detallado).
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo de 12 GB: la cuantización IQ1_S de 9,74 GB (8,94 GB en GPU) permite ejecutar un MoE de 35B en tarjetas como la RTX 3060 de 12 GB o en Macs de 16 GB, algo inviable con el BF16 de 67,4 GB.
- Razonamiento eficiente en producción: el ajuste Swift reduce hasta un 50 % los tokens de pensamiento, lo que abarata el coste por consulta en tareas de razonamiento (matemáticas, lógica) manteniendo puntuaciones cercanas al BF16 (GPQA-Diamond 81,3 % en Q4_K_M frente a 79,8 % del BF16).
- Asistente multimodal local: con el mmproj incluido, el modelo puede procesar imágenes y texto en entornos sin conexión, útil para análisis de documentos escaneados o descripción de imágenes en estaciones de trabajo con una sola GPU.
- Generación de código en pipelines de CI/CD: la cuantización Q4_K_M alcanza 90,2 % en HumanEval+ según la model card, adecuada para revisión de código automatizada y generación de tests en infraestructura con GPU de 24 GB.
- Servicio de inferencia de alto rendimiento: con 135,4–173,9 tok/s de decodificación y 4990–6247 tok/s de prefill en RTX 6000 Ada, es viable para servir a múltiples usuarios concurrentes con vLLM o llama-server.
- Evaluación e investigación de cuantización: los 12 niveles con métricas KL documentadas permiten estudiar el compromiso entre tamaño y fidelidad en modelos MoE, útil para investigadores que comparan técnicas QAT frente a PTQ.
- Despliegue en Apple Silicon: soporte nativo Metal y compatibilidad con LM Studio y Ollama facilitan prototipado en Macs de 16 a 48 GB según el nivel de cuantización.

## Benchmarks y rendimiento

Resultados reportados en la model card (Q4_K_M frente a BF16 del modelo base, y velocidades en NVIDIA RTX 6000 Ada Generation con `llama-bench -p 512 -n 128 -ngl 99`):

| Métrica | Q4_K_M (21,54 GB) | BF16 (67,4 GB) |
|---|---:|---:|
| GPQA-Diamond | 81,3 % | 79,8 % |
| AIME 2025 avg@4 | 79,2 % | 80,0 % |
| HumanEval+ | 90,2 % | no disponible |

Divergencia KL y velocidades por nivel (extracto):

| Nivel | Tamano | Wiki-2048 KLD | Chat top-1 | Decode tok/s | Prefill tok/s |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 9,74 GB | 0,2875 | 85,29 % | 173,9 | 5561 |
| IQ2_XXS | 11,86 GB | 0,1797 | 88,53 % | 167,3 | 4990 |
| Q2_K_XL | 14,00 GB | 0,1273 | 90,31 % | 163,1 | 5305 |
| Q4_K_M | 21,54 GB | 0,0354 | 94,99 % | 155,0 | 5613 |
| Q5_K_M | 25,84 GB | 0,0222 | no disponible | no disponible | no disponible |

Según el autor, Q4_K_M supera a ukisai IQ4_NL en AIME (+2,5 pp), GPQA-D (+2,0 pp) y HumanEval+ (+1,8 pp). No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 8,94 GB (IQ1_S) hasta aproximadamente 38 GB (Q8_0); Q4_K_M ocupa 20,61 GB en GPU.
- GPUs recomendadas: RTX 3060 12 GB (IQ1_S), RTX 4060 Ti 16 GB / RTX 4080 (IQ2–Q3), RTX 4090 24 GB (Q4_K_M), A100/H100/RTX 6000 Ada para Q5–Q8.
- Cabe en GPU de consumo: sí, desde IQ1_S en 12 GB hasta Q4_K_M en 24 GB.
- Macs: desde 16 GB (IQ1_S) hasta 48 GB (Q5_K_M) según el nivel.
- Opciones de despliegue: llama.cpp, llama-server (`-hf`), Ollama, LM Studio; soporte Metal, CUDA, Vulkan y CPU.
- Almacenamiento: cada cuantización se acompaña de un split n-gram PLE en SSD (`11,52 GB` IQ4_NL para niveles de 1–4 bits, `21,76 GB` Q8_0 para 5–8 bits) que no consume VRAM.
- Rendimiento: 135,4–173,9 tok/s de decodificación y 4990–6247 tok/s de prefill en RTX 6000 Ada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QUASAR-QAT Swift-Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | 12 niveles, IQ1_S de 9,74 GB, MTP y visión |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | no disponible | GGUF | Referencia del autor; superado en KLD a igual tamaño según la model card |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (3B activos) | no disponible | no disponible | GGUF | Variante GSQ-RCO; superada en KLD según la model card |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | Mismo pipeline QAT sobre el base sin ajuste Swift; tablas n-gram y mmproj idénticos |

## Limitaciones y advertencias

- No se dispone de evaluación independiente: todas las métricas de rendimiento y KLD provienen de la model card del autor.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de razonamiento reducido puede aumentar errores en tareas de lógica compleja.
- Las cuantizaciones de 1–2 bits (IQ1_S, IQ2_XXS) presentan divergencia KL elevada (0,2875 y 0,1797 en Wiki-2048) y pueden degradar tareas sensibles a la precisión.
- Idiomas: solo se declara inglés y multilingüe sin listado; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada en la información disponible.
- El split n-gram PLE requiere almacenamiento en SSD adicional (11,52–21,76 GB) y su omisión puede afectar al rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B, no indicada.
- Repositorio con 0 descargas y creado recientemente: madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Página del proyecto: https://quasar-qat.github.io/
- Paper: https://arxiv.org/abs/2608.13966
- Código: https://github.com/vincentcounathe/quasar-qat
- GGUF base Qwen4: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Colección: https://huggingface.co/collections/QUASAR-QAT/swift-qwen4-35b-a3b-gguf-quasar-qat-6b1e0f49f24ef608ec6fc2f4
