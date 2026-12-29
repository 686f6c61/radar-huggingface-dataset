# yinheyugongqiao/U2-multilingual

## Resumen

U2-ASR (publicado en el repositorio `yinheyugongqiao/U2-multilingual`) es un modelo de reconocimiento automatico del habla (ASR) multilingue de caracter propietario desarrollado por Unisound, distribuido unicamente como servicio API gestionado (MaaS) en la plataforma de la compania. No se publican pesos ni codigo del modelo: el repositorio contiene un script cliente (`transcribe.py`) que abre una conexion WebSocket al endpoint `wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr` y envia audio para su transcripcion.

El modelo transcribe audio en una lengua especificada mediante el parametro `language` y cubre, segun la model card, seis idiomas operativos: aleman (`de-DE`), italiano (`it-IT`), portugues (`pt-BR`), espanol (`es-MX`), frances (`fr-FR`) y vietnamita (`vi-VN`). Los metadatos de Hugging Face amplian la lista a trece idiomas (arabe, aleman, espanol, frances, indonesio, italiano, japones, coreano, portugues, ruso, tailandes, turco y vietnamita), si bien la documentacion de la API solo detalla los seis primeros.

Su relevancia actual reside en el modelo de acceso y precio: registro sin aprobacion manual, clave API inmediata y tarifa de pago por uso de 1 CNY por hora de audio (aproximadamente 0,15 USD/hora segun el tipo de cambio del 3 de diciembre de 2026), con resultados de WER autoevaluados por debajo del 2 % en varios conjuntos de FLEURS para italiano, aleman y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio propietario; no se publica la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Documentados en la API: aleman, italiano, portugues, espanol, frances y vietnamita. Etiquetas de Hugging Face: ar, de, es, fr, id, it, ja, ko, pt, ru, th, tr, vi |
| Licencia | No disponible; uso sujeto a los terminos de servicio de la plataforma Unisound MaaS |
| Formato de pesos | No disponible (solo acceso via API WebSocket; sin safetensors, GGUF ni ONNX) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo, el numero de parametros, la composicion del corpus de entrenamiento, el volumen de tokens de audio ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card unicamente describe el mecanismo de acceso: una conexion WebSocket autenticada con Bearer token contra el endpoint `wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr`, con el modelo identificado como `u2-asr` en la plataforma MaaS.

El unico dato tecnico de evaluacion disponible es la metodologia: la autoevaluacion del autor cubre 17 combinaciones de conjunto de datos e idioma y 61.057 muestras de audio, empleando los procedimientos oficiales de normalizacion de texto multilingue y calculo de WER del Open ASR Leaderboard. El audio de entrada debe ser WAV mono, PCM16 y 16 kHz (la model card propone convertirlo con `ffmpeg -i input_audio.wav -ac 1 -ar 16000 -c:a pcm_s16le test.wav`).

## Capacidades

- Transcripcion de voz a texto en tiempo real mediante API WebSocket, con seleccion explicita de idioma por parametro.
- Reconocimiento en seis idiomas documentados: aleman, italiano, portugues, espanol, frances y vietnamita.
- Normalizacion de texto compatible con los criterios del Open ASR Leaderboard para el calculo de WER.
- Integracion por clave API con autenticacion Bearer en cabecera HTTP `Authorization`.
- Procesamiento con factor de tiempo real (RTF) medio de 0,3814 y RTFx medio de 2,6394 en la autoevaluacion.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, deteccion de idioma automatica, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y llamadas en espanol o portugues: el modelo admite seleccion de variante regional (`es-MX`, `pt-BR`) y procesa audio mono a 16 kHz, lo que encaja con grabaciones de telefonia y videoconferencia convertidas con `ffmpeg`.
- Subtitulado de contenido audiovisual en frances y aleman: el WER autoevaluado de 2,48 % en FLEURS para frances y 1,74 % en FLEURS para aleman lo hace adecuado como primer paso de generacion de subtitulos, con revision humana posterior.
- Atencion al cliente por voz en italiano y vietnamita: el endpoint WebSocket en tiempo real permite enviar flujos de audio continuos y recibir transcripciones incrementales para agentes conversacionales o analitica posterior.
- Analitica de calidad en centros de contacto: el precio de 1 CNY por hora de audio permite transcribir grandes volumenes de grabaciones a coste marginal bajo, con RTFx de 2,66 en aleman y espanol segun la autoevaluacion.
- Cumplimiento y auditoria de llamadas: la transcripcion de audio telefonico (donde el WER sube a 14,95 % en ESLO Telephony y 21,26 % en Accueil UBS para frances) sirve como indexacion de busqueda, aunque no para transcripcion literal sin revision.
- Prototipado rapido de aplicaciones de voz en Python: el cliente oficial requiere Python 3.11 o superior y solo la dependencia `websockets`, con registro y obtencion de clave sin aprobacion manual en la plataforma MaaS.
- Accesibilidad y documentacion hablada: transcripcion de notas de voz y dictados en portugues y espanol con WER de 2,16 % y 1,81 % respectivamente en FLEURS.

## Benchmarks y rendimiento

