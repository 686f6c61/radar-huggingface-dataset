# wq2012/aec_single_interfering

## Resumen

`aec_single_interfering` es un modelo neuronal de cancelación de eco acústico (AEC, *Acoustic Echo Cancellation*) publicado por el usuario `wq2012` en Hugging Face. Implementa la arquitectura `AEC-Seq2seq` descrita en el artículo *Textual Echo Cancellation* (IEEE SLT 2021, arXiv:2008.06006), y constituye una reproducción open source del baseline neuronal original de Google, construida sobre las librerías Lingvo y TensorFlow. El modelo está entrenado específicamente para la condición de una única voz interferente: mezcla de voz de usuario LibriTTS a 24 kHz con una voz sintética reverberante de LJ Speech a 0 dB de SNR.

El problema que resuelve es la supresión del eco de reproducción en sistemas de voz manos libres (altavoces, videollamadas, asistentes domésticos): dada la señal del micrófono (mezcla de voz cercana y eco del altavoz) y una señal lateral con el audio de referencia reproducido, el modelo reconstruye la voz del usuario limpia de eco. Frente a un AEC adaptativo clásico como NLMS, el enfoque seq2seq reduce drásticamente la tasa de error de palabra (WER) de la señal procesada.

El modelo es pequeño (18,5 M de parámetros entrenables, checkpoint de ~222 MB, TFLite cuantizado de ~19 MB) y está pensado como baseline reproducible y ligero para investigación en cancelación de eco, no como producto de producción. Su relevancia actual radica en que ofrece una implementación abierta, con métricas publicadas y comparables frente a otros modelos de la misma familia (TEC, vanilla seq2seq, NLMS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AEC-Seq2seq: encoder de voz `SpeechEncoderV1` (2x Conv2D 3x3 con stride (2,2), 1x Bi-CLSTM stride (1,1), 3x Bi-LSTM) + decoder `MultiSourceFbeDecoderV1`/`FbeDecoderV1` con atención monotónica GMM multi-fuente |
| Parametros totales | 18.501.730 variables totales; 18.496.991 entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa utterances completas; tamaño lateral de ~235-237 KB por utterance) |
| Tipos de cuantizacion | dynamic-range quantization (TFLite, `model.tflite` de 19.18 MB); checkpoint float de 221.98 MB |
| Idiomas soportados | no disponible (entrenado con voz inglesa de LibriTTS y LJ Speech) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint Lingvo/TensorFlow (`.ckpt`) y TFLite (`.tflite`) |

## Arquitectura y entrenamiento

La arquitectura combina dos encoders de audio: uno sobre la mezcla del micrófono y otro sobre el audio de referencia completo reproducido por el altavoz (entrada lateral de ~180-310 KB). El encoder de voz `SpeechEncoderV1` aplica dos convoluciones 2D 3x3 con stride (2,2), una Bi-CLSTM con stride (1,1) y tres capas Bi-LSTM. El decoder `MultiSourceFbeDecoderV1` emplea atención monotónica GMM multi-fuente, con un Pre-Net de 2x256, una LSTM autorregresiva de 2 capas, factor de reducción de frames r=4 y un `PostEditConvNet` convolucional 1D de 5 capas. Existe además un encoder de texto `TtsEncoderV2` (vocabulario ASCII de 98 símbolos, embedding de 512 dimensiones, 3 Conv1D + 1 Bi-LSTM) orientado a los modelos TEC, no al AEC puro.

El entrenamiento se realizó sobre 400 utterances de entrenamiento, 100 de validación (`dev`), 100 de `test-clean` y 100 de `test-other`, todas a 24 kHz, mezcladas a 0 dB de SNR con respuestas al impulso sintéticas de sala (método de imagen, RT60 = 0,25 s). Se usó batch size 8, Adam con lr = 1e-3 y 500 pasos de entrenamiento, con early stopping por pérdida de validación (`best.ckpt`). No se documenta en la información disponible el uso de RLHF, DPO ni un volumen explícito de tokens; el dataset base son LibriTTS y LJ Speech. La reproducción open source se construyó sobre `lingvo` y `tensorflow`, y difiere del experimento original del paper (que usó 281k utterances internos y código propietario de Google).

