# turkish-sa-asr/bitig-large-v1.0

## Resumen

Bitig Large 1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por Cagan Oflazoglu bajo la organización turkish-sa-asr. Se trata de un ajuste fino de openai/whisper-large-v3 entrenado exclusivamente con audio turco cuyas licencias permiten uso comercial, y que produce texto con mayúsculas y puntuación. Se publica bajo licencia Apache-2.0, lo que lo hace directamente utilizable en productos comerciales sin las restricciones de otros corpus de audio.

El modelo mantiene la arquitectura encoder-decoder de Whisper con 32 capas de encoder y 32 de decoder, y 1.543.490.560 parámetros totales (1,54B). Su propuesta de valor es doble: por un lado, mejora el WER de whisper-large-v3 en los conjuntos de referencia turcos (FLEURS, Common Voice 17, MediaSpeech); por otro, ofrece una alternativa legalmente limpia para despliegue comercial, ya que el autor declara haber filtrado el audio de entrenamiento por licencia.

Es relevante ahora porque el ecosistema turco de ASR carecía de un modelo Apache-2.0 con calidad de producción y formato listo para faster-whisper (CTranslate2). El modelo se distribuye tanto en formato transformers (float16) como en CTranslate2, y lidera el leaderboard TurkASR-Bench con un WER del 12,04 % frente al 12,83 % de whisper-large-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), 32 capas encoder + 32 capas decoder |
| Parametros totales | 1.543.490.560 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | float16 (transformers); CTranslate2 para faster-whisper (otras precisiones no detalladas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 (faster-whisper) |

## Arquitectura y entrenamiento

Bitig Large 1.0 es un ajuste fino supervisado de openai/whisper-large-v3, un transformer encoder-decoder con 32 capas en cada bloque y 1,54B de parámetros. El preprocesado de audio, el tokenizer y la arquitectura subyacente son los de Whisper large-v3; el ajuste se realizó únicamente sobre voz en turco con licencias que permiten uso comercial, según declara el autor. El modelo produce transcripciones con mayúsculas y puntuación, a diferencia de la salida en minúsculas típica de otros ajustes.

No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en ASR). El autor sí documenta un control de contaminación mediante huella de audio entre el material de entrenamiento y los conjuntos de test, y publica el detalle de los solapamientos detectados. Las evaluaciones se hicieron con decodificación CTranslate2 en float16, beam 5 y sin timestamps, aplicando el normalizador `tr-norm-v1` (minúsculas, sin puntuación, números escritos con palabras).

## Capacidades

- Transcripción de voz a texto en turco con mayúsculas y puntuación.
- Reconocimiento robusto en audio telefónico de 8 kHz (evaluado en el COSMOS Speech Benchmark con llamadas reales).
- Buen rendimiento en audio de medios (MediaSpeech) y discurso parlamentario.
- Manejo de números: el normalizador de evaluación los escribe con palabras, y el modelo está evaluado en ese régimen.
- Compatibilidad con `transformers` (pipeline automatic-speech-recognition) y con `faster-whisper` vía CTranslate2.
- Soporte de decodificación con beam search (beam 5 en las evaluaciones oficiales).
- Capacidad multilingüe: no disponible; el modelo está ajustado solo para turco.
- Tool calling, agentes, visión o audio más allá de ASR: no disponible; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está evaluado específicamente en llamadas telefónicas de 8 kHz (COSMOS Speech Benchmark, WER 24,45 %), por lo que es adecuado para volcar conversaciones de contact center a texto con puntuación lista para análisis.
- Actas de reuniones: con la ventana de 30 s de Whisper y decodificación por chunks, se pueden transcribir reuniones en turco y obtener texto con mayúsculas y puntuación sin postprocesado adicional.
- Subtitulado de medios: su WER del 10,16 % en MediaSpeech lo hace viable para generar subtítulos de broadcast en turco, con revisión humana en pasajes con ruido.
- Análisis de discurso parlamentario y político: rinde a la par que whisper-large-v3 en sesiones parlamentarias no vistas (9,48 % frente a 9,59 %), útil para indexar y buscar intervenciones.
- Pipelines de datos para entrenamiento de LLM en turco: al ser Apache-2.0, permite transcribir grandes volúmenes de audio con licencia limpia y generar corpus de texto comercialmente utilizables.
- Despliegue en producción con faster-whisper: el formato CTranslate2 permite servir el modelo con latencia baja en CPU o GPU, integrándolo en servicios de transcripción bajo demanda.
- Investigación en ASR turco: sirve como baseline reproducible con resultados publicados en FLEURS, Common Voice 17, WorldSpeech y MediaSpeech.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, normalizador `tr-norm-v1`, CTranslate2 float16, beam 5, sin timestamps). La fila "Diferencia" es Bitig menos whisper-large-v3, con intervalo del 95 % por bootstrap pareado.

