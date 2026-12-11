# turkish-sa-asr/bitig-large-v1.0

## Resumen

Bitig Large 1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por Çağan Oflazoğlu bajo el paraguas del proyecto turkish-sa-asr. Se trata de un ajuste fino de openai/whisper-large-v3 (1.543.490.560 parámetros) entrenado exclusivamente sobre audio en turco cuyas licencias permiten uso comercial, y produce texto con mayúsculas y puntuación. Se publica bajo licencia Apache-2.0, lo que lo hace apto para integración en productos comerciales sin las restricciones de otros corpus de ASR.

El modelo está pensado para tres escenarios concretos: llamadas telefónicas, reuniones y medios de comunicación. Frente a whisper-large-v3 original, mejora el WER en FLEURS tr test (4,69 frente a 6,05), Common Voice 17 tr test (6,09 frente a 7,90) y MediaSpeech tr (10,16 frente a 11,21), mientras que en discurso parlamentario se mantiene a la par (9,48 frente a 9,59). En el leaderboard TurkASR-Bench de noviembre de 2026 ocupa la primera posición de 33 modelos con un WER de 12,04.

La relevancia actual del modelo reside en su combinación de licencia permisiva, formato compatible con faster-whisper/CTranslate2 y un rendimiento verificado contra el modelo base en cuatro conjuntos de test independientes, con intervalos de confianza calculados mediante bootstrap. La versión 1.0 se etiqueta como `c1.0` (noviembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder y decoder transformer, 32 + 32 capas) |
| Parametros totales | 1.543.490.560 (1,54B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper large-v3, 30 s por segmento) |
| Tipos de cuantizacion | float16; CTranslate2 para faster-whisper (otras cuantizaciones no documentadas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, float16) y CTranslate2 |

## Arquitectura y entrenamiento

Bitig Large 1.0 reutiliza la arquitectura completa de Whisper large-v3: un encoder y un decoder transformer de 32 capas cada uno, con 1,54B parámetros en total. El ajuste fino se realizó únicamente sobre audio en turco con licencias que permiten uso comercial, partiendo de los pesos de openai/whisper-large-v3. El modelo genera texto con mayúsculas y puntuación, a diferencia de muchas variantes ASR que emiten transcripciones en minúsculas sin puntuar.

El autor documenta un protocolo de evaluación riguroso: cada conjunto de test se puntuó una sola vez con el modelo, los ajustes de decodificación (CTranslate2 en float16, beam 5, sin timestamps) y el normalizador `tr-norm-v1` (minúsculas, puntuación eliminada, números escritos como palabras) fijados antes de la ejecución. La comparación con whisper-large-v3 se repitió en la misma ejecución, y las diferencias se acompañan de intervalos de confianza al 95 % calculados mediante bootstrap por bloques pareado (10.000 remuestreos). No se documentan en la información disponible detalles sobre el volumen exacto de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en turco con salida en mayúsculas y puntuada.
- Reconocimiento robusto en dominios de llamadas, reuniones, medios de comunicación y discurso parlamentario.
- Compatibilidad con `transformers` (float16) y con CTranslate2/faster-whisper para inferencia optimizada.
- Manejo de números escritos como palabras mediante el normalizador `tr-norm-v1` en la evaluación.
- Capacidad de procesar audio de hasta 30 segundos por segmento (ventana nativa de Whisper large-v3).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- Capacidades multilingües limitadas al turco: el modelo está ajustado solo para `tr`.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está entrenado y evaluado específicamente sobre audio de llamadas reales (COSMOS Speech Benchmark), por lo que puede integrarse en sistemas de post-procesado o análisis de calidad de conversaciones telefónicas en turco.
- Actas automáticas de reuniones: con salida puntuada y en mayúsculas, las transcripciones son directamente legibles y pueden alimentar sistemas de resumen o búsqueda sin post-procesado de formato.
- Subtitulado y transcripción de medios de comunicación: el rendimiento en MediaSpeech tr (10,16 WER, mejor que whisper-large-v3 con 11,21) lo hace adecuado para indexar y subtitular contenido audiovisual turco.
- Transcripción de sesiones parlamentarias y discurso público: aunque no se entrenó sobre este dominio, iguala a whisper-large-v3 (9,48 frente a 9,59), lo que permite su uso en monitorización de debates y archivos legislativos.
- Integración en pipelines de producción con faster-whisper: el formato CTranslate2 permite desplegar el modelo con menor latencia y huella de memoria que la versión transformers, adecuado para servicios de transcripción en tiempo casi real.
- Evaluación comparativa de ASR en turco: al estar publicado con protocolo de evaluación reproducible y comparaciones contra nueve modelos abiertos y dos APIs comerciales, sirve como referencia para benchmarking interno de otros sistemas.
- Aplicaciones comerciales con requisitos de licencia: al ser Apache-2.0 y entrenado solo con audio de licencia permisiva, puede embeberse en productos de pago sin las restricciones de modelos entrenados con corpus no comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, normalizador `tr-norm-v1`, CTranslate2 float16, beam 5, sin timestamps). El modelo base es whisper-large-v3 decodificado en la misma ejecución.

