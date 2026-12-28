# yinheyugongqiao/U2-ASR

## Resumen

U2-ASR es un modelo de reconocimiento automático del habla (ASR) propietario desarrollado por Unisound y distribuido exclusivamente como servicio gestionado a través de su plataforma MaaS (Model as a Service). El repositorio de Hugging Face actúa como punto de documentación y acceso al cliente de referencia, no como alojamiento de pesos: la inferencia se realiza mediante un endpoint WebSocket con autenticación Bearer (`wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr`).

El modelo resuelve la transcripción de audio en seis idiomas (alemán, italiano, portugués, español, francés y vietnamita), con un enfoque orientado a producción: la documentación especifica el formato de entrada (WAV PCM16 mono a 16 kHz) y ofrece una tarifa de pago por uso de CNY 1 por hora de audio (aproximadamente USD 0,15 según el cambio del 3 de diciembre de 2026). Es relevante porque el autor publica una autoevaluación de 17 combinaciones de dataset e idioma y 61.057 muestras, normalizada con los criterios del Open ASR Leaderboard, lo que permite comparar sus cifras de WER y RTF con modelos open source del mismo segmento.

No se dispone de información sobre arquitectura, número de parámetros, ventana de contexto, cuantizaciones ni formato de pesos, ya que al tratarse de un servicio API propietario estos datos no se exponen en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio gestionado, sin pesos descargables) |
| Idiomas soportados | Alemán (`de-DE`), italiano (`it-IT`), portugués (`pt-BR`), español (`es-MX`), francés (`fr-FR`), vietnamita (`vi-VN`) |
| Licencia | no disponible (uso sujeto a los términos de servicio de la plataforma Unisound MaaS) |
| Formato de pesos | no disponible (distribución exclusiva vía API WebSocket) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo: la model card no detalla si se trata de un transformer encoder-decoder, un modelo basado en CTC, un híbrido ni las técnicas de atención empleadas. Tampoco se indican el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO.

El único dato técnico verificable del proceso de evaluación es el protocolo de medición: 17 combinaciones de dataset e idioma, 61.057 muestras de audio, normalización de texto multilingüe oficial del Open ASR Leaderboard y cálculo de WER con su procedimiento estándar. La evaluación cubre los corpus FLEURS, Common Voice, MLS, además de Accueil UBS (francés) y ESLO Telephony (francés). El tiempo de proceso es notablemente consistente entre idiomas, con un RTF medio de 0,3814 y un RTFx medio de 2,6394, lo que sugiere un pipeline de inferencia homogéneo independientemente del idioma solicitado.

## Capacidades

- Transcripción de audio a texto en seis idiomas, seleccionables mediante el parámetro `language` con códigos de locale (`de-DE`, `it-IT`, `pt-BR`, `es-MX`, `fr-FR`, `vi-VN`).
- Procesamiento de audio en streaming sobre WebSocket, con el endpoint `wss://maas-api.unisound.com/v2/audio/asr/realtime` (el nombre del endpoint indica modo en tiempo real).
- Autenticación por token Bearer en la cabecera HTTP `Authorization`.
- Entrada de audio restringida: WAV mono, 16 kHz, PCM16; la propia model card sugiere usar `ffmpeg` para la conversión previa.
- Cliente de referencia en Python (`transcribe.py`) que requiere Python 3.11 o superior y la dependencia `websockets`.
- No se documentan capacidades de puntuación afectiva, diarización de hablantes, timestamps por palabra, traducción, ni tool calling.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo acepta un idioma por petición mediante el parámetro `language`, por lo que es adecuado para organizaciones que operan en español, francés, alemán, italiano, portugués o vietnamita y necesitan transcribir audio mono a 16 kHz sin gestionar infraestructura de GPU.
- Subtitulado y accesibilidad en vídeo: el endpoint WebSocket de tiempo real permite alimentar audio en streaming y obtener texto conforme se reproduce, con un RTF medio de 0,38 que deja margen para procesar en paralelo a la reproducción.
- Atención al cliente telefónica: la evaluación incluye ESLO Telephony en francés (14,95 % de WER sobre 217 muestras), lo que da una referencia del comportamiento en audio telefónico; útil para dimensionar expectativas antes de desplegar en un centro de llamadas.
- Archivado y búsqueda de grabaciones corporativas: el precio de CNY 1 por hora de audio (aproximadamente USD 0,15) hace viable transcribir lotes históricos de audio sin coste fijo de infraestructura y con pago por consumo.
- Integración en aplicaciones propias mediante API sin aprobación manual: el alta y la obtención de la clave se realizan en la plataforma MaaS sin revisión previa, lo que reduce el tiempo de integración para equipos de desarrollo.
- Prototipado rápido de funcionalidades de voz en productos de software: un script Python con `websockets` y un fichero WAV permiten validar la calidad de transcripción en un idioma concreto antes de comprometer un despliegue on-premise.
- Evaluación comparativa frente a modelos open source: las cifras publicadas por el autor sobre FLEURS, Common Voice y MLS permiten construir una línea base propia antes de optar por un modelo autoalojado.

## Benchmarks y rendimiento

Resultados de autoevaluación publicados por el autor (17 combinaciones de dataset e idioma, 61.057 muestras, normalización oficial del Open ASR Leaderboard):

