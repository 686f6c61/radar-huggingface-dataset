# Scicom-intl/Tiny-Malaysian-STT-Transducer

## Resumen

Tiny Malaysian STT Transducer es un modelo de reconocimiento automático del habla (ASR) desarrollado por Scicom-intl para audio malasio, con soporte para malayo, ingles, mandarin, tamil y el cambio de codigo entre ellos. Emplea una arquitectura Zipformer con cabeza transducer (decoder y joiner sin estado) exportada a ONNX en 8 bits, con 41,7 millones de parametros y apenas 49,8 MB de peso, lo que le permite transcribir a 38 veces el tiempo real en un unico hilo de CPU.

El modelo esta disenado para escenarios de telefonia y audio real con mezcla de idiomas, un caso frecuente en Malasia y Singapur donde el Whisper large-v3 original rinde mal (por ejemplo, 47,2 % de WER en malayo regional frente al 14,3 % de este modelo). Se distribuye en versiones offline (root, `v6`, `v7`, etc.) y versiones de streaming con chunks de 160, 320 y 640 ms, todas compartiendo los mismos pesos exportados de distintas formas.

Es relevante ahora porque demuestra que un modelo de menos de 50 MB puede superar en determinados dominios a modelos de miles de millones de parametros, con licencia Apache 2.0 y despliegue sencillo via sherpa-onnx, tanto en servidores como en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder) + transducer (decoder y joiner sin estado) |
| Parametros totales | 41,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de hasta ~30 s (no es un modelo autoregresivo de contexto) |
| Tipos de cuantizacion | ONNX int8 (todos los ficheros por debajo de 50 MB) |
| Idiomas soportados | ms, en, zh, ta (incluye code-switching entre ellos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |
| Muestreo de entrada | 16 kHz (features de 80 dimensiones; acepta cualquier sampling rate y lo remuestrea) |
| Metodo de decodificacion | greedy_search |
| Version por defecto | v8 (root) con WER 11,6 en el benchmark malasio |
| Tamano del repositorio | 1,4 GB (incluye todas las versiones y variantes de streaming) |

## Arquitectura y entrenamiento

El modelo combina un encoder Zipformer (una variante eficiente de Conformer con atencion y convolucion en bloques jerarquicos) con una cabeza transducer formada por decoder y joiner sin estado. Esta eleccion reduce el coste computacional y permite decodificacion en streaming con look-ahead configurable. Se exporta a ONNX int8 para ejecutarse con sherpa-onnx en CPU.

El entrenamiento parte de transcripciones generadas por un Whisper large-v3 afinado y por anotadores humanos, con aumento de datos de telefonia (linea telefonica). Los pesos de la version por defecto (v8) son una media ponderada: 35 % de `v6`, 45 % de 6 ejecuciones que entrenaron `v6` 2.000 horas adicionales con YouTube malasio y singapurense (podcasts y charlas, 1.510 h; videos de programacion, 655 h, con captions automaticos de YouTube filtrados por acuerdo con `v6`, mas 759 h de videos con subtitulos en ingles de los propios autores) y 20 % de 21 ejecuciones de `v7`, entrenadas desde `v6` con hablantes malasios sinteticos dictando codigo (14 h) y charlas de programacion en ingles (206 h con transcripciones de Whisper large-v3). Las versiones de streaming son los mismos pesos exportados para tres tamanos de chunk (160, 320 y 640 ms).

## Capacidades

- Reconocimiento automatico del habla en malayo, ingles, mandarin y tamil, con soporte explicito de code-switching entre ellos.
- Transcripcion de clips completos (offline) y de audio en directo (streaming) mediante sherpa-onnx.
- Salida con mayusculas y puntuacion.
- Modo streaming con tres granularidades de chunk (160 ms, 320 ms y 640 ms) y latencia de palabra anunciada de ~0,33 s, ~0,41 s y ~0,62 s respectivamente.
- Acepta cualquier sampling rate de entrada y lo remuestrea a 16 kHz.
- Pensado para audio de telefonia y conversaciones reales, con aumento de datos de linea telefonica.
- Sin capacidades de vision, audio generativo ni tool calling (es un modelo ASR puro).

## Casos de uso

- Transcripcion de llamadas de centro de contacto: el modelo esta entrenado con aumento de telefonia y obtiene 24,3 % de WER en un conjunto de llamadas de call-centre retenido, frente al 46,6 % de Whisper large-v3. Se integraria en un pipeline que trocea las llamadas con VAD y decodifica cada turno.
- Subtitulado en directo de reuniones multilingues en Malasia o Singapur: la variante de streaming con chunks de 320 o 640 ms permite emitir palabras con 0,4-0,6 s de latencia y manejar el cambio de codigo malayo-ingles sin cambiar de modelo.
- Asistentes de voz en el borde (edge) o en dispositivos embebidos: con 49,8 MB en int8 y 38x tiempo real en un hilo de CPU, puede ejecutarse en Raspberry Pi o moviles sin GPU.
- Transcripcion de contenido de YouTube malasio (podcasts, charlas, videos de programacion): el modelo se entreno especificamente con este tipo de audio y obtiene 14,9 % de WER en conversacion cotidiana y 12,9 % en videos de programacion malasios retenidos.
- Atencion al cliente en malayo regional y mandarin malasio: el modelo retenido en malayo regional da 14,3 % de WER (Whisper large-v3 da 47,2 %) y en mandarin malasio 19,3 % de CER (Whisper large-v3 da 70,2 %), lo que lo hace apto para transcripcion de soporte local.
- Indexacion y busqueda de audio de archivo: transcripcion offline de clips de hasta 30 s con VAD para segmentar, generando transcripciones indexables para busqueda textual en grabaciones historicas.
- Generacion de subtitulos para contenido educativo en tamil o ingles singapurense: con 8,4 % de WER en Common Voice 22 Tamil y 15,4 % en conversaciones en ingles de Singapur (IMDA), cubre nichos donde los modelos grandes genericos rinden peor.

## Benchmarks y rendimiento

Tasa de error (%), menor es mejor, cuantizacion int8, decodificacion greedy.

| Conjunto de prueba | Este modelo (v8) | Streaming 640 ms | Streaming 320 ms | Streaming 160 ms | Whisper large-v3 | Teacher |
|---|---:|---:|---:|---:|---:|---:|
| Benchmark malasio | 11,6 | 14,8 | 16,3 | 19,6 | 11,9 | 12,1 |
| FLEURS malayo | 11,8 | 14,6 | 16,8 | 19,8 | 9,7 | 11,8 |
| FLEURS ingles | 18,7 | 23,3 | 25,8 | 31,0 | 6,4 | 6,5 |
| FLEURS mandarin (CER) | 17,6 | 19,8 | 21,2 | 24,5 | 6,8 | 8,3 |
| FLEURS tamil | 16,6 | 19,1 | 20,2 | 23,3 | 26,4 | 27,6 |
| Common Voice 22 tamil | 8,4 | 10,4 | 11,5 | 14,4 | 25,1 | 26,1 |
| Malayo regional, retenido | 14,3 | 16,4 | 17,4 | 20,1 | 47,2 | 49,7 |
| Mandarin malasio (CER), retenido | 19,3 | 24,7 | 26,1 | 29,7 | 70,2 | 22,6 |
| Llamadas de call-centre, retenido | 24,3 | 26,6 | 28,0 | 30,7 | 46,6 | - |
| Llamadas sinteticas, retenido | 10,2 | 12,7 | 13,3 | 15,0 | - | - |
| Conversaciones en ingles de Singapur (IMDA) | 15,4 | 18,6 | 19,8 | 23,0 | - | - |
| Conversacion cotidiana YouTube malasio, retenido | 14,9 | 17,6 | 19,1 | 22,1 | - | - |
| Charlas de programacion en ingles, retenido | 13,7 | 17,8 | 19,9 | 23,5 | - | - |
| Videos de programacion YouTube malasio, retenido | 12,9 | 17,4 | 19,0 | 22,4 | - | - |

Nota del autor: el benchmark malasio usa 557 de los 820 clips de Revolab ASR-Benchmark-Public; el 28 de diciembre de 2026 se detectaron 218 grabaciones de ese benchmark en el audio de entrenamiento (la mayoria de FLEURS y Common Voice) y 45 adicionales. El modelo supera a Whisper large-v3 en los conjuntos locales (malayo regional, mandarin malasio, tamil, call-centre), pero queda por detras en FLEURS ingles (18,7 vs 6,4) y FLEURS mandarin (17,6 vs 6,8).

## Requisitos de hardware

- VRAM estimada: no necesita GPU; 49,8 MB en int8 y 41,7 M de parametros. En CPU un hilo es suficiente para 38x tiempo real.
- GPU recomendadas: no requiere GPU. Si se despliega en GPU, cualquier RTX o A100/H100 sirve, pero el modelo esta optimizado para CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso sin GPU dedicada) y en dispositivos embebidos.
- Opciones de despliegue: sherpa-onnx (OfflineRecognizer y OnlineRecognizer), con pip install sherpa-onnx soundfile huggingface_hub. No se mencionan vLLM, llama.cpp ni TGI (no aplican, es un modelo ONNX de ASR).
- Latencia y throughput: 38x tiempo real en un hilo de CPU; en streaming, latencia de palabra de ~0,33 s (160 ms), ~0,41 s (320 ms) y ~0,62 s (640 ms). Requiere flush de 0,66 s al final del stream.

