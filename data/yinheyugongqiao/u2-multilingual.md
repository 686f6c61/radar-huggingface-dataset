# yinheyugongqiao/U2-multilingual

## Resumen

U2-ASR es un modelo propietario de reconocimiento automático del habla (ASR) desarrollado por Unisound y distribuido exclusivamente como servicio gestionado a través de su plataforma MaaS (Model as a Service). Convierte audio en texto para un idioma especificado mediante un parámetro de configuración, con soporte declarado para trece idiomas en los metadatos del repositorio (árabe, alemán, español, francés, indonesio, italiano, japonés, coreano, portugués, ruso, tailandés, turco y vietnamita), aunque la documentación de la API y los resultados de evaluación publicados cubren únicamente cinco: alemán, italiano, portugués, español y francés.

El modelo no se distribuye como pesos descargables: el repositorio de Hugging Face contiene la model card y un script cliente (`transcribe.py`) que se conecta por WebSocket al endpoint `wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr`. La autenticación se realiza con un token Bearer en la cabecera HTTP `Authorization`, y el precio es de pago por uso: 1 CNY por hora de audio (aproximadamente 0,15 USD/hora según el tipo de cambio del 3 de diciembre de 2026).

Su relevancia radica en el coste por hora de audio y en los resultados de autoevaluación publicados: un WER medio de 2,8235 % ponderando por igual los cinco idiomas evaluados sobre 58.498 muestras de audio y 13 combinaciones de dataset e idioma, siguiendo la normalización de texto y el procedimiento de puntuación del Open ASR Leaderboard. No obstante, se trata de una evaluación propia del proveedor y no de una verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio propietario accesible solo por API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de texto; el límite relevante es la duración de audio por sesión, no publicada) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | 13 en metadatos: ar, de, es, fr, id, it, ja, ko, pt, ru, th, tr, vi. Documentados en la API y evaluados: de-DE, it-IT, pt-BR, es-MX, fr-FR |
| Licencia | no disponible en el repositorio; el uso se rige por los terminos de servicio de la plataforma Unisound MaaS |
| Formato de pesos | no disponible (modelo propietario, sin pesos publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo: la model card no describe si se trata de un transformer encoder-decoder, un modelo CTC, un sistema híbrido ni un modelo basado en attention linear. Tampoco se detallan el numero de parametros, la composicion del dataset de entrenamiento, el volumen de horas de audio utilizadas ni si hubo etapas de ajuste fino supervisado o preferencias.

La unica informacion tecnica verificable es la relativa a la interfaz de inferencia: el servicio expone un endpoint WebSocket de reconocimiento en tiempo real (`/v2/audio/asr/realtime`), lo que sugiere soporte de streaming, y el cliente de referencia requiere audio mono, 16 kHz y PCM16 en contenedor WAV. El parametro `language` selecciona el idioma de transcripcion entre los cinco valores documentados (`de-DE`, `it-IT`, `pt-BR`, `es-MX`, `fr-FR`), lo que indica un modelo multilingue con seleccion explicita de idioma en lugar de deteccion automatica documentada.

## Capacidades

- Transcripcion de voz a texto en tiempo real mediante conexion WebSocket persistente.
- Seleccion explicita del idioma de reconocimiento mediante el parametro `language` (valores documentados: `de-DE`, `it-IT`, `pt-BR`, `es-MX`, `fr-FR`).
- Soporte multilingue declarado en metadatos para trece idiomas, aunque solo cinco estan documentados y evaluados.
- Entrada de audio restringida a mono, 16 kHz, PCM16 WAV en el ejemplo oficial (requiere conversion previa con `ffmpeg` si el audio original no cumple estos requisitos).
- Autenticacion por token Bearer en la cabecera HTTP `Authorization`.
- Alta autonomа en la plataforma MaaS: registro, inicio de sesion y obtencion de clave API sin aprobacion manual.
- No se documentan capacidades de diarizacion de hablantes, puntuacion, marcas de tiempo a nivel de palabra, traduccion, identificacion de idioma automatica ni procesamiento de audio distinto de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo real: el endpoint WebSocket de tipo realtime permite enviar audio conforme se captura y recibir texto parcial, lo que encaja con actas automaticas y subtitulado en directo en entornos empresariales con varios idiomas europeos.
- Subtitulado de contenido audiovisual: el WER de autoevaluacion en FLEURS para italiano (1,38 %), español (1,90 %) y portugues (2,12 %) lo hace adecuado para generar subtitulos en esos idiomas antes de una revision humana, con coste de 0,15 USD por hora de audio, muy por debajo del coste tipico de transcripcion manual.
- Atencion al cliente por voz: integracion en centralitas o IVR para transcribir las intervenciones del usuario en español, frances, aleman, italiano o portugues y pasarlas a un sistema de gestion de tickets; la autenticacion por API key y el alta sin aprobacion manual simplifican la puesta en marcha.
- Analitica de grabaciones de contact center: procesamiento por lotes de horas de audio archivadas para extraer texto indexable y alimentar busquedas o analisis de calidad; el modelo de precios por hora de audio hace predecible el coste a escala.
- Accesibilidad y transcripcion de notas de voz: conversion de mensajes de voz de usuarios en aplicaciones moviles a texto en los cinco idiomas documentados, con la advertencia de que la entrada debe remuestrearse a 16 kHz mono PCM16.
- Generacion de datos de entrenamiento para modelos de texto: transcripcion masiva de corpus de audio en varios idiomas para construir datasets de ASR o de texto, aprovechando el WER bajo reportado en los conjuntos FLEURS, MCV y MLS.
- Integracion en pipelines de documentacion clinica o legal: dictado en consultas o despachos con transcripcion en español (`es-MX`) o frances (`fr-FR`), siempre con revision humana dado que no se publican garantias de cumplimiento normativo ni de residencia de datos.

## Benchmarks y rendimiento

Resultados de autoevaluacion publicados por el proveedor sobre 13 combinaciones de dataset e idioma y 58.498 muestras de audio, con normalizacion de texto y puntuacion WER del Open ASR Leaderboard:

| Idioma | FLEURS WER | MCV WER | MLS WER | WER medio del idioma |
|---|---:|---:|---:|---:|
| Aleman | 2,71 % | 3,23 % | — | 2,9673 % |
| Italiano | 1,38 % | 2,16 % | 4,33 % | 2,6253 % |
| Portugues | 2,12 % | — | 3,31 % | 2,7139 % |
| Español | 1,90 % | 2,93 % | 2,71 % | 2,5114 % |
| Frances | 2,91 % | 4,38 % | 2,62 % | 3,2993 % |

El WER medio ponderado por igual entre los cinco idiomas es de 2,8235 %. El guion (—) indica que no se publico resultado para esa combinacion de idioma y dataset. Se trata de cifras de autoevaluacion del propio proveedor, sin verificacion independiente ni comparacion con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- El modelo no se ejecuta en hardware propio: la inferencia ocurre en la infraestructura de Unisound y se consume por API, por lo que no se requiere VRAM ni GPU local.
- El cliente oficial es un script de Python 3.11 o superior cuya unica dependencia es la libreria `websockets`, ejecutable en cualquier maquina con conectividad saliente al endpoint `maas-api.unisound.com`.
- No hay opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) porque no se distribuyen pesos del modelo.
- La latencia y el throughput dependen de la red y del servicio remoto; no se publican cifras de latencia ni de factor de tiempo real.
- El requisito de hardware mas relevante en el lado cliente es el coste de conversion de audio: el ejemplo oficial usa `ffmpeg` para remuestrear a mono, 16 kHz y PCM16, lo que puede hacerse en CPU.
- Para volumenes altos, el cuello de botella practico es el numero de conexiones WebSocket concurrentes permitidas por la plataforma, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| U2-ASR (Unisound) | no disponible | no disponible | WER medio 2,8235 % en 5 idiomas (autoevaluacion) | no disponible; sujeto a terminos de la plataforma MaaS | Solo API de pago (1 CNY/hora de audio) |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por ventana, con troceado para audio largo | no disponible en esta ficha | MIT (pesos abiertos) | Pesos descargables, inferencia local |
| Whisper small / medium (OpenAI) | 244 M / 769 M | 30 s por ventana | no disponible en esta ficha | MIT | Pesos descargables, inferencia local |
| Otros ASR multilingues del Open ASR Leaderboard | no disponible | no disponible | no disponible en esta ficha | variable | variable |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada: la model card no incluye comparaciones con Whisper ni con otros sistemas, y las cifras de Whisper no se han aportado en esta ficha. La diferencia estructural principal frente a modelos abiertos como la familia Whisper es el modo de distribucion: U2-ASR solo se ofrece como servicio gestionado de pago, sin pesos descargables ni ejecucion local.