## Capacidades

- Cancelación de eco acústico en configuraciones de una única voz interferente (altavoz reproduciendo TTS mientras el usuario habla).
- Procesamiento de audio a 24 kHz con entrada dual (micrófono + referencia de reproducción).
- Salida de voz limpia estimada, evaluable mediante WER (ASR) y MCD (distorsión espectral).
- Inferencia en formato TFLite cuantizado, apta para despliegue en dispositivos con recursos limitados.
- Reproducción de un baseline de investigación con métricas publicadas y comparables.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio generativo: es un modelo puramente de mejora de voz.
- Capacidades multilingües: no disponibles; el entrenamiento es únicamente con voz inglesa.

## Casos de uso

- Investigación en cancelación de eco: sirve como baseline reproducible para comparar nuevas arquitecturas AEC contra las métricas publicadas (WER 7,91% en test-clean, 17,29% en test-other).
- Prototipado de pipelines de voz manos libres: integrado mediante la librería `textual-echo-cancellation` (PyPI) para evaluar la supresión de eco en un asistente doméstico antes de invertir en un modelo mayor.
- Evaluación de sistemas de ASR en condiciones de eco: el modelo permite generar señales limpias de eco para medir el impacto en el WER de un reconocedor aguas abajo.
- Despliegue en dispositivos embebidos: el TFLite cuantizado de ~19 MB y 6,36 GFLOPS permite probar AEC neuronal en hardware con presupuesto de cómputo muy ajustado.
- Generación de datasets aumentados: usar el modelo para producir pares (mezcla con eco, voz limpia) que alimenten el entrenamiento de otros sistemas de mejora de voz.
- Docencia y reproducción de resultados: al estar construido sobre Lingvo y TensorFlow con código abierto, facilita replicar el paper *Textual Echo Cancellation* en un entorno académico.
- Comparación de paradigmas AEC: contrastar el enfoque seq2seq con el AEC adaptativo NLMS (WER 58,38% en test-clean) para justificar la elección de arquitectura en un proyecto.

## Benchmarks y rendimiento

Resultados de la reproducción open source, N = 100 mezclas por split, 24 kHz, 0 dB SNR, condición de una voz interferente (LibriTTS + LJ Speech). WER medido con `Qwen3-ASR-0.6B-F16` vía `audio.cpp`; MCD con DTW sobre 13 MFCC; intervalos de confianza bootstrap al 95%.

| Metrica | test-clean (N=100) | test-other (N=100) | Referencia del paper (AEC-Seq2seq) |
|---|---|---|---|
| WER (%) ↓ | 7,91% (84/1062; IC95% [5,68; 10,48]) | 17,29% (175/1012; IC95% [13,34; 21,76]) | 8,30% / 24,3% |
| MCD (dB) ↓ | 4,97 dB (IC95% [4,60; 5,35]) | 4,96 dB (IC95% [4,61; 5,31]) | 6,38 dB / 7,07 dB |
| Tamano entrada lateral (KB) ↓ | 235,403 KB | 236,991 KB | 310 KB |
| Complejidad (GFLOPS) ↓ | 6,36 | 6,40 | 9,51 (401 frames) |

Comparación con baselines y otros modelos de la familia (misma condición, N = 100 por split):

