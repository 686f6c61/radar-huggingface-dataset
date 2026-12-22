# simulacra-inc/chibi-tts

## Resumen

chibi-tts es un sintetizador de voz en japones de 4,5 millones de parametros desarrollado por simulacra-inc. Convierte texto en audio a 24 kHz en dos voces, yamato y mio, y esta disenado para ejecutarse tanto en Python como directamente en el navegador mediante el runtime propio chibi-runtime. La lectura del texto y los acentos los resuelve el modelo complementario chibi-yomi, mientras que chibi-tts se encarga de generar la forma de onda.

El modelo se entrena a partir de las voces de un modelo docente, Irodori-TTS v4.1-Small, y su codec Semantic-DACVAE-Japanese-32dim. Su principal interes reside en el tamano: con pesos float32 de 18,2 MB y versiones cuantizadas GGUF int8 de 5,1 MB e int4 de 3,1 MB, es viable en entornos con recursos muy limitados, incluidos navegadores. Ademas, permite anadir voces nuevas a partir de grabaciones mediante el subcomando `chibi-tts add-voice`.

La relevancia actual esta en la tendencia hacia modelos de sintesis de voz pequenos y desplegables en el cliente, sin depender de servicios en la nube. La licencia Apache 2.0 y la inclusion de los datos de entrenamiento base facilitan la reproduccion y la extension del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con sintesis source-filter |
| Parametros totales | 4.533.067 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32, int8, int4 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

chibi-tts emplea una arquitectura transformer con un esquema de sintesis source-filter, orientada a la generacion de voz a partir de texto y de la lectura fonetica proporcionada por chibi-yomi. El checkpoint principal se distribuye en float32 (18,2 MB), y existen versiones GGUF int8 (5,1 MB) e int4 (3,1 MB) para su ejecucion en el navegador con chibi-runtime. El repositorio incluye tambien un directorio `base/` con el estado de entrenamiento `last.pt` (87,1 MB), el checkpoint bajo `model/` y 1.120 clips de entrenamiento bajo `replay/` (344 MB) para reentrenar o anadir voces.

Los datos de entrenamiento son sinteticos: las frases fueron escritas por un LLM para el proyecto (CC0 1.0) y sintetizadas con Irodori-TTS v4.1-Small y su codec Semantic-DACVAE-Japanese-32dim (MIT), en las voces yamato y mio disenadas a partir de descripciones textuales. Cada clip se verifico con japanese-hubert-base-phoneme-ctc-v4 (Apache 2.0) para comprobar que decia su texto y alinear los fonemas, se rastreo el tono con torchfcpe (MIT) y se hizo una segunda comprobacion con Qwen3-ASR-1.7B (Apache 2.0). Las lecturas y acentos de las frases de entrenamiento los proporciono Haqumei 0.12.4 (Apache 2.0). El codigo parte de tiny-voca (Apache 2.0) de Muhammed Nazeem.

## Capacidades

- Sintesis de voz en japones a 24 kHz a partir de texto.
- Dos voces preentrenadas: yamato y mio.
- Resolucion de lecturas y acentos delegada a chibi-yomi, que incluye diccionario de palabras en ingles.
- Ejecucion en Python con los paquetes chibi-yomi y chibi-tts.
- Ejecucion en navegador mediante el paquete npm chibi-runtime, con cache en el navegador y descarga de los ficheros int4.
- Adicion de voces nuevas a partir de grabaciones con `chibi-tts add-voice`.
- No dispone de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de paginas web en el navegador: chibi-runtime descarga los ficheros int4 (3,1 MB) y sintetiza texto en japones sin salir del cliente, con un rendimiento medido de 103,2 (yamato) y 105,4 (mio) veces mas rapido que tiempo real en Chrome sobre Apple M5.
- Asistentes de voz embebidos en aplicaciones de escritorio o moviles: el checkpoint float32 de 18,2 MB cabe en memoria junto con el resto de la aplicacion y evita dependencias de red.
- Sistemas de accesibilidad para lectura de contenido japones: la sintesis a 24 kHz y la verificacion fonetica del entrenamiento (0,43% y 0,73% de tasa de error de fonemas) permiten una pronunciacion fiable en textos de uso general.
- Aprendizaje de idiomas: la separacion entre chibi-yomi (lectura y acentos) y chibi-tts (voz) permite generar audio de frases japonesas con la lectura correcta.
- Clonacion y personalizacion de voces: `chibi-tts add-voice` parte de `base/`, que incluye el estado de entrenamiento y 1.120 clips de replay, para adaptar el modelo a una voz nueva con datos propios.
- Prototipado de interfaces conversacionales: el bajo coste de inferencia y la ejecucion local permiten iterar sobre dialogos en japones sin coste por peticion.
- Generacion de audio para contenido educativo o narracion de documentos: el modelo produce audio de forma determinista a partir de la lectura de chibi-yomi, lo que facilita la regeneracion y el control de la pronunciacion.

