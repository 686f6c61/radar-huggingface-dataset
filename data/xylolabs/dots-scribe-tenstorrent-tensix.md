# Xylolabs/dots.scribe-Tenstorrent-Tensix

## Resumen

dots.scribe-Tenstorrent-Tensix es un repositorio de pesos cuantizados y empaquetados en formato "tile-packed" para la arquitectura Tensix de Tenstorrent, derivado del modelo base dots-studio/dots.scribe mediante cuantización post-entrenamiento con el toolkit tensix-bfp-gptq. El modelo base es un sistema de reconocimiento automático del habla (ASR) y diarización de hablantes orientado a conversaciones con solapamiento de voces, construido sobre la arquitectura MoE Thinker de Qwen3-Omni. Lo publica Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent Inc.

El paquete ocupa 19,86 GB e incluye los expertos MoE de la capa "thinker" de 48 capas en formato bfloat4_b, las proyecciones de atención en bfloat8_b, y el codificador de audio de 32 capas, embeddings, routers, normas y LM head en BF16, omitiendo la torre de visión no utilizada. La tarea declarada en el pipeline es automatic-speech-recognition, con soporte adicional de detección de solapamiento y diarización.

Su relevancia radica en trasladar un modelo de ASR multi-hablante de alto rendimiento a hardware de aceleración alternativo con cuantización de precisión mixta verificada: la métrica top-1 alcanza el 94,06% y la KL media frente al checkpoint BF16 es de 0,015480 según la evaluación publicada en NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE "thinker" de 48 capas (Qwen3-Omni MoE Thinker) con codificador de audio de 32 capas; torre de visión omitida en este paquete |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, sin desglose publicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos MoE), bfloat8_b (proyecciones de atención), BF16 (codificador de audio, embeddings, routers, normas, LM head) |
| Idiomas soportados | no disponible en la model card; la evaluación publicada incluye divisiones bilingües inglés/coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles ("bfp4-packed/"), formato nativo Tensix; requiere unpack a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base dots.scribe se construye sobre la arquitectura Qwen3-Omni MoE Thinker, un transformer con mezcla de expertos orientado a la detección y transcripción de habla solapada. En este repositorio de Xylolabs los expertos de las 48 capas "thinker" se cuantizan a bfloat4_b, las proyecciones de atención a bfloat8_b, y el codificador de audio de 32 capas junto con embeddings, routers, normas y LM head se mantienen en BF16. La torre de visión queda excluida del paquete.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO). La innovación técnica destacable de este repositorio es la cuantización de precisión mixta orientada a los bloques Tenstorrent Tensix mediante el toolkit tensix-bfp-gptq, con verificación de integridad y desempaquetado reproducible. La evaluación publicada por el autor mide la degradación respecto al checkpoint BF16 del thinker: WikiText-2 KL de 0,017229, chat KL de 0,014337, held-out KL de 0,014874, KL media de 0,015480 y top-1 de 94,06%, todo medido en NVIDIA H200 con PyTorch.

## Capacidades

- Reconocimiento automático del habla (ASR) de múltiples hablantes, con detección explícita de habla solapada.
- Diarización de hablantes e identificación de intervenciones concurrentes, sin diarizador externo.
- Salida estructurada en formatos JSON, RTTM, SRT y VTT.
- Evaluación y detección de solapamiento sostenido con alta recall (91,90% SOR@0.6s en CHiME-8 NOTSOFAR-1 ciego).
- Procesamiento de audio sin ventanas deslizantes ni segmentadores externos en el flujo evaluado.
- Soporte bilingüe en las evaluaciones publicadas (inglés y coreano); el conjunto completo de idiomas no está declarado.
- Capacidad de ejecución sobre hardware Tensix (Blackhole/Wormhole) tras el empaquetado bfp4/bfp8.

## Casos de uso