## Limitaciones y advertencias

- Modelo propietario sin pesos publicados: imposibilita auditoria, ajuste fino, cuantizacion, ejecucion en local y evaluacion reproducible por terceros.
- Los resultados de WER son de autoevaluacion del proveedor; no se ha publicado verificacion independiente ni detalle del protocolo de evaluacion mas alla de la referencia al Open ASR Leaderboard.
- Cobertura documentada limitada a cinco idiomas (`de-DE`, `it-IT`, `pt-BR`, `es-MX`, `fr-FR`) pese a que los metadatos declaran trece; el comportamiento en arabe, indonesio, japones, coreano, ruso, tailandes, turco y vietnamita no esta documentado ni evaluado.
- No se documenta deteccion automatica de idioma: es obligatorio indicar el codigo de idioma, lo que puede degradar la transcripcion de audio con cambios de idioma o con variantes dialectales distintas de la etiqueta seleccionada (por ejemplo, `es-MX` frente a variedades de España).
- Entrada de audio restringida en el ejemplo oficial a mono, 16 kHz, PCM16; audio con otra frecuencia de muestreo, canales o codec requiere preprocesado.
- Licencia no disponible en el repositorio: el uso comercial esta sujeto a los terminos de servicio de la plataforma Unisound MaaS, que deben revisarse antes de integrar el modelo en produccion.
- Coste recurrente por hora de audio (1 CNY, aproximadamente 0,15 USD): a diferencia de un modelo local, el gasto escala linealmente con el volumen procesado.
- Dependencia de un servicio externo: la disponibilidad, los limites de concurrencia, la latencia y la continuidad del endpoint no estan garantizados por contrato publico en la informacion disponible.
- No se publican medidas de sesgo, robustez frente a ruido, acentos o audio de baja calidad, ni garantias de cumplimiento normativo (RGPD u otros) sobre el tratamiento de las grabaciones enviadas a la API.
- Riesgo de alucinacion en ASR: no se documenta el comportamiento del modelo ante silencios, ruido o audio ininteligible, escenarios en los que los sistemas de reconocimiento pueden generar texto espurio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yinheyugongqiao/U2-multilingual
- Plataforma Unisound MaaS: https://maas.unisound.com/
- Pagina de precios de Unisound MaaS: https://maas.unisound.com/docs/price/overview
- Endpoint de reconocimiento en tiempo real: wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr
- Script cliente de referencia: `transcribe.py`, incluido en el repositorio de Hugging Face
