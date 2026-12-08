# temmuzx/bitig-large-v1.0

## Resumen

Bitig Large 1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por Cagan Oflazoglu y publicado bajo el identificador `temmuzx/bitig-large-v1.0`. Se trata de un ajuste fino (fine-tuning) de `openai/whisper-large-v3` entrenado exclusivamente con audio en turco cuyas licencias permiten uso comercial, y produce texto con mayúsculas y puntuación. Su licencia Apache-2.0 lo hace apto para integración en productos comerciales, a diferencia de otros modelos de investigación.

El modelo emplea la arquitectura encoder-decoder de Whisper (32 capas de encoder y 32 de decoder), con 1.543.490.560 parámetros totales y un repositorio de 8,9 GB. Se distribuye tanto en formato `transformers` (float16) como en CTranslate2 para su uso con faster-whisper, lo que facilita el despliegue en producción con latencia reducida.

Su relevancia actual radica en que ofrece una alternativa de código abierto y licencia permisiva para ASR en turco con un rendimiento competitivo: según los datos declarados por el autor, supera a whisper-large-v3 en FLEURS, Common Voice 17 y MediaSpeech, y se sitúa primero de 26 en el leaderboard TurkASR-Bench. Está pensado para transcripción de llamadas, reuniones y medios de comunicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (32 capas encoder + 32 capas decoder) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | float16 (transformers); CTranslate2 (faster-whisper) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 |

## Arquitectura y entrenamiento

Bitig Large 1.0 parte de `openai/whisper-large-v3`, un transformer encoder-decoder con 32 capas en cada bloque, y se ha ajustado fino únicamente sobre habla en turco cuyas licencias permiten uso comercial. El autor declara que el modelo escribe texto con mayúsculas y puntuación, lo que lo diferencia de muchas salidas ASR en minúsculas y sin puntuar.

Los conjuntos de datos citados en la model card incluyen `google/fleurs` y `mozilla-foundation/common_voice_17_0`, además de corpus como ISSAI y emisiones de Voice of America, según se desprende de las comprobaciones de huellas de audio mencionadas. No se especifica en la información disponible el número exacto de horas de entrenamiento ni la composición detallada del dataset. El autor indica que la evaluación se realizó con decodificación CTranslate2 en float16, beam 5 y sin timestamps, y que fijó el modelo, los ajustes de decodificación y el normalizador `tr-norm-v1` antes de la ejecución. No se mencionan técnicas de RLHF ni DPO, propias de modelos de lenguaje, sino un ajuste supervisado clásico de ASR.

## Capacidades

