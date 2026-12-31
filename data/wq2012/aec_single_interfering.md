# wq2012/aec_single_interfering

## Resumen
`aec_single_interfering` es un modelo de cancelación de eco acústico (AEC, por sus siglas en inglés) con arquitectura neuronalseq2seq, desarrollado por el usuario `wq2012` como reproducción de código abierto del paper «Textual Echo Cancellation» (IEEE ASRU 2021, arXiv:2008.06006). El modelo toma dos entradas de audio de 24 kHz: el espectrograma del micrófono, que contiene voz del usuario más una única voz de interferencia (síntesis LJ Speech reverberante), y el espectrograma completo de la señal de referencia limpia; a partir de ambas reconstruye el espectrograma de la voz limpia del usuario.

El modelo se implementa en Lingvo/TensorFlow (con exportación a TFLite) y resuelve el problema concreto de cancelar interferencia de una sola voz en escenarios tipo «textual echo cancellation», donde se dispone de la señal de referencia. Tiene 18,5 millones de parámetros, un tamaño de entrada lateral de 260,046 KB, y una complejidad media de en torno a 7,4–7,5 GFLOPS, lo que lo sitúa en el rango desplegable en dispositivos de borde. Fue entrenado desde cero con 17.766 mezclas y validado con 200, durante 50.000 pasos en TPU.

