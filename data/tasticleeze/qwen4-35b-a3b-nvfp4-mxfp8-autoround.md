# tasticleeze/Qwen4-35B-A3B-NVFP4-MXFP8-AutoRound

## Resumen

Qwen4-35B-A3B-NVFP4-MXFP8-AutoRound es una cuantización de precisión mixta del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y publicado en Hugging Face por el usuario tasticleeze. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 40.717.134.483 parámetros totales (unos 40,7 mil millones), del cual solo una fracción se activa por token (de ahí el sufijo A3B, que indica aproximadamente 3 mil millones de parámetros activos). Esta versión cuantizada reduce el peso del repositorio a 44,1 GB mediante una combinación de NVFP4, MXFP8, FP8 e INT4, pensada para ejecutarse en hardware Blackwell de consumo.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización granular por componente: los expertos enrutados se cuantizan a 4 bits con AutoRound, las proyecciones de atención y de Gated DeltaNet se mantienen en 8 bits (MXFP8), y los elementos sensibles (lm_head, expertos compartidos, routers, torre de visión) permanecen en BF16. El autor indica que está construido específicamente para dos RTX 5060 Ti de 16 GB, lo que lo convierte en un caso de interés para quienes quieren servir un MoE multimodal de ~40B en GPUs de consumo.

El modelo base incorpora arquitectura híbrida (atención completa combinada con Gated DeltaNet y atención dispersa), capacidades multimodales (pipeline image-text-to-text) y decodificación especulativa mediante MTP (multi-token prediction). Esta versión cuantizada requiere un parche menor en vLLM para cargarse correctamente, según se detalla en el archivo SERVING.md del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención completa + Gated DeltaNet + atención dispersa) con MTP para decodificación especulativa |
| Parametros totales | 40.717.134.483 (≈40,7B) |
| Parametros activos | ≈3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, expertos enrutados), MXFP8 (8 bits, atención y Gated DeltaNet), FP8 (8 bits, expertos MTP y embedding N-gram/PLE), INT4 (embedding de tokens, grupos de 128), BF16 (lm_head, expertos compartidos, routers, hyper-connections, torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina capas de atención completa con capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) y atención dispersa, además de un módulo MTP (multi-token prediction) empleado para decodificación especulativa. La model card menciona también un embedding N-gram (PLE) de aproximadamente 20B parámetros, lo que explica en parte la diferencia entre los 35B del nombre comercial y los 40,7B reales del checkpoint. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base en la información proporcionada.

