# snakebird/cohere-transcribe-2.0-metal-q8q4

## Resumen

Cohere Transcribe 2.0 (2.15B) es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs, disenado para transcripcion robusta con marcas de tiempo a nivel de palabra. Esta ficha corresponde a la conversion cuantizada realizada por el usuario `snakebird` para el motor de inferencia `cohere-metal`, un runtime en Swift optimizado para Apple Silicon que utiliza la API Metal. La conversion mantiene la arquitectura original del modelo base (2.15B parametros) pero almacena los pesos del encoder en 8 bits y los del decoder en 4 bits, reduciendo el bundle a aproximadamente 2.2 GB.

El modelo base soporta 14 idiomas y esta orientado a transcripcion con timestamps, una capacidad especialmente util para subtitulado, analisis de audio y pipelines de procesamiento de voz. La relevancia de esta variante concreta reside en que permite ejecutar un modelo ASR de 2.15B en hardware Apple Silicon de forma local, con latencias del orden de 97 ms para clips de 5.4 segundos en un M3 Pro, sin depender de servicios en la nube ni de GPUs dedicadas.

Es importante senalar que este repositorio no es un modelo entrenado desde cero ni un fine-tuning: es una conversion de formato y cuantizacion del checkpoint original de Cohere Labs, publicada bajo licencia Apache 2.0. El bundle solo es compatible con el motor `cohere-metal`; no puede cargarse con Transformers, vLLM ni NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base ASR de Cohere Labs; encoder + decoder) |
| Parametros totales | 2.15B (segun titulo de la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder q8 (8 bits), decoder q4 (4 bits) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propio de cohere-metal (`weights.bin`, `index.json`, `vocab.json`, `alignment.json`); no es safetensors ni GGUF |
| Tamano del repositorio | 2.2 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0 (revision `e7a14c47621a0b2f905fe22e42f601ac0e218201`) |
| Pipeline | automatic-speech-recognition |
| Libreria | cohere-metal |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de encoder, numero de capas, mecanismo de atencion, etc.). Lo que si se documenta es que se trata de un modelo ASR de 2.15B parametros con soporte para marcas de tiempo a nivel de palabra, lo que implica la inclusion de cabeceras de alineamiento (alignment heads) en los pesos. El bundle convertido incluye un fichero `alignment.json` y las cabeceras de alineamiento dentro de `weights.bin`.

En cuanto al proceso de conversion, el repositorio documenta que se uso `tools/export.py` del proyecto `cohere-metal` (commit `6a63cfa0d53b4153ec0430e861e3fc058f007e48`) con el comando `--encoder-quant q8 --decoder-quant q4`. No se realizo ningun entrenamiento ni fine-tuning adicional: es exclusivamente una conversion de formato y cuantizacion post-entrenamiento. La model card cita el informe tecnico original de Cohere titulado "cohere-transcribe-2.0: robust speech recognition with timestamps" (2026), pero no se proporcionan en esta ficha detalles sobre el dataset de entrenamiento, numero de tokens de audio, ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps), util para subtitulado y alineamiento temporal.
- Procesamiento local en Apple Silicon mediante el motor `cohere-metal` (requiere macOS 26 o posterior).
- Inferencia de baja latencia: 97 ms (p50) para un clip de 5.4 s en ingles y 352 ms (p50) para un clip de 25.0 s en espanol, medido en un Apple M3 Pro.
- Consumo de memoria GPU de aproximadamente 2.2 GB.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso; es un modelo especificamente ASR.

## Casos de uso

- Subtitulado y transcripcion con marcas de tiempo: el modelo genera timestamps a nivel de palabra, lo que permite construir ficheros SRT/VTT alineados con precision (diferencias inferiores a 10 ms respecto a la referencia de transformers en las pruebas documentadas). Adecuado para pipelines de subtitulado automatizado en 14 idiomas.
- Transcripcion local en portatiles Apple Silicon: con 2.2 GB de memoria GPU y latencias de ~100-350 ms, es viable transcribir reuniones o notas de voz directamente en un Mac con M3 Pro o superior sin enviar audio a la nube, lo que resulta relevante por privacidad y coste.
- Procesamiento por lotes de archivos de audio en macOS: la CLI `cohere-metal transcribe --timestamps recording.m4a` permite integrar la transcripcion en scripts y flujos de trabajo automatizados sobre ficheros locales.
- Analisis de contenido multilingue: al cubrir 14 idiomas, puede emplearse para transcribir y clasificar contenido en arabe, chino, japones, coreano, griego, polaco, vietnamita, etc., en aplicaciones de moderacion o indexacion de audio.
- Integracion en aplicaciones Swift nativas: la API `Engine(folder:)` permite incrustar la transcripcion en apps macOS escritas en Swift, por ejemplo grabadoras de voz con transcripcion en tiempo real o herramientas de accesibilidad.
- Investigacion en ASR y evaluacion de cuantizacion: el bundle sirve como referencia para comparar el impacto de la cuantizacion q8/q4 frente al checkpoint original en tareas de transcripcion, dado que la model card documenta la verificacion contra las referencias de transformers y NeMo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible. La model card incluye unicamente datos de latencia y una verificacion cualitativa frente a las referencias:

| Prueba | Resultado |
|---|---|
| Clip 5.4 s en ingles (Apple M3 Pro) | 97 ms (p50) |
| Clip 25.0 s en espanol (Apple M3 Pro) | 352 ms (p50) |
| Memoria GPU | ~2.2 GB |
| Verificacion FLEURS (4 clips en/es) | Transcripcion identica a la referencia de transformers en 3 de 4 clips; en el cuarto (`en_us-1852__row_000300`) difiere solo en una cita final corrupta, donde las referencias de NeMo y transformers tambien difieren |
| Precision de timestamps | Todas las marcas de palabra dentro de 10 ms respecto a la referencia |

## Requisitos de hardware

- VRAM/memoria GPU estimada: aproximadamente 2.2 GB (dato medido en Apple M3 Pro).
- Hardware objetivo: Apple Silicon (se documenta M3 Pro; no se especifican otros chips, aunque el requisito es macOS 26 o posterior sobre Apple Silicon).
- No esta disenado para GPUs NVIDIA (A100, H100, RTX 4090) ni para CUDA; el bundle solo funciona con el motor `cohere-metal`.
- Opciones de despliegue: exclusivamente `cohere-metal` (compilado con `swift build -c release`), via CLI (`cohere-metal transcribe --timestamps`) o como libreria Swift (`Engine(folder:)`). No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni NeMo.
- Latencia y throughput: 97 ms p50 para 5.4 s de audio en ingles y 352 ms p50 para 25.0 s en espanol en M3 Pro. No se documenta throughput agregado (horas de audio por hora de proceso).

## Comparativa con modelos similares

No se dispone de datos de rendimiento (WER u otras metricas) del modelo en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable con alternativas como Whisper large-v3, Canary o Parakeet. A continuacion se compara solo en terminos de disponibilidad y formato, con la advertencia de que los datos de los modelos alternativos no provienen de la informacion suministrada y deben verificarse:

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Cohere Transcribe 2.0 metal q8q4 (esta ficha) | 2.15B | No disponible | Apache 2.0 | Bundle cohere-metal, solo Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (original) | 2.15B | No disponible | Apache 2.0 | Checkpoint original; compatible con Transformers, vLLM y NeMo |
| Alternativas ASR de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros no se incluye porque no hay datos de benchmarks en la informacion proporcionada para fundamentarla.

## Limitaciones y advertencias

- Compatibilidad restringida: el bundle solo funciona con el motor `cohere-metal`; Transformers, vLLM y NeMo no pueden cargarlo. Para esos entornos debe usarse el checkpoint original.
- Requisito de plataforma: macOS 26 o posterior sobre Apple Silicon. No hay soporte para Linux, Windows ni GPUs NVIDIA.
- Dependencia de version: los timestamps a nivel de palabra requieren el commit `6a63cfa0d53b4153ec0430e861e3fc058f007e48` de `cohere-metal` o posterior; versiones anteriores solo los soportan para el modelo Nano.
- Cuantizacion agresiva: el decoder esta en 4 bits y el encoder en 8 bits, lo que puede degradar la precision frente al checkpoint original en audio ruidoso o dominios no vistos. La model card solo verifica 4 clips de FLEURS.
- Alucinacion en citas o cierres: en una de las cuatro pruebas documentadas aparece una "cita final corrupta", un fenomeno conocido en modelos ASR y que tambien se observa en las referencias de NeMo y transformers en modo verbatim.
- Sin datos de sesgo ni evaluacion por idioma: no se publican metricas de WER por idioma ni analisis de sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio y citar el trabajo original de Cohere Labs segun la referencia BibTeX incluida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y sin validacion comunitaria amplia.
- No se documenta el comportamiento en audio de mas de 25 segundos ni la gestion de clips largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snakebird/cohere-transcribe-2.0-metal-q8q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Commit del convertidor: https://github.com/BradleyFarquharson/cohere-metal/commit/6a63cfa0d53b4153ec0430e861e3fc058f007e48
- Proyecto Escriba: https://github.com/emcifuentesc/escriba
- Cohere Labs: https://cohere.com/research
- Informe tecnico original: https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07

Nota: los resultados de busqueda web recibidos tratan sobre el videojuego "Snakebird" y el ave anhinga, y no guardan relacion con este modelo; no se han incluido como enlaces relevantes.