## Comparativa con modelos similares

| Aspecto | Tiny Malaysian STT Transducer (v8) | Whisper large-v3 | Tiny-Malaysian-STT-CTC (del mismo autor) |
|---|---|---|---|
| Parametros | 41,7 M | ~1.550 M (large-v3) | no disponible (menor y mas rapido que el Transducer) |
| Peso en int8/ONNX | 49,8 MB | no disponible (formato original no ONNX) | no disponible |
| Idiomas | ms, en, zh, ta con code-switching | 99 idiomas, sin especializacion malasia | ms, en, zh, ta |
| Contexto / clip max | ~30 s por clip (offline) | 30 s por ventana | no disponible |
| Licencia | Apache 2.0 | MIT / Apache 2.0 segun version | Apache 2.0 (mismo autor) |
| Modo streaming | Si (160/320/640 ms) | No (no es streaming nativo) | No disponible |
| WER benchmark malasio | 11,6 | 11,9 | no disponible |
| WER malayo regional | 14,3 | 47,2 | no disponible |
| CER mandarin malasio | 19,3 | 70,2 | no disponible |

No se han proporcionado datos comparativos con otros modelos malasios especificos (por ejemplo, variantes de Whisper afinadas o modelos de Speechmatics/Microsoft). El propio autor referencia su version CTC como alternativa mas rapida pero con peor precision (no se dan cifras).