Resultados de autoevaluacion del autor (17 combinaciones de conjunto de datos e idioma, 61.057 muestras, normalizacion y WER segun el Open ASR Leaderboard):

| Idioma | Conjunto de datos | Muestras | WER | RTF (menor es mejor) | RTFx (mayor es mejor) |
|---|---|---:|---:|---:|---:|
| Aleman | FLEURS | 862 | 1,74 % | 0,391 | 2,56 |
| Aleman | Common Voice | 13.511 | 2,09 % | 0,376 | 2,66 |
| Italiano | FLEURS | 865 | 0,90 % | 0,392 | 2,55 |
| Italiano | Common Voice | 8.951 | 1,86 % | 0,376 | 2,66 |
| Italiano | MLS | 657 | 3,72 % | 0,405 | 2,47 |
| Portugues | FLEURS | 919 | 2,16 % | 0,365 | 2,74 |
| Portugues | MLS | 192 | 2,85 % | 0,377 | 2,65 |
| Espanol | FLEURS | 908 | 1,81 % | 0,412 | 2,43 |
| Espanol | Common Voice | 13.221 | 2,23 % | 0,384 | 2,61 |
| Espanol | MLS | 1.527 | 2,10 % | 0,372 | 2,69 |
| Frances | FLEURS | 676 | 2,48 % | 0,414 | 2,42 |
| Frances | Common Voice | 14.760 | 4,76 % | 0,377 | 2,65 |
| Frances | MLS | 1.449 | 2,12 % | 0,377 | 2,65 |
| Frances | Accueil UBS | 118 | 21,26 % | 0,358 | 2,79 |
| Frances | ESLO Telephony | 217 | 14,95 % | 0,373 | 2,68 |
| Vietnamita | Common Voice | 1.367 | 5,61 % | 0,4393 | 2,28 |
| Vietnamita | FLEURS | 857 | 2,74 % | 0,2962 | 3,38 |

Media aritmetica de las 17 combinaciones: RTF de 0,3814 y RTFx de 2,6394. El autor advierte de que se trata de resultados de autoevaluacion y que las puntuaciones finales de la leaderboard las determina la evaluacion oficial. No se proporcionan comparativas contra otros modelos.

## Requisitos de hardware

- No aplica: el modelo no se distribuye como pesos, por lo que no hay requisitos de VRAM ni de GPU del lado del usuario.
- Todo el computo de inferencia se ejecuta en la infraestructura de Unisound a traves del endpoint MaaS; el cliente unicamente necesita Python 3.11 o superior y la libreria `websockets`.
- No hay opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) ni versiones cuantizadas.
- Latencia y rendimiento reportados por el autor en regimen de servidor: RTF entre 0,2962 (vietnamita, FLEURS) y 0,4393 (vietnamita, Common Voice), con una media de 0,3814, lo que equivale a un procesamiento aproximadamente 2,6 veces mas rapido que el tiempo real.
- El requisito de red es una conexion WebSocket persistente a `maas-api.unisound.com`, con audio preconverted a WAV mono PCM16 de 16 kHz.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables en parametros, contexto, rendimiento o licencia. Como referencia estructural, este servicio se posiciona frente a otros sistemas ASR multilingues accesibles por API o por pesos abiertos, pero no se dispone de cifras para establecer la comparacion.

## Limitaciones y advertencias

- Modelo propietario: no se publican pesos, arquitectura, numero de parametros ni dataset de entrenamiento, lo que impide auditar su comportamiento o desplegarlo en local.
- La licencia no esta disponible en el repositorio; el uso queda sujeto a los terminos de servicio de la plataforma Unisound MaaS y puede modificarse sin preaviso en el repositorio.
- Los resultados de WER son autoevaluados por el autor y no han sido verificados por la evaluacion oficial del Open ASR Leaderboard.
- Rendimiento degradado en audio telefonico y de call center en frances: 14,95 % de WER en ESLO Telephony y 21,26 % en Accueil UBS, frente al 2,48 % en FLEURS. No es fiable para transcripcion literal en dominios con ruido, codecs telefonicos o acentos marcados sin revision humana.
- El vietnamita muestra la tasa de error mas alta en Common Voice (5,61 %), por lo que su uso en produccion en este idioma requiere evaluacion previa con datos propios.
- Los metadatos listan trece idiomas, pero la API solo documenta seis; el comportamiento en arabe, indonesio, japones, coreano, ruso, tailandes y turco no esta verificado.
- El parametro `language` es obligatorio en la practica: no se documenta deteccion automatica de idioma.
- Dependencia de un proveedor unico y de disponibilidad de red: caidas del endpoint o cambios en la politica de precios afectan directamente a la aplicacion cliente.
- Sin soporte documentado de diarizacion, puntuacion, marcas de tiempo por palabra ni identificacion de hablantes.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yinheyugongqiao/U2-multilingual
- Plataforma Unisound MaaS: https://maas.unisound.com/
- Pagina oficial de precios: https://maas.unisound.com/docs/price/overview
- Endpoint de la API: wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr
- Script cliente incluido en el repositorio: `transcribe.py`