Es relevante porque ofrece una reproducción fiel de un baseline académico de AEC disponible con licencia Apache 2.0, así como una comparación cuantitativa de WER y MCD frente a alternativas como AEC-NLMS y variantes sin entrada lateral, lo que facilita evaluar la viabilidad de la cancelación de eco neural en aplicaciones de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-seq2seq neuronal (AEC-Seq2seq) con dos codificadores de voz (`SpeechEncoderV1`) y decoder con atención monotónica GMM multi-fuente (`MultiSourceFbeDecoderV1`) |
| Parametros totales | 18.496.991 parámetros entrenables (18.501.730 variables totales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (duración máxima de entrenamiento de 8,0 s en audio de 24 kHz) |
| Tipos de cuantizacion | Cuantización dinámica a TFLite (`model.tflite`, 18,29 MB); checkpoint en punto flotante |
| Idiomas soportados | No disponible (el entrenamiento usa inglés: LibriTTS, LJSpeech, VCTK) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint Lingvo/TensorFlow (`best.ckpt.data-*`, `best.ckpt.meta`) y TFLite (`model.tflite`) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura dual-encoder: un `SpeechEncoderV1` procesa el espectrograma de la mezcla del micrófono y otro `SpeechEncoderV1` procesa el espectrograma del audio limpio de referencia (audio TTS a 24 kHz). Cada codificador contiene 2x Conv2D 3x3 con stride, 1x Bi-CLSTM y 3x Bi-LSTM. El decoder (`MultiSourceFbeDecoderV1`) consta de una Pre-Net de 2x256, una LSTM autorregresiva de 2 capas, un factor de reducción de trama de r = 4 y un `PostEditConvNet` de convoluciones 1D de 5 capas con atención monotónica GMM multi-fuente.

El entrenamiento se realizó desde cero en aceleradores TPU en la nube durante 50.000 pasos, con batch_size = 32, Adam con learning rate inicial 5e-4 (decaimiento coseno hasta 5e-5 tras 2.000 pasos de calentamiento), recorte de la norma de gradiente a 1,0 y scheduled sampling de 0,0 a 0,25 en los pasos 15.000–35.000. El mejor checkpoint se seleccionó sobre el conjunto dev de 200 mezclas. Los datos de entrenamiento proceden de particiones estrictamente disjuntas de LibriTTS (`train-clean-100`: 33.236; `dev-clean`: 5.736; `test-clean`: 4.837; `test-other`: 5.120), LJSpeech-1.1 (11.200 / 590 / 1.310) y VCTK-0.92 (37.866 / 1.993 / 4.424, 109 hablantes), a 24 kHz con duración máxima de 8,0 s. Se generaron 17.766 mezclas de entrenamiento y 200 de validación a 0 dB SNR, usando respuestas al impulso sintéticas de sala tipo shoebox Allen-Berkley (1979) con RT60 entre 0,15 y 0,50 s y orden de reflexión 5.

## Capacidades
- Cancelación de eco acústico neuronal con entrada lateral de referencia de audio limpia (260,046 KB de entrada lateral).
- Reconstrucción del espectrograma de la voz del usuario a partir de la mezcla de micrófono y la referencia TTS.
- Mejora de voz en presencia de una única voz de interferencia reverberante a 0 dB SNR.
- Evaluación integrada mediante WER (ASR) y MCD (distancia de coeficientes MFCC).
- Procesamiento de audio a 24 kHz con duración máxima de 8,0 s por ventana.
- Exportación a TFLite con cuantización dinámica para inferencia ligera.
- No dispone de soporte documentado de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso
- Cancelación de eco en teleconferencia con teletipo (textual echo cancellation): el modelo recibe el audio del micrófono y la referencia TTS limpia y reconstruye la voz del usuario, reduciendo el WER de la señal con eco en 53,01 %–75,60 % del baseline AEC-NLMS a 8,31 %–20,57 % según split.
- Mejora de voz en dispositivos de borde: con 18,29 MB en TFLite y 7,4–7,5 GFLOPS, puede ejecutarse en dispositivos con recursos limitados para suprimir una voz de interferencia en tiempo real.
- Evaluación de sistemas de cancelación de eco: el modelo sirve como baseline reproducible con métricas públicas (WER y MCD) frente a ground truth y AEC-NLMS, útil para comparar métodos propios en condiciones idénticas.
- Integración en pipelines de ASR: al reducir el WER de 94,54 % de la señal de micrófono cruda a 8,31 % con el modelo, puede colocarse delante de un sistema de reconocimiento de voz para mejorar la transcripción en presencia de eco.
- Investigación en atención monotónica y seq2seq de audio: su decoder con atención monotónica GMM multi-fuente y su configuración dual-encoder son un punto de partida para experimentos en generación de espectrogramas condicionada por audio lateral.
- Prototipado de aplicaciones de asistencia por voz con referencia TTS: en asistentes que ya generan su propia voz de referencia, el modelo puede usarse para cancelar la parte sintética antes de la detección de actividad de voz o el ASR.
- Validación de calidad de voz mediante métricas objetivas: la combinación de WER y MCD con intervalos de confianza bootstrap permite evaluar objetivamente el resultado de un proceso de mejora o cancelación.

## Benchmarks y rendimiento
Resultados de la reproducción de código abierto sobre LibriTTS a 24 kHz (N = 100 mezclas por split, condición de una única voz de interferencia, WER con `Qwen3-ASR-0.6B-F16` y MCD con 13 MFCC y DTW):

| Metrica | `test-clean` (N = 100) | `test-other` (N = 100) | Referencia del paper (`AEC-Seq2seq`) |
|---|---:|---:|---:|
| WER (%) | 8,31 (IC 95 % [6,11, 10,79]) | 20,57 (IC 95 % [16,56, 25,04]) | 8,30 / 24,3 |
| MCD (dB) | 2,17 (IC 95 % [1,99, 2,35]) | 2,55 (IC 95 % [2,29, 2,82]) | 6,38 / 7,07 |
| Entrada lateral (KB) | 260,046 | 260,046 | 310 |
| Complejidad (GFLOPS) | 7,47 | 7,37 | 9,51 |

Comparativa frente a baselines en la misma condición (N = 100):

| Metodo | WER test-clean (%) | WER test-other (%) | MCD test-clean (dB) | MCD test-other (dB) | Entrada lateral (KB) | Complejidad media (GFLOPS) |
|---|---:|---:|---:|---:|---:|---:|
| GroundTruth | 2,77 | 7,49 | 0,00 | 0,00 | 0,000 | 0,00 |
| MicrophoneSignal | 94,54 | 109,83 | 9,08 | 10,21 | 0,000 | 0,00 |
| NlmsAec (AEC-NLMS) | 53,01 | 75,60 | 8,46 | 9,45 | 260,046 | 0,29 |
| NoSideInputSingleInterfering | 8,88 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 70 MB para el checkpoint en punto flotante (18,5 M de parámetros), unos 18,29 MB para el modelo TFLite cuantizado dinámicamente y 0,41 MB para el grafo meta, más la memoria de activaciones para espectrogramas a 24 kHz con duración de hasta 8,0 s.
- GPU recomendadas: no se especifican en la información disponible; el entrenamiento usó TPU. Por tamaño, cualquier GPU con al menos 1–2 GB de VRAM sería suficiente para el checkpoint.
- Compatibilidad con GPU de consumo: sí; el modelo es lo bastante pequeño para tarjetas de consumo, aunque no se ofrecen cifras concretas de VRAM.
- Opciones de despliegue: Lingvo/TensorFlow para el checkpoint completo y TFLite para inferencia ligera en borde. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo de audio).
- Latencia y throughput estimados: no disponible. La complejidad conocida es de 7,47 GFLOPS (test-clean) y 7,37 GFLOPS (test-other), dato que permite estimar el coste computacional por ventana.

