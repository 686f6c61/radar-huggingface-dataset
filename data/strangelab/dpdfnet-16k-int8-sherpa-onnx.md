# strangelab/DPDFNet-16k-INT8-sherpa-onnx

## Resumen

DPDFNet-16k-INT8-sherpa-onnx es una versión cuantizada a INT8 del modelo DPDFNet de Ceva-IP, empaquetada en formato ONNX para su uso con la librería sherpa-onnx. Su función es la supresión de ruido en tiempo real sobre audio de micrófono mono a 16 kHz, procesando bloques de 10 ms en modo streaming. No es un modelo de lenguaje: es un modelo de audio-a-audio especializado en mejora de voz (speech enhancement) pensado para ejecutarse en CPU.

El interés de esta variante reside en la eficiencia: según las mediciones del autor, el fichero INT8 ocupa 2.896.114 bytes frente a los 8.791.035 bytes del DPDFNet estándar de sherpa-onnx, y consume un 40,23 % menos de tiempo de CPU por minuto de audio en un solo hilo de Apple M4, con una calidad de señal prácticamente idéntica (STOI 0,917834 frente a 0,917843). Está publicada por el usuario strangelab bajo licencia Apache 2.0, con el modelo base Ceva-IP/DPDFNet.

Es relevante ahora porque permite integrar reducción de ruido en tiempo real en aplicaciones de dictado, transcripción y asistencia por voz que corren en dispositivos sin GPU, reduciendo el coste computacional sin sacrificar métricas de calidad objetivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (modelo de mejora de voz en dominio de la frecuencia; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming, bloques de 10 ms) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible (el modelo procesa audio, no texto; los tests de ASR posterior usan inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`dpdfnet_baseline_int8.onnx`) |

Datos adicionales: frecuencia de muestreo 16 kHz, mono; tamaño del fichero 2.896.114 bytes; librería de inferencia sherpa-onnx (probado con la versión 2.0.4); pipeline `audio-to-audio`.

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna de DPDFNet en la documentación proporcionada, más allá de que se trata de un modelo de mejora de voz que opera con bloques de entrada de 10 ms (160 muestras a 16 kHz) y mantiene estado en streaming mediante la API `OnlineSpeechDenoiser` de sherpa-onnx. El modelo original es Ceva-IP/DPDFNet y esta publicación es una cuantización INT8 del mismo.

Tampoco se han publicado en la información disponible datos sobre el conjunto de entrenamiento, número de tokens o muestras, ni sobre técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de audio). La innovación destacable de esta variante es la cuantización INT8 con una pérdida de calidad despreciable: el STOI medio pasa de 0,917843 (stock) a 0,917834 (INT8) y el SI-SDR de 18,878 dB a 18,8671 dB, mientras el coste por trama en el percentil 95 baja de 500,04 µs a 281,45 µs.

## Capacidades

