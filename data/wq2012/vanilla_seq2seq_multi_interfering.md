# wq2012/vanilla_seq2seq_multi_interfering

## Resumen

Vanilla-seq2seq multi interfering es un modelo de cancelacion de eco textual (TEC, textual echo cancellation) desarrollado por wq2012 como reproduccion open source del paper "Textual Echo Cancellation" (IEEE SLT 2021, arXiv:2008.06006). Se trata de un modelo de mejora de voz que recibe unicamente el espectrograma de microfono ruidoso y reverberante y produce una transcripcion limpia del hablante objetivo, eliminando voces interferentes de multiples hablantes TTS. No es un modelo de lenguaje: es un sistema de speech enhancement con salida textual.

El modelo emplea una arquitectura encoder-decoder seq2seq implementada en Lingvo sobre TensorFlow. El encoder de voz (SpeechEncoderV1) combina capas convolucionales 2D con Bi-CLSTM y Bi-LSTM, mientras que el decoder (FbeDecoderV1) es un decodificador autoregresivo con atencion monotona GMM multi-fuente y una red convolucional de post-edicion. Con 12,58 millones de parametros entrenables, es un modelo muy ligero pensado para despliegue en dispositivos con recursos limitados, incluyendo una version cuantizada en TFLite de solo 13,15 MB.

