# Scicom-intl/Tiny-Malaysian-STT-CTC

## Resumen

Tiny Malaysian STT CTC es un modelo de reconocimiento automático del habla (ASR) desarrollado por Scicom-intl, especializado en voz malasia y en el cambio de código entre malayo, inglés, mandarín y tamil. Se distribuye como un encoder Zipformer con cabeza CTC exportado a ONNX de 8 bits, con 36,8 millones de parámetros y un tamaño de 42,1 MB, lo que permite inferencia en un solo hilo de CPU a unas 50 veces el tiempo real. El modelo está diseñado para transcripción de clips completos y para audio en vivo mediante la librería sherpa-onnx.

El modelo resuelve un nicho concreto: la transcripción de conversaciones telefónicas y audio real en el contexto malasio y de Singapur, donde los hablantes alternan entre cuatro idiomas dentro de una misma frase. Frente a Whisper large-v3, que es mucho más grande y preciso en inglés estándar, este modelo obtiene mejores resultados en tamil, malayo regional y mandarín malasio, a costa de un peor rendimiento en inglés FLEURS. Es relevante por su huella mínima y su capacidad de ejecutarse en entornos con recursos muy limitados, como centralitas telefónicas o dispositivos embebidos.

La versión por defecto (v6) logra un WER del 14,0 % en el benchmark malasio público de Revolab, y existen variantes de streaming con chunks de 160, 320 y 640 ms, además de versiones v7, v5, v3 y v2 con distintos compromisos entre precisión y dominio. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder) con cabeza CTC |
| Parametros totales | 36,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de hasta ~30 s por inferencia; streaming con chunks de 160/320/640 ms |
| Tipos de cuantizacion | ONNX int8 (8 bits); todos los ficheros por debajo de 50 MB |
| Idiomas soportados | malayo (ms), inglés (en), mandarín (zh), tamil (ta), con cambio de código entre ellos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8), tokens.txt; distribuido vía sherpa-onnx |

## Arquitectura y entrenamiento

El modelo emplea un encoder Zipformer, una variante eficiente de transformer con atención y convoluciones jerárquicas, seguido de una cabeza CTC para decodificación greedy. Se exporta a ONNX en precisión de 8 bits, lo que reduce el peso a 42,1 MB. No emplea un decodificador autorregresivo ni un módulo transducer en esta variante (existe una versión Transducer con el mismo encoder y mayor precisión). La entrada es audio a 16 kHz con 80 dimensiones de features, y la salida incluye mayúsculas y puntuación.

El entrenamiento parte de cero sobre transcripciones generadas por un Whisper large-v3 ajustado y por anotadores humanos, con aumento de datos de línea telefónica. La versión v5 se entrenó con datos que incluyen el National Speech Corpus de IMDA (1.741 h de inglés de Singapur con transcripciones humanas), 360 h de YouTube en malayo y mandarín, 9 h de llamadas sintéticas con cambio de código para pagos, y tres conjuntos de Mozilla Common Voice (9 h en total: malayo leído, inglés con acento malasio y malayo espontáneo), con mayor peso de tamil y audio de centro de llamadas. La v6 es el resultado de promediar v5 al 80:20 con la media de dos ejecuciones adicionales, cada una entrenada más horas sobre sus propios datos con audio nuevo mezclado. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en malayo, inglés, mandarín y tamil, incluyendo cambio de código intra-frase.
- Salida con mayúsculas y puntuación.
- Modo offline para clips completos de hasta ~30 s.
- Modo streaming en vivo con tres tamaños de chunk (160, 320 y 640 ms), con latencias de palabra de aproximadamente 0,30 s, 0,42 s y 0,63 s respectivamente.
- Robustez ante códecs telefónicos (G.711 mu-law a 8 kHz), con degradación mínima en el benchmark (14,0 → 14,3 WER).
- Inferencia en un solo hilo de CPU a ~50x tiempo real.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni thinking mode.

## Casos de uso

- Transcripción de llamadas de centro de contacto: el modelo está entrenado específicamente con audio de call-centre y códecs telefónicos, y su WER del 26,5 % en llamadas retenidas lo hace adecuado para generar transcripciones de atención al cliente en Malasia y Singapur sin depender de GPUs.
- Subtitulado en vivo de reuniones multilingües: con la variante streaming de 320 ms se pueden emitir palabras con ~0,42 s de retardo, suficiente para subtítulos en tiempo real en entornos con hablantes que alternan malayo e inglés.
- Asistentes de voz embebidos: al ocupar 42,1 MB y ejecutarse en un hilo de CPU, puede integrarse en dispositivos de bajo consumo o centralitas PBX para comandos de voz y dictado.
- Análisis de conformidad y calidad en telecomunicaciones: transcripción por lotes de grabaciones de llamadas para auditoría, búsqueda de palabras clave y detección de incidencias, aprovechando el rendimiento de 50x tiempo real.
- Transcripción de contenido audiovisual malasio: vídeos de YouTube en malayo, mandarín o tamil, con la variante v7 que mejora en términos de programación y nombres de ficheros.
- Accesibilidad para hablantes de tamil y malayo regional: el modelo supera ampliamente a Whisper large-v3 en tamil (12,1 % vs 25,1 % en Common Voice 22) y en malayo regional retenido (20,7 % vs 47,2 %), lo que lo hace útil para servicios públicos multilingües.
- Dictado en entornos sanitarios o administrativos con jerga local: la variante v7, orientada a términos técnicos y nombres de ficheros, puede emplearse para transcribir notas dictadas con mezcla de inglés y malayo.

