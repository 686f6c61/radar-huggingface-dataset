# turkishai/bitig-large-v1.0

## Resumen

Bitig Large 1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por Çağan Oflazoğlu y distribuido a través de la organización turkish-sa-asr (con un espejo comunitario en turkishai). Se trata de un fine-tuning de openai/whisper-large-v3 entrenado exclusivamente con audio en turco cuyas licencias permiten uso comercial, y produce texto con mayúsculas y puntuación.

El modelo mantiene la arquitectura encoder-decoder de Whisper large-v3 (32 capas de encoder y 32 de decoder, 1.543.490.560 parámetros) y se publica bajo licencia Apache-2.0, lo que lo hace apto para integración en productos. Su relevancia radica en que reduce el WER respecto al modelo base en los conjuntos de evaluación principales (FLEURS, Common Voice 17, discurso parlamentario y MediaSpeech) manteniendo una licencia permisiva, algo poco habitual en modelos ASR de alta calidad para turco.

La versión 1.0 (tag `c1.0`, noviembre de 2026) se distribuye en formato `transformers` (float16) y en CTranslate2 para su uso con faster-whisper. Existe un hermano de investigación, Kashgari Large 1.0, entrenado con más datos pero restringido a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder, 32 capas de encoder + 32 de decoder |
| Parametros totales | 1.543.490.560 (1,54 mil millones) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper large-v3: 30 s por segmento, según el modelo base) |
| Tipos de cuantizacion | float16 (transformers); CTranslate2 (faster-whisper) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 |

## Arquitectura y entrenamiento

Bitig Large 1.0 parte de openai/whisper-large-v3 y conserva su arquitectura encoder-decoder completa: 32 capas en el encoder y 32 en el decoder, con 1.543.490.560 parámetros en total. El fine-tuning se realizó únicamente sobre habla en turco con licencias que permiten uso comercial, según indica la model card. El modelo genera transcripciones con mayúsculas y puntuación, a diferencia de muchas variantes ASR que devuelven texto normalizado.

Los datos de entrenamiento citados en la model card incluyen google/fleurs y mozilla-foundation/common_voice_17_0, además de audio de otras fuentes (la model card menciona Voice of America y el corpus ISSAI en la comprobación de huellas de audio). El número total de tokens o de horas de audio de entrenamiento no está disponible en la información proporcionada, ni tampoco el detalle de si se aplicó RLHF/DPO (no aplica típicamente a ASR, pero no se confirma). El autor publica un informe completo con el protocolo, las comparaciones y las salidas del modelo por cada puntuación en el repositorio github.com/Coflazo/turkish-sa-asr.

Una innovación destacable en la presentación del modelo es la metodología rigurosa de evaluación: normalizador `tr-norm-v1` (minúsculas, sin puntuación, números escritos como palabras), decodificación con CTranslate2 en float16, beam 5 y sin timestamps, con intervalos de confianza del 95 % obtenidos por bootstrap bloqueado emparejado (10 000 remuestreos). También se realizó una comprobación de huellas de audio entre el conjunto de entrenamiento y los de test.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco con salida de texto con mayúsculas y puntuación.
- Fine-tuned desde whisper-large-v3, por lo que hereda la ventana de audio de 30 segundos por segmento del modelo base (contexto no indicado explícitamente en la información disponible).
- Compatible con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con CTranslate2 y faster-whisper para despliegue optimizado.
- Evaluado en dominios de llamadas, reuniones y medios (el modelo se describe como orientado a productos: "calls, meetings and media").
- No se indican capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo produce texto con mayúsculas y puntuación, lo que reduce el postprocesado necesario para almacenar y analizar transcripciones en un CRM o sistema de calidad.
- Actas automáticas de reuniones: al estar entrenado con audio de habla real y licencias comerciales, puede integrarse en herramientas de videoconferencia para generar transcripciones de reuniones en turco.
- Subtitulado y transcripción de medios: el modelo se ha evaluado en MediaSpeech tr y en sesiones parlamentarias, por lo que es adecuado para transcribir programas de radio, televisión o archivos audiovisuales en turco.
- Accesibilidad y dictado: integración con faster-whisper para aplicaciones de dictado o subtítulos en tiempo real en turco, aprovechando la licencia Apache-2.0 para distribución comercial.
- Análisis de discurso público e institucional: evaluación específica en sesiones parlamentarias (WorldSpeech) lo hace útil para proyectos de análisis de debates o transcripción de archivos institucionales.
- Pipelines de datos para entrenamiento de otros modelos: transcripción masiva de audio turco con fines de anotación, uso permitido por la licencia Apache-2.0.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, normalizador `tr-norm-v1`, CTranslate2 float16, beam 5, sin timestamps; `verified: false` en el model-index):

