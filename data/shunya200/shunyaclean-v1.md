# ShUnYA200/ShunyaClean-v1

## Resumen

ShunyaClean v1 es un modelo de mejora de voz (speech enhancement) en formato ONNX desarrollado por Shunya Studio (autor de Hugging Face: ShUnYA200). Su objetivo es eliminar ruido ambiental —ventiladores de techo, tráfico, lluvia, zumbido de aire acondicionado, clics de teclado— y reverberación de sala en tiempo real sobre la CPU de un portátil, sin depender de PyTorch. Forma parte de una pila de audio offline junto a ShunyaVoice (TTS), ShunyaSTT (ASR) y ShunyaVAD (VAD).

El modelo es muy compacto: 1,39 millones de parámetros y 5,57 MB en FP32 ONNX. Según el autor, procesa audio a 145,7 veces el tiempo real en la CPU de un MacBook Air M4 (10 segundos de audio en 68,6 ms). Está entrenado y evaluado para inglés, hindi y marathi, y declara una ganancia de denoising de +8,02 dB de SI-SDR en escenarios de 0 dB SNR.

Su relevancia actual radica en cubrir la mejora de voz en entornos con recursos muy limitados (CPU, sin GPU, sin framework de deep learning pesado), un nicho poco atendido por los denoisers neuronales habituales, que suelen requerir GPU o al menos PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net compleja sobre STFT de 4 etapas (n_fft=512, hop=256, compresión \|X\|^0.3 estilo DeepFilterNet) con cuello de botella GRU de 2 capas que predice una Complex Ratio Mask acotada |
| Parametros totales | 1.389.090 (1,39 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio a audio; opera sobre ventanas STFT) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 ONNX) |
| Idiomas soportados | Inglés (en), hindi (hi), marathi (mr) |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | ONNX (FP32, 5,57 MB) |

## Arquitectura y entrenamiento

ShunyaClean v1 emplea una U-Net compleja de 4 etapas sobre el espectrograma STFT (transformada de Fourier de tiempo corto, n_fft=512, hop=256) con compresión de magnitud \|X\|^0.3 al estilo de DeepFilterNet. Tras las etapas convolucionales, un cuello de botella temporal de 2 capas GRU modela la dependencia temporal y predice una Complex Ratio Mask acotada, que se aplica al espectrograma para reconstruir la señal mejorada. El diseño está orientado a inferencia en CPU: el autor reporta una diferencia máxima de 2,98e-06 entre la implementación PyTorch y la de ONNX Runtime, lo que sugiere una exportación precisa.

El entrenamiento combina voz limpia en inglés, hindi y marathi procedente de LibriSpeech, AI4Bharat IndicVoices, Rasa y Kathbath, con ruido ambiental real de ESC-50, zumbido sintético de 50/60 Hz, ruido coloreado y respuestas al impulso de sala sintéticas para la tarea de dereverberación. No se indica que se haya utilizado RLHF ni DPO; el entrenamiento se presenta como supervisado sobre pares ruidoso/limpio.

## Capacidades

- Eliminación de ruido ambiental real (ventilador, tráfico, lluvia, zumbido de aire acondicionado, clics de teclado).
- Dereverberación de eco de sala mediante respuestas al impulso sintéticas.
- Preservación de voz limpia con una distorsión mínima reportada (81,84 dB de preservación).
- Inferencia pura en CPU: ONNX Runtime + NumPy + SciPy, sin PyTorch.
- Procesamiento de ficheros WAV mediante una API Python sencilla (`enhance_file`).
- Soporte de inglés, hindi y marathi.
- No se indica soporte de tool calling, agentes, visión ni audio de entrada adicional; la salida es audio mono a 16 kHz.

## Casos de uso

