# xybrid-ai/TinyASR-GGUF

## Resumen

TinyASR-GGUF es una coleccion de 38 ficheros GGUF independientes que empaquetan los modelos de reconocimiento automatico del habla (ASR) de TelegramsMessenger/TinyASR, publicada por xybrid-ai como una cuantizacion Q4_0 lista para inferencia en dispositivo. Cada fichero corresponde a un paquete de uno o varios idiomas concretos (por ejemplo, el paquete en-es-it-pt cubre ingles, espanol, italiano y portugues) e incluye el vocabulario, los codigos de idioma y las listas de tokens especificas del paquete, por lo que no hace falta descargar todo el repositorio para transcribir en un idioma determinado.

El modelo base es un sistema ASR ligero basado en codificadores Zipformer y Zapformer, con un total de 64.415.585 parametros y ficheros cuantizados que ocupan entre 40 y 54 MiB cada uno. Cubre 78 codigos de idioma, incluidas variantes regionales del arabe, hindi, kurdo y japones. Esta orientado a ejecucion on-device en CPU: procesa una unica locucion de entre 155 ms y 30 segundos, remuestreada a mono y 16 kHz, y devuelve la transcripcion en JSON con IDs de tokens y fotogramas aproximados de emision cada 40 ms.

Su relevancia radica en que lleva reconocimiento de voz multilingue a entornos con recursos minimos, sin GPU y con un consumo de disco de decenas de megabytes. No obstante, esta publicacion no incorpora streaming, beam search, identificacion automatica de idioma, deteccion de actividad vocal ni deteccion de fin de turno, de modo que es una pieza de ASR de un solo turno mas que un motor conversacional completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores Zipformer y Zapformer (según paquete de idioma) |
| Parametros totales | 64.415.585 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 155 ms a 30 s por locucion) |
| Tipos de cuantizacion | Q4_0 (unico formato publicado) |
| Idiomas soportados | 78 codigos: af, am, ar (con 12 variantes), as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura `tinyasr`, version de esquema 1) |

## Arquitectura y entrenamiento

El modelo base emplea codificadores de la familia Zipformer y Zapformer, dos variantes de transformer convolucional eficiente creadas para ASR y disenadas para reducir el coste computacional frente a transformers estandar. Segun el paquete descargado, el codificador es Zipformer o Zapformer: por ejemplo, los paquetes en-es-it-pt, en-ru-uk, fr-de, ar o hi-mr-ur usan Zipformer, mientras que am, be, bn, el, fa, he, hu-fi-et, ja o ko usan Zapformer. Los parametros totales ascienden a 64.415.585.

Los detalles de entrenamiento (numero de tokens de audio, composicion del conjunto de datos, tecnicas de alineacion o regularizacion) no estan disponibles en la informacion proporcionada. Tampoco se documenta el uso de RLHF, DPO ni otros procesos de ajuste por preferencias, algo esperable en un modelo de ASR.

La innovacion practica de esta publicacion no esta en la arquitectura, sino en el formato y el empaquetado: 38 ficheros GGUF autononos de 40 a 54 MiB que agrupan vocabulario, codigos de idioma y listas de tokens, permitiendo cuantizacion Q4_0 y decodificacion greedy a contexto completo en CPU. El lector debe soportar la arquitectura `tinyasr` (esquema version 1); un cargador GGUF generico de generacion de texto no puede ejecutar estos ficheros.

## Capacidades

- Transcripcion de voz a texto en 78 codigos de idioma mediante paquetes por idioma o por familias de idiomas.
- Decodificacion greedy a contexto completo en CPU sobre locuciones de 155 ms a 30 s remuestreadas a mono 16 kHz.
- Soporte de paquetes multipagina con seleccion explicita de codigo de idioma (por ejemplo `ar-EG`, `ar-Gulf`, `ku-Sorani`, `ja-Kana`).
- Salida estructurada en JSON con transcripcion, IDs de tokens y fotogramas de emision de tokens cada 40 ms.
- Funcionamiento offline en dispositivo sin necesidad de GPU ni red.
- Todo lo referente a generacion de texto, razonamiento, codigo, tool calling, agentes o multimodalidad no aplica: es exclusivamente un modelo ASR.
- No incluye streaming, beam search, identificacion automatica de idioma, VAD, deteccion de fin de turno ni formateo de parrafos.

## Casos de uso

