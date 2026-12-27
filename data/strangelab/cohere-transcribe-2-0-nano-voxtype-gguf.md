# strangelab/Cohere-Transcribe-2.0-Nano-Voxtype-GGUF

## Resumen

Cohere Transcribe 2.0 Nano Voxtype GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por Strange Lab para su uso dentro de Voxtype, un dictado offline para Linux (con pruebas sobre ARM64). Se trata de una adaptacion de ingenieria, no de un modelo entrenado desde cero: el autor reempaqueta tensores del modelo base de Cohere Labs para que Voxtype los cargue sin servidor externo y con menor huella de memoria.

El aporte practico del fichero es el ahorro de recursos: un unico GGUF de 371 MB frente a los 528 MB del Q8 de catalogo, con un pico de memoria mediana de 502 MiB durante dictado (frente a 697 MiB) en la comparativa del autor sobre Voxtype 1.4.4 en Debian ARM64. El modelo base tiene 456.018.823 parametros de pesos completos segun metadatos de Hugging Face, repo de 0,4 GB y soporte para ingles, aleman, frances y espanol.

Es relevante ahora porque permite dictado multilingue completamente local en maquinas modestas, incluidos equipos ARM64, sin dependencias de nube y con licencia Apache 2.0. No es un modelo generalista de conversacion: es un ASR orientado a transcripcion y dictado, pensado para integrarse en herramientas de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automatico del habla, CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros totales | 456.018.823 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de audio; el autor usa clips de 4-10 s en ingles y 4-20 s en el resto para evaluacion) |
| Tipos de cuantizacion | GGUF Q4_K con tensores Q8_0 (nombre de fichero cohere-transcribe-2.0-nano-Q4_K-Q8_0.gguf) |
| Idiomas soportados | en, de, fr, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (371 MB, un unico fichero) |

## Arquitectura y entrenamiento

La model card no aporta detalles tecnicos de la arquitectura del modelo base, mas alla de su condicion de modelo ASR de Cohere Labs con 456 millones de parametros de pesos y soporte para cuatro idiomas. Tampoco describe datos de entrenamiento, numero de tokens, composicion del dataset ni procedimiento de ajuste (RLHF, DPO u otros).

La contribucion de esta publicacion es de cuantizacion y compatibilidad. Segun la model card, Voxtype 1.4.4 rechazaba el fichero Handy Nano Q4_K_M original por un tipo de tensor (tipo 13). Strange Lab sustituyo sus 52 tensores Q5_K por los tensores Q8_0 correspondientes y verifico los 915 tensores frente a sus fuentes; no hubo reentrenamiento. Existe un NOTICE y un LICENSE que documentan la procedencia, y se publica un SHA-256 del fichero para verificacion de integridad.

## Capacidades

- Transcripcion automatica del habla (ASR) en cuatro idiomas: ingles, aleman, frances y espanol.
- Funcionamiento completamente offline dentro de Voxtype, sin servidor separado.
- Seleccion explicita de idioma mediante configuracion (`voxtype config set cohere.language`), lo que el autor recomienda para reducir errores; el selector de idioma de la bandeja no aparece para este nombre de fichero.
- Integracion en escritorio Linux: salida por escritura directa o portapapeles con xdotool y xclip.
- Uso eficiente de memoria para dictado en maquinas ARM64 con pocos recursos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de otro tipo: es exclusivamente un modelo de transcripcion de audio a texto.

## Casos de uso

- Dictado offline en escritorio Linux: el fichero de 371 MB se carga en Voxtype 1.4.4 sin levantar un servicio aparte; el autor midio 502 MiB de pico mediano durante dictado en ARM64, adecuado para portatiles modestos.
- Documentacion multilingue en espanol, frances, aleman o ingles: seleccionando el idioma explicitamente se obtienen transcripciones de clips de 4-20 segundos; el autor reporta 13 errores en 405 palabras de espanol y 20 en 457 de frances en su set de prueba.
- Trabajo en entornos sin conexion o con datos sensibles: al ejecutarse localmente no hay envio de audio a servicios externos; conviene revisar el uso del portapapeles en caso de dictar texto delicado.
- Despliegue en ARM64 y equipos con poca RAM: el autor lo probo con tres CPU virtuales ARM64 y 6 GiB de memoria, y el fichero usa un 27,2 % menos de memoria de pico mediano incluyendo el arranque (512 MiB frente a 786 MiB del Q8).
- Flujos de transcripcion por lotes de clips cortos: puede invocarse con `voxtype transcribe ejemplo.wav` o integrarse en scripts que procesen WAV mono a 16 kHz.
- Alternativa ligerera frente a modelos mayores: para cargas donde baste un 2,74 % de WER agregado en cuatro idiomas, este fichero de 371 MB es mas ligero que el 2B del mismo autor (1,59 GB) y que el Q8 de catalogo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados en el Hub, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| automatic-speech-recognition | LibriSpeech clean validation y MLS dev (48 clips, cuatro idiomas) | WER agregado (%) | 2,744 |

Comparativa propia del autor con el Nano Q8 de catalogo en Voxtype 1.4.4 sobre ARM64:

