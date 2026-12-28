# Xylolabs/dots.scribe-MLX-8bit

## Resumen

dots.scribe-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo dots.scribe, desarrollado originalmente por dots studio y adaptado por Xylolabs para su ejecución en Apple Silicon. Se trata de un modelo multimodal orientado al reconocimiento automático de voz (ASR) con diarización de hablantes, diseñado específicamente para resolver el problema de la "fiesta cocktail": transcribir conversaciones solapadas de múltiples hablantes manteniendo alta precisión.

La arquitectura subyacente es de tipo MoE multimodal (etiquetada como `qwen3_omni_moe`), que combina un codificador de audio de 32 capas, un codificador de visión, proyecciones del modelo de lenguaje, expertos MoE y embeddings. En esta versión MLX, las proyecciones del LM, expertos, embeddings, router gates y `lm_head` están cuantizados a 8 bits con `group_size=64`, mientras que el codificador de audio, el de visión, las normas y los tensores 1D permanecen en BF16.

El modelo es relevante para desarrolladores que necesitan transcripción y diarización de alta calidad en hardware Apple (Mac con chips M-series), donde MLX ofrece un rendimiento nativo superior a las alternativas basadas en CUDA. El tamaño del repositorio es de 34,8 GB, y la licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen3_omni_moe): codificador de audio de 32 capas, codificador de visión, LM con expertos MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits affine MLX (`group_size=64`); codificadores de audio/visión, normas y tensores 1D en BF16 |
| Idiomas soportados | no disponible (la model card original indica inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

dots.scribe emplea una arquitectura híbrida multimodal basada en un backbone `qwen3_omni_moe`. El componente de audio es un codificador de 32 capas que procesa la señal sonora, complementado por un codificador de visión. El modelo de lenguaje integra capas MoE con expertos y router gates, lo que permite un equilibrio entre capacidad total y cómputo activo por token, aunque los parámetros exactos no están disponibles en la información proporcionada.

La cuantización aplicada por Xylolabs es de 8 bits affine con `group_size=64` sobre las proyecciones del LM, expertos MoE, embeddings, router gates y `lm_head`. El entrenamiento original del modelo base incluye técnicas de detección de solapamiento (overlap-first) y el mecanismo TM2S (referenciado en la model card), aunque los detalles sobre número de tokens, composición del dataset o uso de RLHF/DPO no están disponibles. La cuantización se validó midiendo la divergencia KL frente al modelo BF16 en WikiText-2, chat y texto held-out (evaluado en NVIDIA H200 con PyTorch, FP16 para el cuantizado y BF16 para el baseline).

## Capacidades

- Reconocimiento automático de voz (ASR) de alta precisión en conversaciones multi-hablante.
- Diarización de hablantes: identificación y separación de quién habla en cada segmento.
- Detección de solapamiento de voz (overlapping speech) con alta recall (91,9 % sostenido según la model card).
- Procesamiento de audio como entrada directa en formato WAV.
- Generación de transcripciones con formato de salida JSON, RTTM, SRT y VTT (según la model card del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con `mlx-vlm` para ejecución en Apple Silicon.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión: el modelo incluye codificador de visión, pero no se detallan capacidades específicas en la información proporcionada.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo puede procesar grabaciones con múltiples participantes y generar transcripciones etiquetadas por hablante (diarización), siendo adecuado para actas automáticas en entornos empresariales gracias a su capacidad de manejar solapamiento de voz.
- Atención al cliente y call centers: con un 5,4 % DER en CHiME-8 NOTSOFAR-1, el modelo permite transcribir y separar agentes de clientes en grabaciones telefónicas o de vídeo, facilitando el análisis de calidad y el cumplimiento normativo.
- Subtitulado automático multihablante: la generación de salida en SRT y VTT permite crear subtítulos sincronizados con identificación de hablante para contenido de vídeo, entrevistas o podcasts, usando el modo de diarización integrado.
- Análisis de reuniones para asistentes de notas: integrado en un pipeline de agentes, el modelo puede transcribir reuniones y pasar el texto estructurado a un LLM posterior para resúmenes y extracción de acciones, aprovechando el formato JSON de salida.
- Investigación en procesamiento de audio: para investigadores que trabajan en separación de fuentes y solapamiento de habla, el modelo ofrece un rendimiento de referencia (91,9 % overlap recall, 5,4 % DER) y una versión cuantizada para experimentación en Mac locales sin necesidad de GPUs dedicadas.
- Sistemas de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, ejecutándose localmente en Mac con chip Apple Silicon gracias a la cuantización MLX 8-bit que reduce el requisito de memoria frente a BF16.
- Cumplimiento y auditoría de comunicaciones: procesamiento local de grabaciones sensibles (llamadas, reuniones legales) sin enviar audio a servicios en la nube, aprovechando la licencia Apache 2.0 y la ejecución en hardware Apple.

## Benchmarks y rendimiento

| Modelo | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 34,815 GB | 0,005419 | 0,003567 | 0,003540 | 0,004175 | 96,95 % |
| Xylolabs MLX 6-bit | 27,185 GB | 0,011045 | 0,007710 | 0,007347 | 0,008701 | 95,75 % |

La evaluación se realizó en NVIDIA H200 con PyTorch frente al modelo BF16, con TF32 deshabilitado y el modelo cuantizado en FP16. Los benchmarks de ASR del modelo base (dots.scribe) reportas 91,9 % de solapamiento sostenido y 5,4 % DER en CHiME-8 NOTSOFAR-1 blind. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 35 GB para los pesos en 8 bits MLX (tamaño del repositorio: 34,8 GB). La memoria real de inferencia es superior al tamaño de los pesos debido a los buffers de activación y al codificador de audio en BF16.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada). La model card indica que requiere Apple Silicon; no se proporcionan recomendaciones de GPU NVIDIA para esta versión MLX.
- Cabe en consumer GPU: en Mac con memoria unificada de al menos 48 GB o 64 GB (según el modelo de chip). No es adecuado para GPUs consumer con 24 GB o menos.
- Opciones de despliegue: `mlx-vlm` (librería recomendada para ejecución), con el comando `python -m mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama o TGI para esta versión MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs dots.scribe-MLX-8bit | no disponible | no disponible | Mean KL 0,004175, Top-1 96,95 % (vs BF16) | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs dots.scribe-MLX-6bit | no disponible | no disponible | Mean KL 0,008701, Top-1 95,75 % | Apache 2.0 | Hugging Face (MLX) |
| dots.scribe (BF16) | no disponible | no disponible | 91,9 % overlap recall, 5,4 % DER en CHiME-8 NOTSOFAR-1 | Apache 2.0 | Hugging Face |
| dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (ASR con diarización) como Whisper u otros, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- La cuantización 8-bit introduce divergencia respecto al modelo BF16, cuantificada en un Mean KL de 0,004175 y un Top-1 de 96,95 %. Para aplicaciones que requieran fidelidad máxima al BF16, debe considerarse esta pérdida de precisión.
- Los idiomas soportados no están detallados en la información disponible; la model card original hace referencia a inglés. No se garantiza soporte multilingüe.
- La longitud de contexto no está especificada, lo que limita la planificación de cargas de audio muy largas.
- Requiere hardware Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin reconversión de formato.
- Riesgo de alucinación: como modelo generativo multimodal, puede producir transcripciones no fieles al audio en segmentos con ruido, solapamiento extremo o baja calidad.
- Sesgos: no se dispone de información sobre sesgos demográficos, acústicos o de idioma en la model card.
- Los codificadores de audio y visión permanecen en BF16, lo que reduce el ahorro de memoria respecto a una cuantización completa.
- La model card indica que el proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los términos del NOTICE y LICENSE incluidos en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revisión del modelo base: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Versión Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Versión MLX 6-bit: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/dots.scribe-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del modelo base: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Sitio de dots studio: https://studio.dots.ai/
- Colección en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Checkpoint BF16: https://huggingface.co/dots-studio/dots.scribe
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Licencia del modelo base: https://huggingface.co/dots-studio/dots.scribe/blob/main/LICENSE
- Documento de benchmarks (relativo): BENCHMARKS.md
- CSV de precisión (relativo): accuracy-by-size.csv
- MANIFEST (relativo): MANIFEST
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq/main
