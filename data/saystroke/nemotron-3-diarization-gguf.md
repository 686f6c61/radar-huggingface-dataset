# Saystroke/nemotron-3-diarization-gguf

## Resumen
Nemotron 3 Diarization es un modelo de segmentacion de hablantes (speaker diarization) desarrollado por NVIDIA, distribuido aqui en formato GGUF por el usuario Saystroke. Su tarea consiste en separar una conversacion de audio en intervalos temporales etiquetados según quien habla, lo que permite construir transcripciones con atribucion de interlocutor. El pipeline declarado es `audio-classification`.

Esta ficha corresponde a la redistribucion cuantizada a Q8_0 (108,7 MB) de la conversion original realizada por Handy Computer. El modelo base cuenta con 99.259.800 parametros según los metadatos del Hub y esta pensado para ejecutarse en runtimes compatibles con la arquitectura, como `transcribe.cpp`. Es relevante porque permite incorporar diarizacion en pipelines locales de transcripcion sin depender de servicios en la nube.

La informacion publicada no detalla la arquitectura interna, los datos de entrenamiento ni los idiomas soportados, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio-classification para diarizacion; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | 99.259.800 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica version publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (`Nemotron-3-Diarization-Q8_0.gguf`) |

## Arquitectura y entrenamiento
La informacion disponible no especifica el tipo de arquitectura (transformer, convolucional, híbrida u otra), el numero de capas, la dimension del embedding ni el mecanismo de atencion. Los metadatos del Hub indican un total de 99.259.800 parametros y un tamano de archivo Q8_0 de 108,7 MB, lo que es coherente con un modelo compacto orientado a clasificacion de audio o segmentacion temporal de hablantes.

No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens o horas de audio, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.). El repositorio es una redistribucion sin cambios de la conversion GGUF de Handy Computer sobre el modelo original `nvidia/Nemotron-3-Diarization`.

## Capacidades
- Diarizacion de hablantes: separa una conversacion en intervalos temporales etiquetados por hablante.
- Salida orientada a clasificacion de audio (`audio-classification`), apta para pipelines de transcripcion con atribucion de interlocutor.
- Integracion en runtimes compatibles con la arquitectura, como `transcribe.cpp`.
- Uso como recurso para desarrolladores en pipelines de audio locales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio generativo): no disponibles.

## Casos de uso
- Transcripcion de reuniones con atribucion de hablante: el modelo segmenta el audio en turnos etiquetados, que se combinan con un modelo de reconocimiento de voz para producir actas con "quien dijo que". Es adecuado por su tamano reducido (108,7 MB en Q8_0) y su ejecucion local.
- Actas de entrevistas y periodismo: se procesa el audio de una entrevista y se obtiene una linea temporal de intervenciones, facilitando la edicion posterior y la verificacion de citas.
- Atencion al cliente y grabaciones de call center: permite separar agente y cliente en grabaciones para analitica de calidad, con procesamiento on-premise sin enviar audio a terceros.
- Documentacion clinica o legal con grabaciones sensibles: al ejecutarse en local con `transcribe.cpp`, los datos no salen del entorno, lo que reduce el riesgo de cumplimiento en entornos con datos personales.
- Generacion de subtitulos con identificacion de interlocutor: los intervalos etiquetados se exportan a formatos de subtitulado y se anotan con el hablante correspondiente.
- Investigacion en procesamiento de voz: sirve como componente base para experimentos de segmentacion, evaluacion de metricas DER (Diarization Error Rate) o comparativas entre cuantizaciones.
- Pipelines de accesibilidad: transcripcion de podcasts o clases con identificacion de ponentes para generar versiones textuales navegables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (archivo de 108,7 MB); el consumo real depende del runtime y del audio de entrada, no disponible con precision.
- GPU recomendadas: no disponibles; por tamano, el modelo cabe en practicamente cualquier GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de memoria libre (incluidas integradas modernas en teoria, sujeto al soporte del runtime).
- Opciones de despliegue: `transcribe.cpp` (runtime indicado por el autor); otros runtimes compatibles con GGUF y la arquitectura no estan confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/nemotron-3-diarization-gguf (Q8_0) | 99,26 M | No disponible | Sin benchmarks publicados | openmdw-1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-3-Diarization (original) | 99,26 M (base) | No disponible | Sin datos en esta ficha | No disponible | Hugging Face (modelo base) |
| handy-computer/Nemotron-3-Diarization-gguf | 99,26 M (base) | No disponible | Sin datos en esta ficha | No disponible | GGUF en Hugging Face |

No se dispone de datos suficientes para comparar con otros sistemas de diarizacion de la misma categoria.

## Limitaciones y advertencias
- No hay informacion publicada sobre sesgos del modelo ni sobre su comportamiento con acentos, genero, edad o ruido de fondo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero no se documenta la tasa de error de segmentacion (DER) ni la confusion entre hablantes.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no estan especificados.
- Restricciones de licencia: la licencia es openmdw-1.1 con campo `license: other`; conviene revisar el archivo LICENSE y el NOTICE del repositorio antes de uso comercial.
- El repositorio no es del autor original: es una redistribucion de Saystroke de la conversion de Handy Computer, sin cambios. La responsabilidad de evaluacion recae en la documentacion enlazada de la conversion.
- El modelo es solo para diarizacion; para dictado o reconocimiento de voz hay que usar un modelo ASR distinto (el autor enlaza a sus speech-models).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- No se especifican requisitos de audio de entrada (frecuencia de muestreo, canales, duracion maxima), lo que puede provocar fallos de integracion si no se consulta el runtime.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Saystroke/nemotron-3-diarization-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/nemotron-3-diarization-gguf/resolve/main/Nemotron-3-Diarization-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/nemotron-3-diarization-gguf/blob/main/LICENSE
- Atribucion: https://huggingface.co/Saystroke/nemotron-3-diarization-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Conversion GGUF de Handy Computer: https://huggingface.co/handy-computer/Nemotron-3-Diarization-gguf/tree/dfb4385f5adcd8a108821404b787dbf3835b4590
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelos ASR de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