| Metrica | Este Nano | Catalogo Nano Q8 |
|---|---:|---:|
| Tamanio de descarga | 371 MB | 528 MB |
| Pico mediano de memoria en dictado | 502 MiB | 697 MiB |
| Pico mediano incluyendo arranque | 512 MiB | 786 MiB |
| Errores de palabra en 1.494 palabras | 41 | 42 |

Desglose por idioma sobre 48 clips (12 hablantes por idioma, 4-20 s, con idioma explicito):

| Idioma | Palabras de referencia | Errores de este Nano | Errores del Q8 |
|---|---:|---:|---:|
| Ingles | 258 | 0 | 0 |
| Frances | 457 | 20 | 22 |
| Aleman | 374 | 8 | 8 |
| Espanol | 405 | 13 | 12 |

El autor indica que 42 de 48 transcripciones coincidieron exactamente y que el WER fue de 2,74 % frente a 2,81 %. Advierte que una diferencia de una palabra no establece ventaja de precision. La evaluacion uso clips de audiolibros (LibriSpeech clean validation y Multilingual LibriSpeech dev); el solapamiento con los datos de entrenamiento es desconocido.

## Requisitos de hardware

- VRAM o memoria: el autor reporta 502 MiB de pico mediano durante dictado y 512 MiB incluyendo el arranque en ARM64; las cifras describen su configuracion, no minimos garantizados.
- Entorno de prueba del autor: tres CPU virtuales ARM64 y 6 GiB de RAM con Debian ARM64 y Voxtype 1.4.4.
- GPU recomendadas: no disponible; el uso descrito es en CPU sobre ARM64 y no se documentan requisitos ni aceleracion por GPU.
- GPU de consumo: la model card no describe ejecucion en GPU consumer; el fichero esta orientado a dictado en CPU.
- Opciones de despliegue: Voxtype 1.4.4 con soporte nativo de Cohere; instalacion manual copiando el GGUF al directorio de modelos y seleccionandolo con `voxtype config select-model`. No se documentan otras runtimes (llama.cpp, vLLM, Ollama, TGI).
- Latencia y throughput: no disponibles; el autor no publica tiempos de transcripcion, solo uso de memoria y errores.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| Este fichero (Nano Voxtype GGUF) | 456.018.823 | en, de, fr, es | GGUF, 371 MB | Apache 2.0 | WER agregado 2,74 % (48 clips) | Q4_K con tensores Q8_0, 502 MiB de pico en dictado |
| Catalogo Nano Q8 (Voxtype) | no disponible | en, de, fr, es | GGUF, 528 MB | Apache 2.0 (derivado) | WER 2,81 % (48 clips) | Incluye selector de idioma en la bandeja; 697 MiB de pico en dictado |
| Cohere Transcribe 2.0 2B Voxtype (mismo autor) | no disponible | no disponible | GGUF, 1,59 GB | Apache 2.0 (derivado) | no disponible | Version mayor del mismo modelo base; mas precisa a costa de memoria y disco |
| Handy Nano Q4_K_M | no disponible | no disponible | GGUF | no disponible | no disponible | Voxtype 1.4.4 lo rechaza por tensor de tipo 13; origen de los tensores Q8_0 reemplazados |

## Limitaciones y advertencias

- Sesgos: no se documentan; al ser un modelo entrenado sobre audiolibros (los datos de evaluacion son LibriSpeech y Multilingual LibriSpeech), el dominio de voz leida y las variedades dialecticas de esos corpus pueden no representar otros acentos o registros.
- Alucinacion y errores: el autor advierte de que hay que comprobar nombres propios antes de enviar el texto; cita el caso de una transcripcion en espanol con "Cleves" donde la referencia y el Q8 tenian "Clay".
- Idioma: el modelo soporta en, de, fr y es; el autor no probo otros idiomas y recomienda fijar el idioma explicitamente. Para aleman hay que indicar `de` para que el filtro de muletillas no elimine palabras comunes como "um" o "er".
- Restricciones de licencia: Apache 2.0; la redistribucion debe respetar el LICENSE y el NOTICE del repositorio, que documentan la procedencia de los tensores.
- Caveats de produccion: el selector de idioma de la bandeja no funciona con este nombre de fichero; en X11 los textos con caracteres no ASCII pueden requerir pegado manual y sustituyen el portapapeles; un habla muy baja puede no activar la grabacion y subir la ganancia puede provocar saturacion.
- Evaluacion limitada: los benchmarks son de 48 clips de habla leida, no verificados en el Hub y con solapamiento desconocido con el entrenamiento; no hay datos de latencia ni de rendimiento en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-Voxtype-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision del modelo base citada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Version 2B para Voxtype: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF
- Fichero Handy Nano Q4_K_M de origen: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/tree/e964315c3683c5c767418452ccce0819f455ac11
- Voxtype 1.4.4: https://github.com/peteonrails/voxtype/releases/tag/v1.4.4
- Filtro de muletillas de Voxtype: https://github.com/peteonrails/voxtype/blob/daff7e54d18e419ccf80ad98413ae8afd8bf943c/src/text/mod.rs#L87-L100
- NOTICE: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-Voxtype-GGUF/blob/68498ea8548e91dd3f9f39e13a6748ed1b09b92c/NOTICE
- LICENSE: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-Voxtype-GGUF/blob/68498ea8548e91dd3f9f39e13a6748ed1b09b92c/LICENSE
- LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