## Benchmarks

Evaluacion con un reconocedor de fonemas que escucho, sin el texto, las 191 frases de test reservadas y comparo los fonemas escuchados con la lectura de chibi-yomi:

| Tasa de error de fonemas | yamato | mio |
|---|---:|---:|
| chibi-tts | 0,43% | 0,73% |
| Irodori-TTS v4.1-Small (docente) | 0,67% | 1,29% |

Nota del autor: chibi-tts pronuncia la lectura que se le entrega, mientras que el docente lee el texto por su cuenta. En Chrome sobre Apple M5, chibi-runtime lee el texto con chibi-yomi y lo sintetiza 103,2 (yamato) y 105,4 (mio) veces mas rapido que tiempo real.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para el checkpoint float32 (18,2 MB de pesos); 5,1 MB en int8 y 3,1 MB en int4 para chibi-runtime.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo esta pensado para CPU y para ejecucion en navegador.
- Cabe en cualquier GPU de consumo y en entornos sin GPU; el rendimiento medido en navegador es de 103,2 a 105,4 veces tiempo real en Chrome sobre Apple M5.
- Opciones de despliegue: paquetes Python chibi-yomi y chibi-tts; paquete npm chibi-runtime para navegador con ficheros GGUF int4; los GGUF solo funcionan con chibi-runtime.
- Latencia y throughput: no disponibles mas alla de la cifra de tiempo real en navegador indicada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chibi-tts | 4,5 M | no disponible | 0,43% (yamato) / 0,73% (mio) | Apache 2.0 | Hugging Face, GitHub, npm |
| Irodori-TTS v4.1-Small (docente) | no disponible | no disponible | 0,67% / 1,29% | no disponible | Hugging Face |
| Semantic-DACVAE-Japanese-32dim (codec) | no disponible | no disponible | no aplica (codec) | MIT | Hugging Face |

No se dispone de datos de otros sintetizadores japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- Las voces se entrenaron con habla sintetica de Irodori-TTS v4.1-Small, no con grabaciones humanas, lo que puede limitar la naturalidad y la variedad prosodica.
- La salida oficial de Irodori-TTS lleva marca de agua SilentCipher; no se indica si los clips derivados conservan dicha marca.
- Los ficheros GGUF solo funcionan con chibi-runtime; no son compatibles con llama.cpp ni con otros runtimes GGUF.
- La lectura de texto requiere chibi-yomi y su diccionario de palabras en ingles; chibi-tts por si solo no resuelve lecturas ni acentos.
- No se han publicado datos sobre sesgos, riesgo de alucinacion (poco aplicable en sintesis) ni comportamiento fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias de datos y codecs tienen sus propias licencias (MIT, BSD-3-Clause, CC0) que deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/simulacra-inc/chibi-tts
- Repositorio GitHub: https://github.com/simulacra-inc/chibi-tts
- chibi-yomi en Hugging Face: https://huggingface.co/simulacra-inc/chibi-yomi
- chibi-runtime en npm: https://www.npmjs.com/package/chibi-runtime
- chibi-runtime en GitHub: https://github.com/simulacra-inc/chibi-runtime
- Irodori-TTS v4.1-Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- japanese-hubert-base-phoneme-ctc-v4: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- torchfcpe: https://github.com/CNChTu/FCPE
- Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Haqumei: https://github.com/o24s/haqumei
- tiny-voca: https://github.com/n4ze3m/tiny-voca
