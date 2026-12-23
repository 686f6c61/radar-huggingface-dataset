# turkish-sa-asr/kashgari-large-v1.0-ct2

## Resumen

`turkish-sa-asr/kashgari-large-v1.0-ct2` es la conversion a CTranslate2 del modelo de reconocimiento automatico del habla `kashgari-large-v1.0`, desarrollado por el proyecto turkish-sa-asr. Se trata de un modelo Whisper especializado en turco (`tr`), empaquetado para su uso con `faster-whisper` y el runtime CTranslate2, lo que reduce el consumo de memoria y mejora el throughput frente a la implementacion original en PyTorch.

El modelo resuelve la transcripcion de audio en turco con un tamano de repositorio de 3,1 GB, coherente con una variante "large" de Whisper cuantizada. Su relevancia actual radica en que ofrece una alternativa optimizada para produccion (inferencia en CPU y GPU con menor huella de memoria) frente al Whisper large original, aunque con una licencia restrictiva de evaluacion e investigacion y acceso controlado en Hugging Face.

La ficha se basa exclusivamente en la informacion disponible en la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), convertido a CTranslate2 |
| Parametros totales | no disponible (variante "large" de Whisper; cifra exacta no publicada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper usa ventanas de audio de 30 s; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos ya convertidos a CTranslate2; el tipo concreto de cuantizacion no se especifica) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | research-evaluation (uso restringido a investigacion y evaluacion) |
| Formato de pesos | CTranslate2 (modelo convertido para `faster-whisper`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper, un transformer encoder-decoder disenado para reconocimiento automatico del habla, en su variante de tamano "large". La version publicada aqui es una conversion a CTranslate2 del checkpoint `turkish-sa-asr/kashgari-large-v1.0`, lo que implica que los pesos han sido transformados y potencialmente cuantizados para ejecutarse con el runtime CTranslate2 y la libreria `faster-whisper`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas especificas mas alla de la propia conversion a CTranslate2. La model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en turco.
- Transcripcion de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Ejecucion optimizada con CTranslate2 y `faster-whisper`, con menor uso de memoria y mayor velocidad que la implementacion estandar de Whisper.
- Soporte de inferencia en CPU y GPU segun el runtime CTranslate2.
- Capacidades de traduccion, diarizacion, tool calling, agentes, vision o audio adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y llamadas en turco: el modelo convierte audio en texto para actas y busquedas posteriores, aprovechando el runtime CTranslate2 para procesar lotes de audio con menor huella de memoria.
- Subtitulado automatico de contenido audiovisual en turco: integrable en pipelines de postproduccion para generar subtitulos a partir de pistas de audio.
- Atencion al cliente con analitica de voz: transcripcion de grabaciones de call center para extraer metricas y alimentar sistemas de analisis de calidad.
- Investigacion en procesamiento del habla en turco: uso como linea base o componente de evaluacion en estudios academicos, coherente con la licencia research-evaluation.
- Prototipado de asistentes de voz en turco: integracion en aplicaciones de dictado o comandos por voz durante fases de desarrollo y evaluacion.
- Generacion de corpus etiquetados: transcripcion masiva de audio turco para construir datasets de texto o entrenar otros modelos, siempre dentro de los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,1 GB, por lo que se espera una huella en memoria del orden de varios GB, pero la cifra exacta depende de la cuantizacion aplicada en la conversion CTranslate2.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; CTranslate2 permite ejecucion en CPU y GPU, pero no se confirman modelos concretos.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2; el uso con vLLM, llama.cpp, Ollama o TGI no esta indicado para modelos ASR de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kashgari-large-v1.0-ct2 | no disponible (variante large de Whisper) | no disponible | no disponible | research-evaluation | Acceso restringido (gated) |
| Whisper large (original, OpenAI) | ~1550 M | ventanas de 30 s | benchmarks publicos de Whisper | MIT | Abierto |
| Modelos Whisper large ajustados a turco | no disponible | no disponible | no disponible | variable | variable |

Los datos de parametros y contexto del modelo original de OpenAI se incluyen como referencia general; la model card de `kashgari-large-v1.0-ct2` no proporciona cifras propias para comparar rendimiento.

## Limitaciones y advertencias

- Licencia `research-evaluation`: el uso comercial no esta permitido sin autorizacion expresa; debe revisarse el texto completo de la licencia.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Especializado unicamente en turco (`tr`); no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- No se publican datos de sesgos, composicion del dataset ni evaluaciones de robustez.
- La cuantizacion aplicada en la conversion a CTranslate2 puede degradar ligeramente la precision respecto al modelo base; no se documenta el impacto.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0-ct2
- Modelo base: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Organizacion: https://huggingface.co/turkish-sa-asr
- Runtime CTranslate2: https://github.com/OpenNMT/CTranslate2
- Libreria faster-whisper: https://github.com/SYSTRAN/faster-whisper