## Comparativa con modelos similares
No se dispone de modelos comparables publicados fuera del propio paper y la colección del autor. La comparativa disponible es frente a baselines de la misma evaluación:

| Modelo / baseline | Tipo | Parametros | Contexto | WER test-clean (%) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| `aec_single_interfering` | AEC-Seq2seq dual-encoder | 18,5 M | 8,0 s (entrenamiento) | 8,31 | Apache 2.0 | Hugging Face (`wq2012/aec_single_interfering`) |
| `AEC-NLMS` (`NlmsAec`) | Baseline clásico no neuronal | No aplica | No disponible | 53,01 | No disponible | Interno del paper |
| `vanilla_seq2seq_single_interfering` | Seq2seq sin entrada lateral | No disponible | No disponible | 8,88 | No disponible | Hugging Face (`wq2012/vanilla_seq2seq_single_interfering`) |
| `AEC-Seq2seq` (paper) | AEC-Seq2seq original | No disponible | No disponible | 8,30 | No disponible | Interno de Google, no público |

## Limitaciones y advertencias
- No es un producto oficialmente soportado por Google, según indica la propia model card.
- El modelo está diseñado y entrenado únicamente para la condición de una sola voz de interferencia (LibriTTS + LJ Speech); su comportamiento con múltiples interferencias, ruido estacionario u otras condiciones acústicas no está validado.
- Los datos de entrenamiento son en inglés (LibriTTS, LJSpeech, VCTK) y el rendimiento en otros idiomas no está documentado.
- La calidad de reconstrucción mediante Griffin-Lim (100 iteraciones) puede introducir artefactos respecto a un vocoder neuronal; la model card no mide métricas de calidad perceptual como MOS.
- El rendimiento en `test-other` es notablemente peor que en `test-clean` (20,57 % frente a 8,31 % en WER), lo que limita su uso en escenarios con condiciones acústicas difíciles.
- La duración de las ventanas de entrenamiento es de 8,0 s; el comportamiento con segmentos más largos no está cubierto.
- No se publican resultados de latencia ni de throughput, por lo que la viabilidad en tiempo real debe validarse en el hardware objetivo.
- La licencia Apache 2.0 permite uso comercial, pero sin garantías ni soporte oficial.
- La entrada lateral es imprescindible (260,046 KB por trama); sin la señal de referencia el modelo no puede operar correctamente.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/aec_single_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI: https://pypi.org/project/textual-echo-cancellation/
- Colección de modelos preentrenados: https://huggingface.co/collections/wq2012/textual-echo-cancellation
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/wq2012/tec
- Paper (IEEE ASRU 2021 / arXiv:2008.06006): https://arxiv.org/pdf/2008.06006
- Página de demostración de audio: https://google.github.io/speaker-id/publications/TEC/
- Modelo relacionado sin entrada lateral: https://huggingface.co/wq2012/vanilla_seq2seq_single_interfering
