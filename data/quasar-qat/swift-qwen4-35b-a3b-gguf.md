# QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es la versión cuantizada mediante QAT (quantization-aware training) del fine-tune de eficiencia de razonamiento Swift-Qwen4-35B-A3B, desarrollada por QUASAR-QAT sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B`. El modelo reduce hasta un 50 % el número de tokens de pensamiento respecto al Qwen4-35B-A3B original, lo que se traduce en menor latencia y coste en tareas de razonamiento largo.

La arquitectura es un transformer MoE (mixture of experts) con 35B de parámetros activos y un total de 56.376.690.560 parámetros según los metadatos del Hub. Soporta entrada multimodal imagen-texto (etiqueta `image-text-to-text`), visión nativa con `mmproj`, y decodificación especulativa mediante la cabeza MTP (multi-token prediction) integrada en cada cuantización, además de un split SSD de n-gramas PLE.

El repositorio ofrece 12 niveles de cuantización desde `IQ1_S` (9,74 GB) hasta `Q8_0` (38,61 GB), todos con tipos GGML estándar y compatibles con llama.cpp, Ollama y LM Studio. Su relevancia actual radica en que combina un MoE de 35B activos con cuantizaciones QAT que reducen la divergencia KL respecto al BF16 del orden de un 9 % a un 37 % frente a las cuantizaciones convencionales de tamaño equivalente, permitiendo ejecutar el modelo en GPUs de 12 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP y visión multimodal |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub) |
| Parámetros activos | 35B (A3B según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ2_XXS, IQ2_S, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (12 niveles; el duodécimo no aparece en la tabla extraída) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4-35B-A3B, adaptado mediante un fine-tune orientado a eficiencia de razonamiento que reduce hasta ~50 % los tokens de pensamiento. La cuantización se realiza mediante QAT (quantization-aware training) desarrollado por QUASAR-QAT, con checkpoints v2 que reducen la KLD hasta un 7,3 % y el error de cola p99.9 hasta un 12,5 % respecto a la versión original.

Cada cuantización incluye una cabeza de predicción multi-token (MTP) para decodificación especulativa y está preemparejada con un split SSD de n-gramas PLE (`-00002-of-00002.gguf`) que ocupa 0 GB de VRAM (11,52 GB en IQ4_NL para niveles de 1–4 bits y 21,76 GB en Q8_0 para 5–8 bits). El `mmproj` de visión se ofrece en BF16 (903 MB) y Q8_0 (614 MB), ambos bit-idénticos entre las familias Qwen4 y Swift-Qwen4. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y multimodal (imagen-texto).
- Razonamiento explícito con etiquetas think, optimizado para consumir hasta ~50 % menos tokens de pensamiento.
- Soporte de decodificación especulativa nativa mediante cabeza MTP.
- Visión integrada mediante `mmproj` (BF16 o Q8_0).
- Soporte multilingüe (etiqueta `multilingual`, con inglés explícito).
- Compatible con endpoints y despliegue estándar en llama.cpp, Ollama y LM Studio.
- Ejecución nativa en Apple Silicon (Metal), NVIDIA CUDA, Vulkan y CPU sin kernels personalizados.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento explícito reduciendo el gasto de tokens de pensamiento, lo que disminuye coste y latencia en producción.
- Generación de código asistida: al ejecutarse en llama.cpp y Ollama, puede integrarse en flujos de revisión de código locales o en pipelines de CI/CD con hardware de 12–24 GB.
- Análisis de documentos con imagen: el soporte `mmproj` permite procesar capturas de pantalla, diagramas y páginas escaneadas junto a texto en un único modelo.
- Despliegue en portátiles Apple Silicon: las variantes IQ1_S a IQ2_S (9,74–13,38 GB) caben en Macs de 16–24 GB y aprovechan Metal nativamente.
- Servidores de razonamiento con SLA estricto: las cuantizaciones Q4_K_XL y superiores alcanzan 82,8 % en GPQA-Diamond con 135–174 tok/s de decodificación en RTX 6000 Ada.
- Asistentes locales con privacidad: al ejecutarse íntegramente en GPU consumer o Mac, permite procesar datos sensibles sin salida a servicios externos.
- Investigación en cuantización: el repositorio publica métricas de KLD y error de cola por nivel, útil como referencia para estudiar trade-offs de QAT en MoE.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan cuantizaciones QUASAR-QAT frente a cuantizaciones convencionales de `ukisai/Swift-Qwen4-35B-A3B`. La KLD se mide con `llama-perplexity --kl-divergence` (40 chunks, contexto 2048) frente al BF16 de referencia.

| Cuantización | Tamaño | Wiki-2048 KLD ↓ | Chat KLD ↓ | Chat p99.9 ↓ | Chat top-1 ↑ | Razonamiento |
|---|---:|---:|---:|---:|---:|---|
| IQ1_S | 9,74 GB | 0,2828 | 0,2304 | 5,23 | 85,44 % | no disponible |
| IQ2_XXS | 11,86 GB | 0,1775 | 0,1458 | 4,16 | 88,75 % | GPQA-Diamond 76,3 % |
| IQ2_S | 13,38 GB | 0,1386 | 0,1148 | 3,50 | no disponible | no disponible |
| IQ3_XXS | 15,52 GB | no disponible | no disponible | no disponible | no disponible | AIME 2025 avg@4 74,2 % |
| Q3_K_XL | 19,35 GB | no disponible | no disponible | no disponible | no disponible | AIME 2025 77,5 %; GPQA-Diamond 79,8 % |
| Q4_K_M | 21,54 GB | no disponible | no disponible | no disponible | no disponible | GPQA-Diamond 80,8 % |
| Q4_K_XL | 23,59 GB | no disponible | no disponible | no disponible | no disponible | GPQA-Diamond 82,8 % (164/198) |
| Q5_K_M | 25,84 GB | no disponible | no disponible | no disponible | no disponible | AIME 2025 78,3 %; GPQA-Diamond 80,3 % |
| Q6_K | 30,61 GB | no disponible | no disponible | no disponible | no disponible | no disponible |
| Q8_0 | 38,61 GB | no disponible | no disponible | no disponible | no disponible | no disponible |

Mejoras relativas reportadas frente a cuantizaciones `ukisai` de tamaño equivalente (no todas con cifras completas en el material extraído):

- IQ2_XXS: KLD −34,4 % Wiki / −34,6 % Chat, p99.9 −37,2 %.
- IQ2_S: KLD −30,5 % / −29,1 %, p99.9 −35,9 %.
- Q2_K_XL: KLD −17,2 % / −15,6 %, p99.9 −27,3 %.
- IQ3_XXS: KLD −18,8 % / −21,2 %.
- Q3_K_XL: KLD −20,8 % / −22,1 %, p99.9 −25,4 %.
- Q4_K_M: KLD −16,6 % / −16,1 %, p99.9 −16,2 %.
- Q4_K_XL: KLD −13,8 % / −13,6 %.
- Q5_K_M: KLD −19,1 % / −22,2 %, p99.9 −20,8 %.
- Q6_K: KLD −17,5 % / −20,5 % (frente a Q6_K_XL) y −12,7 % / −16,4 % frente a Q8_0 ukisai.
- Q8_0: KLD −23,3 % / −26,9 %, p99.9 −20,6 %.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (del propio repo, columna "On GPU"): IQ1_S 8,94 GB; IQ2_XXS 11,06 GB; IQ2_S 12,58 GB. Para los niveles superiores el dato de VRAM no aparece en la tabla extraída.
- GPU recomendadas: RTX 6000 Ada Generation (medición oficial de 135,4–173,9 tok/s decode y 4.990–6.247 tok/s prefill). Por tamaño, niveles IQ1–IQ3 encajan en GPUs de 12–16 GB (p. ej. RTX 3060 12 GB o RTX 4060 Ti 16 GB); niveles Q4–Q8 requieren 24–48 GB (RTX 4090, A6000, RTX 6000, H100).
- En GPU consumer: sí, las variantes IQ1_S a IQ3_XXS caben en 12–16 GB; las Q4_K_M y superiores caben en 24 GB (RTX 4090/3090) siempre que se descarte el contexto largo.
- En Apple Silicon: IQ1_S cabe en Mac de 16 GB; IQ2_XXS a IQ2_S en Mac de 24 GB con Metal nativo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, `llama-server -hf` (detección automática del `mmproj`), endpoints compatibles; no se indica compatibilidad con vLLM para este repo (existe una variante aparte W4A16-G128).
- Split SSD PLE: 11,52 GB (niveles 1–4 bits) o 21,76 GB (niveles 5–8 bits), en disco y con 0 GB de VRAM.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre modelos comparables externos en la información proporcionada. La comparación disponible es interna frente a las cuantizaciones del mismo modelo base (`ukisai/Swift-Qwen4-35B-A3B` y su variante GSQ-RCO):

| Modelo | Formato / bits | Tamaño | Rendimiento reportado | Licencia |
|---|---|---|---|---|
| QUASAR-QAT Swift-Qwen4-35B-A3B IQ2_XXS | GGUF 2-bit | 11,86 GB | KLD −34,4 % vs ukisai IQ2_XXS | apache-2.0 |
| ukisai Swift-Qwen4-35B-A3B IQ2_XXS | GGUF 2-bit | 11,88 GB | Referencia de comparación | apache-2.0 |
| ukisai Swift-Qwen4-35B-A3B Q8_0 | GGUF 8-bit | 38,23 GB (implícito: 7,62 GB más que Q6_K de 30,61 GB) | KLD superior al Q6_K QUASAR | apache-2.0 |
| QUASAR-QAT Swift-Qwen4 Q8_0 | GGUF 8-bit | 38,61 GB | KLD −23,3 % / −26,9 % vs ukisai Q8_0 | apache-2.0 |

Modelos comparables de otras familias (Qwen4 original, DeepSeek, Mistral) no disponibles en la información.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no evaluado en la model card; las cuantizaciones de 1–2 bits (IQ1_S, IQ2_XXS) muestran KLD y error de cola elevados (KLD 0,23–0,28 en Wiki-2048), lo que aumenta la probabilidad de salidas degradadas.
- Limitaciones de contexto: la longitud de contexto no está especificada; las mediciones KLD usan 2048 tokens, por lo que el comportamiento en contextos largos no está documentado.
- Idiomas: la etiqueta multilingüe no detalla la lista completa; el inglés es el único idioma explícito.
- Licencia: Apache-2.0, permite uso comercial. No obstante, la licencia del modelo base `ukisai/Swift-Qwen4-35B-A3B` debe verificarse por separado.
- Caveat de producción: el split PLE de n-gramas debe descargarse junto al `.gguf` principal (esquema `-00001-of-00002` / `-00002-of-00002`); omitirlo degrada la calidad. La cabeza MTP requiere decodificación especulativa habilitada en llama.cpp para aprovechar el rendimiento anunciado.
- La cuantización IQ1_S es funcional en 12 GB GPU / 16 GB Mac, pero con KLD y p99.9 mucho más altos que los niveles superiores; su uso en producción debe evaluarse frente a alternativas de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Paper (arXiv:2608.13966): https://arxiv.org/abs/2608.13966
- Página del proyecto: https://quasar-qat.github.io/
- Código: https://github.com/vincentcounathe/quasar-qat
- Variantes Qwen4 GGUF: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Variante NVFP4: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4
- Variante W4A16-G128: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-W4A16-G128
- Variante MLX 4-bit: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit
- Colección: https://huggingface.co/collections/QUASAR-QAT/swift-qwen4-35b-a3b-gguf-quasar-qat-6b1e0f49f24ef608ec6fc2f4
