# UniVerseAI/UniVerse-Svara-1

## Resumen

UniVerse Svara-1 es un modelo de reconocimiento automatico del habla (ASR) en ingles de 65 millones de parametros, desarrollado por UniVerse (autor: Satyam Singh) y publicado bajo licencia Apache 2.0. Se distribuye en dos variantes ONNX cuantizadas, de 46 MB (4 bits) y 71 MB (8 bits), y deriva del modelo base SpeedASR-v1-65M. Su proposito es transcribir voz a texto en ingles con puntuacion, mayusculas reales y digitos formateados en una sola pasada, sin modelos auxiliares de puntuacion o capitalizacion.

La relevancia del modelo radica en su despliegue: esta disenado para ejecutarse en el propio dispositivo, incluido un navegador mediante WebAssembly con sherpa-onnx y ONNX Runtime, sin servidor ni subida de audio. Con 16 kHz mono como entrada y segmentacion por VAD de Silero, procesa 10 segundos de audio en aproximadamente 0,2 segundos en una CPU de escritorio (unas 50 veces tiempo real). En las siete pruebas publicas en ingles del Open ASR Leaderboard declara un WER medio de 6,49 % en la variante de 71 MB y de 6,83 % en la de 46 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (encoder-decoder-joiner) |
| Parametros totales | 65 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada troceado en segmentos de 30 s) |
| Tipos de cuantizacion | ONNX int8 en dos variantes: 4 bits (46 MB) y 8 bits (71 MB); fp32 original de ~260 MB |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx; WASM en navegador) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer transducer, compuesta por encoder, decoder y joiner, con decodificacion por busqueda de haz modificada (maximo 4 rutas activas) sobre tokens BPE. La entrada es audio mono a 16 kHz y los audios largos se trocean en segmentos de 30 s; en modo microfono en directo se utiliza VAD de Silero para la segmentacion. La salida es texto en ingles con puntuacion, mayusculas reales y digitos formateados, generada directamente por el modelo sin etapas separadas.

La cuantizacion es la clave del tamano: cada peso se almacena como entero de baja precision con una escala por canal, reduciendo los 65 millones de parametros de unos 260 MB en fp32 a 46-71 MB de descarga. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el modelo deriva de SpeedASR-v1-65M y su ambito es exclusivamente ingles.

## Capacidades

- Transcripcion de voz a texto en ingles con puntuacion y mayusculas reales incluidas en la salida.
- Formateo de digitos y numeros en la transcripcion sin postprocesado externo.
- Segmentacion automatica de audio en directo mediante VAD de Silero.
- Procesamiento de audio largo mediante troceado en segmentos de 30 s.
- Ejecucion local en CPU y en navegador via WebAssembly, sin conexion tras la primera descarga.
- Decodificacion por busqueda de haz modificada con tokens BPE.
- Ambito limitado a un solo idioma (ingles); no dispone de capacidades multimodales, tool calling ni razonamiento multi-paso, al tratarse de un modelo ASR puro.

## Casos de uso

- Dictado en navegador: integrado via WebAssembly en una aplicacion web, el modelo transcribe localmente tras la primera descarga, de modo que el audio no sale del dispositivo del usuario.
- Subtitulos en directo y accesibilidad: con escucha continua y segmentacion por VAD de Silero, genera transcripciones segmentadas por frases en tiempo real para personas con discapacidad auditiva.
- Notas de reuniones y clases: transcribe grabaciones localmente en un portatil con CPU, evitando enviar audio confidencial a servicios en la nube.
- Comandos de voz y asistentes locales: las variantes de 46-71 MB caben en moviles y dispositivos embebidos, lo que permite reconocimiento de comandos sin conectividad.
- Aplicaciones sensibles a la privacidad (sanidad, legal, defensa): el procesamiento 100 % en dispositivo elimina el riesgo de filtracion de audio a terceros.
- Despliegues con ancho de banda limitado: la variante de 46 MB reduce costes de distribucion en entornos moviles o de red deficiente, a cambio de 0,34 puntos de WER.
- Transcripcion por lotes en servidores modestos: con ~50x tiempo real en CPU de escritorio y poca memoria pico (~191-199 MB), es adecuado para procesar colas de audio sin GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). Media sobre las siete pruebas publicas en ingles del Open ASR Leaderboard:

| Metrica | Variante 71 MB (8 bits) | Variante 46 MB (4 bits) |
|---|---|---|
| Mean WER | 6,49 % | 6,83 % |
| Precision reportada | 93,5 % | 93,2 % |

No se han publicado resultados de otros benchmarks (por ejemplo, por conjunto de datos individual) en la informacion disponible.

## Requisitos de hardware

- Memoria pico declarada: ~191 MB para la variante de 46 MB y ~199 MB para la de 71 MB, en CPU.
- No requiere GPU: disenado para ejecucion en CPU de escritorio, moviles y navegador (WASM).
- GPU recomendadas: no disponible (el modelo no esta orientado a GPU).
- Capacidad en GPU de consumo: irrelevante, dado que funciona integramente en CPU; la memoria de trabajo (~200 MB) queda muy por debajo de cualquier GPU consumer.
- Opciones de despliegue: sherpa-onnx con ONNX Runtime (CPU nativa y WebAssembly en navegador).
- Latencia y throughput: ~0,2 s para 10 s de audio en CPU de escritorio, aproximadamente 50x tiempo real.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con modelos alternativos de la misma categoria; no hay datos de parametros, contexto, rendimiento ni licencia de otros modelos ASR comparables en la documentacion facilitada.

## Limitaciones y advertencias

- Ambito exclusivamente ingles: no transcribe otros idiomas.
- El modelo esta especializado en ASR puro: no genera texto libre, no razona ni dispone de tool calling.
- Los WER declarados (6,49 % y 6,83 %) proceden del autor y figuran como no verificados en el model-index.
- Como todo modelo ASR, puede producir transcripciones erroneas ante acentos marcados, ruido de fondo, jerga o nombres propios; no se detallan sesgos especificos en la informacion disponible.
- Audio de entrada limitado a 16 kHz mono; los audios largos se trocean cada 30 s, lo que puede afectar a la coherencia del texto en los cortes.
- No se publica informacion sobre datos de entrenamiento, lo que impide auditar origen, sesgos o posibles derechos de terceros en el corpus.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; se recomienda revisar las condiciones del modelo base SpeedASR-v1-65M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniVerseAI/UniVerse-Svara-1
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/Satyam-Singh/UniVerse-Svara-1-Live
- Dataset de evaluacion Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
