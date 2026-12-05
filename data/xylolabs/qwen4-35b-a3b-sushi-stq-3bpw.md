# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantización de 3 bits por peso (3bpw) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs el 5 de diciembre de 2026. El modelo base es un transformer híbrido de tipo MoE (mezcla de expertos) con atención lineal combinada con atención dispersa, diseñado para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. Esta versión cuantizada emplea el formato propietario Sushi STQ de Xylolabs, optimizado específicamente para Apple Silicon mediante el runtime `sushi`.

El problema que resuelve esta ficha es el de ejecutar un modelo de aproximadamente 29.000 millones de parámetros reales (nominalmente 35B con 3B activos) en equipos con memoria unificada de 24 GB o más, algo imposible con los pesos en BF16 originales. La cuantización reduce los pesos residentes en GPU a 14,9 GiB, manteniendo el backbone de lenguaje completo, la torre de visión, el drafter MTP y una tabla n-gram por capa en BF16 sin pérdidas. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia actual radica en que demuestra que es viable desplegar un modelo de razonamiento multimodal con contexto de un millón de tokens en hardware de consumo Apple, a costa de una degradación medible pero acotada (KL medio de 0,072 y top-1 del 89,7 % en el prompt estándar). No obstante, requiere un runtime muy específico y no es compatible con los stacks habituales de inferencia como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa, torre de visión y drafter MTP |
| Parametros totales | 28.923.571.603 (dato real de safetensors; nominal 35B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card del base) |
| Tipos de cuantizacion | STQ 3bpw (PAIR1 K=2.0–4.0 en expertos enrutados; SPEC1 K=6.0 en atención densa, DeltaNet y expertos compartidos; 8-bit group_size=64 en embeddings, LM head y router; BF16 en normas, conv1d, torre de visión y tabla n-gram) |
| Idiomas soportados | no disponible (la model card cita evaluación en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards: `model-trunk.safetensors`, `trunk-stq.safetensors`, `layer-0..39.safetensors`, `mtp-0.safetensors`, `ngram-00000..00010.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal (DeltaNet, según la nomenclatura de los tensores cuantizados) con capas de atención dispersa, lo que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas. Incluye además embeddings n-gram por capa que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador, y un drafter MTP (multi-token prediction) para decodificación especulativa. El modelo es multimodal (pipeline `image-text-to-text`), con una torre de visión incluida en `model-trunk.safetensors`.

El proceso de cuantización de Xylolabs aplica Full-Hessian LDLQ por experto con ventana 16 (esquema `pair1`), refit ponderado por Hessiana (`svh`) y alineación de escala KL de extremo a extremo. Los expertos enrutados usan precisión mixta PAIR1 con K entre 2,0 y 4,0 mediante una selección MCKP asimétrica global en 6 grupos; las capas densas usan SPEC1 K=6,0. La tabla n-gram se conserva en BF16 sin pérdidas. La evaluación se hizo contra log-probabilidades exactas en PyTorch BF16 sobre WikiText-2, chat retenido y fragmentos de código y coreano retenidos. No se dispone de información sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.000.000 de tokens.
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión incluida.
- Capacidades de agente de largo horizonte: la model card del base destaca entregables sostenidos en tareas de trabajo del conocimiento.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Decodificación especulativa mediante drafter MTP, que acelera la generación.
- Modo de razonamiento con etiquetas think y control de esfuerzo de pensamiento (según la model card del base).
- Soporte multilingüe (la evaluación de la cuantización incluye coreano; el conjunto completo de idiomas no está detallado).
- Tool calling y function calling: no confirmado explícitamente en la información disponible para esta variante cuantizada.

## Casos de uso

- Asistente de código en local sobre Mac: con 14,9 GiB de pesos residentes cabe en un Mac de 24 GB o más, permitiendo autocompletado y refactorización sin enviar código a la nube.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y la torre de visión permiten procesar informes extensos con figuras en una sola pasada.
- Agentes de automatización de escritorio: el drafter MTP y la arquitectura híbrida reducen la latencia por token, adecuado para bucles de agente multi-paso.
- Prototipado de aplicaciones multimodales en Apple Silicon: útil para desarrolladores que quieren validar pipelines image-text-to-text antes de migrar a infraestructura GPU.
- Procesamiento de corpus multilingües: la evaluación incluye coreano, lo que sugiere utilidad en tareas de traducción y análisis de texto en varios idiomas.
- Investigación en cuantización extrema: sirve como referencia reproducible de un esquema 3bpw con métricas KL publicadas frente a BF16.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio (global) | 0,072025 |
| WikiText-2 KL / top-1 | 0,089854 / 87,72 % |
| Chat KL / top-1 | 0,042563 / 90,48 % |
| Held-out KL / top-1 | 0,083656 / 86,00 % |
| Prompt estándar-4 KL / top-1 | 0,054142 / 89,70 % |
| Pesos GPU residentes | 14,919 GiB |
| Shards de expertos enrutados | 12,235 GB |
| Tamano total del repo | 57,0 GB (53,07 GiB descargados) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 24 GB o más en Apple Silicon (14,9 GiB de pesos GPU + 40,6 GiB de tabla n-gram transmitida por streaming).
- GPU recomendadas: exclusivamente Apple Silicon (M-series); no se indica compatibilidad con A100, H100 ni RTX.
- Cabe en GPU de consumo Apple con 24 GB o más; no hay soporte documentado para GPUs NVIDIA de consumo.
- Despliegue: únicamente mediante el runtime `sushi` (`beamivalice/sushi`) con soporte Qwen4 STQ PAIR1/SPEC1 en macOS Apple Silicon.
- No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-3bpw | 28,9B (3B activos) | 1M | STQ 3bpw | Apache 2.0 | Apple Silicon 24 GB+ |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | BF16 | Apache 2.0 | GPU con ~70 GB+ |
| Alternativas GGUF/AWQ del mismo base | no disponible | 1M | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio de 0,072 y top-1 de 86–90 % frente a BF16, con mayor pérdida en texto fuera de dominio (held-out).
- Requiere el runtime propietario `sushi` y macOS Apple Silicon; no es portable a otros stacks ni a GPUs NVIDIA.
- La tabla n-gram de 40,6 GiB se transmite por streaming, lo que exige almacenamiento rápido y puede afectar a la latencia.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en la model card.
- Idiomas: el conjunto completo no está detallado; la evaluación solo cubre inglés, coreano y código.
- Licencia Apache 2.0 permite uso comercial, pero el runtime `sushi` puede tener sus propias condiciones no especificadas aquí.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- [Hugging Face: Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw](https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Runtime sushi (beamivalice/sushi)](https://github.com/beamivalice/sushi)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Blog Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud: qwen4-35b-a3b](https://www.qwencloud.com/models/qwen4-35b-a3b)
