# turkish-sa-asr/bitig-large-v1.0

## Resumen

Bitig Large 1.0 es un modelo de reconocimiento automático del habla (ASR) para turco, desarrollado por Çağan Oflazoğlu y publicado bajo el identificador `turkish-sa-asr/bitig-large-v1.0`. Se trata de un ajuste fino de `openai/whisper-large-v3` (arquitectura encoder-decoder de 32 + 32 capas y 1.543.490.560 parámetros) entrenado exclusivamente con audio en turco cuyas licencias permiten uso comercial, y produce texto con mayúsculas y puntuación.

El modelo está orientado a productos reales: llamadas, reuniones y medios de comunicación. Su relevancia radica en que ofrece una alternativa Apache-2.0 lista para producción en turco, con formatos `transformers` (float16) y CTranslate2 para `faster-whisper`, y con resultados declarados que superan a `whisper-large-v3` en FLEURS, Common Voice 17 y MediaSpeech.

La ficha se basa en los metadatos del Hub y en la model card del autor; los datos de entrenamiento detallados (número de tokens, composición exacta del dataset) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder, 32 + 32 capas |
| Parametros totales | 1.543.490.560 (1,54 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (transformers) y CTranslate2 (faster-whisper); no se detallan otras |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 |

## Arquitectura y entrenamiento

Bitig Large 1.0 mantiene la arquitectura original de Whisper: un encoder y un decoder de 32 capas cada uno, con 1,54 B de parámetros en total. El ajuste fino parte de `openai/whisper-large-v3` y se realiza únicamente sobre voz en turco con licencias que permiten uso comercial. El modelo genera texto con mayúsculas y puntuación, lo que lo diferencia de otros ajustes que devuelven transcripciones normalizadas.

La model card menciona el uso de los datasets `google/fleurs` y `mozilla-foundation/common_voice_17_0`, así como evaluaciones sobre `disco-eth/WorldSpeech` y `ymoslem/MediaSpeech`. No se especifica el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO. El autor indica que existe una comprobación de huella de audio entre el entrenamiento y los conjuntos de test, que detectó 4 de 1.000 clips de MediaSpeech presentes en audio de entrenamiento (3 en emisiones de Voice of America y 1 en el corpus ISSAI); sin ellos, el WER de Bitig sería 10,18 frente a 11,23 de `whisper-large-v3`.

## Capacidades

- Reconocimiento automático del habla en turco con salida en texto con mayúsculas y puntuación.
- Decodificación con CTranslate2 en float16, beam 5 y sin timestamps, según el protocolo de evaluación del autor.
- Compatible con `transformers` y con `faster-whisper` (CTranslate2).
- Evaluado en dominios de llamadas, reuniones, medios de comunicación y sesiones parlamentarias.
- No se documentan capacidades de traducción, visión, audio understanding ni tool calling; el pipeline declarado es únicamente `automatic-speech-recognition`.
- No se documenta soporte multilingüe: el modelo está especializado en turco.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está entrenado con audio de llamadas reales y evaluado en el COSMOS Speech Benchmark (24,43 WER frente a 27,84 de `whisper-large-v3`), por lo que es adecuado para generar transcripciones con puntuación en entornos de contact center.
- Actas de reuniones: la salida con mayúsculas y puntuación reduce el postprocesado necesario para generar actas o resúmenes a partir de audio de reuniones.
- Subtitulado y transcripción de medios: en MediaSpeech turco obtiene 10,16 WER frente a 11,21 de `whisper-large-v3`, lo que lo hace apto para transcripción de contenido audiovisual.
- Análisis de sesiones parlamentarias: aunque no se entrenó con ese dominio, iguala a `whisper-large-v3` (9,48 frente a 9,59 WER en 10 sesiones), por lo que sirve para transcripción de discurso público formal.
- Integración en pipelines de CI/CD de datos: al estar disponible en CTranslate2 y `faster-whisper`, puede desplegarse como servicio de transcripción por lotes en infraestructura existente.
- Productos comerciales bajo Apache-2.0: la licencia permite incorporar el modelo en productos propietarios sin restricciones de uso comercial, a diferencia de otros ajustes con licencias más restrictivas.
- Evaluación comparativa de ASR en turco: el autor publica un informe con 52 comparaciones frente a once modelos abiertos y dos APIs comerciales, útil como referencia para selección de modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER % tras el normalizador `tr-norm-v1`, decodificación CTranslate2 float16, beam 5, sin timestamps). Los valores `verified` figuran como `false` en el model-index.

