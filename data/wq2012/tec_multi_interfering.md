# wq2012/tec_multi_interfering

## Resumen

TecMultiInterfering es un modelo de cancelación de eco textual (Textual Echo Cancellation, TEC) publicado por el autor wq2012 bajo licencia Apache 2.0. No es un modelo de lenguaje: es un sistema de mejora de voz (speech enhancement) que reconstruye la señal limpia del usuario a partir de una grabación de micrófono contaminada por voces de interferencia, apoyándose en una entrada lateral muy ligera (menos de 0,1 KB) que contiene la transcripción de la fuente de eco. Resuelve el problema de la cancelación de eco acústico cuando la interferencia no es una única fuente conocida, sino múltiples voces superpuestas.

La arquitectura es un sequence-to-sequence con atención monotónica multi-fuente, implementado en Lingvo sobre TensorFlow. El codificador de voz (SpeechEncoderV1) combina convoluciones 2D con stride, capas Bi-CLSTM y Bi-LSTM; el codificador de texto (TtsEncoderV2) procesa la transcripción de la fuente de eco; y el decodificador autoregresivo (MultiSourceFbeDecoderV1) genera el espectrograma de la voz limpia con una red convolucional de post-edición. El modelo tiene 18.206.463 parámetros entrenables y trabaja a 24 kHz.

