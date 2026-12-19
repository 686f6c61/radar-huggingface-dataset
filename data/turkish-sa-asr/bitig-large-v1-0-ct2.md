# turkish-sa-asr/bitig-large-v1.0-ct2

## Resumen

Bitig Large 1.0 CT2 es la conversion a CTranslate2 del modelo de reconocimiento automatico del habla (ASR) Bitig Large 1.0, desarrollado por turkish-sa-asr y afinado a partir de whisper-large-v3 exclusivamente con datos de licencia comercial. Su proposito es ofrecer transcripcion de audio en turco con una precision superior a la del Whisper original, manteniendo la compatibilidad con el ecosistema faster-whisper para despliegues de baja latencia.

El modelo emplea la arquitectura encoder-decoder de Whisper en precision float16 y se distribuye en formato CTranslate2, lo que permite cargarlo directamente por nombre desde faster-whisper. El repositorio ocupa 3,1 GB y esta pensado para entornos de produccion donde se necesita inferencia rapida en GPU o CPU sin depender de los pesos originales en safetensors.

Su relevancia actual radica en que cubre un nicho poco atendido, el ASR de alta calidad en turco, con licencia Apache-2.0 y una mejora consistente en WER frente a whisper-large-v3 en cuatro conjuntos de evaluacion distintos, incluidos dominios dificiles como el parlamento turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16; int8 (indicado para CPU) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (ct2) |

## Arquitectura y entrenamiento

Bitig Large 1.0 es un fine-tuning de whisper-large-v3 sobre datos con licencia comercial, segun indica la model card. La version publicada en este repositorio es la conversion a CTranslate2 en float16, con los mismos pesos que la carpeta `ct2/` del repositorio principal. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta distribucion es el formato CTranslate2, que habilita la carga directa mediante faster-whisper y permite ejecutar el modelo con cuantizacion int8 en CPU o float16 en GPU. La model card advierte de una dependencia concreta: es necesario instalar `av<19`, porque PyAV 19 rompe faster-whisper 1.2.1.

## Capacidades

- Transcripcion de voz a texto en turco con marcas de tiempo opcionales (la model card usa `without_timestamps=True` en los ejemplos de evaluacion).
- Decodificacion con busqueda por haz (`beam_size=5` en los scripts de referencia).
- Inferencia en GPU con float16 y en CPU con int8.
- Integracion nativa con faster-whisper mediante carga por nombre de repositorio.
- No se documentan capacidades de traduccion, vision, audio multimodal, tool calling ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en turco: el modelo procesa audio con busqueda por haz y puede integrarse en pipelines que generen actas automaticas, aprovechando su WER de 4,69 en FLEURS tr.
- Subtitulado de contenido audiovisual: la opcion de marcas de tiempo permite alinear transcripciones con video para plataformas turcas.
- Analisis de discurso parlamentario: con un WER de 9,48 en el conjunto del parlamento turco, es adecuado para indexar y buscar intervenciones en actas oficiales.
- Atencion al cliente por voz: la inferencia en float16 con faster-whisper reduce la latencia lo suficiente para transcribir llamadas en tiempo casi real.
- Generacion de datos etiquetados: al estar entrenado solo con datos de licencia comercial, sus transcripciones pueden usarse para construir corpus turcos con menos riesgo legal.
- Despliegue en servidores sin GPU: la cuantizacion int8 permite ejecutar la transcripcion en CPU para volumenes moderados de audio.
- Investigacion en ASR turco: los scripts de evaluacion y el informe completo en el repositorio de GitHub facilitan la reproducibilidad de los resultados.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card, obtenidos con `language="tr"`, `beam_size=5` y `without_timestamps=True`:

| Conjunto de evaluacion | Bitig Large 1.0 CT2 | whisper-large-v3 |
|---|---|---|
| FLEURS tr | 4,69 | 6,05 |
| Common Voice 17 tr | 6,09 | 7,90 |
| Parlamento turco | 9,48 | 9,59 |
| MediaSpeech tr | 10,16 | 11,21 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 3,1 GB en float16, por lo que la inferencia en GPU requiere del orden de esa cifra mas el overhead de activaciones.
- GPU recomendadas: no se especifican en la informacion disponible; cualquier GPU con al menos ~4 GB de VRAM deberia poder cargar los pesos en float16.
- Compatibilidad con GPU de consumo: probable en tarjetas como RTX 3060 o superiores, aunque no esta confirmado en la documentacion.
- Opciones de despliegue: faster-whisper (metodo documentado), con soporte de CTranslate2 para GPU (float16) y CPU (int8).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS tr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitig Large 1.0 CT2 | no disponible | no disponible | 4,69 | Apache-2.0 | Hugging Face (ct2) |
| whisper-large-v3 | no disponible | no disponible | 6,05 | MIT (Whisper) | Hugging Face |
| Bitig Large 1.0 (original) | no disponible | no disponible | 4,69 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta turco; no se documenta comportamiento multilingue.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio con ruido o silencios largos; no se cuantifica en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los terminos de Common Voice 27 exigen marcar las transcripciones generadas con datos de ese corpus como generadas por maquina.
- Dependencia fragil: es obligatorio instalar `av<19` para que faster-whisper 1.2.1 funcione correctamente.
- Los resultados de WER se obtuvieron con una configuracion concreta (`beam_size=5`, sin timestamps); otros ajustes pueden degradar la precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0-ct2
- Modelo base: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Informe y scripts de evaluacion: https://github.com/Coflazo/turkish-sa-asr