| Conjunto | Bitig Large 1.0 | whisper-large-v3 | Diferencia |
|---|---:|---:|---:|
| FLEURS tr test (743 clips) | 4,69 | 6,05 | −1,37 [−1,85, −0,91] |
| Common Voice 17 tr test (2.000) | 6,09 | 7,90 | −1,81 [−2,35, −1,30] |
| Parliament, 10 sesiones (1.000) | 9,48 | 9,59 | −0,12 [−0,42, +0,11] |
| MediaSpeech tr (1.000) | 10,16 | 11,21 | −1,05 [−1,63, −0,43] |

Resultados en splits de validación y dev declarados en el model-index:

| Conjunto | Split | WER |
|---|---|---:|
| FLEURS tr_tr | validation | 5,94 |
| Common Voice 17 tr | validation | 5,15 |
| WorldSpeech (5 sesiones parlamentarias) | dev | 8,57 |

Resultados de leaderboards externos (ejecutados por los propios boards):

| Leaderboard | Fecha | Bitig Large 1.0 | whisper-large-v3 | Posición |
|---|---|---:|---:|---|
| TurkASR-Bench | 11 de diciembre de 2026 | 12,04 | 12,83 | 1.º de 35 |
| COSMOS Speech Benchmark | 9 de diciembre de 2026 | 24,43 | 27,84 | 12.º de 19, quinto modelo abierto |

El autor señala que en TurkASR-Bench los cinco primeros están a menos de 0,33 puntos y que 38 de las 52 comparaciones del informe se mantienen tras corrección de Holm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 1,54 B de parámetros en float16, el peso ronda los 3 GB, a lo que hay que sumar memoria para el encoder y el decoder durante la decodificación.
- GPU recomendadas: no se especifican en la model card.
- Compatibilidad con GPU de consumo: no se documenta; el tamaño de pesos en float16 es compatible con GPUs de consumo con suficiente VRAM, pero no hay confirmación del autor.
- Opciones de despliegue: `transformers` (float16) y CTranslate2 para `faster-whisper`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS tr test | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Bitig Large 1.0 | 1,54 B | no disponible | 4,69 | Apache-2.0 | Hugging Face |
| whisper-large-v3 | 1,54 B | no disponible | 6,05 | Apache-2.0 (según el modelo base) | Hugging Face |
| Kashgari Large 1.0 | no disponible | no disponible | no disponible en la información | solo investigación | Hugging Face (hermano de investigación) |

El autor indica que el informe compara Bitig con once modelos abiertos y dos APIs comerciales, pero los resultados de esos modelos no se detallan en la información proporcionada. En MediaSpeech, Bitig obtiene 10,16 frente a 11,28 de Kashgari Large 1.0. En COSMOS Speech Benchmark, Kashgari Large 1.0 ocupa el primer puesto entre modelos abiertos con 22,25 frente a 24,43 de Bitig.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada.
- Riesgo de alucinación: no se documenta; en ASR, el riesgo se manifiesta como transcripciones plausibles pero incorrectas, especialmente en audio degradado.
- Limitaciones de contexto o idioma: el modelo está especializado únicamente en turco; no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que el entrenamiento se realizó solo con audio cuyas licencias lo permiten; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Caveat de evaluación: los resultados del model-index figuran con `verified: false`; el autor declara que la comprobación de huella de audio detectó 4 de 1.000 clips de MediaSpeech presentes en entrenamiento y que la comprobación detecta aproximadamente 6 de cada 10 copias degradadas, por lo que puede pasar por alto algunas; el audio de entrenamiento de Common Voice 17 y FLEURS no se ha comprobado.
- En TurkASR-Bench los cinco primeros modelos están a menos de 0,33 puntos, por lo que la ventaja sobre `whisper-large-v3` es estrecha en ese benchmark.
- En sesiones parlamentarias el modelo iguala a `whisper-large-v3` (diferencia −0,12 con intervalo que cruza cero), sin mejora estadísticamente significativa.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Informe completo y repositorio: https://github.com/Coflazo/turkish-sa-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo hermano de investigación (Kashgari Large 1.0): https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- TurkASR-Bench: https://huggingface.co/spaces/yagmurtuncer/turkish-asr-leaderboard
- COSMOS Speech Benchmark: https://huggingface.co/spaces/ytu-ce-cosmos/Turkish-Speech-Benchmark
