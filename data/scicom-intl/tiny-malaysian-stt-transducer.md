# Scicom-intl/Tiny-Malaysian-STT-Transducer

## Resumen

Tiny Malaysian STT Transducer es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Scicom-intl, especializado en voz malasia con conmutacion de codigo entre malayo, ingles, mandarin y tamil. Se distribuye como un modelo transducer con encoder Zipformer de tan solo 41,7 millones de parametros, empaquetado en ONNX de 8 bits con un peso total de 49,8 MB y un rendimiento de aproximadamente 39 veces tiempo real sobre un unico hilo de CPU. Esta orientado a entornos de telefonia y centros de llamadas, donde el hardware es limitado y el audio llega por codecs de telefonia.

El modelo resuelve el problema de transcribir conversaciones multilingues reales en Malasia, un escenario en el que los hablantes alternan entre malayo, ingles, mandarin y tamil dentro de la misma frase. Frente a alternativas mucho mas grandes como Whisper large-v3, ofrece una huella minima y latencia baja, lo que permite desplegarlo en CPU sin GPU. La version por defecto (v6) alcanza un 9,6 % de WER en el benchmark malasio publico de Revolab, ligeramente por debajo del 10,0 % de Whisper large-v3 en ese mismo conjunto.

La familia incluye variantes para audio completo y para audio en vivo con tres tamanos de fragmento (160, 320 y 640 ms), todas derivadas de los mismos pesos. Se entreno desde cero sobre transcripciones generadas por un Whisper large-v3 afinado y por anotadores humanos, con aumento de datos de linea telefonica. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer encoder con cabeza transducer (decoder stateless y joiner) |
| Parametros totales | 41,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de hasta ~30 s; streaming por fragmentos de 160/320/640 ms) |
| Tipos de cuantizacion | ONNX int8 (8 bits); todos los ficheros por debajo de 50 MB |
| Idiomas soportados | malayo (ms), ingles (en), mandarin (zh), tamil (ta), con conmutacion de codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo emplea un encoder Zipformer, una variante eficiente de transformer convolucional disenada para ASR, combinado con una cabeza transducer formada por un decoder stateless y un joiner. Se exporta a ONNX en 8 bits, lo que reduce el peso a menos de 50 MB por fichero y permite inferencia en un solo hilo de CPU. La misma arquitectura se ofrece en version CTC con el mismo encoder (Tiny-Malaysian-STT-CTC), mas pequena y rapida.

El entrenamiento partio de cero sobre transcripciones generadas por un Whisper large-v3 afinado y por transcripciones humanas, con aumento de datos de linea telefonica. La version v5 se obtuvo promediando en proporcion 80:20 el modelo base con la media de dos ejecuciones adicionales, cada una entrenada una hora mas sobre sus propios datos con audio nuevo mezclado: llamadas y conversaciones en ingles de Singapur del National Speech Corpus de IMDA (1.741 h con transcripciones humanas), YouTube en malayo y mandarin (360 h), llamadas de pago sinteticas con conmutacion de codigo (9 h) y tres conjuntos de Mozilla Common Voice (malayo leido, ingles con acento malasio y malayo espontaneo, 9 h), con mayor peso de tamil y audio de centro de llamadas. El modelo y las variantes de streaming comparten los mismos pesos.

## Capacidades

- Transcripcion de voz a texto para audio completo (offline) y audio en vivo (streaming) mediante sherpa-onnx.
- Reconocimiento multilingue con conmutacion de codigo entre malayo, ingles, mandarin y tamil.
- Salida con mayusculas y puntuacion.
- Procesamiento de audio de cualquier frecuencia de muestreo en modo offline; en streaming se usa 16 kHz con fragmentos configurables.
- Acepta clips de hasta unos 30 s en modo offline; para audio mas largo se recomienda segmentar con un VAD.
- Tres variantes de streaming con fragmentos de 160, 320 y 640 ms, con latencias de palabra de aproximadamente 0,33 s, 0,42 s y 0,63 s respectivamente.
- Version v7 orientada a terminos de programacion (codigo, herramientas, nombres de fichero).
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion de llamadas de centro de contacto: el modelo esta entrenado con audio de telefonia y llamadas reales, por lo que transcribe conversaciones de atencion al cliente con mezcla de malayo e ingles de forma directa en CPU.
- Subtitulado en vivo de reuniones o soporte telefonico: las variantes de streaming de 160/320/640 ms permiten generar texto con latencias de 0,33 a 0,63 s por palabra, adecuadas para subtitulos casi en tiempo real.
- Analitica de conversaciones: al ejecutarse a 39 veces tiempo real en un solo hilo, permite procesar grandes volumenes de grabaciones en servidores sin GPU para extraer transcripciones y alimentar analisis posteriores.
- Asistentes de voz en dispositivos con recursos limitados: con 49,8 MB en 8 bits cabe en entornos embebidos o de borde donde no hay GPU disponible.
- Cumplimiento y auditoria en banca o telecomunicaciones: la cobertura de malayo, mandarin, tamil e ingles con conmutacion de codigo encaja con la diversidad linguistica de Malasia y Singapur.
- Transcripcion de contenido en redes: la version v7, mas precisa con terminos de programacion y nombres de fichero, sirve para transcribir tutoriales tecnicos o material de desarrollo.
- Procesamiento por lotes de audio telefonico: combinado con un VAD para segmentar turnos, permite transcribir llamadas largas dividiendolas en clips de hasta 30 s.