| Idioma | Dataset | Muestras | WER | RTF ↓ | RTFx ↑ |
|---|---|---:|---:|---:|---:|
| Alemán | FLEURS | 862 | 1,74 % | 0,391 | 2,56 |
| Alemán | Common Voice | 13.511 | 2,09 % | 0,376 | 2,66 |
| Italiano | FLEURS | 865 | 0,90 % | 0,392 | 2,55 |
| Italiano | Common Voice | 8.951 | 1,86 % | 0,376 | 2,66 |
| Italiano | MLS | 657 | 3,72 % | 0,405 | 2,47 |
| Portugués | FLEURS | 919 | 2,16 % | 0,365 | 2,74 |
| Portugués | MLS | 192 | 2,85 % | 0,377 | 2,65 |
| Español | FLEURS | 908 | 1,81 % | 0,412 | 2,43 |
| Español | Common Voice | 13.221 | 2,23 % | 0,384 | 2,61 |
| Español | MLS | 1.527 | 2,10 % | 0,372 | 2,69 |
| Francés | FLEURS | 676 | 2,48 % | 0,414 | 2,42 |
| Francés | Common Voice | 14.760 | 4,76 % | 0,377 | 2,65 |
| Francés | MLS | 1.449 | 2,12 % | 0,377 | 2,65 |
| Francés | Accueil UBS | 118 | 21,26 % | 0,358 | 2,79 |
| Francés | ESLO Telephony | 217 | 14,95 % | 0,373 | 2,68 |
| Vietnamita | Common Voice | 1.367 | 5,61 % | 0,4393 | 2,28 |
| Vietnamita | FLEURS | 857 | 2,74 % | 0,2962 | 3,38 |

Media simple declarada por el autor: RTF 0,3814 y RTFx 2,6394. No se han publicado comparaciones con modelos de referencia; el autor advierte de que estas cifras son de autoevaluación y que los resultados definitivos dependen de la evaluación oficial.

## Requisitos de hardware

- VRAM estimada para inferencia en local: no aplicable; el modelo se presta únicamente como API gestionada y no se publican pesos.
- GPU recomendadas: no aplicable en cliente; el cálculo lo realiza la infraestructura de Unisound.
- Compatibilidad con GPU de consumo: no aplicable por la misma razón.
- Opciones de despliegue: cliente Python con `websockets` sobre el endpoint WebSocket de la plataforma MaaS. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las cifras publicadas son RTF medio de 0,3814 y RTFx medio de 2,6394 sobre la evaluación del autor; equivalen aproximadamente a 2,6 veces la duración del audio por unidad de tiempo de proceso. No se desglosa cuánto de ese tiempo corresponde a red frente a cómputo del servidor.
- Requisitos de red: conexión WebSocket persistente a `maas-api.unisound.com`, autenticación Bearer y audio previo convertido a WAV mono de 16 kHz PCM16.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Idiomas | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| U2-ASR (Unisound) | API propietaria vía MaaS | de, it, pt, es, fr, vi | no disponible | WER 0,90 %–21,26 % según dataset (autoevaluación) | no disponible (términos de servicio de la plataforma) | API con clave, pago por uso a CNY 1/hora de audio |
| Whisper (OpenAI) | Pesos descargables | más de 90 idiomas | no disponible en la información de esta ficha | no disponible en la información proporcionada | MIT | Hugging Face, ONNX, multitud de runtimes locales |
| SeamlessM4T (Meta) | Pesos descargables | más de 100 idiomas de voz y texto | no disponible en la información de esta ficha | no disponible en la información proporcionada | CC-BY-NC (no comercial) | Hugging Face |

La comparación es cualitativa: la información disponible de esta búsqueda no incluye resultados de benchmark de los modelos alternativos, por lo que no es posible situar a U2-ASR frente a ellos en términos de WER. La diferencia principal es de modelo de distribución: U2-ASR no ofrece pesos, mientras que las alternativas permiten ejecución local y ajuste fino.

## Limitaciones y advertencias

- Modelo propietario sin pesos publicados: no es posible auditar, ajustar ni ejecutar la inferencia en infraestructura propia; toda transcripción depende de la disponibilidad y política de la plataforma Unisound MaaS.
- Licencia no especificada: la model card solo remite a los términos de servicio de la plataforma, sin una licencia concreta identificable. No hay confirmación documentada sobre permitido de uso comercial, redistribución de resultados ni tratamiento de datos de audio enviados al servicio.
- Ausencia de datos de arquitectura y entrenamiento: no se puede estimar la huella de cómputo, el origen de los datos de entrenamiento ni el riesgo de memorización de contenido de los corpus.
- Rendimiento degradado en audio de conversación y telefonía: en francés, Accueil UBS alcanza un 21,26 % de WER sobre 118 muestras y ESLO Telephony un 14,95 % sobre 217; conviene no extrapolar los resultados limpios de FLEURS a estos dominios.
- El vietnamita es el idioma con peor referencia en FLEURS (2,74 % de WER) y Common Voice (5,61 %), además de con menor volumen de muestras (857 y 1.367 respectivamente).
- Cifras de autoevaluación del propio autor sujetas a verificación por la evaluación oficial del Open ASR Leaderboard.
- Dependencia de un formato de entrada estricto: WAV mono, 16 kHz, PCM16; cualquier otro formato requiere conversión previa con `ffmpeg`, lo que introduce una etapa adicional en el pipeline.
- Riesgo de alucinación en segmentos de audio de baja calidad, ruido o silencio no documentado por el autor; no se publican métricas de inserción de texto en silencios.
- Idiomas no cubiertos: solo seis locales; el español se expone como `es-MX`, sin preferencia documentada para variantes de España.
- Dependencia de conectividad: al ser un servicio en red, la latencia total incluye el tránsito y la disponibilidad queda sujeta al proveedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yinheyugongqiao/U2-ASR
- Plataforma Unisound MaaS: https://maas.unisound.com/
- Página oficial de precios: https://maas.unisound.com/docs/price/overview
- Endpoint ASR en tiempo real: wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr
- Cliente de referencia: `transcribe.py`, incluido en el propio repositorio de Hugging Face