- Atención al cliente con grabaciones ruidosas: limpiar llamadas registradas con ruido de fondo antes de transcribirlas con ShunyaSTT, mejorando la tasa de error de palabra sin necesidad de GPU.
- Pipelines de asistentes de voz en local: preprocesar la entrada del micrófono en tiempo real (145,7× real-time en CPU de portátil) antes del ASR, como paso previo a ShunyaSTT.
- Transcripción de entrevistas y clases en entornos ruidosos: eliminar zumbido de aire acondicionado o tráfico en grabaciones de campo en inglés, hindi y marathi.
- Limpieza de audio para modelos ASR de terceros: como preprocesador agnóstico al modelo, al ser un formato ONNX estándar exportable y ligero.
- Aplicaciones offline en dispositivos sin GPU: portátiles, mini-PC o entornos embebidos donde no caben denoisers neuronales con PyTorch.
- Prepocesado para entrenamiento de datos de voz: limpiar corpus de audio ruidosos antes de usarlos para entrenar modelos de voz o diarización.
- Filtrado en tiempo real en aplicaciones de voz sobre protocolo IP o videollamada de escritorio, gracias a su latencia baja en CPU.

## Benchmarks y rendimiento

Datos reportados por el autor, evaluados sobre voz en inglés, hindi y marathi mezclada con ruido real de ESC-50 no visto durante el entrenamiento:

| Nivel de ruido | SI-SDR de entrada | SI-SDR de salida | Ganancia de denoising |
|---|---|---|---|
| 0 dB SNR (ruido = volumen de la voz) | 0,00 dB | 8,02 dB | +8,02 dB |
| 5 dB SNR (ruido de fondo fuerte) | 5,00 dB | 11,57 dB | +6,57 dB |
| 10 dB SNR | 10,00 dB | 15,00 dB | +5,00 dB |
| 15 dB SNR | 15,00 dB | 18,59 dB | +3,59 dB |
| Preservación de voz limpia | — | 81,84 dB | prácticamente intacta |

Otros datos reportados: 10 segundos de audio procesados en 68,6 ms en CPU de MacBook Air M4 (145,7× tiempo real) y diferencia máxima de 2,98e-06 entre PyTorch y ONNX.

## Requisitos de hardware

- No se indica VRAM; el modelo está diseñado para ejecutarse en CPU.
- Tamaño en memoria: 5,57 MB de pesos FP32 ONNX; cabe holgadamente en cualquier dispositivo.
- GPU recomendadas: no aplica; puede ejecutarse con ONNX Runtime en GPU si el usuario lo desea, pero no es requisito, y no se reportan cifras en GPU.
- Cabe en cualquier consumer GPU y en CPU de portátil; el autor cita MacBook Air M4.
- Opciones de despliegue: ONNX Runtime con NumPy y SciPy; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio a audio).
- Latencia y throughput: 10 s de audio en 68,6 ms (145,7× real-time) en CPU de MacBook Air M4.

## Comparativa con modelos similares

No se han proporcionado datos de comparación con denoisers neuronales similares (por ejemplo, DeepFilterNet, RNNoise, NSNet2) en la información disponible. La única referencia directa en la model card es que el diseño de compresión de magnitud sigue el estilo de DeepFilterNet, pero sin comparación de métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShunyaClean v1 | 1,39 M | No disponible | +8,02 dB SI-SDR a 0 dB SNR | Apache 2.0 | ONNX, Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Salida limitada a 16 kHz y mono: pensado para mejora de voz y pipelines de asistentes de voz, no para masterización musical a 48 kHz.
- No elimina voces humanas interferentes que hablan directamente al micrófono; solo ruido ambiental y eco.
- Los benchmarks son autoinformados por el autor y proceden de una evaluación con un conjunto específico (ESC-50), sin validación independiente publicada.
- Repositorio recién creado con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuo.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de licencia.
- No se detalla el proceso de entrenamiento completo ni la composición exacta del dataset (proporciones, horas de audio), lo que dificulta reproducir resultados.
- Riesgo de artefactos en condiciones acústicas muy distintas a las del entrenamiento; se recomienda evaluar sobre datos propios antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaClean-v1
- ShunyaVoice (TTS): https://github.com/Shunya2003/Shunya-audio
- ShunyaSTT (ASR): https://github.com/Shunya2003/Shunya-STT
- ShunyaVAD (VAD): https://github.com/Shunya2003/Shunya-VAD
