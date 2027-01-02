# Saystroke/cohere-transcribe-2.0-gguf

## Resumen

Cohere Transcribe 2.0 en formato GGUF es una redistribución cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario Saystroke dentro de su catálogo de modelos de voz para la aplicación de transcripción local Saystroke. El paquete ofrece los pesos originales convertidos a GGUF con cuantización Q8_0 y un tamaño en disco de 2,35 GB, pensado para ejecutarse con el runtime transcribe.cpp en equipos de escritorio sin necesidad de GPU dedicada.

El modelo resuelve transcripción de voz a texto multilingüe en 14 idiomas, con detección automática del idioma y generación de timestamps, en un flujo de "transcripción tras la grabación": el usuario graba audio y obtiene la transcripción al detener la captura. Su relevancia ahora radica en que permite inferencia local y privada de un modelo de 2,1B parámetros en un formato portable (GGUF) compatible con runtimes ligeros, algo poco habitual en modelos de ASR de este tamaño.

Es importante señalar que se trata de una redistribución sin cambios del GGUF de handy-computer, no de un desarrollo propio de Saystroke; los datos de precisión proceden de mediciones del conversor original y no han sido reproducidos de forma independiente por el redistribuidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2,1B (2.147.302.279 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo cohere-transcribe-2.0-Q8_0.gguf, 2,35 GB) |
| Runtime | transcribe.cpp |
| Tarea | automatic-speech-recognition (voz a texto) |
| Modelo base | CohereLabs/cohere-transcribe-2.0 |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base (tipo de encoder de audio, decoder, atencion o mecanismo de alineacion para timestamps), ni datos sobre volumen de entrenamiento, composicion del dataset o tecnicas de ajuste como RLHF o DPO. La model card solo indica que se trata de un modelo de reconocimiento automatico del habla de 2,1B parametros con deteccion automatica de idioma y salida con timestamps.

La unica innovacion documentada en este paquete es de despliegue, no de entrenamiento: la conversion a GGUF en cuantizacion Q8_0 para ejecutarse sobre transcribe.cpp, un runtime orientado a inferencia local de modelos de voz. El proceso de conversion fue realizado por handy-computer y redistribuido sin modificaciones por Saystroke, con verificacion mediante hash SHA-256 del archivo de pesos.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe.
- Deteccion automatica del idioma del audio sin necesidad de indicarlo manualmente.
- Generacion de timestamps junto con la transcripcion.
- Flujo de transcripcion tras la grabacion: captura de audio y transcripcion al detener la grabacion.
- Inferencia completamente local en el equipo del usuario, sin envio de audio a servicios externos.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni razonamiento multi-paso; el modelo es exclusivamente de ASR.

## Casos de uso

- Notas de reuniones y actas: grabar una reunion y obtener la transcripcion con timestamps al finalizar, lo que facilita localizar intervenciones por marca temporal y revisar acuerdos sin escuchar el audio completo.
- Subtitulado y transcripcion de contenido audiovisual: generar subtitulos en el idioma original para videos, podcasts o clases grabadas, con marcas de tiempo que se alinean directamente con el montaje.
- Dictado local en el puesto de trabajo: transcribir notas de voz en espanol, ingles, frances u otros idiomas soportados sin salida de datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Documentacion clinica o legal dictada: transcripcion de dictados en un equipo local con cuantizacion Q8_0 y runtime transcribe.cpp, evitando el envio de audio sensible a terceros.
- Accesibilidad: conversion a texto de grabaciones para personas con dificultades auditivas, aprovechando la salida con timestamps para sincronizar con el audio.
- Investigacion cualitativa: transcripcion de entrevistas en varios idiomas (por ejemplo, espanol y portugues, o ingles y aleman) con un unico modelo y deteccion automatica de idioma, reduciendo el trabajo manual de segmentacion por idioma.
- Integracion en aplicaciones de escritorio: incrustar el GGUF mediante transcribe.cpp en herramientas nativas que necesiten transcripcion offline sin dependencias de servicios externos.

## Benchmarks y rendimiento

