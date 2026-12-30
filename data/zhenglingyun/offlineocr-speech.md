# zhenglingyun/offlineocr-speech

## Resumen

`zhenglingyun/offlineocr-speech` es un repositorio de redistribucion de ficheros publicos sin modificar orientado a reconocimiento automatico del habla (ASR) en local, sin conexion. No es un modelo entrenado por el autor ni una release oficial de los proyectos upstream: agrupa pesos de terceros en formato GGUF y un detector de actividad vocal (VAD) en ONNX para su uso en una aplicacion de transcripcion offline.

El contenido principal son los paquetes INT4 de Telegram Messenger TinyASR (modelo TinyASR, runtime v10) junto con TinyLID para deteccion de idioma, el VAD de Silero y la conversion comunitaria a GGUF de Reson8 Rumble-2-Flash en cuantizaciones Q4_K y Q8_0. Los metadatos del Hub indican 610.678.800 parametros de pesos completos y un tamano de repositorio de 1,5 GB.

Su relevancia es practica: ofrece un conjunto autocontenido de artefactos para ASR local con licencias permisivas (Apache-2.0 y MIT), con manifiesto de versiones y hashes SHA-256 para verificar integridad. No obstante, los ficheros no son checkpoints de Transformers ejecutables automaticamente y requieren el runtime especifico de cada motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (TinyASR de Telegram Messenger; Rumble-2-Flash de Reson8; VAD Silero) |
| Parametros totales | 610.678.800 (metadatos del Hub, agregado del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (TinyASR), Q4_K y Q8_0 (Rumble-2-Flash GGUF), ONNX (Silero VAD) |
| Idiomas soportados | no disponible (un pack de idioma por sesion en TinyASR; TinyLID como pista de idioma) |
| Licencia | Apache-2.0 (TinyASR, Rumble-2-Flash y su GGUF); MIT (Silero VAD) |
| Formato de pesos | GGUF, ONNX (en contenedor gzip original de Telegram) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura propia: redistribuye artefactos de tres proyectos. TinyASR es un modelo de reconocimiento de voz de Telegram Messenger distribuido en paquetes INT4 y pensado para ejecutarse con el runtime `tinyasr` v10, con un pack de idioma por sesion y reutilizacion del mismo fichero para idiomas compartidos y para mandarin simplificado y tradicional. La atribucion de entrenamiento citada en la model card es ESPnet YODAS v3 (CC BY 3.0), cuyo dataset card recoge los creditos de las fuentes.

Rumble-2-Flash es un modelo de Reson8 en Apache-2.0, del que se incluye una conversion comunitaria a GGUF realizada por `cstr`, disponible en Q4_K o Q8_0 completos. Silero VAD es un detector de actividad vocal en ONNX, copyright 2020-present Silero Team, bajo licencia MIT, distribuido en el contenedor gzip original de Telegram. No se detallan en la informacion disponible datos de entrenamiento como numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla offline mediante TinyASR en paquetes INT4, con un idioma por sesion.
- Deteccion de idioma con TinyLID, descrita por el autor como una pista y no como soporte de cambio de codigo a nivel de frase.
- Deteccion de actividad vocal (VAD) con Silero para segmentar audio antes de la transcripcion.
- Transcripcion adicional mediante Reson8 Rumble-2-Flash en GGUF (Q4_K o Q8_0), con calidad multilingue y compatibilidad de producto no garantizadas segun la model card.
- Ejecucion local de la inferencia; la recuperacion de los modelos requiere conectividad, pero la inferencia no.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: el ambito es exclusivamente audio y OCR/ASR segun los tags (`offline-asr`, `tinyasr`, `gguf`).

## Casos de uso

- Transcripcion de reuniones y notas de voz sin conexion: TinyASR con el pack del idioma de la sesion y Silero VAD para segmentar turnos de habla, sin enviar audio a servicios externos.
- Aplicaciones de dictado en movil o escritorio: los paquetes INT4 de TinyASR reducen el peso en disco y permiten inferencia local en dispositivos con recursos limitados.
- Subtitulado de grabaciones en lote: pipeline con VAD para trocear el audio, TinyLID para preseleccionar idioma y TinyASR para transcribir cada segmento.
- Verificacion de integridad en despliegues: el manifiesto `speech-manifest.json` con versiones, tamanos en bytes y SHA-256 permite comprobar el hash comprimido antes de extraer y el hash en claro antes de cargar.
- Transcripcion multilingue con un segundo motor: usar Rumble-2-Flash en Q8_0 cuando se requiera mayor fidelidad y Q4_K cuando el limite sea de memoria, aceptando que la calidad multilingue no esta garantizada.
- Entornos con requisitos de licencia estrictos: la combinacion Apache-2.0 y MIT facilita la redistribucion en productos comerciales, respetando los ficheros de `licenses/` por artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repositorio completo ocupa 1,5 GB y los pesos agregados suman 610.678.800 parametros; los paquetes INT4 de TinyASR y las cuantizaciones Q4_K/Q8_0 de Rumble-2-Flash reducen el consumo frente a precision completa.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el uso de INT4 y GGUF Q4_K sugiere viabilidad en equipos modestos, pero no hay datos confirmados.
- Opciones de despliegue: runtime `tinyasr` v10 para TinyASR (un pack de idioma por sesion); llama.cpp u otro runtime GGUF para Rumble-2-Flash; ONNX Runtime para Silero VAD. No son checkpoints de Transformers para ejecucion automatica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhenglingyun/offlineocr-speech (redistribucion) | 610.678.800 (agregado) | no disponible | no disponible | Apache-2.0 / MIT | Hugging Face, 0 descargas, 0 likes |
| TelegramMessenger/TinyASR | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (upstream) |
| Reson8/Rumble-2-Flash | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (upstream) |
| cstr/rumble-2-flash-GGUF | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (conversion comunitaria) |

Los tres ultimos son las fuentes directas de los ficheros redistribuidos; no se dispone de datos comparativos de rendimiento ni de parametros por modelo en la informacion proporcionada.

## Limitaciones y advertencias

- No es una release oficial ni un aval de los proyectos upstream: es una redistribucion de ficheros publicos sin modificar.
- Los ficheros no son checkpoints de Transformers para ejecucion automatica; requieren el runtime correspondiente (tinyasr v10, runtime GGUF, ONNX Runtime).
- TinyASR funciona con un idioma por sesion; TinyLID es solo una pista y no soporta cambio de codigo a nivel de frase.
- La calidad multilingue y la compatibilidad de producto de Rumble-2-Flash no estan garantizadas segun la model card.
- El repositorio no incluye grabaciones de usuarios, audio de prueba ni material de firma de aplicaciones.
- La recuperacion de modelos necesita conectividad; solo la inferencia es local.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 y MIT permiten uso comercial, pero deben respetarse los ficheros de `licenses/` aplicables a cada artefacto y la atribucion CC BY 3.0 del dataset ESPnet YODAS v3.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas listados en los metadatos: la validacion en produccion corre por cuenta del integrador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhenglingyun/offlineocr-speech
- Telegram Messenger TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime tinyasr: https://github.com/dkaraush/tinyasr
- Dataset ESPnet YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Silero VAD: https://github.com/snakers4/silero-vad
- Reson8 Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Conversion GGUF de cstr: https://huggingface.co/cstr/rumble-2-flash-GGUF
