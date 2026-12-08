# OmiKhan/bangla-asr-whisper-medium-ct2

## Resumen

OmiKhan/bangla-asr-whisper-medium-ct2 es la conversion a CTranslate2 del modelo de reconocimiento automatico del habla (ASR) OmiKhan/bangla-asr-whisper-medium, un fine-tuning de Whisper medium sobre bengala (bangla). El autor es OmiKhan y el modelo esta pensado para ser ejecutado con faster-whisper en lugar de con la implementacion estandar de Hugging Face Transformers. Los pesos no se reentrenan: se conservan los del modelo original y solo cambia el motor de inferencia, lo que se traduce en una mejora de velocidad de aproximadamente 2,8x en una RTX 3060 (5,3 s frente a 14,9 s por minuto de audio) con una variacion de precision muy pequena en la mayoria de conjuntos de evaluacion.

El modelo resuelve el problema de desplegar ASR en bengala con latencia baja, algo relevante para subtitulado en directo, transcripcion de reuniones y pipelines de audio en produccion donde el rendimiento por clip importa. La arquitectura subyacente es la de Whisper medium (transformer encoder-decoder con atencion estandar), con 769 millones de parametros y una ventana de contexto de audio de 30 segundos por segmento, tal como corresponde a la familia Whisper. El repositorio ocupa 1,5 GB en disco, lo que refleja la conversion a pesos de 16 bits en formato CTranslate2.

