# turkish-sa-asr/kashgari-large-v1.0

## Resumen

kashgari-large-v1.0 es un modelo de reconocimiento automatico del habla (ASR) especializado en turco, desarrollado por el colectivo turkish-sa-asr. Se trata de un ajuste fino de openai/whisper-large-v3 sobre un corpus que combina FLEURS, Common Voice 17.0 y WorldSpeech, con el objetivo de reducir la tasa de error de palabra (WER) en turco respecto al modelo base multilingue. Con 1.543 millones de parametros, hereda la arquitectura encoder-decoder transformer de Whisper y su ventana de contexto de audio de 30 segundos.

El modelo resulta relevante porque el turco es una lengua aglutinante con morfologia compleja, lo que penaliza los sistemas ASR multilingues genericos. Los resultados declarados por el autor sitúan el WER en el rango del 4,5 al 5,7 por ciento en los conjuntos de evaluacion, una mejora sustancial frente a lo que suele obtenerse con Whisper large-v3 sin ajuste especifico. Ademas, se distribuye con soporte para ctranslate2 y faster-whisper, lo que facilita su despliegue en produccion con inferencia acelerada.

La principal advertencia es su licencia: se publica bajo terminos de "research-evaluation" y el acceso es restringido (gated), por lo que requiere aceptar condiciones en Hugging Face y no esta pensado para uso comercial sin autorizacion explicita. El repositorio ocupa 7,3 GB y acumula 18 descargas y 5 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (heredada de Whisper) |
| Tipos de cuantizacion | no disponible (compatible con ctranslate2/faster-whisper, que admiten int8 y float16) |
| Idiomas soportados | turco (tr) |
| Licencia | research-evaluation (acceso restringido) |
| Formato de pesos | safetensors; compatible con ctranslate2 |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder con atencion multitarea que procesa espectrogramas de mel de 30 segundos y genera transcripciones autorregresivamente. El ajuste fino se realizo sobre un dataset compuesto por google/fleurs (tr_tr), mozilla-foundation/common_voice_17_0 (tr) y disco-eth/WorldSpeech, segun declara la model card. No se especifica en la informacion disponible el numero exacto de tokens de audio, la composicion porcentual del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica del modelo reside en su empaquetado para CTranslate2 y faster-whisper, lo que permite decodificacion con cuantizacion int8 y un throughput notablemente superior al de transformers puro. La model card menciona una normalizacion de texto propia para el calculo del WER, denominada "tr-norm-v1", que probablemente unifica variantes ortograficas y puntuacion del turco para hacer comparable la metrica. No se detallan tecnicas de decodificacion especulativa ni attention linear.

## Capacidades

- Transcripcion de voz a texto en turco, incluyendo habla espontanea y lectura de textos.
- Reconocimiento robusto en dominios formales (sesiones parlamentarias de WorldSpeech) y en corpus de lectura (FLEURS, Common Voice).
- Compatibilidad con el pipeline automatic-speech-recognition de transformers.
- Exportacion a CTranslate2 para inferencia con faster-whisper.
- Manejo de audio de hasta 30 segundos por segmento, con posibilidad de chunking para audios mas largos.
- No dispone de capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingue limitada exclusivamente al turco; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de reuniones y actas corporativas en turco: el modelo puede procesar segmentos de 30 segundos y concatenarse para reuniones completas, con WER declarado por debajo del 6 por ciento en habla formal.
- Subtitulado automatico de contenido audiovisual turco: la exportacion a faster-whisper permite generar subtitulos en tiempo casi real con cuantizacion int8 en GPU de gama media.
- Atencion al cliente basada en voz: integrado en un pipeline de ASR previo a un LLM, transcribe llamadas en turco para su analisis y enrutamiento posterior.
- Investigacion linguistica y sociolinguistica: la disponibilidad sobre Common Voice y FLEURS facilita la comparacion de variedades del turco y la evaluacion de sesgos dialectales.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos de habla turca.
- Analisis de sesiones parlamentarias y debates publicos: el modelo se evaluo especificamente sobre WorldSpeech, lo que lo hace adecuado para transcripcion de discurso politico formal.
- Preprocesamiento para datasets de voz: puede usarse para transcribir grandes volumenes de audio turco antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), metrica WER con normalizacion "tr-norm-v1":

| Dataset | Config | Split | WER (%) |
|---|---|---|---|
| FLEURS | tr_tr | validation | 5,27 |
| FLEURS | tr_tr | test | 4,53 |
| Common Voice 17.0 | tr | validation | 4,56 |
| WorldSpeech (5 sesiones parlamentarias reservadas) | tr_tr | dev | 5,67 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (CER, RTF, latencia).

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3-4 GB para los pesos del modelo (1,54 mil millones de parametros a 2 bytes por parametro), mas overhead de activaciones y buffers de audio.
- VRAM estimada en int8 (ctranslate2): en torno a 1,6-2,5 GB, lo que permite ejecucion en GPU consumer de gama media.
- GPU recomendadas: NVIDIA RTX 3060/4060 o superiores para uso en tiempo real; A100/H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en modelos con 6 GB o mas de VRAM, e incluso en CPU con ctranslate2 int8 a velocidades moderadas.
- Opciones de despliegue: transformers, CTranslate2, faster-whisper; no se declara soporte explicito para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kashgari-large-v1.0 | 1.543 M | 30 s | turco | research-evaluation (gated) | Hugging Face, restringido |
| openai/whisper-large-v3 | 1.550 M | 30 s | multilingue (99 idiomas) | MIT (open source) | Abierto |
| whisper-large-v3-turbo | 809 M | 30 s | multilingue | MIT | Abierto |

Frente a whisper-large-v3, kashgari-large-v1.0 ofrece presumiblemente mejor WER en turco a costa de perder cobertura multilingue y quedar restringido a investigacion. whisper-large-v3-turbo es mas ligero y rapido, pero no esta especializado en turco. No se dispone de datos de WER comparables de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "research-evaluation": no se autoriza el uso comercial sin permiso explicito del autor; el acceso es gated y requiere aceptar condiciones.
- Sesgos potenciales derivados de los corpus de entrenamiento (Common Voice, FLEURS y WorldSpeech), que pueden sobrerrepresentar determinados registros y acentos.
- Riesgo de alucinacion en audio con ruido, silencios largos o musica, comportamiento comun en la familia Whisper.
- Limitacion a un unico idioma: no transcribe correctamente otras lenguas y puede forzar salidas en turco ante audio extranjero.
- Ventana de audio fija de 30 segundos; audios mas largos requieren segmentacion manual o mediante pipeline.
- Los resultados de WER son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan en la informacion disponible el volumen de datos de entrenamiento ni posibles tecnicas de mitigacion de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de referencia (arxiv:2605.09167): https://arxiv.org/abs/2605.09167
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
