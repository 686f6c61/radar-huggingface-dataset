# prabanta-dev/whisper-large-v3-turbo-JNS

## Resumen

whisper-large-v3-turbo-JNS es una conversion de formato del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por el desarrollador prabanta-dev. No se trata de un reentrenamiento ni de una cuantizacion: los pesos se mantienen en media precision (fp16) tal y como los publico OpenAI, pero se reescriben en JNS, el formato propietario del motor de inferencia Janas-LLM, escrito en C y orientado a ejecucion local en CPU o GPU. El repositorio ocupa 1,6 GB y contiene un unico fichero de pesos de 1,63 GB.

El modelo hereda la arquitectura encoder-decoder de la familia Whisper y la variante "turbo", que reduce el numero de capas del decoder para acelerar la decodificacion manteniendo la calidad del large-v3. Resuelve transcripcion y traduccion de audio a texto sin conexion a la nube, y su interes practico esta en que permite desplegar ASR de alta calidad en equipos de sobremesa mediante una unica herramienta (Janas-LLM) que expone endpoints compatibles con la API de transcripciones.

La relevancia de esta publicacion es limitada pero concreta: solo es util si se utiliza el ecosistema Janas, ya que el fichero JNS no es legible por otras herramientas. El autor declara que la salida coincide con whisper.cpp sobre los mismos pesos, con un coseno medio de 0,999933 en los logits por token, lo que sirve como validacion de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, heredada de Whisper) |
| Tipos de cuantizacion | ninguno; pesos en media precision (fp16) |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper large-v3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | JNS (formato propietario de Janas-LLM); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder para speech-to-text descrito en el paper arXiv:2212.04356. La variante turbo recorta el decoder respecto a large-v3 para reducir coste de decodificacion, manteniendo el encoder de large-v3. No se ha realizado ningun entrenamiento, ajuste fino ni RLHF en esta publicacion: el autor indica explicitamente que "nothing was retrained or quantized".

La unica transformacion es la conversion de los safetensors y la configuracion de OpenAI al orden de lectura de Janas-LLM mediante la herramienta `hf2jns_whisper`, conservando el tokenizer y los filtros mel. La conversion es determinista: dos ejecuciones producen los mismos bytes. Como innovacion tecnica destacable, el autor reporta equivalencia numerica con whisper.cpp sobre los mismos pesos y audio, con coseno medio de 0,999933 en los logits de cada token.

## Capacidades

- Transcripcion de audio a texto (automatic speech recognition) en local, sin nube.
- Traduccion de audio a texto (endpoint `/v1/audio/translations` en Janas-LLM).
- Procesamiento de grabaciones largas segmentadas en ventanas de audio.
- Ejecucion en CPU o GPU segun el motor Janas-LLM.
- Servido mediante API compatible con los endpoints de transcripciones y traducciones.
- Integracion en la app de escritorio Brebus (microfono en el campo de chat y ajustes de voz).
- No dispone de tool calling, agentes ni modo de razonamiento: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en local: el modelo convierte grabaciones largas en texto sin enviar audio a servicios externos, adecuado para entornos con requisitos de privacidad.
- Subtitulado de video: genera transcripciones que se pueden alinear con pistas de subtitulos en pipelines de postproduccion.
- Dictado por voz en aplicaciones de escritorio: la integracion con Brebus permite introducir texto por microfono en el campo de chat.
- Traduccion de audio a texto en ingles: el endpoint de traducciones permite consumir contenido hablado en otros idiomas y obtener texto en ingles.
- Servicio de ASR autoalojado: mediante `janas-server` se expone una API de transcripciones para integrar en backends propios.
- Archivado y busqueda de contenido hablado: transcripcion masiva de grabaciones para indexacion y busqueda posterior.
- Prototipado en equipos sin GPU: al ejecutarse en CPU con Janas-LLM, permite pruebas de ASR en portatiles convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la equivalencia numerica con whisper.cpp: coseno medio de 0,999933 en los logits por token sobre los mismos pesos y el mismo audio.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero de pesos ocupa 1,63 GB en fp16; se necesita al menos esa cantidad de memoria mas el overhead del motor y del audio en proceso.
- GPU recomendadas: no especificadas por el autor; al ser fp16 y ~1,6 GB, cualquier GPU con 4 GB o mas de VRAM deberia poder alojarlo.
- GPU de consumo: si, cabe en GPUs de consumo con suficiente VRAM; tambien esta disenado para ejecucion en CPU.
- Opciones de despliegue: exclusivamente Janas-LLM (`janas-server`), la app Brebus o la CLI `janas-get`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato JNS es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-JNS | no disponible | no disponible (ventanas de 30 s) | JNS | MIT | Solo Janas-LLM |
| openai/whisper-large-v3-turbo | no disponible | no disponible (ventanas de 30 s) | safetensors | MIT | Transformers, whisper.cpp, etc. |
| whisper.cpp (pesos GGML de Whisper) | no disponible | no disponible (ventanas de 30 s) | GGML | MIT | whisper.cpp |

La diferencia principal frente a las alternativas no esta en calidad ni en tamano, sino en el formato: la version JNS solo es util dentro del ecosistema Janas, mientras que los safetensors originales y los pesos GGML tienen soporte amplio en herramientas estandar.

## Limitaciones y advertencias

- Formato propietario: el fichero JNS solo lo lee Janas-LLM; no se puede cargar con Transformers, whisper.cpp, faster-whisper ni otras herramientas habituales.
- Sin cuantizacion: al mantener fp16, no se beneficia de reducciones de memoria propias de formatos cuantizados.
- Sin datos de benchmarks propios: la calidad depende integramente del modelo base de OpenAI; no hay evaluaciones independientes de esta conversion.
- Riesgo de alucinacion: heredado de Whisper, especialmente en audio con ruido, silencios largos o idiomas de bajos recursos.
- Idiomas: la model card no detalla la lista de idiomas soportados; hay que remitirse a la documentacion de Whisper large-v3.
- Licencia MIT: permite uso comercial, pero se debe conservar la atribucion a OpenAI y al autor de la conversion.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Dependencia de version: requiere Janas-LLM v2026.11.18 o posterior.

## Enlaces

- Hugging Face: https://huggingface.co/prabanta-dev/whisper-large-v3-turbo-JNS
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio Janas: https://github.com/prabanta-dev/janas
- Releases de Janas-LLM: https://github.com/prabanta-dev/janas/releases
- Paper de Whisper: https://arxiv.org/abs/2212.04356