- Dictado offline en aplicaciones moviles y de escritorio: empaquetando un fichero Q4_0 de ~40 MiB se puede integrar dictado multilingue sin GPU ni conexion, transcribiendo cada locucion de hasta 30 s e insertando el texto en el campo activo.
- Subtitulado y transcripcion por lotes de grabaciones cortas: para entrevistas o notas de voz fragmentadas en locuciones de menos de 30 s, el modelo convierte cada segmento en texto en CPU con coste de memoria minimo.
- Asistentes por voz en entornos embebidos: dispositivos de bajo consumo (raspberry, electronica dedicada) pueden ejecutar inferencia con una huella de disco de 40-54 MiB y sin aceleracion hardware, usando los codigos de idioma como parametro de configuracion.
- Indexado y busqueda de audio en archivos personales: transcribiendo notas de voz y grabaciones cortas a JSON con marcas temporales de 40 ms se pueden construir indices de busqueda textual sobre contenido hablado.
- Prototipado de pipelines ASR multilingues: los 38 paquetes y sus listas de codigos cubren desde tamiles hasta yoruba o cantonés (`yue`), lo que facilita validar cobertura linguistica sin descargar un modelo multimodal completo.
- Transcripcion en entornos sin conectividad y con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, el audio no sale del dispositivo, lo que encaja en cumplimiento normativo para datos sensibles.
- Generacion de conjuntos de datos de voz etiquetada: la salida JSON con IDs de tokens y fotogramas de emision puede usarse para alinear transcripciones y construir datos de entrenamiento o evaluacion para otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con suficiente RAM para el fichero (~40-54 MiB) y un colchon para el vocabulario y las listas de tokens; no requiere VRAM cuantificable de forma separada.
- Cabe en cualquier GPU de consumo e, incluso, en dispositivos sin GPU al no necesitar aceleracion para el decodificador greedy en CPU.
- No se recomienda GPU dedicada para este perfil de modelo; su interes esta en ejecucion on-device sobre CPU.
- Despliegue mediante el binario `zzz` compilado con soporte ASR (`-Dasr=true`) y lector de la arquitectura `tinyasr` (version 1); no es compatible con vLLM, TGI, llama.cpp u Ollama, que son cargadores de generacion de texto.
- Latencia y throughput no disponibles; la documentacion solo indica que el decodificador es greedy a contexto completo y que los fotogramas de emision se producen cada 40 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-GGUF (esta publicacion) | 64.415.585 | 78 codigos | GGUF, Q4_0 | Apache 2.0 | Hugging Face, 38 paquetes |
| TelegramMessenger/TinyASR (modelo base) | 64.415.585 | 78 codigos | Pesos originales por paquetes | No disponible en la informacion | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa directamente comparable documentada es el modelo base TelegramMessenger/TinyASR, del que esta publicacion es una cuantizacion GGUF. No se dispone de datos de benchmarks que permitan comparar prestaciones con Whisper u otros modelos ASR.

## Limitaciones y advertencias

- Sesgos conocidos no disponibles: la model card no documenta sesgos linguisticos ni demograficos.
- Riesgo de alucinacion no cuantificado; el contenido de transcripciones en idiomas de bajos recursos puede degradarse sin que se publiquen metricas de error.
- El modelo no cubre streaming ni beam search: funciona por locuciones cerradas de 155 ms a 30 s, por lo que hay que trocear grabaciones largas manualmente.
- Se exige remuestreo a mono 16 kHz; unas condiciones de audio distintas pueden reducir la calidad de transcripcion.
- No hay identificacion automatica de idioma: en paquetes multipagina hay que indicar el codigo de idioma manualmente.
- Los fotogramas de emision cada 40 ms son aproximados y no marcan fronteras de palabra.
- La compatibilidad de ejecucion esta restringida a runtimes que implementen el lector `tinyasr` (esquema 1); los cargadores GGUF genericos no pueden ejecutar estos ficheros.
- La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de la propia licencia, pero la documentacion no aclara condiciones adicionales del modelo base.
- Repositorio sin descargas ni likes en el momento de redactar la ficha, lo que implica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xybrid-ai/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Directorio de paquetes del modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/models
- Fichero de ejemplo en-es-it-pt: https://huggingface.co/xybrid-ai/TinyASR-GGUF/resolve/main/TinyASR-en-es-it-pt-Q4_0.gguf