## Benchmarks y rendimiento

Tasa de error (%), menor es mejor, 8 bits, decodificacion greedy.

| Conjunto de prueba | Este modelo (v6) | Streaming 640 ms | Streaming 320 ms | Streaming 160 ms | Whisper large-v3 | Teacher |
|---|---:|---:|---:|---:|---:|---:|
| Benchmark malasio | 9,6 | 12,3 | 13,8 | 17,2 | 10,0 | 10,7 |
| FLEURS malayo | 11,9 | 15,0 | 17,1 | 20,7 | 9,7 | 11,8 |
| FLEURS ingles | 18,7 | 23,0 | 26,0 | 32,1 | 6,4 | 6,5 |
| FLEURS mandarin (CER) | 17,7 | 20,0 | 21,6 | 25,5 | 7,0 | 8,5 |
| FLEURS tamil | 16,5 | 18,8 | 20,3 | 23,5 | 26,4 | 27,6 |
| Common Voice 22 tamil | 8,3 | 10,2 | 11,3 | 14,3 | 25,1 | 26,1 |
| Malayo regional, held out | 17,3 | 20,0 | 21,8 | 24,9 | 47,2 | 49,7 |
| Mandarin malasio (CER), held out | 19,8 | 24,5 | 25,7 | 29,8 | 70,2 | 22,6 |
| Llamadas de centro de llamadas, held out | 24,3 | 27,2 | 28,1 | 31,2 | 46,6 | no disponible |
| Llamadas sinteticas, held out | 9,8 | 12,3 | 12,7 | 15,4 | 23,3 | 5,4 |
| Conversaciones en ingles de Singapur (IMDA), held out | 18,2 | 23,5 | 24,4 | 28,8 | no disponible | no disponible |

La diferencia de este modelo frente a Whisper large-v3 en el benchmark malasio es de -0,4 puntos (intervalo de confianza del 95 %: -1,4 a +0,6). El "teacher" es el Whisper large-v3 afinado que genero la mayoria de las transcripciones de entrenamiento. Parte del mandarin malasio de Whisper large-v3 sale en caracteres tradicionales, que cuentan como errores. Los conjuntos held out son filas de prueba de datos propios no publicos; el conjunto de llamadas agrupa 187 clips.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo corre en CPU (49,8 MB en 8 bits).
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX puede acelerar la inferencia, aunque no se especifican modelos concretos.
- Cabe en cualquier GPU de consumo y en entornos sin GPU; pensado para CPU con un solo hilo.
- Opciones de despliegue: sherpa-onnx (libreria oficial del modelo, con OfflineRecognizer y OnlineRecognizer). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Rendimiento: aproximadamente 39 veces tiempo real en un solo hilo de CPU; latencia de palabra de 0,33 s (160 ms), 0,42 s (320 ms) y 0,63 s (640 ms) en streaming. No se detalla throughput maximo por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER benchmark malasio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Malaysian STT Transducer (este) | 41,7 M | clips ~30 s; streaming por fragmentos | 9,6 | Apache 2.0 | Hugging Face, sherpa-onnx |
| Tiny Malaysian STT CTC (mismo autor) | no disponible (menor que el transducer) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper large-v3 | no disponible en la informacion | no disponible | 10,0 | no disponible en la informacion | no disponible en la informacion |
| Teacher (Whisper large-v3 afinado) | no disponible en la informacion | no disponible | 10,7 | no disponible en la informacion | no disponible en la informacion |

En FLEURS ingles, Whisper large-v3 obtiene 6,4 frente a 18,7 de este modelo, y en FLEURS mandarin 7,0 frente a 17,7; en cambio, en tamil y en datos malasios held out el modelo pequeno supera ampliamente a Whisper large-v3 (por ejemplo, 17,3 frente a 47,2 en malayo regional y 19,8 frente a 70,2 en mandarin malasio). No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en ingles y mandarin estandar (FLEURS) es notablemente peor que el de Whisper large-v3; el modelo esta optimizado para variedades malasias y audio telefonico.
- El WER en llamadas reales de centro de llamadas held out es del 24,3 %, el mas alto de la tabla; conviene validar en el dominio concreto antes de produccion.
- En modo offline acepta clips de hasta unos 30 s; el audio mas largo debe segmentarse con un VAD.
- Las variantes de streaming pierden precision frente a la version offline (de 9,6 a 12,3-17,2 en el benchmark malasio segun el tamano de fragmento).
- La version v7 mejora en terminos de programacion pero empeora ligeramente en algunos conjuntos a traves de codecs telefonicos respecto a v6.
- Parte de las transcripciones de entrenamiento proceden de un modelo (Whisper large-v3 afinado), lo que puede propagar sus sesgos y errores.
- No se detallan sesgos especificos ni tasas de alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales ni condiciones de atribucion mas alla de las de la propia licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-Transducer
- Version CTC: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-CTC
- Dataset de benchmark malasio (Revolab): https://huggingface.co/datasets/Revolab/ASR-Benchmark-Public
- Figura de error frente a tamano: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-Transducer/resolve/main/figures/size.png