| Conjunto de evaluación | Bitig Large 1.0 | whisper-large-v3 | Diferencia (Bitig − base) |
|---|---:|---:|---:|
| FLEURS tr test (743 clips) | 4.69 | 6.05 | −1.37 [−1.85, −0.91] |
| Common Voice 17 tr test (2000) | 6.09 | 7.90 | −1.81 [−2.35, −1.30] |
| Parlamento, 10 sesiones (1000) | 9.48 | 9.59 | −0.12 [−0.42, +0.11] |
| MediaSpeech tr (1000) | 10.16 | 11.21 | −1.05 [−1.63, −0.43] |

Resultados adicionales en validación/dev declarados en el model-index:

| Conjunto de evaluación | WER (%) |
|---|---:|
| FLEURS tr validation | 5.94 |
| Common Voice 17 tr validation | 5.15 |
| WorldSpeech, 5 sesiones parlamentarias (dev) | 8.57 |

La model card indica que el informe compara Bitig con once modelos abiertos y dos APIs comerciales en los mismos conjuntos, y que 38 de sus 52 comparaciones se mantienen tras la corrección de Holm. En MediaSpeech es más preciso que el otro modelo del proyecto, Kashgari (10.16 frente a 11.28). La comprobación de huellas de audio encontró 4 de los 1000 clips de test de MediaSpeech dentro del audio de entrenamiento (3 en emisiones de Voice of America y 1 en el corpus ISSAI); sin ellos, Bitig obtiene 10.18 y whisper-large-v3 11.23. La propia model card advierte que la comprobación detecta aproximadamente 6 de cada 10 copias degradadas y que el audio de entrenamiento de Common Voice 17 y FLEURS aún no se ha comprobado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 1,54 mil millones de parámetros, en float16 los pesos ocupan aproximadamente 3,1 GB, a lo que hay que sumar memoria para activaciones y el estado del decoder.
- GPU recomendadas: no se indican en la información disponible. Por tamaño, el modelo es desplegable en GPU de consumo, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada explícitamente en la información proporcionada.
- Opciones de despliegue: transformers (float16) y CTranslate2 para faster-whisper; otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | WER FLEURS tr test | Disponibilidad |
|---|---|---|---:|---:|---|
| Bitig Large 1.0 | 1,54 B | Turco | Apache-2.0 | 4.69 | Hugging Face (turkish-sa-asr y espejo turkishai) |
| whisper-large-v3 | 1,54 B | Multilingüe | MIT | 6.05 | Hugging Face (openai) |
| Kashgari Large 1.0 | No disponible | Turco | Solo investigación | No disponible | Hugging Face (turkish-sa-asr) |

Los datos de WER de whisper-large-v3 y Kashgari proceden del informe del autor citado en la model card. No se dispone en la información proporcionada de los resultados de los once modelos abiertos y dos APIs comerciales con los que se compara Bitig en el informe completo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: propio de los modelos ASR basados en Whisper; la model card no lo cuantifica. En discurso parlamentario el modelo queda a la par con whisper-large-v3 (diferencia no significativa, intervalo que cruza cero).
- Limitaciones de idioma: el modelo está entrenado y evaluado solo en turco; no se garantiza su comportamiento en otros idiomas.
- Contaminación de datos: la comprobación de huellas de audio detectó 4 clips de test de MediaSpeech dentro del audio de entrenamiento; la comprobación solo detecta aproximadamente 6 de cada 10 copias degradadas y no se ha aplicado aún al audio de entrenamiento de Common Voice 17 y FLEURS.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio es un espejo comunitario y la model card pide citar el trabajo original; conviene conservar los ficheros LICENSE y NOTICE.
- Caveat para producción: los valores de benchmark son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; el autor publica el protocolo y las salidas en el informe para su reproducción.
- El hermano de investigación Kashgari Large 1.0 tiene restricción de uso no comercial; no debe confundirse con Bitig.

## Enlaces

- Hugging Face (espejo comunitario): https://huggingface.co/turkishai/bitig-large-v1.0
- Hugging Face (repositorio original): https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo hermano de investigación: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Informe completo y protocolo: https://github.com/Coflazo/turkish-sa-asr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
