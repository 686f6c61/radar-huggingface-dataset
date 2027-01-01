# wq2012/tec_multi_interfering

## Resumen

`wq2012/tec_multi_interfering` es un modelo de cancelacion de eco textual (Textual Echo Cancellation, TEC) para voz, publicado por el usuario wq2012 como reproduccion open source del articulo de IEEE ASRU 2021 (arXiv:2008.06006). Resuelve un problema concreto de procesamiento de audio: reconstruir la senal de voz limpia del usuario a partir de una senal de microfono ruidosa y reverberante, usando como guia lateral la transcripcion del foco de interferencia (por ejemplo, un TTS que reproduce voz en el dispositivo).

El modelo es de tipo sequence-to-sequence con atencion monotona multi-fuente y un codificador de texto ligero: recibe el espectrograma del microfono y una transcripcion ASCII de 98 simbolos (0,037 KB de entrada lateral) y genera el espectrograma Mel de la voz limpia. Tiene 18,2 millones de parametros entrenables y se distribuye en formato TensorFlow/Lingvo con una version TFLite cuantizada de 18,08 MB.

Su relevancia practica radica en la eficiencia: con una complejidad de 3,95 GFLOPS y una entrada lateral minima, obtiene en la reproduccion open source 7,98 % de WER en `test-clean` y 20,40 % en `test-other` en el escenario de multiples voces interferentes a 0 dB SNR, mejorando las cifras de referencia del articulo original (14,8 % y 32,5 %). Es un caso claro de cancelacion de eco asistida por texto aplicable a asistentes de voz y dispositivos con reproduccion simultanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sequence-to-sequence con atencion monotona multi-fuente (encoder de habla `SpeechEncoderV1` + encoder de texto `TtsEncoderV2` + decoder GMM `MultiSourceFbeDecoderV1`) |
| Parametros totales | 18.214.084 variables totales (18.206.463 entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento `max_duration_sec = 8.0` s de audio por muestra) |
| Tipos de cuantizacion | dinamic-range quantization (fichero `model.tflite` de 18,08 MB); checkpoint TensorFlow en precision completa (69,48 MB) |
| Idiomas soportados | no disponibles como lista explicita; el vocabulario de texto es ASCII de 98 simbolos y los datasets de entrenamiento son en ingles (LibriTTS, LJSpeech, VCTK) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint TensorFlow/Lingvo (`best.ckpt.data-00000-of-00001`, `best.ckpt.meta`) y `model.tflite` |

## Arquitectura y entrenamiento

El modelo combina tres componentes. El encoder de habla `SpeechEncoderV1` aplica dos convoluciones 2D 3x3 con stride (2, 2), una capa Bi-CLSTM con stride (1, 1) y tres capas Bi-LSTM. El encoder de texto `TtsEncoderV2` usa un vocabulario ASCII de 98 simbolos, embeddings de 512 dimensiones, tres capas Conv1D y una Bi-LSTM; su salida es la "entrada lateral" de 0,037 KB que guia la atencion. El decoder `MultiSourceFbeDecoderV1` es un decoder GMM con atencion monotona multi-fuente, Pre-Net de 2x256, LSTM autorregresivo de dos capas, factor de reduccion de frames r = 4 y una `PostEditConvNet` de cinco capas convolucionales 1D.

El entrenamiento se hizo desde cero en TPU durante 50.000 pasos con `batch_size = 32`, Adam con lr = 5e-4 decaido en coseno hasta 5e-5 tras 2.000 pasos de warmup, clipping de norma de gradiente 1.0 y scheduled sampling de 0.0 a 0.25 entre los pasos 15k y 35k. Se usaron 25.000 mezclas de entrenamiento y 200 de validacion a 24 kHz, combinando LibriTTS, LJSpeech-1.1 y VCTK-0.92 (109 hablantes) a 0 dB SNR con respuestas al impulso sinteticas de sala tipo Allen-Berkley (habitaciones de 3-7 m por 3-7 m por 2,4-3,6 m, RT60 uniforme entre 0,15 y 0,50 s, distancia fuente-microfono uniforme entre 0,20 y 0,70 m, orden de reflexion 5, DRR mediano +9,9 dB). Durante el entrenamiento se anadio una cabeza auxiliar lineal de alineamiento de eco que se descarta antes de la exportacion, de modo que el grafo de inferencia es un `TecModel` sin modificar.

## Capacidades

- Reconstruccion de voz limpia a partir de un espectrograma de microfono ruidoso y reverberante.
- Cancelacion de eco textual: usa la transcripcion del audio reproducido por el dispositivo como guia lateral para separar la voz del usuario.
- Manejo de multiples voces interferentes (escenario entrenado con 109 hablantes de VCTK mezclados a 0 dB SNR).
- Generacion de espectrograma Mel, con sintesis posterior mediante Griffin-Lim de 100 iteraciones.
- Entrada lateral de tamano minimo (0,037 KB), adecuada para dispositivos con ancho de banda o computo limitado.
- Exportacion a TFLite con cuantizacion de rango dinamico para inferencia en movil o edge.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio de salida directo.

## Casos de uso

