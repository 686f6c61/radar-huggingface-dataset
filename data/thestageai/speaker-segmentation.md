# TheStageAI/speaker-segmentation

## Resumen

Speaker Segmentation (on-device) es un paquete de inferencia en dispositivo del modelo de segmentación de hablantes `pyannote/segmentation-3.0`, distribuido por TheStage AI. El modelo original, desarrollado por pyannote, resuelve la tarea de segmentación de hablantes: dado un fragmento corto de audio, indica trama a trama qué hablante local está hablando, incluyendo solapamientos de voz. Es la etapa de segmentación dentro de un pipeline de diarización; por sí solo no asigna identidades de hablante a lo largo de una grabación completa.

TheStage AI no entrena un modelo nuevo, sino que cuantiza y empaqueta el modelo de pyannote en formatos ejecutables en dispositivo: un paquete Core ML para Apple (macOS e iOS) y una compilación portable de CPU para Android. El objetivo es ejecutar la segmentación localmente, sin enviar audio a la nube, en aplicaciones móviles y de escritorio. El repositorio ocupa aproximadamente 0,1 GB e incluye los motores cifrados que el SDK de TheStage descarga, cachea y abre en tiempo de ejecución.

La relevancia actual radica en la demanda de procesamiento de audio privado en el propio dispositivo y en la disponibilidad de un camino de migración: la propia model card recomienda, para aplicaciones nuevas de diarización, usar `TheStageAI/Nemotron-3-Diarization` junto con `TheStageAI/speaker-id-v2`, y mantiene este repositorio para aplicaciones construidas sobre el modelo de segmentación anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base pyannote/segmentation-3.0, empaquetado como Core ML y compilacion CPU) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de audio; 10 s en el modelo original |
| Tipos de cuantizacion | Cuantizacion aplicada por TheStage AI; tipos concretos no disponibles |
| Idiomas soportados | No disponible (depende del modelo base; la segmentacion es acustica, no linguistica) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.thestage`, `engines.zip`) para Apple; `engines.zip` CPU para Android; motores cifrados gestionados por el SDK |

## Arquitectura y entrenamiento

El modelo subyacente es `pyannote/segmentation-3.0`, un segmentador de hablantes de pyannote. La entrada es audio mono a 16 kHz en ventanas fijas (10 s en el modelo original) y la salida es actividad de hablante por trama, con seguimiento de hasta 3 hablantes por ventana, incluyendo habla solapada. La arquitectura interna del modelo base no se detalla en la informacion proporcionada; el paquete de TheStage AI no modifica el diseno del modelo, sino que lo cuantiza y lo exporta a formatos ejecutables en dispositivo.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion destacable del paquete es la ingenieria de despliegue: empaquetado Core ML para Apple Silicon, compilacion CPU portable para Android, motores cifrados resueltos por el SDK y ejecucion completamente local. El SDK de Apple resuelve la revision por si mismo (revision `v1.4` para macOS/iOS), por lo que debe dejarse el parametro `revision` sin definir.

## Capacidades

- Segmentacion de hablantes trama a trama dentro de una ventana de audio, incluyendo habla solapada.
- Seguimiento de hasta 3 hablantes por ventana en el modelo original.
- Deteccion de actividad de voz como subproducto de la segmentacion (pipeline `voice-activity-detection`).
- Ejecucion completamente en dispositivo: inferencia local sin envio de audio a servidores.
- Soporte de Apple Silicon (macOS e iOS) mediante Core ML y de Android mediante compilacion CPU portable.
- Integracion con el SDK de TheStage: descarga, cache y apertura de motores cifrados mediante token de acceso.
- No realiza identificacion de hablante a lo largo de una grabacion ni etiquetado de "quien dijo que"; para eso requiere un pipeline de diarizacion completo.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Diarizacion en aplicaciones moviles: integrado como etapa de segmentacion dentro de un pipeline de diarizacion en iOS o Android, permite dividir el audio en turnos de habla antes de agrupar voces, con todo el procesamiento en el dispositivo.
- Transcripcion de reuniones con separacion de hablantes: combinado con un motor de reconocimiento de voz local, el segmentador aporta las fronteras de turno para etiquetar cada fragmento transcrito con el hablante correspondiente.
- Notas de voz y grabaciones de entrevistas: en aplicaciones de grabacion en macOS o iOS, el modelo detecta quien habla y cuando en ventanas de 10 s, habilitando resumenes o indices por hablante sin subir el audio a la nube.
- Cumplimiento y privacidad en entornos sanitarios o legales: al ejecutarse en dispositivo, el audio de pacientes o clientes no sale del terminal, lo que facilita el cumplimiento de requisitos de proteccion de datos.
- Analisis de llamadas en centros de contacto con procesamiento local: segmentacion de turnos de agente y cliente en dispositivos o estaciones de trabajo, reduciendo costes de infraestructura y latencia.
- Deteccion de actividad de voz en asistentes de voz: el modelo puede filtrar silencio y ruido antes de activar el reconocimiento de voz, ahorrando bateria y computo en moviles.
- Herramientas de accesibilidad: subtitulado en tiempo real con indicacion de cambio de hablante en dispositivos Apple, sin conexion de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion en dispositivo (CPU, GPU o Neural Engine segun plataforma), no para GPU de servidor.
- GPU recomendadas: no aplica en el sentido habitual; en Apple se ejecuta sobre Apple Silicon mediante Core ML (CPU, GPU o Neural Engine); en Android sobre CPU.
- Cabe en GPU de consumo: el diseno apunta a dispositivos moviles y equipos Apple Silicon, por lo que el consumo de recursos es reducido, aunque no se publican cifras concretas de memoria.
- Opciones de despliegue: SDK de TheStage para Apple (`github.com/TheStageAI/AppleSDK`) y para Android (`github.com/TheStageAI/AndroidSDK`); los motores se cargan a traves del SDK con un token de acceso de `app.thestage.ai`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/speaker-segmentation | No disponible | Ventanas de 10 s | Segmentacion de hablantes en dispositivo | MIT | Hugging Face, motores cifrados via SDK |
| pyannote/segmentation-3.0 | No disponible | Ventanas de 10 s | Segmentacion de hablantes | MIT | Hugging Face |
| TheStageAI/Nemotron-3-Diarization | No disponible | No disponible | Diarizacion completa (recomendado por TheStage para apps nuevas) | No disponible | Hugging Face |
| TheStageAI/speaker-id-v2 | No disponible | No disponible | Identificacion de hablante | No disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo realiza segmentacion dentro de una ventana; no identifica hablantes de forma consistente a lo largo de una grabacion completa. Para diarizacion completa hay que combinarlo con un modulo de identificacion.
- Limite de 3 hablantes por ventana en el modelo original; escenas con mas hablantes simultaneos pueden degradar la salida.
- Entrada restringida a audio mono a 16 kHz en ventanas fijas; el preprocesado incorrecto del audio afecta a la calidad de la segmentacion.
- Los motores estan cifrados y no estan pensados para cargarse directamente: requieren el SDK de TheStage y un token de acceso, lo que introduce dependencia de un proveedor externo y de su plataforma.
- La licencia del paquete es MIT, heredada de pyannote/segmentation-3.0, pero el uso practico esta condicionado por los terminos del SDK de TheStage y el acceso a `app.thestage.ai`; conviene revisar las condiciones del servicio antes de un despliegue comercial.
- No es una version oficial de pyannote; TheStage AI produce el empaquetado y no se hace responsable de la paridad exacta con el modelo original.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a un modelo discriminativo) ni evaluacion multilingue.
- El repositorio tiene un uso muy bajo (7 descargas, 0 likes) y la propia model card lo presenta como mantenido por compatibilidad con aplicaciones antiguas, lo que sugiere que no recibira mejoras activas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/speaker-segmentation
- Modelo base: https://huggingface.co/pyannote/segmentation-3.0
- Modelo de diarizacion recomendado: https://huggingface.co/TheStageAI/Nemotron-3-Diarization
- Modelo de identificacion de hablante: https://huggingface.co/TheStageAI/speaker-id-v2
- Plataforma TheStage: https://app.thestage.ai
- SDK para Apple: https://github.com/TheStageAI/AppleSDK
- SDK para Android: https://github.com/TheStageAI/AndroidSDK
- Documentacion: https://docs.thestage.ai
- Coleccion de modelos en dispositivo: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- Cuenta en X: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
