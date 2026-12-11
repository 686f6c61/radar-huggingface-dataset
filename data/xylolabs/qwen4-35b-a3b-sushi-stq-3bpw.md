# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantización de 3 bits por peso (3bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por Xylolabs. El modelo original es un transformer híbrido de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, pensado para inferencia eficiente y despliegue autoalojado. Esta versión concreta reduce el peso en memoria del modelo hasta unos 14,9 GiB de pesos residentes en GPU, lo que permite ejecutarlo en equipos Apple Silicon con 24 GB o más de memoria unificada.

La cuantización emplea el formato propietario Sushi STQ del autor, con soporte para el runtime `sushi` (beamivalice/sushi) en macOS sobre Apple Silicon. Se conservan todas las partes del modelo original: el backbone de lenguaje, la torre de visión, el drafter MTP y una tabla n-gram por capa en BF16 sin pérdida. El objetivo declarado es ofrecer una variante de bajo consumo de memoria manteniendo una divergencia KL controlada frente a la referencia en BF16.

Es relevante para desarrolladores que quieran probar un modelo multimodal (image-text-to-text) de gran tamaño en hardware de consumo Apple, sacrificando algo de fidelidad de cuantización a cambio de un despliegue viable en 24 GB de memoria unificada. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), atención densa + DeltaNet lineal, torre de visión y drafter MTP |
| Parametros totales | 28.923.571.603 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 3bpw (PAIR1 ventana 16 para expertos enrutados, SPEC1 K=6.0 para atención densa/DeltaNet/expertos compartidos, 8-bit group_size=64 para embeddings y LM head, BF16 para normas y tabla n-gram) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en chunks de coreano y codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 57,0 GB; 53,07 GiB totales, 14,919 GiB de pesos GPU residentes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que combina atención densa con capas DeltaNet (atención lineal) y una arquitectura de mezcla de expertos con aproximadamente 3B de parámetros activos por token sobre un total nominal de 35B. Incluye además una torre de visión para entrada image-text-to-text, un drafter MTP (multi-token prediction) para decodificación especulativa y una tabla n-gram por capa. La model card del modelo base menciona formación post-entrenamiento y despliegue compatible con Transformers, vLLM, SGLang y TokenSpeed.

Esta versión cuantizada no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO). El trabajo del autor se centra en la cuantización: aplica Full-Hessian LDLQ exacto por experto (ventana 16, `pair1`), refit ponderado por Hessiano (`svh`) y alineación de escala KL de extremo a extremo. Los expertos enrutados usan precisión mixta PAIR1 (K entre 2,0 y 4,0, selección MCKP asimétrica global en 6 grupos); las capas densas y DeltaNet usan SPEC1 K=6,0; embeddings, LM head y router usan 8-bit affine con group_size=64; las normas y la tabla n-gram se mantienen en BF16/FP32 sin pérdida.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline declarado: image-text-to-text, conversacional).
- Comprensión de imágenes gracias a la torre de visión incluida en la cuantización (`model-trunk.safetensors`).
- Razonamiento y generación de código (la evaluación incluye chunks de código retenidos).
- Capacidades multilingües parcialmente evidenciadas (evaluación en coreano), aunque la lista oficial de idiomas no está disponible.
- Decodificación especulativa mediante drafter MTP incluido y actualizado a la revisión upstream `e45bb9529f`.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Compatibilidad de despliegue: runtime `sushi` en Apple Silicon; el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización STQ requiere `sushi`.

## Casos de uso

- Inferencia local en Mac con memoria unificada: un Mac con 24 GB o más puede cargar los 14,9 GiB de pesos GPU residentes y transmitir la tabla n-gram de 40,6 GiB, permitiendo ejecutar un modelo multimodal de gran tamaño sin GPU dedicada.
- Prototipado de asistentes multimodales: la torre de visión incluida permite construir demos de image-text-to-text (descripción de imágenes, preguntas sobre capturas) en un portátil Apple Silicon.
- Evaluación de cuantizaciones de bajo bit: investigadores que comparen PAIR1/SPEC1 frente a otras técnicas pueden usar esta variante 3bpw junto a las de 4bpw y 2,25bpw del mismo autor para estudiar la curva de degradación KL.
- Generación de código en local: los chunks de código retenidos en la evaluación indican uso para autocompletado y generación en entornos sin conexión, con la ventaja de no enviar datos a la nube.
- Procesamiento de documentos con imágenes en flujos offline: al soportar entrada image-text-to-text, puede extraer información de capturas o páginas escaneadas en pipelines locales.
- Experimentación con decodificación especulativa: el drafter MTP incluido permite medir aceleraciones de decodificación en el runtime `sushi` sobre Apple Silicon.
- Docencia y formación: sirve para ilustrar técnicas de cuantización avanzada (Hessiano completo, LDLQ, alineación KL) con métricas reproducibles publicadas en BENCHMARKS.md.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a PyTorch BF16) en WikiText-2, chat retenido y chunks retenidos de coreano/código. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Retenido KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw (este) | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

KL estándar-4 en prompt: 0,054142 (89,70% top-1).

## Requisitos de hardware

- VRAM/memoria: 14,919 GiB de pesos GPU residentes más 12,235 GB de shards de expertos enrutados; el repo completo ocupa 53,07 GiB (57,0 GB) por la tabla n-gram de 40,6 GiB transmitida desde disco.
- Hardware objetivo declarado: Apple Silicon con 24 GB o más de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el runtime `sushi`, que es específico de macOS en Apple Silicon; no hay datos de despliegue en CUDA para esta cuantización.
- Cabe en GPU de consumo Apple (M-series con 24 GB+); no se confirma compatibilidad con GPUs consumer NVIDIA.
- Despliegue: `sushi serve` (beamivalice/sushi, con soporte Qwen4 STQ PAIR1/SPEC1); descarga vía `huggingface-cli`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | 28,9B (A3B) | no disponible | 3bpw STQ | apache-2.0 | Hugging Face, runtime sushi |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | 28,9B (A3B) | no disponible | 4bpw STQ | apache-2.0 | Hugging Face, runtime sushi |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 28,9B (A3B) | no disponible | 2,25bpw STQ | apache-2.0 | Hugging Face, runtime sushi |
| Qwen/Qwen4-35B-A3B (base) | 35B nominal (A3B) | no disponible | BF16 | apache-2.0 | Hugging Face, Transformers/vLLM/SGLang/TokenSpeed |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,072 frente al BF16, con acuerdo top-1 del 86,00% en datos retenidos; el pack 4bpw es más fiel si hay memoria suficiente.
- Requiere el runtime `sushi` y macOS sobre Apple Silicon; no es un artefacto estándar de Transformers ni funciona directamente en vLLM, SGLang o llama.cpp.
- La tabla n-gram de 40,6 GiB se transmite desde disco, lo que puede afectar la latencia y exige almacenamiento rápido.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad para esta variante.
- Lista de idiomas soportados no disponible; la evidencia multilingüe se limita a coreano en la evaluación.
- Longitud de contexto no especificada en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base y del runtime `sushi` antes de un uso comercial en producción.
- Sin datos de benchmarks de tareas ni de throughput; no se recomienda como base para decisiones de producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw/blob/main/BENCHMARKS.md
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
