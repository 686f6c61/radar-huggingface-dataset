# Noobbbbb/whisper-small-en-ctc

## Resumen

`Noobbbbb/whisper-small-en-ctc` es un modelo de reconocimiento automático del habla en inglés que reutiliza el codificador (encoder) de `openai/whisper-small` congelado y le acopla una cabeza CTC de 9,9 millones de parámetros, eliminando por completo el decodificador autorregresivo de Whisper. El resultado es un sistema de transcripción que emite un símbolo por fotograma de audio en una sola pasada, sin lenguaje interno ni generación token a token.

El autor lo construyó como pieza de un conjunto mayor en el que una única pasada del encoder alimenta además cabezas auxiliares de pistas vocales y sonido de fondo. La motivación principal es evitar el bucle de repetición conocido del decodificador de Whisper cuando el hablante repite frases; una cabeza CTC no puede entrar en ese tipo de bucle porque su salida está acotada por la longitud del audio.

Es un modelo inicial (cabeza entrenada 6 épocas sobre LibriSpeech train-clean-100) y es menos preciso que Whisper-small completo en habla leída limpia: 11,5 % de WER en test-clean frente a 3,5 %. Su interés está en el compromiso que ofrece: sin decodificador, más rápido en CPU, salida determinista y encoder reutilizable para otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-small congelado + cabeza CTC (3 capas transformer encoder) |
| Parametros totales | 88,2 M (encoder) + 9,9 M (cabeza) = 98,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de 30 s por ventana (entradas rellenadas a 30 s, 50 fotogramas/s) |
| Tipos de cuantizacion | fp16 (pesos publicados en fp16); no se documentan otras |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`encoder.safetensors`, `head.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de Whisper-small (88,2 M de parámetros, sin modificar y congelado, ejecutado en fp16) seguido de una cabeza CTC compuesta por layer norm, proyección lineal de 768 a 512, tres capas de transformer encoder (8 cabezas, feed-forward de 2048, pre-norm, GELU, dropout 0,1), otra layer norm y una proyección final a 29 símbolos: blank CTC, espacio, apóstrofo y las letras a-z. La entrada de la cabeza es la última capa del encoder, a 50 fotogramas por segundo; el audio se rellena a 30 s como en Whisper estándar y los fotogramas de relleno se enmascaran.

El entrenamiento usó únicamente LibriSpeech train-clean-100 (28.539 enunciados, unas 100 horas) con pérdida CTC, optimizador AdamW, learning rate pico de 5e-4 con esquema one-cycle, weight decay 0,01, batch de 24 y clipping de gradiente de 1,0, durante 6 épocas en una única GPU de 8 GB. Solo se entrenó la cabeza. El WER en un subconjunto fijo de 500 clips de test-clean bajó de 21,7 % (época 1) a 11,8 % (época 6). El decodificador de Whisper-small tiene 153,6 M de parámetros y se descartó, de modo que el conjunto completo ocupa unos 196 MB en fp16 frente a unos 480 MB del modelo original.

## Capacidades

- Transcripción de voz a texto en inglés, en una sola pasada no autorregresiva.
- Salida restringida a minúsculas, espacios y apóstrofos: sin puntuación, sin mayúsculas y sin dígitos (los números se escriben como palabras).
- Sin bucle de repetición: al emitir un símbolo por fotograma, no puede repetir frases indefinidamente como el decodificador de Whisper.
- Conserva repeticiones reales del habla (por ejemplo, palabras repetidas que Whisper tiende a colapsar).
- Inferencia más rápida en CPU y GPU que Whisper-small con decodificador.
- Encoder reutilizable: la salida del encoder queda disponible para otras cabezas (el autor la usa para pistas vocales y sonido de fondo).
- No soporta tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.
- Capacidad multilingüe: no, solo inglés.

## Casos de uso

- Transcripción en dispositivos con recursos limitados: al eliminar el decodificador, el modelo ocupa unos 196 MB en fp16 y transcribe un clip de 10 s en 1,76 s en CPU de 4 hilos, frente a 2,86 s de Whisper-small con decodificador; adecuado para portátiles o equipos sin GPU.
- Procesamiento por lotes de audio en GPU: en una RTX 2000 Ada de 8 GB, todo test-clean (2.620 clips) tarda 128 s con lotes de 16 frente a 201 s de Whisper-small, lo que reduce el coste de pipelines de transcripción masiva.
- Escenarios con habla repetitiva o entrecortada: en grabaciones donde el hablante reinicia la misma frase varias veces, el decodificador de Whisper entra en bucle hasta el límite de tokens, mientras que la cabeza CTC sigue el audio y se detiene cuando termina.
- Sistema multimodal de análisis de audio: una sola pasada del encoder alimenta simultáneamente la transcripción y cabezas auxiliares de pistas vocales o sonido de fondo, evitando ejecutar el encoder varias veces.
- Prototipado de ASR con salida determinista: al no haber muestreo ni decodificación autorregresiva, las transcripciones son reproducibles, lo que facilita pruebas de regresión en pipelines de desarrollo.
- Transcripción de habla leída limpia en inglés con requisitos de latencia moderados: aunque el WER es mayor que el de Whisper-small, el coste por clip es menor y la salida es estable en audios de duración variable cortados en tramos de 30 s.

## Benchmarks y rendimiento

Evaluación con el normalizador de texto inglés de Whisper aplicado a salidas y referencias.

LibriSpeech test-clean (2.620 clips, 5,4 horas):

| Modelo | WER | CER | Clips sin error |
|---|---|---|---|
| Whisper-small con su decodificador (greedy) | 3,5 % | 1,3 % | no disponible |
| Este modelo (encoder + cabeza CTC, greedy) | 11,5 % | 3,2 % | 569 de 2.620 |

LibriSpeech test-other (2.939 clips, 5,3 horas):

| Modelo | WER | CER | Clips sin error |
|---|---|---|---|
| Whisper-small con su decodificador (greedy) | 7,6 % | 3,4 % | no disponible |
| Este modelo | 25,1 % | 8,3 % | 225 de 2.939 |

Evolución del WER por época en un subconjunto fijo de 500 clips de test-clean (Whisper-small con decodificador obtiene 4,2 % en ese mismo subconjunto):

| Epoca | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| WER | 21,7 % | 17,2 % | 14,1 % | 12,8 % | 12,2 % | 11,8 % |

Velocidad en la misma máquina (portátil con RTX 2000 Ada de 8 GB y su CPU de 4 hilos):

| Escenario | Este modelo | Whisper-small con decodificador |
|---|---|---|
| CPU, clip de 10 s | 1,76 s | 2,86 s |
| GPU, test-clean completo, lotes de 16 | 128 s | 201 s |
| GPU, test-other completo, lotes de 16 | 144 s | 216 s |

## Requisitos de hardware

- VRAM estimada: unos 196 MB de pesos en fp16 (176 MB de encoder + 20 MB de cabeza); el consumo real depende del tamaño de lote y de las activaciones del encoder.
- GPU recomendadas: el autor midió con una RTX 2000 Ada de 8 GB; cualquier GPU consumer con 4 GB o más debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, en tarjetas de gama media y baja con 4-8 GB; también funciona en CPU (1,76 s por clip de 10 s con 4 hilos).
- Opciones de despliegue: el repositorio incluye `ctc_inference.py` con la clase `WhisperCTC`, que carga los safetensors y usa GPU si está disponible; requiere `torch`, `transformers`, `safetensors`, `librosa` y `huggingface_hub`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,76 s por clip de 10 s en CPU; 128 s para 2.620 clips en GPU con lotes de 16 (unos 20 clips por segundo). El encoder domina el coste porque Whisper rellena toda entrada a 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noobbbbb/whisper-small-en-ctc | 98,1 M (sin decodificador) | 30 s por ventana | 11,5 % | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M (incluye decodificador de 153,6 M) | 30 s por ventana | 3,5 % | Apache 2.0 | Hugging Face |
| Whisper-small con decodificador (referencia del autor) | 244 M | 30 s por ventana | 3,5 % | Apache 2.0 | Hugging Face |

El modelo base `openai/whisper-small` es la alternativa directa: mismo encoder, pero con decodificador autorregresivo, mayor precisión en habla limpia y mayor coste computacional. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión claramente inferior a Whisper-small: 11,5 % de WER en test-clean y 25,1 % en test-other, frente a 3,5 % y 7,6 %. La brecha crece en habla más difícil.
- Entrenado solo con habla limpia de LibriSpeech train-clean-100; el rendimiento en audio ruidoso, con acentos marcados o conversacional es previsiblemente peor.
- Sin modelo de lenguaje en la decodificación: la mayoría de errores son faltas de ortografía en palabras sueltas (por ejemplo, "amids" por "amidst"), no palabras omitidas o inventadas.
- Salida sin puntuación, sin mayúsculas y sin dígitos; los números aparecen como palabras.
- Solo inglés; no hay soporte multilingüe.
- El encoder rellena toda entrada a 30 s, por lo que clips cortos cuestan aproximadamente lo mismo que uno de 30 s.
- Es una versión inicial (cabeza de 6 épocas); el autor la describe como menos precisa que Whisper completo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio es autocontenido y no requiere descargar `openai/whisper-small` por separado, pero depende de código de inferencia propio (`ctc_inference.py`) en lugar de una integración estándar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-en-ctc
- Modelo base: https://huggingface.co/openai/whisper-small
- Cabeza auxiliar de pistas vocales del mismo autor: https://huggingface.co/Noobbbbb/whisper-small-voice-cues
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
