# turkish-sa-asr/bitig-large-v1.0

## Resumen

Bitig Large 1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por Çağan Oflazoğlu bajo el identificador turkish-sa-asr. Se trata de un ajuste fino de openai/whisper-large-v3 entrenado exclusivamente con audio en turco cuyas licencias permiten uso comercial, y produce texto con mayúsculas y puntuación.

El modelo resuelve un problema concreto: la mayoría de los fine-tunes de Whisper para turco se entrenan con corpus cuya licencia no permite explotación comercial, o no ofrecen una evaluación reproducible. Bitig Large 1.0 se distribuye bajo Apache-2.0 con un informe completo de protocolo, comparativas y salidas de modelo en un repositorio público.

Con 1.543.490.560 parámetros (encoder y decoder de 32 + 32 capas), ventana de contexto de audio de 30 segundos heredada de Whisper y pesos en float16 más CTranslate2, está pensado para productos de llamadas, reuniones y medios. Su relevancia actual radica en que combina licencia permisiva, formato listo para faster-whisper y resultados verificables frente a whisper-large-v3 en FLEURS, Common Voice 17, discurso parlamentario y MediaSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder, 32 + 32 capas |
| Parametros totales | 1.543.490.560 (1,54 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | float16 (transformers) y CTranslate2 para faster-whisper |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 |

## Arquitectura y entrenamiento

Bitig Large 1.0 mantiene la arquitectura estándar de Whisper: un encoder y un decoder transformer con 32 capas cada uno y 1,54 mil millones de parámetros, partiendo de los pesos de openai/whisper-large-v3. El ajuste fino se realizó únicamente sobre voz en turco con licencias que permiten uso comercial, lo que lo diferencia de otros fine-tunes que incorporan corpus restringidos.

El autor publica un informe completo en github.com/Coflazo/turkish-sa-asr con el protocolo de evaluación, las comparativas y las salidas del modelo detrás de cada puntuación. La decodificación de referencia se realizó con CTranslate2 en float16, beam 5 y sin timestamps. El modelo escribe texto con mayúsculas y puntuación, y las métricas se calculan tras aplicar el normalizador tr-norm-v1 (minúsculas, sin puntuación, números escritos como palabras). Existe un modelo hermano de investigación, Kashgari Large 1.0, entrenado con más datos pero restringido a uso de investigación.

## Capacidades

- Reconocimiento automático del habla en turco con salida en texto con mayúsculas y puntuación.
- Transcripción de audio de hasta 30 segundos por ventana, con segmentación para audio más largo.
- Compatibilidad con la librería transformers y con CTranslate2 / faster-whisper para inferencia optimizada.
- Evaluado en dominios diversos: lectura (FLEURS), voz colaborativa (Common Voice 17), discurso parlamentario y medios de comunicación (MediaSpeech).
- Soporte de decodificación con beam search (beam 5 en la configuración de referencia).
- No se documentan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está entrenado y evaluado en audio telefónico real (COSMOS Speech Benchmark, con WER de 24,43 frente a 27,84 de whisper-large-v3), por lo que es adecuado para volcar conversaciones a texto con puntuación y mayúsculas listas para análisis posterior.
- Actas de reuniones y transcripción de voz colaborativa: en Common Voice 17 turco obtiene un WER de 6,09 en test, lo que lo hace viable para transcribir grabaciones de reuniones con múltiples hablantes tras segmentar el audio.
- Subtitulado y transcripción de medios: en MediaSpeech turco alcanza un WER de 10,16, el mejor de los dos modelos del proyecto, adecuado para generar subtítulos de emisiones de radio y televisión.
- Análisis de discurso parlamentario y actas oficiales: aunque no fue entrenado con ese dominio, iguala a whisper-large-v3 (9,48 frente a 9,59 en 10 sesiones), lo que permite transcribir sesiones parlamentarias con calidad equivalente al modelo base y licencia comercial.
- Integración en pipelines de producto con faster-whisper: al distribuirse en CTranslate2, puede desplegarse en servicios de transcripción de baja latencia sin depender de transformers, con cuantización float16.
- Generación de conjuntos de datos etiquetados para entrenar otros modelos: la salida con mayúsculas y puntuación y la licencia Apache-2.0 permiten usar las transcripciones como datos de entrenamiento o evaluación en proyectos comerciales.
- Evaluación comparativa de ASR turco: el informe del proyecto compara Bitig con nueve modelos abiertos y dos APIs comerciales en los mismos conjuntos, lo que lo convierte en una referencia reproducible para benchmarking interno.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER en %, tras el normalizador tr-norm-v1, decodificación CTranslate2 float16, beam 5, sin timestamps). La fila de diferencia es el WER de Bitig menos el de whisper-large-v3, con intervalo del 95 % por bootstrap pareado en bloques (10.000 remuestreos).

| Conjunto | Bitig Large 1.0 | whisper-large-v3 | Diferencia |
|---|---:|---:|---:|
| FLEURS tr test (743 clips) | 4,69 | 6,05 | −1,37 [−1,85; −0,91] |
| Common Voice 17 tr test (2.000) | 6,09 | 7,90 | −1,81 [−2,35; −1,30] |
| Parlamento, 10 sesiones (1.000) | 9,48 | 9,59 | −0,12 [−0,42; +0,11] |
| MediaSpeech tr (1.000) | 10,16 | 11,21 | −1,05 [−1,63; −0,43] |