| Conjunto de test | Bitig Large 1.0 | whisper-large-v3 | Diferencia [IC 95 %] |
|---|---:|---:|---|
| FLEURS tr test (743 clips) | 4,69 | 6,05 | −1,37 [−1,85, −0,91] |
| Common Voice 17 tr test (2.000) | 6,09 | 7,90 | −1,81 [−2,35, −1,30] |
| Parliament, 10 sesiones (1.000) | 9,48 | 9,59 | −0,12 [−0,42, +0,11] |
| MediaSpeech tr (1.000) | 10,16 | 11,21 | −1,05 [−1,63, −0,43] |

Resultados en validación (declarados en el model-index):

| Conjunto | Split | WER |
|---|---|---:|
| FLEURS tr | validation | 5,94 |
| Common Voice 17 tr | validation | 5,15 |
| WorldSpeech (5 sesiones parlamentarias) | dev | 8,57 |
| WorldSpeech (10 sesiones parlamentarias) | test | 9,48 |
| MediaSpeech tr | train | 10,16 |

Leaderboards externos (ejecutados por terceros):

| Leaderboard | Fecha | Bitig Large 1.0 | whisper-large-v3 | Posición |
|---|---|---:|---:|---|
| TurkASR-Bench | 24 nov 2026 | 12,04 | 12,83 | 1.º de 33 |
| COSMOS Speech Benchmark | 9 dic 2026 | 24,43 | 27,84 | 12.º de 19 (5.º modelo abierto) |

El autor indica que 31 de sus 44 comparaciones se mantienen tras la corrección de Holm. En MediaSpeech, Bitig supera a su hermano de investigación Kashgari Large 1.0 (10,16 frente a 11,28).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en float16 para los 1,54B parámetros, más el overhead de activaciones y buffers de audio (estimación típica de 4-6 GB en total para transformers float16).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100, H100, L4, RTX 4090, RTX 3090 y RTX 4080 son suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores; también en GPUs de 8 GB con margen ajustado.
- Opciones de despliegue: `transformers` (float16), CTranslate2/faster-whisper (formato publicado por el autor), y potencialmente Ollama o servidores compatibles con faster-whisper.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica que las cifras de benchmark se obtuvieron con CTranslate2 float16 y beam 5, pero no publica medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS tr test | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Bitig Large 1.0 | 1,54B | 30 s por segmento | 4,69 | Apache-2.0 | Hugging Face, CTranslate2 |
| whisper-large-v3 | 1,54B | 30 s por segmento | 6,05 | Apache-2.0 (MIT en código) | Hugging Face, OpenAI |
| Kashgari Large 1.0 | no disponible | no disponible | no disponible | solo investigación | Hugging Face |
| APIs comerciales (2) | no aplica | no disponible | comparadas en el informe del autor | propietaria | servicios comerciales |

Kashgari Large 1.0 es el hermano de investigación del proyecto, entrenado con más datos pero restringido a uso de investigación; en MediaSpeech obtiene 11,28 frente a 10,16 de Bitig. El informe del autor compara Bitig con nueve modelos abiertos y dos APIs comerciales sobre los mismos conjuntos, aunque los resultados detallados de esos competidores no se incluyen en la información disponible.

## Limitaciones y advertencias

- El modelo solo soporta turco; no debe usarse para otros idiomas sin un ajuste específico.
- Riesgo de alucinación en audio de baja calidad, ruido o acentos no representados en el entrenamiento; no se documentan análisis de sesgo por acento, género o edad.
- En discurso parlamentario no supera de forma estadísticamente significativa a whisper-large-v3 (diferencia −0,12 con IC que cruza cero), por lo que la mejora no está garantizada en ese dominio.
- La verificación de huella de audio detectó 4 de 1.000 clips de test de MediaSpeech presentes en el audio de entrenamiento (3 en emisiones de Voice of America y 1 en el corpus ISSAI); el autor indica que la cifra corregida (10,18 frente a 11,23) mantiene la conclusión, pero el chequeo solo detecta aproximadamente 6 de cada 10 copias degradadas y no se ha aplicado aún a los conjuntos de entrenamiento de Common Voice 17 ni FLEURS.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias del audio de entrenamiento subyacente si redistribuye derivados.
- No se documentan capacidades de diarización de hablantes, timestamps ni segmentación avanzada; el autor evaluó sin timestamps.
- Las cifras de benchmark no están verificadas de forma independiente (`verified: false` en el model-index), salvo las de los leaderboards externos TurkASR-Bench y COSMOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Informe completo y repositorio: https://github.com/Coflazo/turkish-sa-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Hermano de investigación Kashgari Large 1.0: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Leaderboard TurkASR-Bench: https://huggingface.co/spaces/yagmurtuncer/turkish-asr-leaderboard
- Leaderboard COSMOS Speech Benchmark: https://huggingface.co/spaces/ytu-ce-cosmos/Turkish-Speech-Benchmark
