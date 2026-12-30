# simonroetzer/quill-large-4bit

## Resumen

Quill Large 4-bit es una conversion cuantizada a 4 bits de Cohere Transcribe 2, un modelo de reconocimiento automatico del habla (ASR) de 2.000 millones de parametros desarrollado originalmente por Cohere y Cohere Labs. La conversion la publica el usuario simonroetzer y empaqueta los pesos, el vocabulario y la configuracion en un fichero portatil de 1,11 GB en el formato nativo de Quill, un motor de transcripcion escrito en Rust que ejecuta la inferencia en CPU.

El modelo resuelve la transcripcion de audio en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) sin necesidad de GPU, lo que lo hace relevante para entornos donde el coste energetico o la disponibilidad de aceleradores es una restriccion. La cuantizacion almacena 444 matrices de pesos en 4 bits con escalas en coma flotante, reduciendo de forma sustancial el espacio en disco respecto al modelo original.

Su utilidad practica depende del runtime Quill (requiere Rust 1.98 o superior, Git, curl y FFmpeg) y no es un checkpoint estandar de PyTorch o safetensors, por lo que su integracion en ecosistemas como Transformers, vLLM o WhisperX no es directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Cohere Transcribe 2; encoder-decoder de AA para transcripcion, detalles no publicados en la informacion disponible) |
| Parametros totales | 2B |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con escalas en coma flotante (444 matrices de pesos) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Quill (`.quill`); fichero `large-q4.quill` de 1,11 GB |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2 (2B), convertido a un formato cuantizado propio de Quill. La model card no detalla la arquitectura interna (si es transformer encoder-decoder, tipo CTC o hibrida), ni el volumen de datos de entrenamiento, ni si se aplico RLHF o DPO. Tampoco se describe el dataset de audio utilizado ni su composicion.

La innovacion tecnica de esta version no reside en la arquitectura, sino en el proceso de cuantizacion: 444 matrices se almacenan en 4 bits con escalas en coma flotante, lo que produce un unico fichero portatil de 1,11 GB. La model card incluye el SHA-256 del fichero (`001153c2ba3eaedc8ef734073d40a0322a3fc2476751090c83a92f9e7366470f`) y el checksum de origen que enlaza con el modelo original de Cohere. El runtime Quill empaqueta una vez en cada maquina destino (`large-local.quill`) para reutilizarlo en inferencias posteriores.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas con seleccion explicita de idioma (`--language en`) o deteccion automatica (`auto`).
- Transcripcion de ficheros de audio en CPU mediante el runtime Rust Quill.
- Ejecucion sin GPU, pensada para entornos con recursos limitados o despliegues locales.
- Formato portatil de un solo fichero con pesos, vocabulario y configuracion incluidos.
- No dispone, segun la informacion disponible, de tool calling, function calling, razonamiento multimodal, generacion de codigo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones ofimaticas en CPU: el fichero de 1,11 GB se copia a un portatil y se procesan grabaciones de audio convertidas a WAV mono a 16 kHz con FFmpeg, sin necesidad de GPU.
- Subtitulado de contenido audiovisual en distintos idiomas: la opcion `--language auto` y la lista de 14 idiomas permiten generar transcripciones para videos en arabe, japones, coreano o lenguas europeas con un unico modelo.
- Pipelines de archivado de llamadas o entrevistas: al ser un runtime en Rust y ejecutarse en CPU, encaja en servidores sin aceleradores dedicados que procesan lotes nocturnos de audio.
- Investigacion en ASR ligero y cuantizacion: el paquete permite evaluar el impacto de una cuantizacion de 4 bits con escalas en coma flotante frente al modelo base de 2B.
- Entornos de privacidad estricta: la transcripcion se realiza localmente sin enviar audio a servicios externos, siempre que se instale el runtime Quill y las dependencias (Rust, Git, curl, FFmpeg).
- Prototipado de aplicaciones de voz en escritorio: el motor Quill expone un binario de linea de comandos que se puede invocar desde scripts para convertir grabaciones en texto en un flujo de trabajo iterativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los benchmarks del proyecto Quill en el repositorio del runtime, pero no incluye cifras concretas de WER, latencia ni throughput.

## Requisitos de hardware

- Inferencia en CPU: el fichero cuantizado a 4 bits ocupa 1,11 GB, lo que permite ejecutarlo en equipos de escritorio con RAM suficiente para cargar el modelo y el audio (no se indica un minimo exacto en la informacion disponible).
- GPU: no se requiere GPU; el proyecto esta orientado explicitamente a inferencia en CPU.
- Cabida en GPU de consumo: no aplica para el flujo documentado; el formato `.quill` depende del runtime Quill y no de aceleracion CUDA.
- Opciones de despliegue: runtime Quill (`quill-asr`, binario compilado con `cargo build --release`). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Dependencias de sistema: Rust 1.98 o superior, Git, curl y FFmpeg.
- Latencia y throughput: no disponibles. La model card advierte de que el reconocimiento puede omitir palabras o repetir frases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Quill Large 4-bit (esta ficha) | 2B | No disponible | 14 | Apache 2.0 | Formato Quill, 1,11 GB |
| Cohere Transcribe 2 | 2B | No disponible | No disponible en esta informacion | Apache 2.0 | Modelo base en Hugging Face |
| Quill Nano 4-bit | No disponible | No disponible | No disponible | No disponible | Formato Quill, 4 bits (referenciado en la model card) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- El reconocimiento puede omitir palabras o repetir frases; la model card recomienda revisar manualmente las transcripciones importantes contra la grabacion.
- La model card no documenta sesgos por idioma, acento o dominio; no hay informacion sobre el rendimiento por lengua.
- No es un checkpoint estandar de PyTorch o safetensors: solo funciona con el runtime Quill, lo que limita su portabilidad fuera de ese ecosistema.
- El proceso requiere empaquetado previo (`--pack`) en cada maquina destino y depende de la disponibilidad de Rust 1.98 o superior, Git, curl y FFmpeg.
- La cuantizacion introducira degradacion frente al modelo base de 2B, aunque la model card no cuantifica el impacto en el WER.
- El modelo lleva menos de una hora publicado (creado y actualizado el 2026-12-30) y registra 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.
- Cohere y Cohere Labs no patrocinan ni respaldan esta conversion; la distribucion corre a cargo del autor del repositorio bajo la licencia Apache 2.0.
- La longitud de contexto no esta documentada, lo que impide planificar el procesado de audio largo sin pruebas previas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simonroetzer/quill-large-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision concreta del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Repositorio del runtime Quill: https://github.com/MrFruitDude/quill-asr
- Documentacion del formato Quill: https://github.com/MrFruitDude/quill-asr/blob/main/FORMAT.md
- Herramientas de cuantizacion: https://github.com/MrFruitDude/quill-asr/tree/main/tools/quantize
- Benchmarks del proyecto Quill: https://github.com/MrFruitDude/quill-asr#where-it-stands
- Quill Nano 4-bit: https://huggingface.co/simonroetzer/quill-nano-4bit