La relevancia actual del modelo radica en que combina un fine-tuning especifico para bengala con un runtime optimizado (CTranslate2 + faster-whisper), una combinacion poco frecuente en modelos de ASR de bajo资源. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el modelo base esta disponible por separado para quien prefiera el formato estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 769 millones (heredados de Whisper medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento; 448 posiciones de tokens en el decoder |
| Tipos de cuantizacion | float16, int8_float16, int8 (CPU) |
| Idiomas soportados | bengala (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (model.bin), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es una conversion directa del fine-tuning OmiKhan/bangla-asr-whisper-medium, que a su vez parte de Whisper medium de OpenAI. La arquitectura es la clasica de Whisper: un encoder transformer que procesa espectrogramas de Mel de 30 segundos y un decoder autorregresivo que genera tokens de texto. No se ha reentrenado ni ajustado el modelo en esta version; el autor indica explicitamente que "los pesos no se reentrenan, solo cambia el motor que los ejecuta". La conversion se realizo con `ctranslate2.converters.TransformersConverter`, copiando el tokenizer y generando pesos en formato CTranslate2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El autor menciona que el fine-tuning original se entreno y evaluo con clips de 1 a 25 segundos, lo que condiciona el uso recomendado. La innovacion tecnica de esta version es el propio runtime CTranslate2, que aplica optimizaciones de inferencia (fusion de operaciones, gestion de memoria y soporte de cuantizacion int8) y permite ejecutar el modelo con faster-whisper. Un detalle relevante es el ajuste necesario de `max_length` a 880 tokens para compensar que CTranslate2 4.9.1 detiene la generacion a la mitad de `max_length`; con el valor por defecto de 448 se pierden finales de transcripcion en bengala, que consume aproximadamente 5 tokens por palabra.

## Capacidades

- Transcripcion de voz a texto en bengala (bangla) con salida de texto plano.
- Reconocimiento de habla leida (Wikipedia, frases de voluntarios) y habla mediatica (drama, narracion, noticias), segun los conjuntos de evaluacion del autor.
- Decodificacion greedy con beam_size=1 y temperatura 0.0, configuracion con la que se obtuvieron todos los numeros publicados.
- Soporte de timestamps opcional (desactivado en la configuracion de referencia mediante `without_timestamps=True`).
- Filtro VAD opcional (`vad_filter=True`) para segmentar grabaciones largas, aunque el autor no lo evaluo.
- Ejecucion en GPU con float16 o int8_float16, y en CPU con int8.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al bengala; no se documenta traduccion a otros idiomas.

## Casos de uso

- Subtitulado en directo de contenido en bengala: con 5,3 s por minuto de audio en una RTX 3060 (tiempo/audio 0,088), el modelo es adecuado para generar subtitulos casi en tiempo real en retransmisiones o reuniones, procesando clips de 1 a 25 segundos.
- Transcripcion de archivos de audio y video en bengala: integrable en pipelines batch con faster-whisper, procesando grabaciones divididas en segmentos y uniendo las salidas.
- Atencion al cliente automatizada en bengala: transcripcion de llamadas o mensajes de voz para alimentar sistemas de analisis o respuesta, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Generacion de subtitulos para plataformas de video: el modelo permite transcribir contenido mediatico (drama, narracion, noticias) con un WER de 11,33 en el conjunto DL Sprint 4.0 eval, adecuado para subtitulado asistido con revision humana.
- Investigacion en ASR de bajo资源: sirve como punto de partida para experimentos con bengala, comparando variantes (distil, live-ct2) publicadas por el mismo autor.
- Despliegue en hardware de gama media: con cuantizacion int8_float16 consume 1.372 MB adicionales de VRAM en una RTX 3060, lo que permite ejecutarlo junto a otros procesos en GPUs de 8-12 GB.
- Procesamiento en CPU para entornos sin GPU: con `device="cpu"` y `compute_type="int8"` puede ejecutarse en servidores sin acelerador, aunque el autor no publico tiempos para esa configuracion.

## Benchmarks y rendimiento

Resultados de WER (%) publicados por el autor, con decodificacion greedy y el mismo normalizador de texto para todos los sistemas. La columna "Cambio" es la diferencia respecto al modelo original con intervalo de confianza del 95%.

| Conjunto de prueba | Original | Este modelo | Cambio [IC 95%] |
|---|---:|---:|---:|
| DL Sprint 4.0 eval (habla mediatica; 4.234 clips, 16,85 h) | 11,17 | 11,33 | +0,15 [−0,12, +0,49] |
| FLEURS test (frases leidas de Wikipedia; 920 clips) | 15,60 | 16,22 | +0,62 [+0,16, +1,18] |
| Common Voice test (frases leidas) | 10,14 | 10,16 | +0,02 [−0,06, +0,10] |
| Kathbath validation (frases leidas) | 10,28 | 10,24 | −0,05 [−0,15, +0,07] |

El autor atribuye la diferencia en FLEURS a que faster-whisper calcula sus propias caracteristicas de audio y el pipeline estandar anade 0,2 s de silencio; los pesos int8 dan el mismo resultado (dentro de 0,03 puntos), por lo que la causa es el motor y no la cuantizacion.

Rendimiento en RTX 3060 (12 GB), un clip a la vez, 200 clips de DL Sprint eval (48,8 min de audio):

| Version | Tiempo / audio | 1 min de audio | VRAM adicional | Tamano en disco |
|---|---:|---:|---:|---:|
| Original, Transformers, float16 | 0,248 | 14,9 s | +2.159 MB | 3,06 GB |
| Este modelo, float16 | 0,088 | 5,3 s | +2.231 MB | 1,53 GB |
| Este modelo, int8_float16 | 0,108 | 6,5 s | +1.372 MB | 1,53 GB |

En decodificacion de 8 clips a la vez el original tambien mejora (tiempo/audio 0,052), por lo que la ventaja se reduce en lotes grandes offline.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,2 GB adicionales en float16 y 1,4 GB en int8_float16 en una RTX 3060, segun las mediciones del autor.
- GPU recomendadas: RTX 3060 (probada por el autor), A100 (usada para la evaluacion), T4 (usada para una ejecucion del original); cualquier GPU con CUDA 12 y cuDNN 9.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con float16; en 6 GB conviene int8_float16.
- Opciones de despliegue: faster-whisper 1.2.1 con ctranslate2 4.9.1; en CPU con `device="cpu"` y `compute_type="int8"`.
- Latencia y throughput: 5,3 s por minuto de audio en RTX 3060 con float16 (tiempo/audio 0,088); 6,5 s con int8_float16; el autor no publico cifras para CPU.
- Requisitos de software: CUDA 12 cuBLAS y cuDNN 9; si falta `cublas64_12.dll`, instalar las librerias o importar torch (build CUDA 12) antes de faster_whisper.
- Nota de configuracion: cargar el audio con librosa a 16 kHz mono, ya que faster-whisper 1.2.1 no puede abrir archivos con PyAV 19; ajustar `max_length=880`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER DL Sprint eval | Licencia | Formato |
|---|---|---:|---:|---|---|
| bangla-asr-whisper-medium (original) | 769 M | 30 s audio | 11,17 | Apache 2.0 | safetensors |
| bangla-asr-whisper-medium-ct2 (este) | 769 M | 30 s audio | 11,33 | Apache 2.0 | CTranslate2 |
| bangla-asr-whisper-medium-distil | 4 de 24 capas decoder | 30 s audio | 12,27 | Apache 2.0 | no disponible |
| bangla-asr-whisper-medium-live-ct2 | no disponible | 30 s audio | 13,02 | Apache 2.0 | CTranslate2 |

Los tres modelos comparables son variantes del mismo autor. El original ofrece la mejor precision con menor velocidad; el distil reduce capas del decoder para ganar velocidad a costa de WER; el live-ct2 prioriza latencia (1,7 s por minuto de audio) con mayor WER. No se dispone de comparacion con otros modelos ASR de bengala fuera de esta familia.

## Limitaciones y advertencias

- Solo soporta bengala; no se documentan otros idiomas ni traduccion.
- El WER en FLEURS empeora 0,62 puntos respecto al original, con intervalo de confianza que excluye el cero; la causa no esta confirmada.
- Entrenado y evaluado con clips de 1 a 25 segundos; para grabaciones largas hay que cortar el audio en pausas (por ejemplo con `vad_filter=True`), ruta no evaluada por el autor.
- Con ctranslate2 4.9.1 es obligatorio ajustar `max_length=880`; valores superiores pueden superar las 448 posiciones de Whisper y provocar fallos, y el valor por defecto de 448 trunca transcripciones largas en bengala.
- faster-whisper 1.2.1 no puede abrir archivos con PyAV 19; hay que cargar el audio con librosa u otra libreria.
- Riesgo de alucinacion en audio con ruido, silencios o dominios no representados en el entrenamiento; no se documentan sesgos especificos.
- Requiere CUDA 12 y cuDNN 9 para GPU; en CPU el autor no publico tiempos ni WER.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-ct2
- Modelo base: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium
- Variante distil: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-distil
- Variante live-ct2: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-live-ct2
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