| Metodo | WER test-clean ↓ | WER test-other ↓ | MCD test-clean ↓ | MCD test-other ↓ | Lateral test-clean (KB) ↓ | GFLOPS ↓ |
|---|---|---|---|---|---|---|
| GroundTruth | 3,86 | 6,62 | 0,00 | 0,00 | 0,000 | 0,00 |
| MicrophoneSignal | 80,32 | 102,77 | 9,92 | 10,74 | 0,000 | 0,00 |
| NlmsAec | 58,38 | 85,77 | 9,51 | 10,33 | 235,403 | 0,24 |
| NoSideInputSingleInterfering | 39,08 | 54,35 | 7,07 | 7,38 | 0,000 | 4,17 |
| **AecSingleInterfering** | **7,91** | **17,29** | **4,97** | **4,96** | **235,403** | **6,36** |
| TecSingleInterfering | 29,76 | 50,59 | 5,52 | 5,55 | 0,074 | 4,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float ocupa ~222 MB y el TFLite cuantizado ~19 MB; la inferencia cabe holgadamente en menos de 1 GB de memoria en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte TensorFlow, incluida una GTX 1050 o superior; para entrenamiento o evaluación por lotes se recomienda una RTX 3090/4090 o A100/H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con al menos 1-2 GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: TensorFlow/Lingvo para el checkpoint, TensorFlow Lite para el modelo cuantizado, y la librería `textual-echo-cancellation` (v0.2.3) como envoltorio de alto nivel. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; la complejidad de 6,36 GFLOPS por utterance sugiere inferencia en tiempo real en hardware modesto, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Condicion | WER test-clean ↓ | MCD test-clean ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `aec_single_interfering` | 18,5 M | 1 voz interferente | 7,91% | 4,97 dB | Apache 2.0 | Hugging Face |
| `vanilla_seq2seq_single_interfering` | no disponible | 1 voz interferente, sin entrada lateral | 39,08% | 7,07 dB | Apache 2.0 (repo del mismo autor) | Hugging Face |
| `tec_single_interfering` | no disponible | 1 voz interferente, entrada lateral textual mínima (0,074 KB) | 29,76% | 5,52 dB | Apache 2.0 | Hugging Face |
| AEC-NLMS (clásico) | no aplica | 1 voz interferente | 58,38% | 9,51 dB | no aplica | Implementación de referencia |

El modelo ofrece el mejor WER y MCD de su categoría entre las alternativas comparadas, a costa de una entrada lateral de ~235 KB y 6,36 GFLOPS, frente a los 0,074 KB y 4,62 GFLOPS de la variante TEC. La variante TEC prioriza eficiencia de ancho de banda a costa de peor cancelación de eco.

## Limitaciones y advertencias

- Entrenado exclusivamente para la condición de una única voz interferente (LibriTTS + LJ Speech); no cubre múltiples voces interferentes ni condiciones acústicas distintas a las simuladas (RT60 = 0,25 s).
- Dataset de entrenamiento muy reducido (400 utterances) y solo 500 pasos de optimización; el rendimiento en dominios reales puede degradarse notablemente.
- El WER se mide con un ASR concreto (`Qwen3-ASR-0.6B-F16`); los valores no son directamente comparables con métricas obtenidas con otros reconocedores.
- No se documentan sesgos demográficos, acentos ni idiomas cubiertos; el entrenamiento es con voz inglesa, por lo que el comportamiento en castellano es incierto.
- Riesgo de alucinación de voz: al ser un modelo generativo seq2seq, puede introducir artefactos o contenido no presente en la señal original, especialmente en segmentos con baja SNR.
- La reproducción open source no es el modelo oficial de Google ni está soportada oficialmente; el paper original usó 281k utterances internos y código propietario, por lo que las cifras no son equivalentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte explícitamente que no es un producto soportado por Google; conviene validar el modelo en el dominio objetivo antes de producción.
- Dependencia de Lingvo y TensorFlow, con ecosistema menos activo que PyTorch; el mantenimiento futuro de la librería puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/aec_single_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI: https://pypi.org/project/textual-echo-cancellation/
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/wq2012/tec
- Paper (arXiv:2008.06006v4): https://arxiv.org/pdf/2008.06006
- Página de demos de audio: https://google.github.io/speaker-id/publications/TEC/
- Modelo relacionado (vanilla seq2seq): https://huggingface.co/wq2012/vanilla_seq2seq_single_interfering
- Modelo relacionado (TEC): https://huggingface.co/wq2012/tec_single_interfering
- Librería Lingvo: https://github.com/tensorflow/lingvo
