# ttsfree/mirror-ozgurguler-piper-tr-antalia-medium

## Resumen

`ttsfree/mirror-ozgurguler-piper-tr-antalia-medium` es un espejo no modificado de los ficheros de inferencia del modelo de síntesis de voz `ozgurguler/piper-tr-antalia-medium`, un TTS turco (tr_TR) basado en Piper VITS en variante "medium". El modelo original lo publica el autor `ozgurguler` y este repositorio lo mantiene la infraestructura de TTSFree4U para que las voces sigan operativas si el repositorio de origen desaparece o se mueve. El espejo no añade licencia nueva: los derechos permanecen en los autores originales.

Técnicamente es un modelo VITS de un solo hablante con unos 15,7 millones de parámetros en el generador durante la inferencia, frecuencia de muestreo de 22.050 Hz en mono y exportado a ONNX (60,6 MB). Resuelve la conversión de texto turco a voz sintética mediante fonemas de eSpeak-NG con normalización previa obligatoria con `trnorm`. Es relevante para desarrolladores que necesitan un TTS turco ligero y desplegable en entornos con pocos recursos (asistentes domésticos, IVR, Home Assistant, pipelines de audio) sin depender de APIs en la nube.

El modelo se afina desde el checkpoint base `lj-med_1000` de Piper (entrenado sobre LJ Speech) usando el corpus `cloud0day3/antalia-voice-corpus` (una actriz de voz profesional con consentimiento comercial y addendum de redistribución pública). El repositorio espejo ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (texto a voz, un solo hablante) |
| Parametros totales | Aproximadamente 15,7 M en el generador en inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es ONNX de 60,6 MB |
| Idiomas soportados | Turco (tr_TR) |
| Licencia | CC-BY-4.0 (pesos); corpus Antalia: CC BY 4.0; dataset Emre (DFKI) referenciado en notas de licencia: CC BY-NC-SA 4.0; eSpeak-NG: GPL-3.0-or-later; base LJSpeech: dominio publico |
| Formato de pesos | ONNX (`tr_TR-antalia-medium.onnx`) y configuracion JSON (`tr_TR-antalia-medium.onnx.json`) |

## Arquitectura y entrenamiento

Modelo Piper VITS "medium" con generador de aproximadamente 15,7 M de parametros en inferencia, salida mono a 22.050 Hz y front-end de fonemas eSpeak-NG (`tr`). Se afina desde el checkpoint `lj-med_1000` (Piper medium entrenado desde cero durante 1000 epocas por Bryce Beattie sobre LJ Speech de Keith Ito y Linda Johnson, dominio publico) durante 426 epocas y 13.632 batches (`last.ckpt`), exportado a ONNX el 2026-10-07. El codigo de entrenamiento es `piper1-gpl` (GPL-3.0) en un commit fijado, con receta y front-end en `turkish-tts` (Apache-2.0).

Los datos de entrenamiento provienen de `cloud0day3/antalia-voice-corpus` (Antalia, Patientdesk.ai), un corpus de voz leida en turco de una sola hablante profesional que grabo bajo acuerdo comercial y firmo un addendum para redistribucion publica, licenciado CC BY 4.0. Transformaciones aplicadas: remuestreo de 24 kHz a 22,05 kHz, transcripciones convertidas a forma hablada con `trnorm`, eliminacion de clips cuyo texto discrepa de la transcripcion ASR del corpus y retencion de 20 clips como conjunto de validacion. No se menciona uso de RLHF ni DPO en la informacion disponible. El modelo de origen no emplea tecnicas como decodificacion especulativa o atencion lineal; su innovacion principal es la normalizacion previa con `trnorm` para tratar numeros, fechas y abreviaturas antes del fonemizador.

## Capacidades

- Sintesis de voz en turco (tr_TR) de un solo hablante, 22.050 Hz en mono.
- Inferencia rapida y ligera: ONNX de 60,6 MB y aproximadamente 15,7 M de parametros en el generador.
- Integracion con el ecosistema Piper (`piper-tts`) y con el frontal `trnorm` para normalizacion de texto turco.
- Compatible con Home Assistant mediante `wyoming-piper` (en ese caso sin `trnorm`, usando las reglas de lectura de eSpeak-NG).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un TTS.
- No hay multi-hablante ni capacidades multilingues: solo turco.
- No dispone de modo thinking (etiquetas think) ni de salidas de audio en streaming documentadas en la informacion disponible.

## Casos de uso