Esta versión cuantizada fue producida con AutoRound (Intel) aplicando 1000 iteraciones por bloque a los expertos enrutados en las 40 capas, con datos de calibración procedentes de OpenCodeReasoning, OpenThoughts-114k, codeparrot-clean-valid y pile-calibration-v5. Los expertos MTP y el embedding N-gram (PLE) se toman sin cambios del release FP8 oficial de Qwen (commit 96ea0a8503ca). El autor cita el trabajo de Minima (arXiv 2609.04098) sobre la robustez de Gated DeltaNet frente a la cuantización y un bug de escalas desajustadas al fusionar capas, lo que justifica mantener esas proyecciones en 8 bits. No se detalla si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (pipeline declarado), con torre de visión mantenida en BF16.
- Generación de código, con calibración específica sobre datasets de razonamiento de código (OpenCodeReasoning, codeparrot).
- Razonamiento matemático y de tipo cadena de pensamiento, presumiblemente mediante etiquetas think del modelo base (no confirmado en la información disponible).
- Decodificación especulativa mediante MTP, que acelera la generación al predecir varios tokens por paso.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de un MoE multimodal de ~40B en dos RTX 5060 Ti de 16 GB: el objetivo declarado del autor es precisamente este escenario, aprovechando la cuantización mixta para que el checkpoint de 44,1 GB quepa en 32 GB de VRAM combinada con offload parcial.
- Asistente de código en estación de trabajo: los expertos enrutados están calibrados con OpenCodeReasoning y codeparrot, lo que lo hace adecuado para autocompletado y generación de código en entornos de desarrollo locales con GPU Blackwell.
- Procesamiento de documentos con imagen y texto: al conservar la torre de visión en BF16, puede emplearse para tareas de image-text-to-text como descripción de capturas, extracción de información de documentos escaneados o respuesta a preguntas sobre imágenes.
- Razonamiento con decodificación especulativa de baja latencia: el módulo MTP permite generar varios tokens por paso, útil en aplicaciones interactivas donde la latencia percibida importa (chat, agentes conversacionales).
- Investigación en cuantización: sirve como referencia reproducible de una receta granular (NVFP4 + MXFP8 + FP8 + INT4 + BF16) para estudiar el impacto de cada precisión en la calidad del modelo, con datos de calibración públicos.
- Despliegue en clúster pequeño con vLLM: al usar compressed-tensors y vLLM, puede integrarse en pipelines de inferencia con batching continuo, aunque requiere el parche indicado en SERVING.md.
- Prototipado de agentes multimodales: combinando visión y generación de texto en un solo checkpoint, es adecuado para experimentar con flujos que alternan imagen y texto, siempre que se valide empíricamente el soporte de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona comparaciones cualitativas con la cuantización NVFP4 de RadixArk y mediciones KL de terceros (bertholomus, dymoo, ProCreations, beanscrack, sambit9238), pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de perplejidad en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,1 GB en safetensors; en inferencia con vLLM se necesita además memoria para KV cache y activaciones. El autor lo diseña para 2× RTX 5060 Ti de 16 GB (32 GB totales), lo que implica offload o reparto entre GPUs.
- GPU recomendadas: RTX 5060 Ti 16 GB (Blackwell) en configuración de dos unidades, según el autor. Para mayor holgura, GPUs Blackwell profesionales (RTX 6000 Blackwell, B200) o A100/H100 con suficiente VRAM, aunque no se documentan configuraciones para estas.
- Cabe en GPU de consumo: sí, en dos RTX 5060 Ti de 16 GB según el autor; en una sola GPU de consumo de 24 GB (RTX 4090) no se garantiza por el tamaño del checkpoint.
- Opciones de despliegue: vLLM (librería declarada), con parche necesario para cargar el modelo (ver SERVING.md). No se mencionan llama.cpp, Ollama ni TGI; el formato compressed-tensors y las precisiones NVFP4/MXFP8 limitan las alternativas.
- Latencia y throughput: no disponibles. La decodificación especulativa vía MTP debería mejorar el throughput respecto a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tasticleeze/Qwen4-35B-A3B-NVFP4-MXFP8-AutoRound | 40,7B totales, ≈3B activos | no disponible | NVFP4 + MXFP8 + FP8 + INT4 + BF16 | apache-2.0 | Hugging Face, requiere parche vLLM |
| RadixArk (Qwen4 NVFP4) | mismo modelo base | no disponible | NVFP4 | apache-2.0 (presumible) | Hugging Face, citado como referencia de calidad |
| unsloth/Qwen4-35B-A3B-GGUF | mismo modelo base | no disponible | GGUF (varias precisiones) | apache-2.0 (presumible) | Hugging Face, orientado a llama.cpp |
| Qwen/Qwen4-35B-A3B (FP8 oficial) | 40,7B totales, ≈3B activos | no disponible | FP8 | apache-2.0 | Hugging Face, referencia del autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- La cuantización a 4 bits de los expertos enrutados introduce pérdida de calidad respecto al modelo base; el autor la mitiga con AutoRound, pero no publica métricas de degradación.
- Requiere un parche en vLLM para cargarse correctamente (SERVING.md); sin él, el despliegue estándar puede fallar.
- El soporte de vLLM para embeddings de tokens cuantizados en Qwen4 era inexistente y hubo que abrir un fix upstream (PR 72825), lo que indica posible fragilidad en versiones futuras.
- Diseñado para Blackwell (NVFP4 y MXFP8 requieren soporte de esa generación); no es portable a GPUs Ampere o Ada sin conversión.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en modelos de esta familia y puede incrementarse con la cuantización.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base (enlazada en la model card) por si impone condiciones adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- El autor reconoce el uso de Claude (Anthropic) para diseñar el pipeline, los tests y redactar la model card, lo que conviene tener en cuenta al evaluar la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tasticleeze/Qwen4-35B-A3B-NVFP4-MXFP8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper citado (Minima, Gated DeltaNet y cuantización): https://arxiv.org/abs/2609.04098
- AutoRound (Intel): https://github.com/intel/auto-round
- vLLM: https://github.com/vllm-project/vllm
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Fix upstream de vLLM para embeddings cuantizados: https://github.com/vllm-project/vllm/pull/72825
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- PyTorch: https://pytorch.org
- Cuantización NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk
- Cuantización NVFP4 de bertholomus: https://huggingface.co/bertholomus/Qwen3.8-Flash-Next-NVFP4-GPTQ
- Cuantización NVFP4 de Minima: https://huggingface.co/minima-ai/mnma_qwen3.8_27b_nvfp4
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Intel AI: https://huggingface.co/intel-ai
- Tech2wild W4A16-FP8PLE: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- primitive-ai: https://huggingface.co/primitive-ai
- dymoo (sensibilidad): https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- ProCreations: https://huggingface.co/ProCreations
- beanscrack: https://huggingface.co/beanscrack
- sambit9238: https://huggingface.co/sambit9238
- TensorRaya: https://github.com/TensorRaya
- The Kaitchup: https://huggingface.co/kaitchup
- Dataset de calibración OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset de calibración OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset de calibración codeparrot-clean-valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
- Dataset de calibración pile-calibration-v5: https://huggingface.co/datasets/lemon07r/pile-calibration-v5