Resultados en validación declarados en el model-index:

| Conjunto | Split | WER (tr-norm-v1) |
|---|---|---:|
| FLEURS tr_tr | validation | 5,94 |
| Common Voice 17 tr | validation | 5,15 |
| WorldSpeech (5 sesiones parlamentarias) | dev | 8,57 |
| WorldSpeech (10 sesiones parlamentarias) | test | 9,48 |
| MediaSpeech tr | train | 10,16 |

Tableros externos que ejecutaron el modelo por su cuenta:

| Tablero | Qué evalúa | Bitig Large 1.0 | whisper-large-v3 | Posición |
|---|---|---:|---:|---|
| TurkASR-Bench (11 dic 2026) | 5.200 enunciados de 7 fuentes, dígitos como palabras | 12,04 | 12,83 | 1.º de 35 |
| COSMOS Speech Benchmark (9 dic 2026) | grabaciones no publicadas de llamadas reales | 24,43 | 27,84 | 12.º de 19 y 5.º modelo abierto |

Notas del autor: en TurkASR-Bench los cinco primeros están a menos de 0,33 puntos. En COSMOS, Kashgari Large 1.0 es el primer modelo abierto con 22,25. En MediaSpeech, Bitig (10,16) supera a Kashgari (11,28). Una comprobación de huella de audio detectó 4 de los 1.000 clips de test de MediaSpeech dentro del audio de entrenamiento (3 en emisiones de Voice of America y 1 en el corpus ISSAI); sin ellos Bitig obtiene 10,18 y whisper-large-v3 11,23. El autor advierte que la comprobación detecta aproximadamente 6 de cada 10 copias degradadas y que el audio de entrenamiento de Common Voice 17 y FLEURS aún no se ha verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, los 1,54 B de parámetros ocupan aproximadamente 3,1 GB de pesos, más overhead de activaciones y buffers de atención; en la práctica se recomienda reservar entre 4 y 6 GB de VRAM para audio de 30 segundos.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para float16 sin problemas; A100, H100 o L40S para alto throughput por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; también en GPUs de 8 GB como RTX 3070 o RTX 4060 con margen ajustado.
- Opciones de despliegue: transformers (float16), CTranslate2, faster-whisper, y servidores compatibles con endpoints de Hugging Face (el modelo está marcado como endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER turco (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitig Large 1.0 | 1,54 B | 30 s por ventana | 4,69 FLEURS test; 6,09 CV17 test; 10,16 MediaSpeech | Apache-2.0 | Hugging Face, CTranslate2 |
| openai/whisper-large-v3 | 1,55 B | 30 s por ventana | 6,05 FLEURS test; 7,90 CV17 test; 11,21 MediaSpeech | MIT (modelo base) | Hugging Face, múltiples runtimes |
| Kashgari Large 1.0 | no disponible | no disponible | 11,28 MediaSpeech; 22,25 COSMOS | solo investigación | Hugging Face |
| whisper-large-v3-turbo | no disponible | 30 s por ventana | no disponible | MIT | Hugging Face |

Bitig Large 1.0 mejora a whisper-large-v3 en los cuatro conjuntos evaluados por el autor, con intervalos de confianza que excluyen el cero en FLEURS, Common Voice 17 y MediaSpeech, y empate estadístico en discurso parlamentario. Frente a Kashgari Large 1.0, Bitig es más preciso en MediaSpeech pero Kashgari obtiene mejor resultado en el COSMOS Speech Benchmark (22,25 frente a 24,43); la diferencia clave es la licencia, ya que Kashgari está restringido a investigación.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo por acento, género o edad en la información disponible.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio musical; no se han publicado tasas de alucinación.
- Limitaciones de contexto e idioma: solo soporta turco; la ventana de audio es de 30 segundos por segmento, por lo que audio más largo requiere segmentación previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor incluye un fichero NOTICE que debe conservarse en la redistribución.
- Caveat de evaluación: la comprobación de huella de audio detecta aproximadamente 6 de cada 10 copias degradadas y no se ha aplicado al audio de entrenamiento de Common Voice 17 ni de FLEURS, por lo que podría existir solapamiento no detectado.
- Los resultados de benchmarks están marcados como no verificados (verified: false) en el model-index; los tableros externos TurkASR-Bench y COSMOS son ejecuciones independientes.
- En el COSMOS Speech Benchmark, con llamadas reales no publicadas, el WER sube a 24,43, muy por encima de los conjuntos de lectura; el rendimiento en audio telefónico real es sensiblemente peor que en benchmarks académicos.
- El modelo no ofrece diarización de hablantes ni timestamps en la configuración de referencia (beam 5, sin timestamps).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Informe completo y comparativas: https://github.com/Coflazo/turkish-sa-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo hermano de investigación (Kashgari Large 1.0): https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- TurkASR-Bench: https://huggingface.co/spaces/yagmurtuncer/turkish-asr-leaderboard
- COSMOS Speech Benchmark: https://huggingface.co/spaces/ytu-ce-cosmos/Turkish-Speech-Benchmark
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
