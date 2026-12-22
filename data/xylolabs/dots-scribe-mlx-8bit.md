# Xylolabs/dots.scribe-MLX-8bit

## Resumen

dots.scribe es un modelo de reconocimiento automático del habla (ASR) y diarización de hablantes desarrollado por dots studio, diseñado específicamente para escenarios de "cocktail party" con múltiples hablantes y solapamiento de voz. Se construye sobre una arquitectura tipo `qwen3_omni_moe` (MoE multimodal con codificadores de audio y visión) y su objetivo principal es la detección de alta cobertura de habla solapada, un problema tradicionalmente difícil para los sistemas ASR convencionales.

La versión aquí descrita, `dots.scribe-MLX-8bit`, es una cuantización de 8 bits en formato MLX realizada por Xylolabs para Apple Silicon, con `group_size=64`. Las proyecciones del modelo de lenguaje, los expertos MoE, los embeddings, las puertas del router y el `lm_head` están en 8 bits, mientras que el codificador de audio de 32 capas, el codificador de visión, las normalizaciones y los tensores 1D permanecen en BF16.

Su relevancia radica en que ofrece un pipeline end-to-end de transcripción y diarización con detección de solapamiento sin ventanas deslizantes, con métricas publicadas sobre el benchmark ciego CHiME-8 NOTSOFAR-1 (91,90 % de recall de solapamiento sostenido, 5,43 % DER) y salidas en JSON, RTTM, SRT y VTT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_omni_moe (MoE multimodal con codificador de audio de 32 capas y codificador de visión) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine MLX (`group_size=64`); codificador de audio, codificador de visión, normas y tensores 1D en BF16 |
| Idiomas soportados | no disponible (la model card upstream está en inglés y chino simplificado; no se especifica el conjunto de idiomas soportados por el modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `dots-studio/dots.scribe` emplea una arquitectura `qwen3_omni_moe`, es decir, un transformer con mezcla de expertos (MoE) y componentes multimodales: un codificador de audio de 32 capas y un codificador de visión. La cuantización de Xylolabs aplica 8 bits afines con `group_size=64` a las proyecciones del modelo de lenguaje, los expertos MoE, los embeddings, las puertas del router y el `lm_head`; el resto de componentes (codificadores, normas y tensores 1D) se mantienen en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un mecanismo denominado TM2S ("How TM2S Works") y un informe técnico "coming soon", pero no se detalla su funcionamiento en la información proporcionada. La cuantización fue evaluada en PyTorch sobre NVIDIA H200 comparando contra BF16 en WikiText-2, chat y texto reservado, con TF32 desactivado.

## Capacidades

- Reconocimiento automático del habla (ASR) con pipeline `automatic-speech-recognition`.
- Diarización de hablantes (identificación de quién habla en cada segmento).
- Detección de habla solapada de alta cobertura: métrica `SOR@0.6s` (solapamiento sostenido ≥600 ms con ≥50 % de cobertura).
- Procesamiento end-to-end sin ventanas deslizantes.
- Generación de salidas estructuradas en JSON, RTTM, SRT y VTT.
- Componente de visión integrado en la arquitectura base (codificador de visión), aunque la model card no detalla tareas de visión específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Transcripción de reuniones multiparte: el modelo está diseñado para escenarios de "cocktail party" con varios hablantes simultáneos; su detección de solapamiento sostenido (91,90 % en CHiME-8 NOTSOFAR-1) permite transcribir reuniones donde varias personas hablan a la vez sin perder segmentos.
- Generación de subtítulos con identificación de hablante: la salida en SRT y VTT con diarización permite producir subtítulos listos para publicación que distinguen quién dice cada frase.
- Actas automáticas de reuniones: la salida JSON estructurada con segmentos y hablantes se puede postprocesar para generar resúmenes y actas con atribución de intervenciones.
- Análisis de llamadas de atención al cliente: la diarización y la transcripción end-to-end permiten separar agente y cliente en grabaciones y alimentar sistemas de calidad o compliance.
- Investigación en procesamiento de audio: el modelo sirve como referencia para evaluar técnicas de detección de solapamiento y diarización sobre benchmarks como CHiME-8 NOTSOFAR-1.
- Despliegue local en Apple Silicon: la versión MLX 8-bit (34,8 GB) permite ejecutar el pipeline completo en equipos con memoria unificada suficiente, sin depender de GPUs NVIDIA, mediante `mlx-vlm`.
- Pipelines de transcripción forense o periodística: la salida RTTM es el formato estándar para evaluar y anotar diarización, útil en flujos de verificación y anotación.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad de la cuantización (KL frente a BF16, medida en PyTorch sobre NVIDIA H200, con TF32 desactivado):

| Build | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 34.815 GB | 0.005419 | 0.003567 | 0.003540 | 0.004175 | 96.95% | 6/7 |
| Xylolabs MLX 6-bit | 27.185 GB | 0.011045 | 0.007710 | 0.007347 | 0.008701 | 95.75% | 6/7 |

Métricas del modelo base `dots.scribe` en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones, canal único):

