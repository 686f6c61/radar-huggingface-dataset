# Tinigon/pyannote-diarization-community-1

## Resumen

`pyannote-diarization-community-1` es un pipeline de diarizacion de hablantes (segmentacion y asignacion de quien habla en cada momento) desarrollado por pyannote y redistribuido por el usuario Tinigon como espejo sin modificaciones del original `pyannote/speaker-diarization-community-1`. El objetivo es ingerir audio mono a 16 kHz y producir turnos de habla etiquetados por hablante, incluyendo deteccion de actividad de voz, deteccion de cambio de hablante y deteccion de habla solapada.

La version `community-1` mejora respecto a `speaker-diarization-3.1` en asignacion y conteo de hablantes, introduce la llamada diarizacion "exclusiva" para reconciliar marcas de tiempo con transcripciones y permite uso completamente offline. Es relevante porque el espejo elimina la necesidad de aceptar condiciones de usuario y de disponer de un token de Hugging Face, lo que facilita la descarga automatizada en aplicaciones como VideoOCR.

El modelo se distribuye como pipeline de `pyannote-audio` bajo licencia CC-BY-4.0. No se dispone de datos publicos sobre numero de parametros, arquitectura interna detallada ni tamano del repositorio (0.0 GB reportados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion de hablantes basado en `pyannote-audio` (componentes de VAD, deteccion de cambio de hablante y solapamiento; arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio de duracion arbitraria por ventanas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el pipeline es agnostico al idioma; los benchmarks incluyen corpus en chino, ingles y otros) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (pipeline `pyannote-audio` con pesos gestionados por la libreria) |

## Arquitectura y entrenamiento

El pipeline integra varias etapas de `pyannote-audio`: deteccion de actividad de voz, deteccion de cambio de hablante y deteccion de habla solapada, combinadas para producir la diarizacion final. La entrada es audio mono a 16 kHz; los ficheros estéreo o multicanal se convierten a mono promediando canales y las frecuencias de muestreo distintas se remuestrean automaticamente a 16 kHz.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Los benchmarks reportados cubren corpus academicos como AISHELL-4, AliMeeting, AMI, AVA-AVD, CALLHOME, DIHARD 3, Ego4D, MSDWild, RAMC, REPERE y VoxConverse, lo que sugiere entrenamiento y evaluacion sobre una coleccion amplia de dominios (reuniones, telefonia, videos egocentricos y conversaciones espontaneas). La innovacion destacada de `community-1` es la diarizacion exclusiva, que simplifica la reconciliacion con marcas de tiempo de transcripcion, junto con el uso offline.

## Capacidades

- Diarizacion de hablantes: segmenta el audio y asigna cada turno a un hablante identificado.
- Deteccion de actividad de voz (VAD).
- Deteccion de cambio de hablante (speaker change detection).
- Deteccion de habla solapada (overlapped speech detection).
- Asignacion y conteo de hablantes mejorados respecto a `speaker-diarization-3.1`.
- Diarizacion exclusiva para alinear turnos con timestamps de transcripcion.
- Procesamiento offline sin conexion a internet.
- Procesamiento en CPU por defecto y en GPU mediante `pipeline.to(torch.device("cuda"))`.
- Precarga de audio en memoria para acelerar el procesamiento.
- Hooks de progreso (`ProgressHook`) para monitorizar la ejecucion.
- No incluye generacion de texto ni transcripcion: es un componente previo a un sistema ASR.

## Casos de uso

- Transcripcion de reuniones con identificacion de participantes: el pipeline genera turnos etiquetados por hablante que se combinan con un sistema ASR para producir actas con atribucion correcta de intervenciones, aprovechando la diarizacion exclusiva para alinear timestamps.
- Analisis de llamadas de atencion al cliente: permite separar las intervenciones del agente y del cliente en grabaciones telefonicas (dominio CALLHOME), habilitando metricas de tiempo de habla y deteccion de solapamientos.
- Generacion de subtitulos con etiquetas de hablante en video: integrado en aplicaciones de procesamiento de video (como VideoOCR), asigna cada segmento de subtitulo a un hablante identificado.
- Investigacion en linguistica y ciencias sociales: cuantificacion de turnos de palabra, interrupciones y solapamientos en corpus de conversaciones espontaneas (AMI, DIHARD 3).
- Sistemas de grabacion de reuniones en entornos con multiples microfonos: la conversion automatica a mono y el remuestreo a 16 kHz simplifican la ingestion de audio heterogeneo.
- Pipelines de accesibilidad para personas con discapacidad auditiva: etiquetado de quien habla en transcripciones de clases, conferencias o juicios.
- Analisis forense o de compliance de grabaciones: segmentacion por hablante para localizar intervenciones concretas en audios largos.

## Benchmarks y rendimiento

Tasas de error de diarizacion (DER, en %) publicadas por el autor original. Procesamiento completamente automatico, sin margen de perdon y sin omitir habla solapada.

| Benchmark | legacy (3.1) | community-1 | precision-2 |
|---|---|---|---|
| AISHELL-4 | 12.2 | 11.7 | 11.4 |
| AliMeeting (channel 1) | 24.5 | 20.3 | 15.2 |
| AMI (IHM) | 18.8 | 17.0 | 12.9 |
| AMI (SDM) | 22.7 | 19.9 | 15.6 |
| AVA-AVD | 49.7 | 44.6 | 37.1 |
| CALLHOME (part 2) | 28.5 | 26.7 | 16.6 |
| DIHARD 3 (full) | 21.4 | 20.2 | 14.7 |
| Ego4D (dev.) | 51.2 | 46.8 | 39.0 |
| MSDWild | 25.4 | 22.8 | 17.3 |
| RAMC | 22.2 | 20.8 | 10.5 |
| REPERE (phase2) | 7.9 | 8.9 | 7.4 |
| VoxConverse (v0.3) | 11.2 | 11.2 | 8.5 |

`community-1` mejora a `legacy` en la mayoria de benchmarks (con una leve regresion en REPERE, de 7.9 a 8.9). `precision-2` es un modelo alojado en la nube de pyannoteAI con resultados superiores, pero requiere clave de API.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el pipeline funciona en CPU por defecto y puede moverse a cualquier GPU CUDA disponible mediante `pipeline.to(torch.device("cuda"))`.
- Compatibilidad con GPU de consumo: no se especifica un modelo concreto; al ser un pipeline de audio de tamano reducido en comparacion con LLM, es probable que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: libreria `pyannote.audio` (instalacion con `pip install pyannote.audio`); ejecucion local en CPU o GPU; opcion de version alojada en pyannoteAI cloud (`speaker-diarization-community-1-cloud`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | DER destacado | Notas |
|---|---|---|---|---|---|
| `pyannote/speaker-diarization-community-1` (este, via espejo) | Pipeline local | CC-BY-4.0 | Hugging Face, sin token en el espejo | AMI IHM 17.0, DIHARD 3 20.2 | Uso offline, diarizacion exclusiva |
| `pyannote/speaker-diarization-3.1` | Pipeline local | CC-BY-4.0 (original) | Hugging Face con token | AMI IHM 18.8, DIHARD 3 21.4 | Version legacy, peor en la mayoria de benchmarks |
| `pyannote/speaker-diarization-precision-2` | Pipeline alojado | no disponible | pyannoteAI cloud con API key | AMI IHM 12.9, DIHARD 3 14.7 | Mejor precision, requiere conexion y credenciales |

## Limitaciones y advertencias

- Es un espejo no modificado; el mantenimiento y las actualizaciones dependen del autor del espejo (Tinigon), no de pyannote.
- El rendimiento en escenarios con mucho solapamiento o audio egocentrico es limitado: DER de 44.6 en AVA-AVD y 46.8 en Ego4D.
- La regresion en REPERE (8.9 frente a 7.9 de la version 3.1) indica que la mejora no es uniforme en todos los dominios.
- No realiza transcripcion: necesita acoplarse a un sistema ASR independiente.
- No se especifican idiomas soportados; el rendimiento puede variar segun el idioma y el acento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a los autores originales de pyannote.
- El modelo no reporta parametros ni arquitectura interna, lo que dificulta estimar requisitos de recursos con precision.
- Riesgo de confusion en el conteo de hablantes en grabaciones con voces similares o ruido de fondo, comun en pipelines de diarizacion.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/Tinigon/pyannote-diarization-community-1
- Modelo original: https://huggingface.co/pyannote/speaker-diarization-community-1
- Blog de pyannote sobre community-1: https://www.pyannote.ai/blog/community-1
- Version cloud: https://hf.co/pyannote/speaker-diarization-community-1-cloud
- Blog de precision-2: https://www.pyannote.ai/blog/precision-2
- Dashboard de pyannoteAI: https://dashboard.pyannote.ai
- Tokens de Hugging Face: https://hf.co/settings/tokens
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Paper AISHELL-4: https://arxiv.org/abs/2104.03603
- Paper AVA-AVD: https://arxiv.org/abs/2111.14448
- Paper DIHARD 3: https://arxiv.org/abs/2012.01477
- Paper Ego4D: https://arxiv.org/abs/2110.07058
- Corpus AliMeeting: https://www.openslr.org/119/
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Corpus CALLHOME: https://catalog.ldc.upenn.edu/LDC2001S97
- Corpus DIHARD 3: https://catalog.ldc.upenn.edu/LDC2022S14
- Corpus MSDWild: https://github.com/X-LANCE/MSDWILD
- Corpus RAMC: https://www.openslr.org/123/
- Corpus REPERE: https://www.islrn.org/resources/360-758-359-485-0/
- Corpus VoxConverse: https://github.com/joonson/voxconverse
