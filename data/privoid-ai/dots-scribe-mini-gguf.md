# Privoid-ai/dots.scribe-mini-GGUF

## Resumen

dots.scribe-mini GGUF es la version cuantizada en formato GGUF de dots.scribe-mini, un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por Dots Studio y convertido por Privoid-ai para su uso con speech.cpp. El modelo transcribe audio en ingles y mandarin e incorpora diarizacion de hablantes (etiquetado de quien habla) y marcas temporales por segmento, orientado a grabaciones de reuniones multi-hablante. Con 2.349.243.536 parametros en pesos completos, el repositorio ofrece cuatro niveles de cuantizacion (F16, Q8_0, Q6_K y Q5_K) que van de 4,70 GB a 1,63 GB en disco.

Su relevancia reside en que permite ejecutar transcripcion con diarizacion de forma completamente offline en el propio equipo, sin enviar el audio a servicios en la nube, lo que encaja con escenarios con requisitos de privacidad. La salida incluye hablante, inicio, fin y texto en formato JSON, facil de integrar en pipelines. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque con una restriccion tecnica importante: los archivos solo funcionan con una rama especifica de speech.cpp y no son compatibles con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 2.349.243.536 (2,35 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K |
| Idiomas soportados | Ingles (en), mandarin (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a speech.cpp) |

## Arquitectura y entrenamiento

El repositorio es una conversion a GGUF del modelo base dots-studio/dots.scribe-mini. La model card no proporciona detalles sobre la arquitectura interna (tipo de encoder/decoder, atencion, mecanismos de diarizacion), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se detalla el funcionamiento del modulo de diarizacion o de las marcas temporales.

La informacion tecnica disponible se limita al proceso de cuantizacion a GGUF y al motor de inferencia: speech.cpp, una implementacion en C++17, con soporte de GPU via Metal en macOS y ejecucion en CPU en el resto de plataformas. El autor indica que la rama requerida es dots-scribe-mini-tm2s, fijada al commit a25de98e03b7a4e26e3b46c58c22d773dc350401, y que el binario debe compilarse con CMake 3.20 o superior.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ingles y mandarin.
- Diarizacion de hablantes: etiqueta cada segmento con un identificador de hablante (Speaker 0, Speaker 1, etc.) mediante la opcion `--speakers`.
- Marcas temporales por segmento (inicio y fin) mediante la opcion `--timestamps`.
- Salida estructurada en JSON con los campos speaker, start, end y text.
- Procesamiento por lotes y modo servidor local de API (`speech serve`), que mantiene el modelo cargado entre peticiones y escucha solo en la maquina local.
- Ejecucion totalmente offline, sin dependencias de red durante la inferencia.
- Generacion de subtitulos SRT con nombres de hablante (el codigo de ejemplo de la model card lo implementa).
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones de trabajo: el modelo procesa grabaciones WAV (previa conversion con ffmpeg desde MP3 u otros formatos) y devuelve segmentos con hablante y marcas temporales, adecuado para actas automaticas de reuniones en ingles o mandarin.
- Generacion de subtitulos con identificacion de hablante: el ejemplo de la model card produce archivos SRT con etiquetas "Speaker N", util para subtitular videos de sesiones tecnicas o entrevistas.
- Documentacion de reuniones con privacidad estricta: al ejecutarse integramente en local, permite transcribir material confidencial (legal, sanitario o financiero) sin exportar el audio a terceros.
- Integracion en aplicaciones de escritorio: el modo servidor local (`speech serve --port 8099`) expone la transcripcion como API HTTP en la propia maquina, pensado para apps que procesan muchas grabaciones y quieren evitar recargar el modelo.
- Pipelines de analisis de reuniones: la salida JSON con speaker/timestamp/text se puede ingerir en bases de datos o sistemas de resumenes posteriores para construir buscadores sobre transcripciones.
- Herramientas CLI en entornos sin GPU: en plataformas distintas de macOS la inferencia corre en CPU, de modo que puede desplegarse en portatiles modestos con el archivo Q5_K (1,63 GB).
- Prototipado con Python o Node.js: los ejemplos de la model card llaman al binario mediante subprocess/execFile sin requerir librerias externas, lo que facilita integrarlo en scripts existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica referencia cualitativa es un ejemplo real de salida con el archivo Q6_K sobre un clip corto de una reunion del corpus AMI (lineas con marcas temporales y etiquetas de hablante), sin metricas numericas como WER o DER.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Como orientacion por tamano de archivo: F16 4,70 GB (2,35 mil millones de parametros en FP16), Q8_0 2,51 GB, Q6_K 1,94 GB y Q5_K 1,63 GB; a estos valores hay que sumar memoria para el audio y el runtime.
- GPU recomendadas: no especificadas en la model card. En macOS la inferencia usa la GPU via Metal; en otras plataformas el autor indica que se usa la CPU.
- Compatibilidad con GPU de consumo: no se documenta explicitamente, pero el archivo Q5_K (1,63 GB) es de tamano reducido y en principio apto para GPUs de consumo; no hay datos oficiales sobre RTX 4090, A100 o H100.
- Opciones de despliegue: exclusivamente speech.cpp (rama dots-scribe-mini-tm2s, commit a25de98e03b7a4e26e3b46c58c22d773dc350401) con los binarios `speech` (CLI) y `speech serve` (servidor local). No funciona en llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: no disponibles. La model card advierte de que grabaciones demasiado largas pueden devolver transcripciones incompletas (campo `stop` distinto de "complete" o presencia de "untimed") y recomienda acortar el audio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de ASR con diarizacion.

## Limitaciones y advertencias

- Solo soporta ingles y mandarin; no se indica cobertura de otros idiomas.
- No hay datos publicados de WER, DER (error de diarizacion) ni de latencia, por lo que el rendimiento real no puede evaluarse con cifras.
- Incompatibilidad total con llama.cpp, Ollama y LM Studio: requiere compilar una rama concreta de speech.cpp fijada a un commit especifico, lo que complica el mantenimiento y la actualizacion.
- La salida puede ser incompleta en grabaciones largas; los ejemplos sugieren validar el campo `stop` y el campo "untimed" antes de usar el resultado.
- El binario de speech.cpp y la rama usada no forman parte del repositorio Hugging Face; su procedencia y mantenimiento recaen en un tercero (nemoramo/speech.cpp).
- No hay informacion sobre sesgos del modelo ni sobre su comportamiento ante acentos, ruido o solapamiento de voces.
- Riesgo de alucinacion en transcripcion: no documentado por el autor; en ASR este riesgo existe siempre con audio ruidoso o silencioso y no hay validacion oficial al respecto.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la rama de speech.cpp, que no se detallan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el mismo dia, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Privoid-ai/dots.scribe-mini-GGUF
- Modelo base: https://huggingface.co/dots-studio/dots.scribe-mini
- Sitio del autor: https://privoid.ai
- Motor de inferencia (rama dots-scribe-mini-tm2s): https://github.com/nemoramo/speech.cpp
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