| Conjunto | Bitig Large 1.0 | whisper-large-v3 | Diferencia |
|---|---:|---:|---|
| FLEURS tr test (743 clips) | 4,69 | 6,05 | -1,37 [-1,85, -0,91] |
| Common Voice 17 tr test (2.000) | 6,09 | 7,90 | -1,81 [-2,30, -1,32] |
| Parliament, 10 sesiones (1.000) | 9,48 | 9,59 | -0,12 [-0,42, +0,11] |
| MediaSpeech tr (1.000) | 10,16 | 11,21 | -1,05 [-1,60, -0,49] |

Conjuntos de desarrollo:

| Conjunto | Bitig Large 1.0 | Kashgari Large 1.0 | whisper-large-v3 |
|---|---:|---:|---:|
| FLEURS tr (338 clips) | 5,94 | 5,27 | 7,48 |
| Common Voice 17 tr (2.000) | 5,15 | 4,56 | 6,71 |
| Parliament (1.000) | 8,57 | 5,67 | 8,72 |

Leaderboards independientes (cifras del board a 19 de noviembre de 2026):

| Board | Qué evalúa | Bitig Large 1.0 | whisper-large-v3 | Posición |
|---|---|---:|---:|---|
| TurkASR-Bench | 5.200 utterances de siete fuentes, números con palabras | 12,04 | 12,83 | 1.º de 26 |
| COSMOS Speech Benchmark | 200 llamadas telefónicas reales a 8 kHz | 24,45 | 28,03 | 7.º de 13, segundo mejor modelo abierto |

En TurkASR-Bench, la puntuación limpia (excluyendo la fuente YouTube y clips solapados) es 12,10 sobre 4.455 utterances. El autor documenta que 4 de los 1.000 clips de test de MediaSpeech aparecen en audio de entrenamiento; sin ellos, Bitig obtiene 10,18 y whisper-large-v3 11,23.

## Requisitos de hardware

- VRAM estimada en float16: aproximadamente 3,1 GB solo para pesos (1,54B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB para inferencia con batches pequeños.
- GPU recomendadas: A100 o H100 para throughput alto en producción; RTX 4090, RTX 3090 o L4 para despliegues de volumen medio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en float16; en CPU es viable con CTranslate2 en int8, aunque con mayor latencia.
- Opciones de despliegue: `transformers` (pipeline ASR), `faster-whisper` con CTranslate2 (recomendado por el autor para producción), y servidores compatibles con la API de Whisper. vLLM, llama.cpp y Ollama no están indicados en la información disponible para este modelo.
- Latencia y throughput: no disponible; el autor solo especifica los ajustes de decodificación (beam 5, float16), no cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | WER FLEURS tr test | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Bitig Large 1.0 | 1,54B | 30 s (Whisper) | 4,69 | Apache-2.0 | HF, transformers + CTranslate2 |
| whisper-large-v3 | 1,54B | 30 s (Whisper) | 6,05 | MIT (según OpenAI) | HF, ampliamente disponible |
| Kashgari Large 1.0 | no disponible | no disponible | no disponible en test (5,27 en dev) | no disponible (research use only según la card de Bitig) | HF (hermano de investigación) |

Kashgari Large 1.0 es el modelo hermano de investigación del mismo autor, entrenado con más datos y restringido a uso de investigación; supera a Bitig en los conjuntos de desarrollo (FLEURS 5,27, Common Voice 4,56, Parliament 5,67) y en COSMOS (22,45). No se dispone de otros modelos turcos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para turco; no debe usarse para otros idiomas.
- Riesgo de alucinación inherente a Whisper: en segmentos con silencio, ruido o audio musical puede generar texto inventado.
- Rendimiento degradado en audio telefónico de 8 kHz: WER del 24,45 % en COSMOS, muy superior al de otros dominios.
- El autor reconoce que el control de contaminación por huella de audio detecta solo aproximadamente 6 de cada 10 copias degradadas, y que el audio de entrenamiento de Common Voice 17 y FLEURS aún no se ha verificado.
- Los resultados de los conjuntos de test están marcados como no verificados (`verified: false`) en el model-index.
- En discurso parlamentario no supera de forma significativa a whisper-large-v3 (intervalo de diferencia cruza el cero).
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por posibles atribuciones adicionales.
- No hay información publicada sobre sesgos demográficos, de acento o de género en el rendimiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo hermano de investigación (Kashgari Large 1.0): https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Leaderboard TurkASR-Bench: https://huggingface.co/spaces/yagmurtuncer/turkish-asr-leaderboard
- Leaderboard COSMOS Speech Benchmark: https://huggingface.co/spaces/ytu-ce-cosmos/Turkish-Speech-Benchmark
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
