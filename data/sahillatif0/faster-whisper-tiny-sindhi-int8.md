# sahillatif0/faster-whisper-tiny-sindhi-int8

## Resumen

faster-whisper-tiny-sindhi-int8 es una version cuantizada a INT8 en formato CTranslate2 del modelo sahillatif0/whisper-tiny-sindhi, un ajuste fino de Whisper Tiny especializado en reconocimiento automatico del habla (ASR) en sindhi, una lengua indoaria escrita en alfabeto perso-arabe. Lo publica el usuario sahillatif0 y su proposito es ofrecer transcripcion de voz en sindhi en entornos con recursos muy limitados: CPU, dispositivos moviles o edge.

El repositorio ocupa 43,9 MB en cuantizacion INT8, aproximadamente 17 veces menos que una variante Medium INT8 y 5,7 veces menos que una Small INT8 del mismo autor. El modelo parte de Whisper Tiny (arquitectura encoder-decoder transformer de OpenAI) y se ha ajustado sobre el conjunto de datos google/fleurs para el idioma sd. Su relevancia radica en que el Whisper Tiny original obtiene un WER superior al 100 % en sindhi, mientras que este ajuste alcanza un 28,93 % de WER en clips puros de sindhi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Tiny (encoder-decoder transformer) convertida a CTranslate2 |
| Parametros totales | No disponible (heredados de Whisper Tiny; el repo pesa 43,9 MB en INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | INT8 (CTranslate2); el modelo padre esta en FP16 |
| Idiomas soportados | Sindhi (sd) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (INT8) para faster-whisper |

## Arquitectura y entrenamiento

El modelo es una conversion a CTranslate2 con cuantizacion INT8 de sahillatif0/whisper-tiny-sindhi, que a su vez es un ajuste fino de Whisper Tiny. Whisper emplea una arquitectura encoder-decoder de tipo transformer que recibe espectrogramas de audio y genera tokens de texto; el ajuste se ha realizado sobre el dataset google/fleurs en sindhi. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica es la cuantizacion INT8 mediante CTranslate2, que reduce el modelo a 43,9 MB y permite inferencia en CPU y dispositivos edge con faster-whisper. La model card recomienda parametros de decodificacion especificos (beam_size=5, no_repeat_ngram_size=6, repetition_penalty=1.05) para evitar repeticiones en la salida.

## Capacidades

- Reconocimiento automatico del habla (ASR) en sindhi con alfabeto perso-arabe.
- Transcripcion de audio con segmentacion temporal y marcas de tiempo por segmento.
- Inferencia en CPU con cuantizacion INT8 y bajo consumo de memoria (43,9 MB).
- Decodificacion configurable con beam search y control de repeticiones.
- Integracion con la libreria faster-whisper.
- No soporta tool calling, agentes, vision ni audio multimodal mas alla de la transcripcion.

## Casos de uso

- Transcripcion de audio en dispositivos moviles o edge: el modelo ocupa 43,9 MB en INT8 y funciona en CPU, lo que permite transcribir notas de voz en sindhi sin conexion.
- Subtitulado de contenido audiovisual en sindhi: la salida segmentada con marcas de tiempo facilita generar subtitulos para videos y programas locales.
- Sistemas de atencion al ciudadano en sindhi: se puede integrar en aplicaciones de voz para transcripcion de consultas en zonas con recursos limitados.
- Archivado y digitalizacion de grabaciones historicas en sindhi: permite convertir entrevistas y registros orales a texto para busqueda posterior.
- Pipelines de datos para investigacion linguistica: transcripcion masiva de corpus orales en sindhi para estudios o para reentrenar modelos mayores.
- Aplicaciones de accesibilidad: dictado por voz en sindhi en editores de texto o herramientas de comunicacion para personas con movilidad reducida.
- Prototipado rapido en CPU: al no requerir GPU, sirve para validar flujos de ASR en sindhi antes de escalar a modelos Small o Medium del mismo autor.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo padre en FP16 (sahillatif0/whisper-tiny-sindhi) evaluado sobre FLEURS sd_in test con n=980:

| Conjunto | WER | CER |
|---|---|---|
| Sindhi puro (n=737) | 28,93 % | 11,38 % |
| Todos los clips (n=980, beam 5) | 32,86 % | 14,53 % |

Como referencia, la model card indica que el Whisper Tiny base obtiene un WER superior al 100 % en este mismo idioma. No se han publicado resultados especificos para la version INT8 en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio pesa 43,9 MB en INT8, por lo que la huella de memoria es minima y cabe en cualquier equipo.
- GPU: no es necesaria; el modelo esta pensado para CPU. Funciona tambien en GPU si se desea mayor velocidad.
- Consumer GPU: cabe en cualquier GPU consumer, aunque su uso previsto es CPU y edge.
- Despliegue: faster-whisper con device="cpu" y compute_type="int8"; el formato CTranslate2 es compatible con el servidor de inferencia de CTranslate2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| faster-whisper-tiny-sindhi-int8 | 43,9 MB | sd | apache-2.0 | Version INT8 de Whisper Tiny ajustada a sindhi; minimo consumo |
| sahillatif0/whisper-tiny-sindhi | 79,5 MB (FP16) | sd | apache-2.0 | Modelo padre sin cuantizar |
| faster-whisper-small-sindhi-int8 | 249,6 MB | sd | apache-2.0 | Variante Small INT8 del mismo autor; mayor precision |
| faster-whisper-medium-sindhi-int8 | 738 MB | sd | apache-2.0 | Variante Medium INT8; maxima precision del autor |

## Limitaciones y advertencias

- El modelo solo cubre sindhi; no es multilingue.
- Whisper Tiny tiene una capacidad limitada de parametros, por lo que la precision (28,93 % de WER en sindhi puro) es inferior a la de variantes Small o Medium del mismo autor.
- La version INT8 puede introducir degradaciones menores respecto al modelo padre FP16; no se han publicado metricas propias de la cuantizacion.
- Riesgo de alucinacion y repeticiones en pasajes de audio ruidoso o silencioso; la model card recomienda usar no_repeat_ngram_size y repetition_penalty.
- Procesa ventanas de audio de 30 segundos, lo que limita la transcripcion de grabaciones largas sin segmentacion previa.
- Licencia Apache 2.0: permite uso comercial con atribucion y manteniendo el aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sahillatif0/faster-whisper-tiny-sindhi-int8
- Modelo padre: https://huggingface.co/sahillatif0/whisper-tiny-sindhi
- Variante Small: https://huggingface.co/sahillatif0/faster-whisper-small-sindhi-int8
- Variante Medium: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- TTS complementario: https://huggingface.co/sahillatif0/sindhi-tts
- GitHub: https://github.com/Sahillatif0/sindhi-asr
- Dataset: https://huggingface.co/datasets/google/fleurs