- Supresión de ruido en tiempo real sobre audio de micrófono mono a 16 kHz.
- Procesamiento en streaming por bloques de 10 ms, con estado interno y método `flush()` para vaciar el buffer al final de la señal.
- Ejecución en CPU con un solo hilo (probado en Apple M4), sin requisito de GPU.
- Integración directa en la API `OnlineSpeechDenoiser` de sherpa-onnx mediante la configuración `config.model.dpdfnet.model`.
- Salida alineada con la entrada: el ejemplo del autor devuelve las 38.363 muestras de la grabación de prueba con un retardo inicial de 640 muestras (40 ms) que debe descartarse.
- No es un modelo de generación de texto: no tiene capacidades de razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Dictado y transcripción en tiempo real en dispositivos sin GPU: el modelo se inserta antes del reconocedor de voz (por ejemplo, el Nemotron English INT8 de 80 ms de sherpa-onnx) para reducir ruido de fondo en la señal del micrófono con un coste de CPU de 1,65 s por minuto de audio en un hilo M4.
- Aplicaciones de voz en movilidad o escritorio (reuniones, notas de voz): el fichero de 2,90 MB y el procesamiento por bloques de 10 ms permiten embeberlo en apps de escritorio o móvil sin dependencias de GPU.
- Preprocesado de audio para pipelines de ASR en servidores CPU: al reducir el ruido antes de la transcripción se puede mejorar la robustez en entornos ruidosos, aunque el autor advierte que en su prueba con Nemotron el audio sin procesar obtuvo menor WER (12,582 % frente a 15,864 % tras la supresión INT8).
- Limpieza de grabaciones de voz para archivo o análisis posterior: el modo offline (alimentar la señal completa por bloques y llamar a `flush()`) permite generar un WAV denoised con `soundfile`, útil para material de entrenamiento o revisión manual.
- Integración en asistentes de voz locales: al ser ONNX y Apache 2.0, puede distribuirse dentro de aplicaciones de escritorio que ya usan sherpa-onnx para wake-word o ASR.
- Evaluación comparativa de cuantización en producción: sirve como referencia para medir el compromiso entre tamaño, CPU y calidad (STOI/SI-SDR) frente al modelo stock en despliegues reales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`). Entorno: sherpa-onnx 2.0.4, 16 kHz mono, un hilo de CPU Apple M4.

Evaluación de supresión de ruido sobre 64 pares de test de VoiceBank-DEMAND-16k (2 hablantes, 159 s de audio, seis pasadas en caliente):

| Metrica | INT8 | Stock DPDFNet | FP32 optimizado |
|---|---|---|---|
| Tamano del fichero (bytes) | 2.896.114 | 8.791.035 | no disponible |
| CPU mediana (s por minuto de audio, sin flush) | 1,64758 | 2,75661 | 2,06285 |
| Ahorro de CPU frente a stock (%) | 40,23 | — | — |
| Mediana del percentil 95 de duración por llamada (µs) | 281,45 | 500,04 | no disponible |
| STOI medio | 0,917834 | 0,917843 | no disponible |
| SI-SDR medio (dB) | 18,8671 | 18,878 | no disponible |

Evaluación aguas abajo con ASR Sherpa 80 ms Nemotron English INT8 sobre LibriSpeech test-other (33 hablantes, 33 clips sin cambios y 33 con ruido añadido a 5 dB, 914 palabras de referencia):

| Metrica | Valor |
|---|---|
| WER tras supresión INT8 (%) | 15,864 |
| WER tras supresión stock (%) | 16,083 |
| WER sin supresión (%) | 12,582 |
| Transcripciones normalizadas idénticas a stock (de 66) | 43 |

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU; el autor lo probó con un solo hilo en Apple M4.
- VRAM: no aplica (no requiere GPU).
- GPU recomendadas: no aplica; no se documenta uso en GPU.
- Cabe en cualquier equipo con CPU: el fichero ONNX ocupa 2,90 MB.
- Despliegue: sherpa-onnx 2.0.4 (API `OnlineSpeechDenoiser`), con Python 3.12, numpy 2.5.5 y soundfile 0.14.0 en el ejemplo oficial.
- Latencia y throughput: mediana del percentil 95 de duración por llamada de 281,45 µs en INT8 (frente a 500,04 µs en stock); 1,64758 s de CPU por minuto de audio en un hilo M4.
- Plataformas no probadas según el autor: Android, otros procesadores, audio a 48 kHz y OBS.

## Comparativa con modelos similares

| Modelo | Tamano | CPU (s/min, 1 hilo M4) | STOI | SI-SDR (dB) | Licencia |
|---|---|---|---|---|---|
| DPDFNet-16k-INT8-sherpa-onnx (este) | 2,90 MB | 1,64758 | 0,917834 | 18,8671 | Apache 2.0 |
| DPDFNet stock de sherpa-onnx | 8,79 MB | 2,75661 | 0,917843 | 18,878 | no disponible en la informacion proporcionada |
| DPDFNet FP32 optimizado | no disponible | 2,06285 | no disponible | no disponible | no disponible en la informacion proporcionada |

No se han proporcionado datos de otros modelos de supresión de ruido comparables (por ejemplo, RNNoise o DeepFilterNet) en la información disponible.

## Limitaciones y advertencias

- El autor advierte que, para dictado en inglés con Nemotron, el audio sin procesar obtuvo el menor WER (12,582 %) frente al audio denoised (15,864 % INT8, 16,083 % stock), incluso en los clips con ruido; la supresión no siempre mejora el ASR aguas abajo.
- Solo se ha probado audio mono a 16 kHz; 48 kHz y otros formatos no están validados.
- Solo se ha probado el flujo CPU en Python sobre macOS; Android, otros procesadores y OBS no están testeados.
- La configuración por defecto de sherpa-onnx no selecciona denoiser: hay que fijar manualmente `config.model.dpdfnet.model`; las apps que fijan su propio fichero o checksum no pueden usar este reemplazo directamente.
- El streaming introduce un retardo inicial de 640 muestras (40 ms) que debe descartarse; además hay que alimentar 640 muestras silenciosas antes de `flush()` para no perder el final de la grabación.
- Las salidas muestran diferencias ligeras respecto al modelo stock (solo 43 de 66 transcripciones normalizadas idénticas).
- Todos los resultados de benchmarks están marcados como no verificados (`verified: false`) por el autor.
- No hay información sobre sesgos, idiomas o comportamiento fuera del dominio de voz humana con ruido de fondo.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/DPDFNet-16k-INT8-sherpa-onnx
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Releases de modelos de speech enhancement de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speech-enhancement-models
- Dataset VoiceBank-DEMAND-16k: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k/tree/4497db342d7312978c45690591fda86117831940
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