- Reconocimiento automático del habla en turco con salida en texto con mayúsculas y puntuación.
- Transcripción de audio de llamadas telefónicas, reuniones y medios de comunicación.
- Funcionamiento con CTranslate2 y faster-whisper para inferencia optimizada.
- Compatible con la librería `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de decodificación con beam search (beam 5 en la evaluación declarada).
- No se documentan capacidades de traducción, diarización, detección de idioma ni tool calling en la información disponible.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está evaluado específicamente en 200 llamadas telefónicas reales a 8 kHz (COSMOS Speech Benchmark), por lo que es adecuado para entornos de contact center donde el audio es de banda estrecha.
- Actas de reuniones y sesiones parlamentarias: su WER de 9,48 en sesiones parlamentarias (10 sesiones, 1.000 clips) lo hace viable para transcripción de discursos formales y generación de actas.
- Subtitulado y transcripción de medios: con un WER de 10,16 en MediaSpeech tr, puede emplearse para indexar y transcribir contenido audiovisual turco.
- Integración en pipelines de CI/CD de transcripción: al distribuirse en CTranslate2, se puede desplegar con faster-whisper en servicios de transcripción por lotes con latencia controlada.
- Aplicaciones de accesibilidad: generación de subtítulos en tiempo casi real para contenido en turco, aprovechando la salida puntuada y con mayúsculas que reduce el postprocesado.
- Análisis de voz del cliente: transcripción de grabaciones para análisis de sentimiento y extracción de temas, donde la licencia Apache-2.0 permite uso comercial sin restricciones adicionales.
- Investigación en ASR turco: como base de comparación reproducible frente a whisper-large-v3, con resultados publicados en FLEURS y Common Voice 17.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, normalizador `tr-norm-v1`, CTranslate2 float16, beam 5, sin timestamps). La columna de diferencia es Bitig menos whisper-large-v3, con intervalo de confianza al 95 % mediante bootstrap emparejado.

| Conjunto de evaluacion | Bitig Large 1.0 | whisper-large-v3 | Diferencia |
|---|---:|---:|---:|
| FLEURS tr test (743 clips) | 4,69 | 6,05 | -1,37 [-1,85, -0,91] |
| Common Voice 17 tr test (2.000) | 6,09 | 7,90 | -1,81 [-2,30, -1,32] |
| Parliament, 10 sesiones (1.000) | 9,48 | 9,59 | -0,12 [-0,42, +0,11] |
| MediaSpeech tr (1.000) | 10,16 | 11,21 | -1,05 [-1,60, -0,49] |

Resultados en dev sets:

| Conjunto de evaluacion | Bitig Large 1.0 | Kashgari Large 1.0 | whisper-large-v3 |
|---|---:|---:|---:|
| FLEURS tr (338 clips) | 5,94 | 5,27 | 7,48 |
| Common Voice 17 tr (2.000) | 5,15 | 4,56 | 6,71 |
| Parliament (1.000) | 8,57 | 5,67 | 8,72 |

Leaderboards independientes (cifras del tablero a 19 de noviembre de 2026):

| Tablero | Que evalua | Bitig Large 1.0 | whisper-large-v3 | Posicion |
|---|---|---:|---:|---|
| TurkASR-Bench | 5.200 enunciados de siete fuentes | 12,04 | 12,83 | 1.º de 26 |
| COSMOS Speech Benchmark | 200 llamadas reales a 8 kHz | 24,45 | 28,03 | 7.º de 13 (2.º mejor modelo abierto) |

Nota del autor: en TurkASR-Bench, la puntuación limpia (excluyendo YouTube y clips presentes en entrenamiento) es 12,10 sobre 4.455 enunciados.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,54B parámetros, en float16 requiere aproximadamente 3 GB de pesos, más overhead de activaciones; en la práctica se recomienda al menos 6-8 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 y RTX A5000 para servidores de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070), especialmente con CTranslate2 en float16 o int8.
- Opciones de despliegue: `transformers` (float16), CTranslate2 con faster-whisper, y potencialmente vLLM/TGI si se adapta el pipeline de audio; Ollama y llama.cpp no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER FLEURS tr test | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Bitig Large 1.0 | 1,54B | ventana Whisper 30 s | 4,69 | Apache-2.0 | Hugging Face |
| whisper-large-v3 | 1,55B | ventana Whisper 30 s | 6,05 | Apache-2.0 (MIT en OpenAI) | Hugging Face |
| Kashgari Large 1.0 | no disponible | no disponible | no disponible (5,27 en dev FLEURS) | solo investigación | Hugging Face |

Kashgari Large 1.0 es el hermano de investigación del mismo autor, entrenado con más datos pero restringido a uso de investigación; en los dev sets supera a Bitig en FLEURS (5,27 frente a 5,94) y Common Voice (4,56 frente a 5,15). Whisper-large-v3 es el modelo base y la referencia directa, con licencia permisiva y mayor cobertura multilingüe, pero peor WER en turco según los datos declarados.

## Limitaciones y advertencias

- El modelo solo soporta turco; no se debe emplear para otros idiomas sin un ajuste adicional.
- Los resultados de benchmarks son declarados por el autor y no verificados (`verified: false`); deben interpretarse con cautela.
- El autor reconoce contaminación parcial: 4 de 1.000 clips de MediaSpeech test estaban presentes en el audio de entrenamiento, y 83 de 743 filas de YouTube en TurkASR-Bench comparten texto con datos de entrenamiento; la comprobación de huellas detecta solo ~6 de cada 10 copias degradadas y los conjuntos de entrenamiento de Common Voice 17 y FLEURS no se han comprobado.
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido.
- En habla parlamentaria el modelo está a la par de whisper-large-v3 (diferencia no significativa), por lo que no aporta mejora en ese dominio.
- En llamadas telefónicas a 8 kHz el WER sube a 24,45, lo que limita su uso en audio de muy baja calidad sin postprocesado.
- Aunque la licencia es Apache-2.0, el autor incluye ficheros `LICENSE` y `NOTICE` que conviene revisar para cumplir los requisitos de atribución.
- No se documentan sesgos específicos ni evaluación de equidad por acento o género en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temmuzx/bitig-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Hermano de investigación (Kashgari Large 1.0): https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Leaderboard TurkASR-Bench: https://huggingface.co/spaces/yagmurtuncer/turkish-asr-leaderboard
- Leaderboard COSMOS Speech Benchmark: https://huggingface.co/spaces/ytu-ce-cosmos/Turkish-Speech-Benchmark
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