Es relevante porque aborda un escenario difícil (interferencia de múltiples voces reverberantes a 0 dB SNR) con una entrada lateral de tamaño despreciable, lo que lo hace atractivo para dispositivos con recursos limitados: existe una versión cuantizada en TFLite de solo 19,02 MB. El modelo es una reproducción open source del trabajo presentado en IEEE SLT 2021 (arXiv:2008.06006), no el modelo original de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sequence-to-sequence con atención monotónica multi-fuente (SpeechEncoderV1 + TtsEncoderV2 + MultiSourceFbeDecoderV1), implementada en Lingvo/TensorFlow |
| Parámetros totales | 18.206.463 entrenables (18.214.084 variables totales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantización | Dynamic-range quantization (TFLite, 19,02 MB); checkpoint float de 218,51 MB |
| Idiomas soportados | No disponible (procesa audio y transcripciones ASCII de 98 símbolos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint Lingvo/TensorFlow y modelo TFLite |

## Arquitectura y entrenamiento

El modelo sigue el paradigma TEC: recibe el espectrograma del micrófono ruidoso y reverberante junto con la transcripción de la fuente de eco, y produce el espectrograma de la voz limpia del usuario. El codificador de voz aplica dos convoluciones 3x3 con stride (2,2), una Bi-CLSTM con stride (1,1) y tres capas Bi-LSTM. El codificador de texto usa un vocabulario ASCII de 98 símbolos, embeddings de 512 dimensiones, tres Conv1D y una Bi-LSTM. El decodificador es un FbeDecoderV1 con Pre-Net de 2x256, LSTM autoregresivo de dos capas, factor de reducción de trama r = 4 y un PostEditConvNet convolucional 1D de cinco capas. La atención es monotónica y multi-fuente.

El entrenamiento se realizó con 400 utterances de entrenamiento y 100 de validación, mezclando LibriTTS a 24 kHz con VCTK reverberante (109 hablantes TTS) a 0 dB SNR, usando respuestas de impulso sintéticas por método de imagen con RT60 = 0,25 s. La selección de checkpoint fue por early stopping sobre la pérdida de validación, con 500 pasos, batch de 8 y Adam con lr = 1e-3. Cabe destacar que el paper original usó un corpus interno de 281.000 utterances; esta versión es una reproducción open source independiente, por lo que los resultados no son directamente comparables con los del artículo.

## Capacidades

- Reconstrucción de voz limpia a partir de audio de micrófono contaminado por múltiples voces de interferencia.
- Cancelación de eco textual basada en la transcripción de la fuente de eco (entrada lateral inferior a 0,1 KB).
- Manejo de reverberación (RT60 = 0,25 s) y de mezclas a 0 dB SNR.
- Procesamiento de audio a 24 kHz.
- Inferencia ligera: 3,90 GFLOPS en test-clean y 3,55 GFLOPS en test-other.
- Despliegue en dispositivos de recursos limitados mediante modelo TFLite cuantizado de 19,02 MB.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; es un modelo exclusivamente de audio.

## Casos de uso

- Cancelación de eco en asistentes de voz: el modelo puede eliminar la voz del asistente (TTS) del micrófono mientras el usuario habla, usando la transcripción del TTS como entrada lateral de 0,05 KB.
- Videollamadas con múltiples interlocutores: permite aislar la voz del usuario frente a varias voces de fondo reverberantes, mejorando la inteligibilidad antes de la codificación.
- Dispositivos de audio embebidos: la versión TFLite de 19 MB y los menos de 4 GFLOPS permiten ejecución en hardware de bajo consumo sin GPU dedicada.
- Preprocesado para ASR: al reducir la WER de la señal de micrófono (50,77% a 24,31% en test-clean), sirve como etapa previa a sistemas de reconocimiento de voz.
- Reuniones y grabaciones en salas reverberantes: corrige la reverberación (RT60 = 0,25 s) y las voces superpuestas antes del archivado o la transcripción.
- Telefonía y auriculares con cancelación de eco: sustituye o complementa la cancelación acústica tradicional (AEC-NLMS) cuando hay varias fuentes de interferencia.

## Benchmarks y rendimiento

Evaluación de la reproducción open source (N = 100 mezclas por split, 24 kHz, 0 dB SNR, condición de múltiples voces LibriTTS + VCTK):

| Métrica | test-clean (N = 100) | test-other (N = 100) | Referencia del paper |
|---|---|---|---|
| WER (%) ↓ | 24,31% (238/979; IC 95% [18,94; 30,47]) | 36,25% (344/949; IC 95% [30,34; 42,52]) | 14,8% / 32,5% |
| MCD (dB) ↓ | 4,74 dB (IC 95% [4,42; 5,07]) | 4,91 dB (IC 95% [4,54; 5,30]) | 6,46 dB / 7,71 dB |
| Entrada lateral (KB) ↓ | 0,050 KB | 0,045 KB | 0,06 KB |
| Complejidad (GFLOPS) ↓ | 3,90 GFLOPS | 3,55 GFLOPS | 6,90 GFLOPS (401 tramas) |

Comparación con líneas base y modelos relacionados en la misma condición de múltiples voces:

| Método | WER test-clean ↓ | WER test-other ↓ | MCD test-clean ↓ | MCD test-other ↓ | Entrada lateral test-clean (KB) ↓ |
|---|---|---|---|---|---|
| GroundTruth | 3,06% | 6,85% | 0,00 | 0,00 | 0,000 |
| MicrophoneSignal | 50,77% | 67,33% | 7,50 | 7,82 | 0,000 |
| NlmsAec (AEC-NLMS) | 34,22% | 48,58% | 7,01 | 7,43 | 203,0 |
| TecMultiInterfering | 24,31% | 36,25% | 4,74 | 4,91 | 0,050 |

## Requisitos de hardware

- VRAM estimada: el checkpoint float ocupa 218,51 MB; la inferencia requiere muy poca memoria (por debajo de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con soporte TensorFlow; para producción a gran escala, A100 o H100 permiten alto throughput, aunque el modelo es pequeño y no las necesita.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060 en adelante) e incluso en CPU; la versión TFLite está pensada para dispositivos embebidos y móviles.
- Opciones de despliegue: TensorFlow/Lingvo para el checkpoint completo, TFLite para la versión cuantizada, y el paquete PyPI `textual-echo-cancellation` (v0.2.3).
- Latencia y throughput: no disponibles; la complejidad de 3,55-3,90 GFLOPS sugiere inferencia en tiempo real en hardware modesto, pero no se han publicado cifras de latencia.

## Comparativa con modelos similares

| Modelo | Condición | WER test-clean ↓ | MCD test-clean ↓ | Entrada lateral (KB) ↓ | Licencia |
|---|---|---|---|---|---|
| TecMultiInterfering | Múltiples voces | 24,31% | 4,74 dB | 0,050 | Apache 2.0 |
| TecSingleInterfering (wq2012/tec_single_interfering) | Voz única | 29,76% | 5,52 dB | 0,074 | Apache 2.0 |
| AecSingleInterfering (wq2012/aec_single_interfering) | Voz única | 7,91% | 4,97 dB | 235,403 | Apache 2.0 |
| NlmsAec (AEC-NLMS) | Múltiples voces | 34,22% | 7,01 dB | 203,0 | Algoritmo clásico |

## Limitaciones y advertencias

- El modelo es una reproducción open source; sus resultados no equivalen a los del paper original (que usó corpus interno de 281.000 utterances y otra base de código).
- El WER en test-other (36,25%) es notablemente superior al de test-clean (24,31%), lo que indica degradación con habla más difícil.
- Entrenado con solo 400 utterances; la generalización a dominios, idiomas o condiciones acústicas distintas de LibriTTS + VCTK no está garantizada.
- Requiere la transcripción de la fuente de eco como entrada lateral; sin ella no puede operar en modo TEC.
- Los idiomas soportados no están documentados; el vocabulario ASCII de 98 símbolos limita las transcripciones a caracteres ASCII.
- Riesgo de artefactos y alucinación espectral en la reconstrucción de voz, especialmente con SNR muy bajos o reverberación superior a la entrenada.
- No es un producto oficialmente soportado por Google, pese a la procedencia del trabajo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes (LibriTTS y VCTK) para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/tec_multi_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI: https://pypi.org/project/textual-echo-cancellation/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wq2012/tec
- Paper (IEEE SLT 2021, arXiv:2008.06006): https://arxiv.org/pdf/2008.06006
- Página de demos de audio: https://google.github.io/speaker-id/publications/TEC/
- Modelo relacionado (voz única): https://huggingface.co/wq2012/tec_single_interfering
- Modelo relacionado (AEC voz única): https://huggingface.co/wq2012/aec_single_interfering
- Modelo relacionado (seq2seq sin entrada lateral): https://huggingface.co/wq2012/vanilla_seq2seq_single_interfering
