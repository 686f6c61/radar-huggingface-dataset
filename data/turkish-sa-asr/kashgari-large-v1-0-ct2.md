# turkish-sa-asr/kashgari-large-v1.0-ct2

## Resumen

Kashgari large v1.0 CT2 es la conversión a CTranslate2 del modelo de reconocimiento automático del habla (ASR) `turkish-sa-asr/kashgari-large-v1.0`, especializado en turco. Está pensado para su uso con el ecosistema `faster-whisper`, que permite ejecutar modelos basados en Whisper con inferencia acelerada sobre CPU y GPU mediante el motor CTranslate2. El autor es la organización `turkish-sa-asr`, centrada en ASR para turco.

El modelo deriva de una arquitectura Whisper de tipo large (el nombre "large" y el tamaño del repositorio, 3,1 GB, son coherentes con un modelo de esa familia, aunque no se detallan los parámetros exactos). Su relevancia radica en ofrecer una alternativa optimizada para transcripción en turco con un runtime de alto rendimiento, si bien su licencia es de solo investigación y el acceso está restringido (gated), lo que limita su uso en producción comercial.

La información pública disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni especificaciones finas más allá de lo que indican los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (familia large), convertida a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio típica de Whisper, 30 s, no confirmada explícitamente) |
| Tipos de cuantizacion | no disponible (formato CTranslate2; el repo ocupa 3,1 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | research-evaluation (solo investigación/evaluación) |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para transcripción y traducción de voz, adaptado aquí al turco. La versión publicada es una conversión a CTranslate2 del modelo original `turkish-sa-asr/kashgari-large-v1.0`, lo que permite ejecutarlo con `faster-whisper` y aprovechar optimizaciones de inferencia (cuantización, kernels optimizados) sobre CPU y GPU.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino supervisado o técnicas de alineación como RLHF/DPO. Tampoco consta información sobre innovaciones técnicas específicas más allá de la propia conversión a CTranslate2.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco.
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con `faster-whisper` y CTranslate2 para inferencia optimizada.
- No se documentan capacidades de traducción, diarización, tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo convierte audio en texto para actas o búsqueda posterior, aprovechando la aceleración de CTranslate2 en CPU/GPU.
- Subtitulado de contenido audiovisual en turco: generación de transcripciones con marcas temporales mediante `faster-whisper`.
- Análisis de atención al cliente: transcripción de grabaciones de call centers turcos para su posterior análisis de calidad o sentimiento.
- Investigación lingüística y corpus de habla turca: creación de datasets transcritos en entornos académicos, coherente con la licencia de solo investigación.
- Prototipado de asistentes de voz en turco: integración en pipelines de ASR para experimentación con interfaces conversacionales.
- Evaluación comparativa de sistemas ASR en turco: uso como referencia en estudios de benchmarking dentro de un marco de investigación.
- Indexación de archivos de audio y podcast en turco: conversión a texto para búsqueda semántica en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,1 GB, por lo que en precisión completa o cuantizada en CTranslate2 puede requerir del orden de varios GB de memoria.
- GPU recomendadas: no especificadas; por familia Whisper large suele ejecutarse en GPU con 8-16 GB de VRAM, aunque no hay datos confirmados para esta conversión.
- Compatibilidad con GPU de consumo: probable en GPUs con suficiente VRAM (por ejemplo, RTX 3090/4090), no confirmado.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2; también es posible ejecución en CPU con cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| kashgari-large-v1.0-ct2 | no disponible (familia Whisper large) | no disponible | research-evaluation | gated, solo investigación |
| Whisper large v3 (OpenAI) | ~1,55 B | ventana de audio de 30 s | MIT | público |
| Whisper large v3 turbo (OpenAI) | ~809 M | ventana de audio de 30 s | MIT | público |

Nota: los datos de Whisper large v3 y turbo corresponden a la familia estándar de OpenAI; no se dispone de datos de rendimiento específicos del modelo turco para comparar numéricamente.

## Limitaciones y advertencias

- Licencia de solo investigación/evaluación: no está permitido el uso comercial sin autorización adicional.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Especializado únicamente en turco; no se garantiza rendimiento en otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real frente a otros modelos ASR no está verificado.
- Riesgo de alucinación inherente a modelos Whisper en segmentos de audio ambiguos o con ruido.
- Escasez de documentación sobre datos de entrenamiento y sesgos potenciales.
- Ventana de contexto de audio limitada (típica de Whisper, no confirmada explícitamente) para audios muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0-ct2
- Modelo base: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Librería CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