Los resultados proceden de las mediciones del conversor original (handy-computer) para esta cuantizacion; Saystroke no las ha reproducido de forma independiente. Se mide la tasa de error por palabra (WER), donde valores menores son mejores.

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 1,37% |
| FLEURS · en | 3,27% |
| FLEURS · fr | 3,68% |
| FLEURS · de | 3,31% |
| FLEURS · it | 1,99% |
| FLEURS · es | 2,92% |
| FLEURS · pt | 3,54% |
| FLEURS · el | 5,32% |
| FLEURS · nl | 4,48% |
| FLEURS · pl | 3,72% |
| FLEURS · vi | 4,15% |
| FLEURS · ar | 9,19% |

No constan resultados para chino, japones ni coreano en la informacion disponible. Comparar siempre sobre el mismo idioma y conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 pesa 2,35 GB en disco; con la cuantizacion Q8_0 los pesos ocupan aproximadamente 2-2,5 GB en memoria. La model card advierte de que hay que reservar memoria adicional para el motor transcribe.cpp y los buffers de audio, por lo que conviene disponer de un margen de varios cientos de MB adicionales.
- GPU recomendadas: no disponibles en la documentacion; el runtime indicado es transcribe.cpp y la model card describe inferencia local en el ordenador del usuario sin especificar aceleracion por GPU.
- Cabida en GPU de consumo: no disponible. Por tamano de pesos (2,35 GB), un modelo Q8_0 de 2,1B cabria en GPU de consumo de 6-8 GB de VRAM, pero no hay datos publicados que confirmen soporte GPU en transcribe.cpp.
- Opciones de despliegue: aplicacion Saystroke (flujo Models, busqueda de "Cohere Transcribe 2", Download y Use) y runtime transcribe.cpp. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la misma categoria (ASR multilingue de ~2B en GGUF). No disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Saystroke/cohere-transcribe-2.0-gguf | 2,1B | no disponible | 14 | Apache 2.0 | GGUF Q8_0 |
| CohereLabs/cohere-transcribe-2.0 | 2,1B | no disponible | 14 | Apache 2.0 (segun este paquete) | no disponible |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es exclusivamente de reconocimiento del habla; no realiza traduccion, diarizacion ni razonamiento sobre el texto.
- La calidad es desigual segun el idioma: el WER en arabe (9,19%) y griego (5,32%) es notablemente superior al de ingles o italiano (3,27% y 1,99% en FLEURS), por lo que el arabe en particular puede requerir revision humana en produccion.
- No hay mediciones publicadas para chino, japones ni coreano, tres de los 14 idiomas anunciados.
- Los datos de rendimiento provienen del conversor original y no han sido verificados de forma independiente por el redistribuidor; conviene reproducirlos en el propio conjunto de audio antes de un despliegue.
- Se trata de una redistribucion sin cambios del GGUF de handy-computer; el mantenedor del paquete no es el autor del modelo.
- La licencia Apache 2.0 corresponde al modelo y es independiente de la licencia MIT de la aplicacion Saystroke; en caso de uso comercial hay que conservar los avisos de licencia y de atribucion del paquete (LICENSE y NOTICE).
- La model card indica que las puntuaciones se comparan sobre el mismo idioma y conjunto de test; no deben extrapolarse a dominios con ruido, acentos fuertes o audio telefónico.
- Al ser unicamente Q8_0, no hay variantes mas pequeñas del paquete; el consumo de memoria no puede reducirse con cuantizaciones de menor precision desde este repositorio.
- Uso en produccion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su creacion es muy reciente; evaluar estabilidad y soporte antes de depender de el en un entorno productivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Saystroke/cohere-transcribe-2.0-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion GGUF original (handy-computer): https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf/blob/c5ee570b152bafdede71a08da15a10526d889209/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Descarga directa del archivo Q8_0: https://huggingface.co/Saystroke/cohere-transcribe-2.0-gguf/resolve/main/cohere-transcribe-2.0-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/cohere-transcribe-2.0-gguf/blob/main/LICENSE
- Creditos y atribucion: https://huggingface.co/Saystroke/cohere-transcribe-2.0-gguf/blob/main/NOTICE