| Metrica | Valor |
|---|---|
| SOR@0.6s (recall de solapamiento sostenido) | 91.90% |
| DER@0.25s | 5.43% |
| tcp@5s | 23.25% |

No se han publicado en la información disponible resultados de benchmarks estándar de ASR como WER sobre LibriSpeech, Common Voice u otros conjuntos.

## Requisitos de hardware

- Tamano del repositorio: 34,8 GB (pesos en 8 bits MLX). La VRAM/memoria unificada necesaria para inferencia será del orden de ese tamaño más el overhead de activaciones y del codificador de audio en BF16; no se ha publicado una cifra exacta.
- Optimizado para Apple Silicon mediante la librería MLX y `mlx-vlm`; requiere memoria unificada suficiente para alojar ~35 GB de pesos, por lo que encaja en equipos Apple con 48 GB o más de memoria unificada.
- No está pensado para GPUs NVIDIA en su formato MLX; para ese entorno existen las versiones BF16 y FP8 del modelo base y una build para Tenstorrent Tensix.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`); el modelo base soporta vLLM v0.32.0 según la model card upstream.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dots.scribe-MLX-8bit | no disponible | no disponible | Mean KL 0.004175 vs BF16; Top-1 96.95% | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| Xylolabs/dots.scribe-MLX-6bit | no disponible | no disponible | Mean KL 0.008701 vs BF16; Top-1 95.75% | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| dots-studio/dots.scribe (BF16) | no disponible | no disponible | SOR@0.6s 91.90%, DER@0.25s 5.43% en CHiME-8 NOTSOFAR-1 | Apache 2.0 | Hugging Face |
| dots-studio/dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/dots.scribe-Tenstorrent-Tensix | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR/diarización comparables (p. ej. Whisper, pyannote) en la información proporcionada, por lo que no se incluye comparación numérica con ellos.

## Limitaciones y advertencias

- La cuantización introduce una pérdida de fidelidad frente a BF16: Mean KL de 0,004175 y Top-1 del 96,95 % en las pruebas de Xylolabs; no es una copia exacta del modelo original.
- El tamaño del repositorio (34,8 GB) implica requisitos de memoria elevados para un modelo de ASR, lo que limita su despliegue en equipos modestos.
- La model card no especifica los idiomas soportados; no se debe asumir cobertura multilingüe.
- No hay información sobre sesgos, tasas de alucinación en transcripción ni comportamiento en audio de baja calidad o ruido extremo.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE de Xylolabs; el proyecto es independiente y no está afiliado a Tenstorrent Inc.
- El modelo está cuantizado en MLX y orientado a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA con los mismos pesos.
- El informe técnico del modelo base está anunciado como "coming soon", por lo que faltan detalles de entrenamiento y evaluación reproducibles.
- No se han publicado resultados de WER en benchmarks estándar de ASR en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revisión upstream: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Versión FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Versión MLX 6-bit: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit
- Versión Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Web de dots studio: https://studio.dots.ai/
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
