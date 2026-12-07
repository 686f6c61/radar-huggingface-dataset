# OmiKhan/bangla-asr-whisper-medium-live-ct2

## Resumen

Bangla ASR Whisper Medium Live CT2 es un modelo de reconocimiento automático de voz (ASR) especializado en bengalí, desarrollado por OmiKhan. Se trata de una versión destilada del modelo completo `OmiKhan/bangla-asr-whisper-medium`: conserva el codificador completo (las 24 capas) pero reduce el decodificador a solo 4 de sus 24 capas, lo que reduce el cómputo de generación de texto de forma drástica. El modelo se distribuye ya convertido a CTranslate2 para su uso con faster-whisper, con 428 millones de parámetros y 0,86 GB en disco.

El objetivo del modelo es habilitar subtitulado en vivo (live captions) en bengalí con latencia y precisión aceptables. Según la model card, procesa 1 minuto de audio en 1,7 s en una RTX 3060 (frente a 14,9 s del modelo completo, 8,5× más rápido), con un coste de precisión de +1,85 puntos de WER en habla de medios (13,02 % frente a 11,17 %). En modo en vivo alcanza un 17,1 % de WER con una latencia mediana de 1,9 s sobre 22 grabaciones de TV y YouTube.

El modelo está pensado para despliegue en producción con faster-whisper y requiere un bucle de streaming propio para funcionar correctamente en tiempo real, ya que Whisper no está diseñado para audio fragmentado. La licencia es Apache 2.0 y el único idioma soportado es el bengalí (bn).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) destilado: encoder completo de 24 capas, decoder reducido a 4 capas |
| Parametros totales | 428M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (estándar de Whisper); `max_length` recomendado de 880 tokens en faster-whisper |
| Tipos de cuantizacion | float16 (probado); CTranslate2 admite otras cuantizaciones (int8, int8_float16) no documentadas por el autor |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo convertido para faster-whisper) |
| Tamano en disco | 0,86 GB (repo: 0,9 GB) |
| Modelo base | OmiKhan/bangla-asr-whisper-medium |
| Libreria | ctranslate2 / faster-whisper |
| Fecha de publicacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo parte de `OmiKhan/bangla-asr-whisper-medium`, un fine-tuning de Whisper medium sobre bengalí. La destilación reduce el decodificador de 24 a 4 capas manteniendo intacto el codificador, de modo que la mayor parte de la capacidad de "escucha" se conserva y el ahorro computacional se concentra en la generación autoregresiva de tokens, que es el cuello de botella en streaming. El estudiante se entrenó durante 2 épocas y después se convirtió a CTranslate2 para su uso con faster-whisper.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque los resultados se reportan sobre DL Sprint 4.0 (habla de medios: drama, narración, noticias) y FLEURS. Existe una variante hermana entrenada 4 épocas (`bangla-asr-whisper-medium-distil`) con mayor precisión (12,27 % de WER) pero más lenta (3,2 s por minuto de audio); la versión de 2 épocas es la que se validó en subtitulado en vivo y la que se publica para ese fin.

La innovación principal no está en el entrenamiento sino en el pipeline de inferencia: un bucle de streaming que decodifica audio reciente, fija una palabra como final cuando dos decodificaciones consecutivas coinciden en ella y en todas las anteriores, aplica un guardián de repeticiones (frases de 1-4 palabras repetidas 5 o más veces se colapsan a una), recorta el audio tras el último segmento de habla detectado con Silero VAD, omite la redecodificación de restos menores de 1 s y recorta el buffer cuando supera los 15 s.

## Capacidades

- Transcripción de voz a texto en bengalí (bn), tanto en modo offline sobre clips como en modo streaming.
- Decodificación rápida: 1,7 s por minuto de audio en RTX 3060 con float16.
- Subtitulado en vivo con latencia mediana de 1,9 s y WER del 17,1 % en grabaciones de TV y YouTube.
- Gestión de repeticiones y alucinaciones mediante el bucle de streaming del autor (guardián de repeticiones, VAD, corte de silencio).
- Salida sin timestamps (`without_timestamps=True`) en la configuración recomendada.
- No soporta tool calling, agentes, visión, audio de entrada más allá de la transcripción ni capacidades multilingües: está especializado exclusivamente en bengalí.
- No dispone de modo thinking ni de razonamiento multi-paso.

## Casos de uso

- Subtitulado en vivo de televisión y YouTube en bengalí: el modelo y su bucle de streaming están diseñados y validados para este escenario, con 17,1 % de WER y 1,9 s de latencia mediana sobre 22 grabaciones reales, lo que lo hace adecuado para emisiones en directo donde priman la latencia y la estabilidad del texto.
- Transcripción de archivos de audio y vídeo en bengalí: para postproducción o generación de subtítulos offline, el modelo procesa 1 minuto de audio en 1,7 s, de modo que una hora de material se transcribe en aproximadamente 1,7 minutos en una RTX 3060.
- Generación de actas y resúmenes de reuniones en bengalí: la transcripción rápida permite alimentar pipelines posteriores de resumen o búsqueda; el modelo entrega texto plano sin timestamps, suficiente para indexación.
- Accesibilidad para personas con discapacidad auditiva en contenido bengalí: el bajo coste computacional permite desplegar el modelo en servidores modestos y servir subtítulos a múltiples espectadores.
- Moderación y análisis de contenido audiovisual: transcripción masiva de emisiones para clasificación, búsqueda de palabras clave o detección de temas, aprovechando el throughput del modelo destilado.
- Investigación en ASR de bajos recursos: sirve como línea base rápida para experimentos con bengalí, dado que el repo incluye el pipeline de simulación en tiempo real (`pipeline/stream_sim.py`) y el backend web (`web/backend/live.py`).
- Prototipado de asistentes de voz en bengalí: la latencia de 1,9 s y el tamaño de 0,86 GB permiten integrarlo en aplicaciones interactivas sin infraestructura de GPU de gama alta.

