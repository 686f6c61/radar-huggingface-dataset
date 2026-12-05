# Nukthean/soriya-asr-khmer-325m

## Resumen

Soriya ASR Khmer 325M es un modelo de reconocimiento automático del habla (ASR) para jemer (khmer), desarrollado por el usuario Nukthean y publicado en Hugging Face bajo licencia Apache 2.0. Combina la torre de audio Conformer de 12 capas del modelo google/embeddinggemma-2 (dimensión 1024) con un lector CTC de 6 capas Transformer (dimensión 512, 8 cabezas, vocabulario de 582 unidades). El resultado es un modelo de aproximadamente 324,8 millones de parámetros y unos 620 MB en safetensors.

El modelo resuelve la transcripción de audio en jemer mediante CTC, un enfoque sin decodificador autorregresivo que simplifica la inferencia y reduce la latencia frente a arquitecturas encoder-decoder. Está entrenado en dos etapas: primero sobre el corpus Digital-Divide-Data/khmer-speech-dataset y después con adaptación multi-dominio sobre datos conversacionales y ministeriales.

Es relevante por su tamaño compacto (325M) y su rendimiento en dominio: 3,91 % de CER en el corpus de evaluación interno. No obstante, el propio autor lo etiqueta como "archived" y experimento temprano, y remite a una versión posterior (Krama Khmer ASR) para uso en producción. Esta ficha describe el checkpoint tal como está publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (torre de audio de 12 capas, d=1024) + lector CTC Transformer de 6 capas (d=512, 8 cabezas) |
| Parametros totales | 324.836.211 (~324,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; el autor recomienda segmentos de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el autor no documenta cuantizaciones para este checkpoint) |
| Idiomas soportados | jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ~620 MB) y model.pt (~652 MB) |

## Arquitectura y entrenamiento

El modelo es un sistema híbrido: reutiliza la torre de audio Conformer de google/embeddinggemma-2 como extractor de características acústicas y añade un lector CTC de 6 capas Transformer que proyecta las representaciones a un vocabulario de 582 unidades. La decodificación es CTC pura, sin decodificador causal ni re-scoring en este checkpoint (la versión posterior Krama incorpora un decodificador causal de 3 capas como re-scorer).

El entrenamiento se realizó en dos etapas. La etapa 1 (Pure Foundation) entrenó 6.800 pasos, aproximadamente 700 horas, exclusivamente sobre Digital-Divide-Data/khmer-speech-dataset, descongelando las 6 capas superiores del Conformer (6–11). La etapa 2 (Joint Multi-Domain Adaptation) añadió 1.000 pasos con una mezcla del 50 % de datos conversacionales (sengtha/iany-khmer-voice) y 50 % ministeriales (seanghay/khmer_grkpp_speech), con el Conformer completamente congelado (unfreeze_top_k = 0). El checkpoint seleccionado corresponde al paso 6.800 + 1.000 con un weight soup del lector con alpha = 0,60. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en jemer (khmer) a partir de audio de 16 kHz en WAV, MP3, OGG y FLAC.
- Decodificación CTC sin modelo de lenguaje externo en este checkpoint.
- Procesamiento por ventanas para audio largo: la función transcribe() segmenta automáticamente en bloques de 30 s por defecto.
- Ejecución en CPU (FP32) y GPU (CUDA).
- Normalización de texto jemer mediante khmernormalizer y segmentación de palabras con khmercut para el cálculo de WER.
- No soporta tool calling, function calling, agentes, visión, audio de entrada multimodal ni modo de razonamiento explícito.
- Capacidad monolingüe: solo jemer; no se documenta soporte multilingüe.

## Casos de uso

- Transcripción de archivos de audio históricos o culturales en jemer: el modelo alcanza 3,91 % de CER en el corpus Digital Divide Data, por lo que es adecuado para digitalizar entrevistas y grabaciones etnográficas con revisión humana ligera.
- Subtitulado de contenido audiovisual jemer: con ventanas de 30 s y decodificación CTC, se puede integrar en pipelines de generación de subtítulos para vídeo, aceptando una tasa de error mayor en audio con ruido o acentos no vistos.
- Investigación lingüística y creación de corpus: útil para anotar automáticamente grandes volúmenes de audio jemer antes de una corrección manual, dado su bajo coste computacional (325M parámetros).
- Prototipado de asistentes de voz para jemer: al ejecutarse en CPU y GPU de consumo, sirve para validar interfaces de dictado o búsqueda por voz en aplicaciones locales.
- Evaluación comparativa de ASR de bajo recurso: como checkpoint de referencia reproducible (paso 6.800 + 1.000, weight soup alpha 0,60) para comparar arquitecturas Conformer-CTC en jemer.
- Despliegue en entornos con recursos limitados: el peso de ~620 MB permite ejecución en servidores sin GPU dedicada, útil para organizaciones con infraestructura modesta.
- Transcripción de reuniones o actas ministeriales: la etapa 2 incluyó datos ministeriales, por lo que el modelo está adaptado a registros formales, aunque el autor recomienda la versión Krama para producción.