- Asistentes de voz locales en Home Assistant: el modelo cabe en el flujo de `wyoming-piper` como voz turca; basta copiar los dos ficheros ONNX y JSON al directorio de datos y seleccionar la voz.
- Telefonia e IVR en turco: el modelo es rapido y de bajo consumo, adecuado para generar avisos y menus dinamicos en centralita telefónica; conviene normalizar el texto con `trnorm` antes de sintetizar para resolver fechas y numeros.
- Locuciones para aplicaciones moviles o web fuera de linea: el ONNX de 60,6 MB puede empaquetarse en apps cliente para leer contenidos en turco sin red.
- Audiolibros y contenido accesible de caracteristicas generales: su tasa de muestreo de 22,05 kHz y su estilismo de locucion hacen viable la generacion por lotes de texto en idioma turco, siempre declarando que la voz es sintetica.
- Prototipos de interfaces conversacionales: es util como voz de referencia rapida mientras se valida la experiencia de usuario antes de pasar a modelos de mayor calidad (EMA Lightning o pocket-tts-turkish).
- Generacion masiva de avisos y notificaciones: pipelines de audio por lotes que necesiten turco con baja dependencia computacional, sin GPU obligatoria.
- Investigacion y pruebas de front-end: por su ligereza, es util para validar tuberias de normalizacion `trnorm` y fonemizacion eSpeak-NG antes de adoptar modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras; por el tamano del modelo (aproximadamente 15,7 M de parametros y ONNX de 60,6 MB) cabe en CPUs modernas y en GPU de gama baja.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion; cualquier GPU con soporte ONNX Runtime es suficiente. No se requieren A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: si, en cualquier GPU de consumo actual; de hecho, la inferencia en CPU es viable.
- Opciones de despliegue: `piper-tts` (CLI y libreria), `wyoming-piper` para Home Assistant, y ejecucion ONNX con ONNX Runtime. No se menciona soporte especifico de vLLM, TGI, llama.cpp ni Ollama (son herramientas para modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tr_TR-antalia-medium (este modelo) | ~15,7 M (generador), ONNX 60,6 MB | No aplica | VITS + eSpeak-NG; rapido pero menos natural que modelos mayores | CC-BY-4.0 (pesos); Antalia CC BY 4.0 | Hugging Face (espejo `ttsfree` y origen `ozgurguler`) |
| EMA Lightning (turco) | No disponible | No aplica | Segun el autor, mas natural que Antalia medium | No disponible | No disponible |
| pocket-tts-turkish | No disponible | No aplica | Segun el autor, mas natural que Antalia medium | No disponible | No disponible |

## Limitaciones y advertencias

- La voz es sintetica: se debe declarar como tal donde el oyente pueda confundirse (telefono, IVR, anuncios, video). El autor prohibe explicitamente su uso para suplantar al locutor o a cualquier persona real.
- La model card senala que las peticiones de uso aceptable (no fraude, no ingenieria social, no robocalls politicos) son peticiones bajo CC-BY-4.0 y no condiciones de licencia; el modelo Antalia 1 del titular del dataset usa Open RAIL-M, donde si son vinculantes.
- Calidad limitada: VITS con eSpeak-NG es inteligible y muy rapido, pero menos natural que modelos mayores; la prosodia y el acento dependen de las reglas turcas de eSpeak-NG.
- Solo lectura de texto, un solo hablante y estilo predominantemente de centro de llamadas o asistente.
- Requiere normalizar el texto con `trnorm` antes de pasarlo al modelo; si no, los numeros se leen segun las reglas de eSpeak-NG.
- Se documentan diferencias de pronunciacion conocidas: la locutora leia `TL` como "Turk lirasi" mientras `trnorm` escribe "lira", y la locutora leia el guion como "tire" mientras `trnorm` lo omite.
- Notas de licencia contradictorias en el propio espejo: la model card de origen cita pesos CC-BY-4.0 y dataset Antalia CC BY 4.0, pero las notas de TTSFree4U mencionan tambien un dataset Emre (DFKI) CC BY-NC-SA 4.0 con restriccion no comercial. Debe aclararse antes de uso comercial o publicidad.
- Atribucion obligatoria a Antalia (CC BY 4.0) al usar o redistribuir los pesos.
- El front-end eSpeak-NG es GPL-3.0-or-later y el codigo de entrenamiento `piper1-gpl` es GPL-3.0, lo que puede condicionar la distribucion del producto final.
- Repositorio con 0 descargas y 0 likes y actualizado el mismo dia de su creacion; no hay evidencia de validacion independiente de calidad.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-ozgurguler-piper-tr-antalia-medium
- Repositorio de origen: https://huggingface.co/ozgurguler/piper-tr-antalia-medium
- Corpus de entrenamiento: https://huggingface.co/datasets/cloud0day3/antalia-voice-corpus
- Codigo de entrenamiento piper1-gpl: https://github.com/OHF-Voice/piper1-gpl
- Front-end y receta `turkish-tts` (trnorm): https://github.com/ozguradmin/turkish-tts
- Checkpoints base de Piper: `rhasspy/piper-checkpoints`
- Sitio del usuario del espejo: https://ttsfree4u.vercel.app
