# OpenASR/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de codigo abierto con 450 millones de parametros, desarrollado por Cohere y Cohere Labs. Este repositorio concreto, publicado por OpenASR, no contiene los pesos en su formato original, sino una conversion de los mismos al contenedor propietario `.oasr`, respaldado internamente por GGUF, para su ejecucion nativa en el runtime OpenASR sin dependencia de Python en tiempo de inferencia.

El modelo resuelve el problema de la transcripcion multilingue en entornos locales, incluyendo CPU y Apple Silicon, con un consumo de memoria muy contenido (entre 402 MB y 886 MB segun cuantizacion). Cubre 14 idiomas, entre ellos arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas. Su arquitectura es del tipo FastConformer encoder-decoder, la misma familia que su hermano mayor Cohere Transcribe 2.

Es relevante ahora porque ofrece una alternativa de pesos abiertos, con licencia Apache-2.0, para transcripcion en dispositivos sin GPU dedicada, con factores de tiempo real (RTF) de 0,02x a 0,06x en hardware Apple M1. El repositorio incluye builds fp16, q8_0 y q4_k, siendo q8_0 el recomendado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder |
| Parametros totales | 450M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8_0, q4_k |
| Idiomas soportados | 14 (arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF); checkpoint original en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer encoder-decoder, la misma familia arquitectonica y conjunto de funciones de transcripcion que Cohere Transcribe 2. FastConformer es una variante de Conformer con atencion submuestreada que reduce la longitud de la secuencia de entrada, lo que disminuye el coste computacional del encoder en tareas de audio de larga duracion.

No se dispone de informacion detallada sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El repositorio de OpenASR unicamente documenta el proceso de conversion: importacion del checkpoint fijado de CohereLabs mediante la herramienta `openasr model-pack import`, cuantizacion a fp16, q8_0 y q4_k, y empaquetado con enlace de pesos por mmap de copia cero y reutilizacion de buffers de grafo para minimizar la memoria pico.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas.
- Ejecucion nativa en CPU y Apple Silicon sin Python en tiempo de inferencia.
- Tres niveles de cuantizacion con degradacion minima de calidad: q8_0 mantiene un ΔWER del 0,0 % frente a fp16 en el clip de referencia JFK.
- Procesamiento por lotes mediante la CLI de OpenASR (`openasr transcribe`).
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de idioma explicita ni salida con marcas de tiempo en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio en CPU con un RTF de 0,05x en q8_0 sobre M1, lo que permite transcribir una hora de audio en unos tres minutos sin conexion a servicios externos.
- Subtitulado de contenido audiovisual multilingue: al cubrir 14 idiomas, se puede usar para generar subtitulos en ingles, frances, aleman, arabe o japones dentro de un pipeline de postproduccion.
- Asistentes de voz embebidos: los builds q4_k (402 MB) y q8_0 (512 MB) caben en dispositivos con memoria limitada, lo que facilita su integracion en aplicaciones de escritorio o sistemas empotrados con Apple Silicon.
- Cumplimiento y privacidad de datos: al ejecutarse completamente en local sin Python en inferencia, es adecuado para entornos donde el audio no puede salir del dispositivo, como sanidad o legal.
- Investigacion en ASR: sirve como linea base ligera de 450M parametros para comparar tecnicas de cuantizacion o evaluar el impacto de la conversion de formato en la calidad de transcripcion.
- Preprocesado de datasets de audio: la CLI permite transcribir grandes lotes de grabaciones para generar transcripciones de referencia o datos de entrenamiento en otros modelos.
- Accesibilidad: transcripcion en tiempo real de conversaciones presenciales en portatiles Apple Silicon con latencia baja (RTF 0,02x en GPU M1).

## Benchmarks y rendimiento

El autor publica mediciones de eficiencia y calidad de transcripcion, pero no benchmarks estandar de ASR como WER sobre LibriSpeech, Common Voice o FLEURS completos.

| Metrica | fp16 | q8_0 | q4_k |
|---|---|---|---|
| Tamano del fichero | 886.304.032 B (~845 MB) | 512.011.552 B (~488 MB) | 402.058.176 B (~383 MB) |
| RAM pico | 1,04 GB | 662 MB | no disponible |
| RTF en CPU M1 | 0,06x | 0,05x | no disponible |
| RTF en GPU M1 | 0,03x | 0,02x | no disponible |
| ΔWER vs fp16 (clip JFK) | 0,0 % | 0,0 % | no disponible |

En una evaluacion sobre 56 grabaciones FLEURS en 14 idiomas, el build q4_k coincidio con la salida fp16 oficial en 50 de 56 clips tras normalizacion de texto. Frente a referencias humanas, registro 189 ediciones de caracteres sobre 5.524 caracteres de referencia, lo que equivale a un CER normalizado del 3,42 %.

## Requisitos de hardware

- VRAM/RAM estimada: 1,04 GB en fp16, 662 MB en q8_0 y aproximadamente 400-500 MB en q4_k.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo esta optimizado para CPU y Apple Silicon (M1 y posteriores). No se documenta soporte CUDA.
- Cabe en cualquier GPU de consumo y en la mayoria de sistemas con al menos 1 GB de memoria libre.
- Opciones de despliegue: runtime OpenASR Core 0.2.1 o superior mediante la CLI `openasr`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,05x en CPU M1 y 0,02x en GPU M1 con q8_0 sobre un clip de 11 segundos, es decir, entre 20 y 50 veces mas rapido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (OpenASR) | 450M | 14 | no disponible | Apache-2.0 | `.oasr` | Optimizado para CPU y Apple Silicon, sin Python en inferencia |
| Whisper large-v3 (OpenAI) | 1.550M | ~99 | 30 s de audio | MIT | safetensors, GGUF, etc. | Mayor cobertura idiomatica y ecosistema mas amplio; requiere mas recursos |
| Whisper small (OpenAI) | 244M | ~99 | 30 s de audio | MIT | safetensors, GGUF, etc. | Menor tamano pero menor precision en idiomas de bajos recursos |
| Cohere Transcribe 2 (completo) | no disponible | 14 | no disponible | Apache-2.0 | safetensors | Modelo hermano mayor del que Nano es la version reducida |

No se han publicado comparaciones directas de WER entre este modelo y Whisper en la informacion disponible.

## Limitaciones y advertencias

- Solo se documentan 14 idiomas; no cubre la mayoria de lenguas de bajos recursos que si aborda Whisper.
- No se dispone de datos publicos de WER sobre benchmarks estandar, por lo que la calidad real frente a alternativas es dificil de verificar.
- El CER del 3,42 % procede de una muestra pequena (56 clips FLEURS) y no debe extrapolarse a todos los dominios.
- El modelo esta empaquetado en formato `.oasr`, lo que limita su uso a OpenASR; no es directamente cargable en frameworks como Transformers, vLLM o llama.cpp sin reconversion.
- No hay informacion sobre sesgos, robustez frente a ruido, acentos o audio de baja calidad.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar los terminos del modelo base original en CohereLabs.
- No se documenta soporte de marcas de tiempo, diarizacion ni deteccion de idioma, lo que puede limitar casos de uso avanzados.
- La fecha de creacion del repositorio (diciembre de 2026) y su bajo numero de descargas (866) sugieren un ecosistema joven con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenASR/cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio OpenASR: https://github.com/QuintinShaw/openasr
- Sitio web de OpenASR: https://openasr.org