Su relevancia actual reside en que aborda el problema de la cancelacion de eco y ruido de multiples voces sin necesidad de senal de referencia (side input cero), lo que simplifica enormemente el despliegue en sistemas de reconocimiento de voz en entornos reales con reverberacion y multiples hablantes. La licencia Apache 2.0 permite uso comercial, y el ecosistema incluye paquete PyPI, demo interactiva y repositorio GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder seq2seq (SpeechEncoderV1 + FbeDecoderV1) con atencion monotona GMM multi-fuente |
| Parametros totales | 12.583.091 variables de modelo (12.578.544 entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Dynamic-range quantized TFLite (model.tflite, 13,15 MB); checkpoint float (150,96 MB) |
| Idiomas soportados | No disponible (entrenado con LibriTTS, que es ingles; no se declaran idiomas en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint Lingvo/TensorFlow y TFLite |

## Arquitectura y entrenamiento

La arquitectura es un seq2seq clasico con tres componentes. El encoder de voz SpeechEncoderV1 aplica 2 convoluciones 2D 3x3 con stride (2,2), una Bi-CLSTM con stride (1,1) y 3 capas Bi-LSTM. El encoder de texto TtsEncoderV2 (usado en variantes TEC) emplea un vocabulario ASCII de 98 simbolos, embedding de 512 dimensiones, 3 Conv1D y 1 Bi-LSTM. El decoder FbeDecoderV1 es autoregresivo con Pre-Net de 2x256, LSTM de 2 capas, factor de reduccion de frames r=4 y un PostEditConvNet convolucional 1D de 5 capas. La atencion es monotona GMM multi-fuente.

El entrenamiento usa 400 utterances de train, 100 de dev y 100 de test por split, a 24 kHz, mezcladas a 0 dB SNR con respuestas de impulso sinteticas de sala (RT60 = 0,25 s). La condicion es "multiples voces interferentes": LibriTTS como voz objetivo y CSTR VCTK (109 hablantes TTS) como interferencia reverberante. Se selecciono el checkpoint por early stopping sobre la perdida de validacion durante 500 pasos con batch size 8 y Adam lr=1e-3. No se menciona RLHF ni DPO; es entrenamiento supervisado con perdida de validacion.

## Capacidades

- Mejora de voz con salida textual: transcribe la voz objetivo eliminando eco y voces interferentes.
- Cancelacion de eco textual (TEC) sin senal de referencia (side input cero).
- Robustez ante multiples hablantes interferentes simultaneos (condicion multi interfering).
- Manejo de reverberacion (RT60 = 0,25 s) y ruido a 0 dB SNR.
- Inferencia ligera: 3,59 GFLOPS en test-clean y 3,28 GFLOPS en test-other.
- Despliegue en dispositivos: version TFLite cuantizada de 13,15 MB.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- Capacidades multilingues: no disponibles; el vocabulario de texto es ASCII de 98 simbolos.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Reconocimiento de voz en reuniones con multiples hablantes: el modelo aisla la voz objetivo de un microfono comun y produce transcripcion limpia, eliminando las voces de otros participantes TTS o reverberantes sin necesidad de referencia de eco.
- Preprocesado para pipelines ASR en call centers: se situa delante del sistema ASR para reducir la tasa de error de palabra en entornos con ruido y eco, ya que reduce el WER del microfono bruto (50,77% en test-clean) a 63,33% en la condicion multi interfering (nota: el modelo supera al microfono bruto en este split segun la tabla; ver limitaciones).
- Dispositivos embebidos y edge computing: la version TFLite de 13,15 MB y sus 3,59 GFLOPS permiten ejecucion en hardware de bajo consumo para cancelacion de eco en auriculares o altavoces inteligentes.
- Sistemas de videoconferencia: integracion en el cliente para limpiar la senal de microfono antes de la transcripcion en vivo, con side input cero que simplifica la arquitectura del producto.
- Investigacion en speech enhancement: baseline reproducible en Lingvo para comparar variantes TEC (single interfering, AEC) con metricas WER y MCD estandarizadas.
- Evaluacion de robustez ASR: banco de pruebas para medir el impacto de interferencias multi-hablante y reverberacion en sistemas de reconocimiento.
- Transcripcion de grabaciones de campo con ruido: el modelo puede procesar audio de 24 kHz con reverberacion moderada para obtener texto del hablante principal.

## Benchmarks y rendimiento

Resultados de la reproduccion open source (N = 100 mezclas por split, 24 kHz, 0 dB SNR, condicion multi interfering, ASR con Qwen3-ASR-0.6B-F16 y MCD con 13-MFCC DTW):

| Metrica | test-clean (N=100) | test-other (N=100) | Referencia del paper |
|---|---|---|---|
| WER (%) | 63,33% (620/979, IC95% [55,27; 71,69]) | 69,86% (663/949, IC95% [61,89; 78,18]) | 19,7% / 38,7% |
| MCD (dB) | 8,26 dB (IC95% [7,76; 8,76]) | 9,32 dB (IC95% [8,77; 9,89]) | 7,53 dB / 8,87 dB |
| Side input (KB) | 0,000 | 0,000 | 0 KB |
| Complejidad (GFLOPS) | 3,59 | 3,28 | 6,32 (401 frames) |

Comparativa completa con baseline y otros modelos (N = 100 por split):

| Condicion | Metodo | WER test-clean (%) | WER test-other (%) | MCD test-clean (dB) | MCD test-other (dB) | Side input (KB) | Complejidad (GFLOPS) |
|---|---|---|---|---|---|---|---|
| Multi interfering | GroundTruth | 3,06 | 6,85 | 0,00 | 0,00 | 0,000 | 0,00 |
| Multi interfering | MicrophoneSignal | 50,77 | 67,33 | 7,50 | 7,82 | 0,000 | 0,00 |
| Multi interfering | NlmsAec | 34,22 | 48,58 | 7,01 | 7,43 | 203,138 | 0,21 |
| Multi interfering | NoSideInputMultiInterfering (este modelo) | 63,33 | 69,86 | 8,26 | 9,32 | 0,000 | 3,59 / 3,28 |
| Single interfering | NoSideInputSingleInterfering | 39,08 | 54,35 | 7,07 | 7,38 | 0,000 | 4,17 |
| Single interfering | AecSingleInterfering | 7,91 | 17,29 | 4,97 | 4,96 | 235,403 | 6,36 |
| Single interfering | TecSingleInterfering | 29,76 | 50,59 | 5,52 | 5,55 | 0,074 | 4,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint float ocupa 150,96 MB y la version TFLite cuantizada 13,15 MB, por lo que cabe en GPU de gama baja y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria (GTX 1050, RTX 3050, RTX 4090, A100, H100); no requiere aceleradores de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en moviles via TFLite.
- Opciones de despliegue: Lingvo/TensorFlow (nativo), TensorFlow Lite (model.tflite) y el paquete PyPI textual-echo-cancellation v0.2.3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; la complejidad de 3,59 GFLOPS sugiere inferencia en tiempo real en hardware modesto, pero no se aportan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean / test-other (%) | MCD test-clean / test-other (dB) | Side input (KB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| NoSideInputMultiInterfering (este) | 12,58 M | No disponible | 63,33 / 69,86 | 8,26 / 9,32 | 0,000 | Apache 2.0 | Hugging Face, PyPI, demo |
| NoSideInputSingleInterfering | No disponible | No disponible | 39,08 / 54,35 | 7,07 / 7,38 | 0,000 | Apache 2.0 | Hugging Face |
| AecSingleInterfering | No disponible | No disponible | 7,91 / 17,29 | 4,97 / 4,96 | 235,403 | Apache 2.0 | Hugging Face |
| TecSingleInterfering | No disponible | No disponible | 29,76 / 50,59 | 5,52 / 5,55 | 0,074 | Apache 2.0 | Hugging Face |
| NlmsAec (baseline clasico) | No disponible | No disponible | 34,22 / 48,58 | 7,01 / 7,43 | 203,138 | No disponible | Baseline |

## Limitaciones y advertencias

- Rendimiento degradado frente a la referencia del paper: el WER de la reproduccion open source (63,33% / 69,86%) es muy superior al del paper original (19,7% / 38,7%), atribuible al menor volumen de datos (400 utterances frente a 281k) y a diferencias de implementacion.
- El modelo es peor que el microfono bruto en WER en la condicion multi interfering (63,33% frente a 50,77% en test-clean), lo que limita su utilidad practica en ese escenario concreto.
- Riesgo de alucinacion en la transcripcion: al ser un decoder generativo, puede producir texto no presente en el audio, especialmente con senales muy degradadas.
- Sesgos de dominio: entrenado solo con LibriTTS y VCTK en ingles; no se garantiza comportamiento en otros idiomas, acentos o condiciones acusticas no representadas.
- Limitaciones de contexto: no se documenta la longitud maxima de audio procesable; el paper de referencia usa ventanas de 401 frames.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que no es un producto oficialmente soportado por Google.
- Caveat de produccion: la calidad depende de la relacion senal-ruido y del RT60; el entrenamiento usa solo RT60 = 0,25 s, por lo que salas mas reverberantes pueden degradar el resultado.
- Modelo pequeno (12,58 M de parametros) con capacidad limitada frente a sistemas de speech enhancement de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/vanilla_seq2seq_multi_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI: https://pypi.org/project/textual-echo-cancellation/
- Demo interactiva: https://huggingface.co/spaces/wq2012/tec
- Paper (arXiv): https://arxiv.org/pdf/2008.06006
- Pagina de demos de audio: https://google.github.io/speaker-id/publications/TEC/
- Modelo relacionado single interfering: https://huggingface.co/wq2012/vanilla_seq2seq_single_interfering
- Modelo relacionado AEC single interfering: https://huggingface.co/wq2012/aec_single_interfering
- Modelo relacionado TEC single interfering: https://huggingface.co/wq2012/tec_single_interfering
- Libreria Lingvo: https://github.com/tensorflow/lingvo