## Limitaciones y advertencias

- Riesgo de alucinacion en audio ruidoso o fuera de dominio: es un modelo transducer con decodificacion greedy y no tiene mecanismo de rechazo.
- El modelo esta especializado en malasio y Singapur; en FLEURS ingles queda muy por detras de Whisper large-v3 (18,7 vs 6,4) y en mandarin tambien (17,6 vs 6,8). No usarlo como ASR generico multilingue.
- La salida no es en tiempo real perfecta: los modos de streaming tienen latencia de 0,33 a 0,62 s y requieren flush de 0,66 s al final del stream, lo que puede perder las ultimas silabas si no se gestiona.
- Limite de ~30 s por clip en modo offline: audio mas largo debe segmentarse con VAD.
- Posible contaminacion de entrenamiento: el propio autor ha detectado 218 grabaciones del benchmark malasio (y 45 mas) dentro del audio de entrenamiento, lo que sesga las cifras de ese conjunto. Los numeros del benchmark malasio deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset Revolab ASR-Benchmark-Public y de las fuentes de audio de entrenamiento (YouTube, Common Voice) para cumplir sus terminos.
- Sin soporte de tool calling ni otras capacidades fuera del ASR; no sirve para tareas de razonamiento o generacion.
- El modelo ha sido actualizado el 28 de diciembre de 2026 (v8) y podria seguir recibiendo cambios; las versiones anteriores (`v2`-`v7`) tienen WER ligeramente peor (11,9-12,7).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-Transducer
- Version CTC del mismo autor: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-CTC
- Dataset del benchmark malasio: https://huggingface.co/datasets/Revolab/ASR-Benchmark-Public
- Imagen de error vs tamano: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-Transducer/resolve/main/figures/size.png
- Libreria sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