- Transcripción de reuniones y actas: el modelo cubre conversaciones multi-hablante con solapamiento y produce salidas RTTM, SRT o VTT directamente, lo que permite generar subtítulos y transcripciones de sesiones de trabajo sin diarizador adicional.
- Análisis forense de audio en entornos de hardware Tensix: la cuantización bfp4/bfp8 permite desplegar inferencia de ASR en placas Blackhole o Wormhole sin depender de GPUs NVIDIA, útil en despliegues edge o soberanos.
- Subtitulado automático con identificación de hablante: combina la transcripción y la diarización en una sola pasada, generando archivos VTT con etiquetas de hablante para vídeos de reuniones o podcasts.
- Atención al cliente en call centers: la detección de solapamiento es relevante cuando los clientes interrumpen al agente, escenario habitual en llamadas reales que los ASR convencionales degradan por descarte de habla concurrente.
- Investigación en benchmarks de solapamiento: el formato empaquetado y las métricas KL publicadas permiten reproducir evaluaciones de cuantización bfp4/bfp8 y contrastar con el checkpoint BF16 de referencia.
- Procesado por lotes de grabaciones ambientales en entorno Tensix: un empaquetado de 19,86 GB facilita el despliegue en nodos con memoria limitada frente a un BF16 completo.

## Benchmarks y rendimiento

Datos publicados en la model card del paquete cuantizado (medición en NVIDIA H200, PyTorch, frente al checkpoint BF16 del thinker):

| Carpeta | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Kl media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs `bfp4-packed/` | 19,86 GB | 0,017229 | 0,014337 | 0,014874 | 0,015480 | 94,06% |

Datos publicados del modelo base dots.scribe en CHiME-8 NOTSOFAR-1 (canal único ciego, 160 sesiones):

| Metrica | Valor |
|---|---:|
| SOR@0.6s (recall de solapamiento sostenido) | 91,90% |
| DER@0.25s | 5,43% |
| tcp@5s | 23,25% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es de ASR y diarización, no de razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete empaquetado ocupa 19,86 GB; tras unpack a BF16 el peso es mayor, no disponible con precisión en la información proporcionada.
- GPU recomendadas para evaluación: la model card cita NVIDIA H200 (PyTorch) como plataforma de medición; no se especifican requisitos mínimos para otros aceleradores.
- Inferencia sobre Tensix: el formato está pensado para ejecutarse en hardware Tenstorrent Tensix (Blackhole, Wormhole), no en GPU consumer estándar sin despaquetado previo.
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: toolkit tensix-bfp-gptq (comandos `verify` y `unpack`), entorno Python 3.10–3.14 y vLLM v0.32.0 citados en el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dots.scribe-Tenstorrent-Tensix | no disponible | no disponible | Top-1 94,06% frente a BF16 (KL media 0,015480); 91,90% SOR@0.6s | Apache-2.0 | Hugging Face (19,86 GB) |
| dots-studio/dots.scribe (BF16) | no disponible | no disponible | Referencia BF16; mismas métricas CHiME-8: 91,90% SOR@0.6s, 5,43% DER@0.25s | Apache-2.0 | Hugging Face |
| dots-studio/dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se han identificado en la información disponible otros modelos comparables de ASR multi-hablante con empaquetado específico para Tensix.

## Limitaciones y advertencias

- El paquete cuantizado introduce pérdida frente al BF16 de referencia (KL media 0,015480), por lo que escenarios sensibles a transcripción exacta deberían validarse contra el modelo base.
- Requiere unpack a BF16 o carga mediante el toolkit tensix-bfp-gptq; no es un formato de uso directo en transformers sin ese paso previo.
- La torre de visión está omitida, por lo que no hay capacidades de vídeo o imagen en este paquete.
- El conjunto de idiomas soportados no está declarado; las evaluaciones bilingües publicadas se limitan a inglés y coreano.
- La longitud de contexto no está publicada, por lo que no se puede garantizar el manejo de audios largos sin segmentación.
- Proyecto comunitario independiente de Xylolabs, no respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse NOTICE y MANIFEST para trazar la revisión de origen y las modificaciones.
- Riesgo de alucinación en ASR: como todo sistema de transcripción, puede generar texto plausible en tramos de audio degradado o con música; no se documentan tasas específicas de alucinación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Modelo base (revisión concreta): https://huggingface.co/dots-studio/dots.scribe/tree/385cc4980b994879b5659d1df2ed4995fb28ef77
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Toolkit tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio dots.scribe: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- BENCHMARKS.md: https://github.com/XylolabsInc/tensix-bfp-gptq (referenciado en la model card; ruta exacta no disponible)
- Página de dots studio: https://studio.dots.ai/
- Informe técnico y página de demo: próximamente, según la model card (sin URL disponible)