## Benchmarks y rendimiento

Resultados de WER (%) con decodificación greedy, un normalizador de texto común para todos los sistemas y evaluación en A100. El cambio es este modelo menos el modelo completo, con intervalo de confianza del 95 % por bootstrap emparejado.

| Conjunto de prueba | Modelo completo | Este modelo | Cambio [IC 95 %] |
|---|---:|---:|---:|
| DL Sprint 4.0 eval (habla de medios: drama, narración, noticias; 4.234 clips, 16,85 h) | 11,17 | 13,02 | +1,85 [+1,48, +2,28] |
| FLEURS test (habla leída de Wikipedia) | no disponible | no disponible | no disponible |

Comparativa de velocidad y precisión entre variantes del mismo autor:

| Modelo | Formato | 1 min de audio (RTX 3060) | WER DL Sprint eval |
|---|---|---:|---:|
| bangla-asr-whisper-medium | estándar | 14,9 s | 11,17 |
| bangla-asr-whisper-medium-ct2 | CTranslate2 | 5,3 s | 11,33 |
| bangla-asr-whisper-medium-distil | 4 capas, 4 épocas | 3,2 s | 12,27 |
| Este modelo | 4 capas, 2 épocas, CTranslate2 | 1,7 s | 13,02 |

En modo en vivo, el modelo alcanza un 17,1 % de WER con una latencia mediana de 1,9 s sobre 22 grabaciones de TV y YouTube, frente al 30,1 % del siguiente mejor modelo abierto de bengalí en vivo. La decodificación por fragmentos con ajustes estándar de Whisper cuesta 7,7 puntos de WER adicionales con fragmentos de 1 s, de ahí la necesidad del bucle de streaming del autor.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 0,86 GB en disco en CTranslate2; en float16 la inferencia requiere aproximadamente 1-2 GB de VRAM, aunque el autor no publica una cifra exacta.
- GPU probada: RTX 3060 (Windows), con CUDA 12 cuBLAS y cuDNN 9.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con al menos 4 GB de VRAM.
- Despliegue: faster-whisper 1.2.1 con ctranslate2 4.9.1 (versiones probadas por el autor). No se documenta soporte para vLLM, TGI ni llama.cpp, dado que el formato es CTranslate2.
- Throughput: 1,7 s por minuto de audio en RTX 3060 (una pista a la vez), equivalente a unas 35 veces más rápido que tiempo real.
- Latencia en vivo: mediana de 1,9 s con fragmentos de 1 s en el bucle de streaming del autor.
- Nota de configuración: `max_length = 880` es necesario para transcripciones largas; valores superiores pueden superar las 448 posiciones de Whisper y provocar fallos. La carga de audio debe hacerse con librosa (16 kHz mono) porque faster-whisper 1.2.1 no abre archivos con PyAV 19.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER (DL Sprint) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bangla-asr-whisper-medium-live-ct2) | 428M (4 capas decoder) | 30 s de audio | 13,02 | Apache 2.0 | Hugging Face, CTranslate2 |
| bangla-asr-whisper-medium (completo) | ~769M (24 capas decoder) | 30 s de audio | 11,17 | Apache 2.0 | Hugging Face |
| bangla-asr-whisper-medium-distil | 428M (4 capas decoder, 4 épocas) | 30 s de audio | 12,27 | Apache 2.0 | Hugging Face |
| Whisper medium original (multilingüe) | 769M | 30 s de audio | no disponible para bengalí | MIT | Hugging Face, OpenAI |

El modelo se posiciona como la opción más rápida de la familia, sacrificando 1,85 puntos de WER frente al completo a cambio de una mejora de 8,5× en velocidad. Frente a modelos genéricos como Whisper medium original, la ventaja es el fine-tuning específico en bengalí y la conversión a CTranslate2, aunque no se publican comparaciones directas de WER con Whisper medium original en este conjunto de evaluación.

## Limitaciones y advertencias

- Solo soporta bengalí (bn); no es multilingüe.
- Pérdida de precisión de +1,85 puntos de WER respecto al modelo completo en habla de medios; en dominios distintos (habla leída, acentos, ruido) el degradado puede ser mayor y no está documentado.
- Whisper no está diseñado para audio en vivo: decodificar fragmentos con ajustes estándar provoca repeticiones y alucinaciones (7,7 puntos de WER adicionales con fragmentos de 1 s). Es imprescindible usar el bucle de streaming del autor o uno equivalente con guardián de repeticiones y VAD.
- La configuración de `max_length` es delicada: por debajo de 880 se truncan transcripciones largas; por encima se puede superar el límite de 448 posiciones de Whisper y provocar fallos.
- Dependencia de versiones concretas: faster-whisper 1.2.1, ctranslate2 4.9.1, CUDA 12 y cuDNN 9; con PyAV 19 la carga de archivos falla y hay que pasar muestras de audio directamente.
- Riesgo de alucinación en silencios o restos de audio cortos; el pipeline del autor lo mitiga omitiendo restos menores de 1 s y aplicando VAD, pero no lo elimina por completo.
- No se documentan sesgos específicos del modelo; al estar entrenado sobre habla de medios bengalíes, puede tener peor rendimiento en dialectos regionales o registros coloquiales no representados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica tal cual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-live-ct2
- Modelo base: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium
- Versión completa en CTranslate2: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-ct2
- Versión destilada de 4 épocas: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-distil
- Demo de subtitulado en vivo: https://asr.omikhan.com
- Repositorio del pipeline en vivo (tag live-v1): https://github.com/omikhan4901/asr/tree/live-v1
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