## Benchmarks y rendimiento

Tasa de error (%) con cuantización de 8 bits y decodificación greedy. Menor es mejor.

| Conjunto de prueba | Este modelo | Streaming 640 ms | Streaming 320 ms | Streaming 160 ms | Whisper large-v3 | Teacher |
|---|---:|---:|---:|---:|---:|---:|
| Benchmark malasio | 14,0 | 17,3 | 19,7 | 24,4 | 10,0 | 10,7 |
| FLEURS Malay | 16,2 | 20,5 | 23,8 | 29,6 | 9,7 | 11,8 |
| FLEURS English | 26,3 | 32,0 | 35,5 | 42,5 | 6,4 | 6,5 |
| FLEURS Mandarin (CER) | 18,8 | 21,0 | 22,6 | 25,6 | 7,0 | 8,5 |
| FLEURS Tamil | 20,5 | 23,4 | 25,4 | 30,0 | 26,4 | 27,6 |
| Common Voice 22 Tamil | 12,1 | 14,8 | 16,6 | 21,0 | 25,1 | 26,1 |
| Malayo regional, retenido | 20,7 | 24,0 | 26,3 | 30,9 | 47,2 | 49,7 |
| Mandarín malasio (CER), retenido | 19,4 | 24,1 | 26,2 | 28,7 | 70,2 | 22,6 |
| Llamadas de centro de contacto, retenidas | 26,5 | 29,2 | 30,2 | 33,8 | 46,6 | no disponible |
| Llamadas sintéticas, retenidas | 13,4 | 16,2 | 17,9 | 22,9 | 23,3 | 5,4 |
| Conversaciones en inglés de Singapur (IMDA), retenidas | 20,5 | 24,9 | 26,5 | 31,0 | no disponible | no disponible |

Rendimiento a través de códecs telefónicos:

| Condición | Este modelo | Whisper large-v3 | Teacher |
|---|---:|---:|---:|
| Tal como se almacena | 14,0 | 10,0 | 10,7 |
| G.711 mu-law, 8 kHz | 14,3 | 10,9 | no disponible |

La diferencia de este modelo frente a Whisper large-v3 en el benchmark malasio es de +4,0 puntos (intervalo de confianza del 95 %: +2,9 a +5,1).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 42,1 MB de pesos en int8 y huella de memoria muy reducida (inferencia en CPU).
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; también en Raspberry Pi y similares.
- Opciones de despliegue: sherpa-onnx (OfflineRecognizer para clips, OnlineRecognizer para streaming), con soporte para Python, C++, C#, Java, Kotlin, Swift, Go y Node.js a través de los bindings de sherpa-onnx.
- Latencia y throughput: ~50x tiempo real en un solo hilo de CPU; latencia de palabra de ~0,30 s (160 ms), ~0,42 s (320 ms) y ~0,63 s (640 ms) en modo streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | WER benchmark malasio | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Tiny Malaysian STT CTC (este) | 36,8 M | ~30 s offline; 160–640 ms streaming | 14,0 | Apache 2.0 | Hugging Face, sherpa-onnx |
| Whisper large-v3 | ~1.550 M | 30 s | 10,0 | MIT (pesos abiertos) | Hugging Face, múltiples runtimes |
| Tiny Malaysian STT Transducer | mismo encoder | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Teacher (Whisper large-v3 ajustado) | ~1.550 M | 30 s | 10,7 | no disponible | no disponible |

El modelo sacrifica precisión en inglés estándar (26,3 vs 6,4 en FLEURS English) a cambio de una huella 40 veces menor y un mejor rendimiento en tamil, malayo regional y mandarín malasio. Frente a Whisper large-v3, la diferencia global en el benchmark malasio es de 4 puntos de WER, pero la ventaja en latencia, coste y despliegue en CPU es sustancial.

## Limitaciones y advertencias

- El WER en inglés FLEURS es del 26,3 %, muy superior al de Whisper large-v3 (6,4 %); no es adecuado para transcripción de inglés estándar sin acento malasio.
- El modelo está especializado en el contexto malasio y de Singapur; su rendimiento fuera de ese dominio geográfico y lingüístico no está documentado y probablemente sea deficiente.
- Procesa un clip cada vez, de hasta ~30 s; para audio más largo es necesario segmentar con un detector de actividad de voz (VAD).
- Riesgo de alucinación en segmentos con ruido, silencio o audio musical; la decodificación CTC greedy no incorpora un modelo de lenguaje externo que corrija salidas improbables.
- El rendimiento en llamadas reales de centro de contacto es del 26,5 % de WER, aceptable para búsqueda y analítica pero insuficiente para transcripción literal de alta fidelidad.
- La variante v7 mejora en términos de programación pero empeora ligeramente en algunos conjuntos a través de códecs telefónicos; la elección de versión debe validarse con datos propios.
- No dispone de marcas de tiempo por palabra ni diarización de hablantes.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-CTC
- Versión Transducer: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-Transducer
- Dataset de benchmark malasio: https://huggingface.co/datasets/Revolab/ASR-Benchmark-Public
- Librería sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- IMDA National Speech Corpus: https://www.imda.gov.sg/