## Benchmarks y rendimiento

Evaluación sobre Digital-Divide-Data/khmer-speech-dataset (3.648 clips, 8,60 h, 12 hablantes, semilla 42):

| Metrica | Resultado |
|---|---|
| CER (corpus) | 3,91 % |
| CER (media) | 3,96 % |
| CER (mediana) | 2,14 % |
| WER (khmercut) | 10,31 % |
| Exact match | 29,6 % (1.080/3.648 clips) |

Evaluación fuera de dominio sobre google/fleurs km_kh:

| Split | Clips | Duracion | CER | IC 95 % | WER (khmercut) | Exact match |
|---|---|---|---|---|---|---|
| test | 771 | 3,15 h | 15,85 % | 15,01–16,67 % | 29,28 % | 3,2 % |
| validation | 326 | 1,29 h | 16,06 % | 14,55–17,66 % | 30,58 % | 3,1 % |
| train | 1.675 | 7,10 h | 14,51 % | 13,87–15,19 % | 25,42 % | 4,7 % |
| all | 2.772 | 11,54 h | 15,06 % | 14,60–15,56 % | 27,10 % | 4,1 % |

Resumen comparativo entre dominios:

| Dominio | Corpus / split | Clips | Duracion | CER | WER (khmercut) | Exact match |
|---|---|---|---|---|---|---|
| En dominio (habla cultural) | Digital-Divide-Data | 3.648 | 8,60 h | 3,91 % | 10,31 % | 29,6 % |
| Fuera de dominio (noticias) | FLEURS test | 771 | 3,15 h | 15,85 % | 29,28 % | 3,2 % |
| Fuera de dominio (completo) | FLEURS all | 2.772 | 11,54 h | 15,06 % | 27,10 % | 4,1 % |

No se han publicado comparaciones con otros modelos ASR de jemer en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3–2 GB en bf16/fp16 (pesos de ~620 MB más activaciones); en CPU FP32, en torno a 2,5–3 GB de RAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más; también en CPU.
- Opciones de despliegue: el autor proporciona un script Python propio (embeddinggemma_asr.py) con PyTorch, soundfile, soxr, khmernormalizer, transformers, huggingface_hub y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda segmentar en ventanas de 30 s para mantener baja latencia y uso de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER en jemer | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soriya ASR Khmer 325M (este) | 324,8 M | ventanas de 30 s | 3,91 % (en dominio), 15,85 % (FLEURS test) | Apache 2.0 | Hugging Face, archivado |
| Krama Khmer ASR (Nukthean) | no disponible | no disponible | no disponible (entrenado en 1.568,77 h, 8 dominios) | no disponible | Hugging Face, version recomendada por el autor |
| Krama Khmer ASR ONNX INT8 | no disponible | no disponible | no disponible | no disponible | Hugging Face, 358,3 MiB, sin PyTorch |
| Otros ASR de jemer | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo etiquetado como "archived" y "earlier experiment — research only": el propio autor recomienda usar Krama Khmer ASR para aplicaciones reales.
- Degradación notable fuera de dominio: el CER sube de 3,91 % (en dominio) a 15,85 % en FLEURS test, con solo 3,2 % de transcripciones exactas.
- El WER calculado con khmercut es poco fiable en FLEURS por la segmentación inconsistente de nombres propios y términos latinos; el autor recomienda usar CER como métrica principal.
- Vocabulario limitado a 582 unidades CTC, frente a las 3.072 del modelo posterior; puede afectar a la cobertura ortográfica del jemer.
- Sin decodificador causal ni re-scoring en este checkpoint, lo que limita la corrección contextual de errores.
- Monolingüe (solo jemer); no apto para otros idiomas sin reentrenamiento.
- Sin datos publicados sobre sesgos demográficos, acentos o variedades dialectales del jemer.
- Riesgo de alucinación en pasajes con ruido, solapamiento de hablantes o audio musical; no se documenta mitigación.
- Licencia Apache 2.0 permite uso comercial, pero al ser un experimento archivado no hay garantías de mantenimiento ni soporte.
- El código de ejemplo de la model card referencia el repositorio Nukthean/embeddinggemma-2-khmer-asr, distinto del ID de este modelo (Nukthean/soriya-asr-khmer-325m); conviene verificar la correspondencia de pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nukthean/soriya-asr-khmer-325m
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Version recomendada (Krama Khmer ASR): https://huggingface.co/Nukthean/krama-asr-khmer
- Version ONNX INT8: https://huggingface.co/Nukthean/krama-asr-khmer-onnx
- Demo en navegador: https://huggingface.co/spaces/Nukthean/krama-asr-khmer-demo
- Dataset Digital-Divide-Data/khmer-speech-dataset: https://huggingface.co/datasets/Digital-Divide-Data/khmer-speech-dataset
- Dataset sengtha/iany-khmer-voice: https://huggingface.co/datasets/sengtha/iany-khmer-voice
- Dataset seanghay/khmer_grkpp_speech: https://huggingface.co/datasets/seanghay/khmer_grkpp_speech
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