- Cancelacion de eco en asistentes de voz de television o altavoces inteligentes: cuando el dispositivo reproduce una respuesta TTS mientras el usuario habla, el modelo recibe el espectrograma del microfono y la transcripcion del TTS y reconstruye la voz del usuario, evitando que el ASR transcriba la respuesta del propio asistente.
- Videollamadas con reproduccion simultanea de audio: en escenarios de conferencia donde un participante comparte audio, el modelo permite separar la voz del hablante local de la reproduccion remota usando la transcripcion del flujo compartido.
- Preprocesado para ASR en dispositivos con altavoz y microfono cercanos: al reducir el eco y la reverberacion antes del reconocedor, baja el WER en entornos de sala con RT60 de hasta 0,5 s.
- Integracion en pipelines de mejora de voz en tiempo casi real: con 3,95 GFLOPS y 18,2 millones de parametros, el modelo cabe en el presupuesto de computo de un SoC movil o de un DSP con aceleracion TFLite.
- Evaluacion y reproduccion de investigacion en separacion de fuentes asistida por texto: el repositorio y el paquete `textual-echo-cancellation` permiten reproducir los experimentos del articulo y comparar con baselines.
- Filtrado de audio en grabaciones de reuniones con un solo microfono: si se dispone de la transcripcion del audio reproducido (por ejemplo, de una llamada o de un video), el modelo puede reducir esa fuente interferente en la mezcla grabada.

## Benchmarks y rendimiento

Resultados de la reproduccion open source de `TecMultiInterfering` con N = 100 mezclas por split, a 0 dB SNR y con multiples voces interferentes (LibriTTS + VCTK de 109 hablantes). El WER se mide con `Qwen3-ASR-0.6B-F16` y el MCD con DTW sobre 13 MFCC, con intervalos de confianza bootstrap al 95 %:

| Metrica | `test-clean` (N = 100, 1.228 palabras) | `test-other` (N = 100, 1.201 palabras) | Referencia del articulo (`TEC (proposed)`) |
|---|---|---|---|
| WER (%) | 7,98 % (98/1228, IC 95 % [5,92; 10,20]) | 20,40 % (245/1201, IC 95 % [16,51; 24,66]) | 14,8 % / 32,5 % |
| MCD (dB) | 2,24 dB (IC 95 % [2,10; 2,38]) | 2,59 dB (IC 95 % [2,37; 2,81]) | 6,46 dB / 7,71 dB |
| Tamano de entrada lateral (KB) | 0,037 KB (con padding: 0,037 KB) | 0,037 KB (con padding: 0,037 KB) | 0,06 KB |
| Complejidad (GFLOPS) | 3,95 GFLOPS | 3,93 GFLOPS | 6,90 GFLOPS |

La model card incluye ademas una tabla comparativa completa entre condiciones y metodos (por ejemplo, `GroundTruth` con WER 2,77 % en `test-clean` y 7,49 % en `test-other`, o `MicrophoneSignal` con WER 94,54 % en `test-clean`); los datos de esa tabla estan parcialmente truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint de 18,2 millones de parametros ocupa 69,48 MB en precision completa y el fichero TFLite cuantizado 18,08 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: no hay recomendacion publicada; por tamano, cualquier GPU con soporte de TensorFlow o TFLite es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: TensorFlow/Lingvo para el checkpoint, TFLite (`model.tflite`) para edge y movil, y el paquete PyPI `textual-echo-cancellation` (v0.3.0). No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo reporta complejidad de 3,95 GFLOPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER `test-clean` (multiples voces) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/tec_multi_interfering` | 18,2 M entrenables | no disponible (audio max. 8,0 s en entrenamiento) | 7,98 % | Apache 2.0 | Hugging Face, PyPI, GitHub, demo en Spaces |
| `TEC (proposed)` del articulo ASRU 2021 | no disponible | no disponible | 14,8 % (referencia) | no disponible | solo articulo |
| `GroundTruth` (referencia de evaluacion) | no aplica | no disponible | 2,77 % (referencia) | no disponible | no aplica |
| `MicrophoneSignal` (linea base sin cancelacion) | no aplica | no disponible | 94,54 % (referencia) | no disponible | no aplica |

Los modelos comparados en la tabla de la model card son condiciones de evaluacion y la referencia del articulo; no se han publicado datos en la informacion disponible sobre modelos de terceros con la misma tarea de cancelacion de eco textual.

## Limitaciones y advertencias

- Aviso del autor: "This is not an officially supported Google product".
- Es una reproduccion open source del articulo original; no usa las infraestructuras propietarias, el vocoder WaveRNN ni el ASR interno del articulo, por lo que las cifras no son directamente equivalentes en todos los componentes.
- El vocabulario de texto es ASCII de 98 simbolos y los datos de entrenamiento son en ingles; no hay soporte documentado para otros idiomas ni alfabetos.
- El entrenamiento limita cada muestra a 8,0 s (`max_duration_sec = 8.0`); no hay informacion sobre comportamiento en audio mas largo.
- La sintesis de salida usa Griffin-Lim de 100 iteraciones, lo que puede introducir artefactos de calidad frente a un vocoder neuronal.
- El WER se ha medido con `Qwen3-ASR-0.6B-F16` en lugar del ASR interno del articulo, por lo que la comparacion con la referencia publicada no es exactamente homogenea.
- La condicion entrenada es multiples voces interferentes; para una sola voz interferente existe otro modelo de la misma coleccion.
- No hay informacion sobre sesgos, tasas de alucinacion ni datos de latencia en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (LibriTTS, LJSpeech, VCTK) si se va a redistribuir el modelo o los datos.
- El numero de descargas (14) y likes (0) indica un modelo poco adoptado; no hay evidencia publica de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/tec_multi_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI: https://pypi.org/project/textual-echo-cancellation/
- Coleccion de modelos preentrenados: https://huggingface.co/collections/wq2012/textual-echo-cancellation
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/wq2012/tec
- Articulo (IEEE ASRU 2021 / arXiv:2008.06006): https://arxiv.org/pdf/2008.06006
- Pagina de demostraciones de audio: https://google.github.io/speaker-id/publications/TEC/
- Lingvo (framework base): https://github.com/tensorflow/lingvo
