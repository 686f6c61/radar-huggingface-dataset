# wq2012/vanilla_seq2seq_single_interfering

## Resumen

Vanilla-Seq2seq (variante `NoSideInputSingleInterfering`) es un modelo de cancelación de eco textual (TEC, *textual echo cancellation*) desarrollado por wq2012 como reproducción open source del trabajo "Textual Echo Cancellation" publicado en IEEE SLT 2021. El modelo toma únicamente el espectrograma de la señal de micrófono ruidosa y reverberante (sin ninguna entrada lateral, de ahí "no side input") y produce directamente la transcripción del habla del usuario, eliminando la interferencia de una única voz sintética de texto-a-voz (TTS). Resuelve el problema de los asistentes de voz que se activan mientras el propio dispositivo reproduce audio: en lugar de cancelar el eco en el dominio de la señal, lo cancela en el dominio del texto.

Técnicamente es una arquitectura seq2seq encoder-decoder de pequeño tamaño (12,58 M de parámetros entrenables) construida sobre Lingvo y TensorFlow, con un encoder de voz convolucional + Bi-LSTM, un decoder autoregresivo con atención monotónica GMM y un post-procesado convolucional. Se distribuye también como `model.tflite` cuantizado dinámicamente de 13,15 MB, lo que lo hace apto para despliegue en dispositivos con recursos limitados. Es relevante ahora como referencia reproducible y ligera para pipelines de cancelación de eco acústico en asistentes embebidos, aunque sus cifras de WER son notablemente peores que las de las variantes TEC y AEC del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq encoder-decoder (SpeechEncoderV1 + FbeDecoderV1) sobre Lingvo/TensorFlow |
| Parametros totales | 12.583.091 variables totales; 12.578.544 entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa espectrogramas de utterance completa; complejidad de 4,17 GFLOPS para 401 frames) |
| Tipos de cuantizacion | Cuantizacion dinámica de rango (dynamic-range quantized) en `model.tflite` (13,15 MB); checkpoint float de 150,96 MB |
| Idiomas soportados | no disponible (entrenado con LibriTTS y LJ Speech, ambos en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint Lingvo/TensorFlow y `model.tflite` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Vanilla-Seq2seq sin entrada lateral. El encoder de voz `SpeechEncoderV1` combina dos capas Conv2D 3x3 con stride (2,2), una capa Bi-CLSTM con stride (1,1) y tres capas Bi-LSTM. El decoder `FbeDecoderV1` usa un Pre-Net de 2x256, una LSTM autoregresiva de 2 capas, un factor de reducción de frames r = 4 y un `PostEditConvNet` de 5 capas convolucionales 1D. La atención es monotónica multi-fuente basada en GMM. En esta variante no se usa el encoder de texto `TtsEncoderV2`, ya que no hay entrada lateral de texto de referencia.

El entrenamiento se realizó sobre 400 utterances de entrenamiento, 100 de validación, 100 de `test-clean` y 100 de `test-other`, todas a 24 kHz, mezclando LibriTTS con LJ Speech a 0 dB SNR y respuestas al impulso sintéticas por el método de imagen con RT60 = 0,25 s. Se usó Adam con lr = 1e-3, batch size 8 y 500 pasos de entrenamiento, con early stopping por pérdida de validación (`best.ckpt`). Es importante señalar que esta es una reproducción open source: el paper original usó el codebase interno de Google y 281k utterances de LibriTTS + TTS internos, no este conjunto reducido. No se documenta uso de RLHF ni DPO.

## Capacidades

- Cancelación de eco textual: dado el espectrograma de micrófono con una única voz TTS interferente, genera la transcripción del habla del usuario.
- Supresión de ruido y reverberación implícita en el dominio del texto, sin etapa explícita de mejora de señal.
- Funcionamiento sin entrada lateral: no requiere el texto de referencia del TTS ni la señal de referencia del altavoz.
- Procesamiento de audio a 24 kHz con espectrogramas de utterance completa.
- Salida en vocabulario ASCII de 98 símbolos (caracteres), orientada a texto en inglés.
- Inferencia en dispositivo mediante `model.tflite` cuantizado.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el vocabulario y los datos son de inglés.

## Casos de uso

- Asistentes de voz con reproducción simultánea: el modelo permite transcribir la orden del usuario mientras el dispositivo reproduce una locución TTS, eliminando el eco en el dominio del texto sin necesidad de referencia del altavoz.
- Dispositivos embebidos con recursos limitados: el `model.tflite` de 13,15 MB y 12,58 M de parámetros permite ejecutar la cancelación de eco en hardware de bajo consumo donde un modelo de ASR completo no cabría.
- Evaluación de pipelines de cancelación de eco: sirve como baseline reproducible (sin entrada lateral) para comparar frente a variantes AEC y TEC del mismo autor.
- Investigación en cancelación de eco textual: punto de partida ligero para experimentos con atención monotónica y decodificación seq2seq sobre audio.
- Prototipado de kioscos o altavoces inteligentes: integración en flujos donde se requiere una transcripción tolerante a una única fuente de interferencia TTS.
- Docencia y reproducción de resultados: permite replicar las métricas del paper con un conjunto de datos público y pequeño, útil para validar metodologías de evaluación con WER y MCD.

## Benchmarks y rendimiento

Resultados de la reproducción open source sobre 100 mezclas por split a 0 dB SNR, condición de una única voz interferente (LibriTTS + LJ Speech), con WER calculado mediante Qwen3-ASR-0.6B-F16 vía audio.cpp y MCD con DTW de 13 MFCC e intervalos de confianza bootstrap al 95%:

| Metrica | test-clean (N=100) | test-other (N=100) | Referencia del paper |
|---|---|---|---|
| WER (%) | 39,08 [30,26; 48,91] | 54,35 [44,66; 64,93] | 25,4 / 54,0 |
| MCD (dB) | 7,07 [6,86; 7,29] | 7,38 [7,13; 7,64] | 7,85 / 8,84 |
| Side input (KB) | 0,000 | 0,000 | 0 |
| Complejidad (GFLOPS) | 4,17 | 4,20 | 6,32 (401 frames) |

Comparación con otros métodos en la misma condición:

| Metodo | WER test-clean (%) | WER test-other (%) | MCD test-clean (dB) | Side input (KB) | GFLOPS |
|---|---|---|---|---|---|
| GroundTruth | 3,86 | 6,62 | 0,00 | 0,000 | 0,00 |
| MicrophoneSignal | 80,32 | 102,77 | 9,92 | 0,000 | 0,00 |
| NlmsAec | 58,38 | 85,77 | 9,51 | 235,403 | 0,24 |
| NoSideInputSingleInterfering | 39,08 | 54,35 | 7,07 | 0,000 | 4,17 |
| AecSingleInterfering | 7,91 | 17,29 | 4,97 | 235,403 | 6,36 |
| TecSingleInterfering | 29,76 | 50,59 | 5,52 | 0,074 | 4,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el checkpoint de 150,96 MB; el `model.tflite` cuantizado de 13,15 MB requiere memoria mínima.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU y en dispositivos móviles vía TFLite.
- Opciones de despliegue: TensorFlow/Lingvo para el checkpoint, TensorFlow Lite para el modelo cuantizado, y el paquete PyPI `textual-echo-cancellation` (v0.2.3). No se documenta soporte para vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la información proporcionada. La complejidad de 4,17 GFLOPS por utterance de 401 frames da una referencia del coste computacional, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean / test-other (%) | Side input (KB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NoSideInputSingleInterfering (este) | 12,58 M | no disponible | 39,08 / 54,35 | 0,000 | Apache 2.0 | Hugging Face |
| AecSingleInterfering | no disponible | no disponible | 7,91 / 17,29 | 235,403 | no disponible | Hugging Face |
| TecSingleInterfering | no disponible | no disponible | 29,76 / 50,59 | 0,074 | no disponible | Hugging Face |

Las variantes AEC y TEC del mismo autor superan claramente a este baseline en WER, a costa de requerir entrada lateral (AEC) o un side input mínimo de texto (TEC). Este modelo destaca por no necesitar ninguna referencia externa y por su reducido tamaño.

## Limitaciones y advertencias

- WER elevado: 39,08% en `test-clean` y 54,35% en `test-other`, muy por encima de las variantes AEC y TEC del mismo autor; no es adecuado para producción sin un ASR posterior o sin combinar con otras etapas.
- Entrenamiento con solo 400 utterances y 500 pasos: el modelo está infraentrenado respecto al paper original (281k utterances), lo que explica parte de la brecha de rendimiento.
- Diseñado para una única voz interferente TTS; no está validado para múltiples voces interferentes ni para ruido ambiental arbitrario.
- Idiomas: entrenado exclusivamente con datos en inglés (LibriTTS, LJ Speech); no se garantiza funcionamiento en castellano ni en otros idiomas.
- Riesgo de alucinación de texto: al ser un decoder autoregresivo, puede generar transcripciones plausibles pero incorrectas, especialmente con SNR bajo o reverberación distinta a la de entrenamiento (RT60 = 0,25 s).
- Dependencia de la condición acústica: las respuestas al impulso sintéticas usadas en entrenamiento pueden no generalizar a salas reales.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica que no es un producto oficialmente soportado por Google.
- No es un modelo de lenguaje: no soporta tool calling, agentes, visión ni generación de texto libre; su única salida es la transcripción del habla.
- Fecha de creación del repositorio (2026-10-04) posterior a la del paper (2020): conviene verificar la procedencia y el estado de mantenimiento del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/vanilla_seq2seq_single_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI: https://pypi.org/project/textual-echo-cancellation/
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/wq2012/tec
- Paper (arXiv:2008.06006v4): https://arxiv.org/pdf/2008.06006
- Página de demos de audio: https://google.github.io/speaker-id/publications/TEC/
- Modelo AEC comparable: https://huggingface.co/wq2012/aec_single_interfering
- Modelo TEC comparable: https://huggingface.co/wq2012/tec_single_interfering
