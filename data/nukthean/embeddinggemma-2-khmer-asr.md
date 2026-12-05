# Nukthean/embeddinggemma-2-khmer-asr

## Resumen

EmbeddingGemma-2 Khmer ASR es un modelo experimental de reconocimiento automático del habla (ASR) para jemer, desarrollado por el usuario Nukthean sobre la torre de audio Conformer de Google EmbeddingGemma-2. Combina un codificador de audio de 12 capas (d=1024) con un lector CTC basado en Transformer de 6 capas (d=512, 8 cabezas) y un vocabulario de 582 unidades. Con 324,8 millones de parámetros, resuelve la transcripción de audio jemer en texto, una tarea con pocos recursos comparada con el ASR de lenguas mayoritarias.

El modelo es una ejecución temprana conservada para referencia y reproducibilidad. El propio autor indica que la versión recomendada para uso real es Krama Khmer ASR, entrenada sobre 1.568,77 horas y 8 dominios con un vocabulario ortográfico de 3.072 unidades y un rescorer causal de 3 capas. Esta ficha describe el checkpoint aquí publicado, que debe considerarse de investigación.

La relevancia actual radica en su enfoque: reutilizar una torre de audio preentrenada de EmbeddingGemma-2 y adaptarla mediante ajuste fino en dos etapas a un idioma de bajos recursos, logrando un CER del 3,91% en el corpus de dominio y del 15,85% en FLEURS (dominio no visto). La licencia Apache 2.0 facilita su reutilización comercial, aunque el estado archivado y los resultados limitados fuera de dominio exigen cautela en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (torre de audio EmbeddingGemma-2, 12 capas, d=1024) + lector CTC Transformer (6 capas, d=512, 8 cabezas) |
| Parámetros totales | 324.836.211 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en ventanas de 30 s con segmentación automática |
| Tipos de cuantización | no disponible (pesos en safetensors y model.pt; sin variantes GGUF/ONNX publicadas en este repo) |
| Idiomas soportados | jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (~620 MB), model.pt (~652 MB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema híbrido: un codificador Conformer de 12 capas con dimensión 1024 heredado de google/embeddinggemma-2, seguido de un lector CTC de 6 capas Transformer (d=512, 8 cabezas de atención) que proyecta sobre un vocabulario de 582 unidades. La decodificación es CTC pura, sin modelo de lenguaje externo ni rescorer en este checkpoint.

El entrenamiento se realizó en dos etapas. La primera (Pure Foundation) consistió en 6.800 pasos sobre aproximadamente 700 horas del corpus Digital-Divide-Data/khmer-speech-dataset, con las 6 capas superiores del Conformer (6-11) descongeladas. La segunda (Joint Multi-Domain Adaptation) añadió 1.000 pasos con una mezcla del 50% de voz conversacional (sengtha/iany-khmer-voice) y 50% de voz ministerial (seanghay/khmer_grkpp_speech), con el Conformer completamente congelado (unfreeze_top_k = 0). El checkpoint seleccionado corresponde al paso 6.800 + 1.000 con un weight soup del lector con alpha = 0,60. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz jemer a texto mediante CTC, con entrada de audio a 16 kHz en formatos WAV, MP3, OGG y FLAC.
- Segmentación automática de audio largo en ventanas no solapadas de 30 segundos para mantener baja latencia y consumo de memoria.
- Normalización de texto jemer mediante la dependencia khmernormalizer.
- Evaluación con métricas CER y WER (segmentación con khmercut) y tasa de coincidencia exacta.
- Ejecución en CPU (FP32) y en GPU NVIDIA (CUDA).
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento.
- Capacidad multilingüe limitada al jemer; no se documenta soporte de otras lenguas.

## Casos de uso

- Transcripción de archivos de audio históricos o culturales: el modelo alcanza un CER del 3,91% sobre el corpus Digital-Divide-Data, por lo que es adecuado para digitalizar grabaciones de dominio cultural jemer con revisión humana posterior.
- Subtitulado de material audiovisual en jemer: la segmentación automática en ventanas de 30 segundos permite procesar vídeos largos sin intervención manual, generando transcripciones base para subtítulos.
- Investigación en ASR de bajos recursos: sirve como referencia reproducible de ajuste fino de una torre Conformer preentrenada sobre un idioma con pocos datos, útil para experimentos comparativos.
- Prototipado de asistentes de voz en jemer: al ejecutarse en CPU en FP32, permite integrar la transcripción en entornos sin GPU para pruebas de concepto.
- Análisis de llamadas o entrevistas conversacionales: la etapa 2 incluyó voz conversacional (iany-khmer-voice), lo que aporta cierta robustez en habla espontánea, aunque con las limitaciones de un checkpoint archivado.
- Extracción de texto para indexación y búsqueda: las transcripciones pueden alimentar motores de búsqueda o sistemas de gestión documental en jemer, con un paso de corrección posterior dado el 29,6% de coincidencia exacta en dominio.

## Benchmarks y rendimiento

Evaluación sobre Digital-Divide-Data/khmer-speech-dataset (3.648 clips, 8,60 h, 12 hablantes, semilla 42):

| Métrica | Resultado |
|---|---|
| CER (corpus) | 3,91% |
| CER (media) | 3,96% |
| CER (mediana) | 2,14% |
| WER (khmercut) | 10,31% |
| Coincidencia exacta | 29,6% |

Evaluación sobre google/fleurs km_kh (dominio no visto):

| Split | Clips | Duración | CER | IC 95% | WER (khmercut) | Coincidencia exacta |
|---|---|---|---|---|---|---|
| test | 771 | 3,15 h | 15,85% | 15,01 – 16,67% | 29,28% | 3,2% |
| validation | 326 | 1,29 h | 16,06% | 14,55 – 17,66% | 30,58% | 3,1% |
| train | 1.675 | 7,10 h | 14,51% | 13,87 – 15,19% | 25,42% | 4,7% |
| all | 2.772 | 11,54 h | 15,06% | 14,60 – 15,56% | 27,10% | 4,1% |

El autor señala que el CER es la métrica fiable en jemer para FLEURS, ya que khmercut segmenta de forma inconsistente nombres propios extranjeros y términos latinos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB en FP32 (324,8 M de parámetros) y unos 0,7 GB en bf16; el checkpoint ocupa ~620 MB en safetensors.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM; A100 o H100 no son necesarias pero funcionan. Una RTX 4090 ejecuta el modelo con holgura.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: el repositorio proporciona el script embeddinggemma_asr.py con funciones load_model y transcribe; requiere torch, soundfile, soxr, khmernormalizer, transformers, huggingface_hub y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | CER (FLEURS km) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2 Khmer ASR (este) | 324,8 M | ventanas de 30 s | 15,85% (test) | Apache 2.0 | Hugging Face (archivado) |
| Krama Khmer ASR | no disponible (658,2 MiB bf16) | no disponible | no disponible | no disponible | Hugging Face (recomendado por el autor) |
| Krama Khmer ASR ONNX INT8 | no disponible (358,3 MiB) | no disponible | no disponible | no disponible | Hugging Face (CPU sin PyTorch) |

No se dispone de datos de benchmarks de modelos de terceros para una comparación cuantitativa rigurosa en jemer.

## Limitaciones y advertencias

- Checkpoint archivado y experimental: el autor recomienda usar Krama Khmer ASR para aplicaciones reales.
- Degradación fuera de dominio: el CER sube del 3,91% en dominio al 15,85% en FLEURS, y la coincidencia exacta cae del 29,6% al 3,2%.
- WER poco fiable en FLEURS por la segmentación inconsistente de khmercut con nombres extranjeros.
- Solo soporta jemer; no hay capacidades multilingües documentadas.
- Sin rescorer ni modelo de lenguaje externo, lo que limita la corrección de errores en decodificación CTC.
- Riesgo de alucinación y errores en nombres propios, términos técnicos y audio con ruido o acentos no representados en los datos de entrenamiento.
- Sesgos potenciales derivados de los corpus de entrenamiento (predominio de voz cultural y ministerial), no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el estado archivado y la falta de garantías de rendimiento desaconsejan su uso en producción sin evaluación propia.
- No se documentan cuantizaciones ni formatos optimizados en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nukthean/embeddinggemma-2-khmer-asr
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Versión recomendada (PyTorch): https://huggingface.co/Nukthean/krama-asr-khmer
- Versión recomendada (ONNX INT8): https://huggingface.co/Nukthean/krama-asr-khmer-onnx
- Demo en navegador: https://huggingface.co/spaces/Nukthean/krama-asr-khmer-demo
- Dataset Digital-Divide-Data/khmer-speech-dataset: https://huggingface.co/datasets/Digital-Divide-Data/khmer-speech-dataset
- Dataset sengtha/iany-khmer-voice: https://huggingface.co/datasets/sengtha/iany-khmer-voice
- Dataset seanghay/khmer_grkpp_speech: https://huggingface.co/datasets/seanghay/khmer_grkpp_speech
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
