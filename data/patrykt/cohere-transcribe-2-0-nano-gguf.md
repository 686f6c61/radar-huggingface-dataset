# PatrykT/cohere-transcribe-2.0-nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de aproximadamente 456 millones de parametros desarrollado por Cohere y Cohere Labs bajo licencia Apache 2.0. Este repositorio concreto, publicado por el usuario PatrykT, es una conversion no oficial a formato GGUF en cuantizacion Q8_0 del modelo original `CohereLabs/cohere-transcribe-2.0-nano`, pensada para ejecutarse con el motor CrispASR en la aplicacion Android Local Scribe. No se ha reentrenado ni ajustado nada: solo se han convertido y cuantizado los pesos.

El modelo resuelve el problema de transcripcion de voz a texto multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) con un tamano lo bastante reducido como para caber en dispositivos moviles. Su relevancia practica radica en que ofrece una alternativa abierta y ligera frente a servicios de ASR en la nube, con una huella de unos 504 MB en disco en esta cuantizacion.

La conversion incluye soporte de marcas de tiempo a nivel de palabra mediante una cabeza de alineacion dedicada, y esta verificada con hashes SHA-256 reproducibles. Es importante senalar que el archivo solo funciona con el backend `cohere_v2` de CrispASR (arquitectura GGUF `cohere-transcribe-v2`); ni llama.cpp ni whisper.cpp pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere Transcribe v2 (encoder-decoder ASR con cabeza de alineacion temporal) |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta ~30 s (recomendado) |
| Tipos de cuantizacion | Q8_0 (esta publicacion); pesos intermedios F16 en la conversion |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `cohere-transcribe-2-nano-q8_0.gguf`, 504.498.240 bytes) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento del habla de tipo encoder-decoder con una cabeza de alineacion especifica para generar marcas de tiempo a nivel de palabra. El `config.json` original define esa cabeza con `alignment_head_config` (tamano de vocabulario de marcas de tiempo 14965, tamano oculto 256 y tamano de kernel 5). El conversor de CrispASR lee esos mismos valores bajo nombres de release candidate (`word_timestamp_vocab_size`, `word_boundary_hidden_size`, `word_boundary_kernel_size`).

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens de audio procesados ni si hubo etapas de ajuste fino con RLHF o preferencias; la model card de esta conversion no los detalla. Lo que si se documenta con precision es el proceso de conversion: los pesos se leyeron desde la revision `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8` del modelo original, se escribieron como matrices F16 (918.603.776 bytes) y se cuantizaron a Q8_0 con `crispasr-quantize` sin matriz de importancia. De los 915 tensores, 335 quedaron en Q8_0; normas, sesgos, convoluciones, el banco de filtros mel y las cabezas de marcas de tiempo conservan su precision. Dos conversiones independientes (7 y 8 de diciembre de 2026) produjeron archivos F16 y Q8_0 identicos byte a byte.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con seleccion explicita de idioma mediante codigos ISO (`en`, `pl`, `es`, etc.).
- Generacion de marcas de tiempo a nivel de palabra gracias a la cabeza de alineacion incluida en el modelo.
- Procesamiento de audio en segmentos de hasta aproximadamente 30 segundos, en mono a 16 kHz.
- Funcionamiento totalmente local en CPU (verificado en Apple M2 Pro con 4 hilos), sin dependencia de servicios en la nube.
- Integracion con la aplicacion Android Local Scribe como modelo experimental para mejorar transcripciones tras una grabacion.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de reuniones en dispositivos moviles: Local Scribe usa este GGUF para mejorar la transcripcion de una grabacion ya realizada, aprovechando las marcas de tiempo por palabra para alinear el texto con el audio.
- Notas de voz offline en Android: al ejecutarse en CPU y ocupar unos 504 MB, permite dictado y transcripcion sin conexion en telefonos de gama media.
- Subtitulado de contenido multilingue: con 14 idiomas y marcas de tiempo por palabra, sirve para generar subtitulos sincronizados en ingles, espanol, frances, aleman, japones o chino, entre otros.
- Analisis de grabaciones de reuniones (AMI): los resultados reportados con microfono de mesa (21,0 % WER) y con auricular (18,7 % WER) indican utilidad en actas automaticas de reuniones, aunque con margen de mejora en audio lejano.
- Procesamiento por lotes en servidores sin GPU: al correr en CPU con CrispASR, se puede usar para transcribir archivos de audio en pipelines de bajo coste.
- Investigacion en ASR multilingue: como modelo abierto Apache 2.0 de 456 M de parametros, sirve de base para experimentos de cuantizacion, evaluacion de WER por idioma o comparacion con modelos mayores.

## Benchmarks y rendimiento

Datos de la model card de esta conversion (una sola ejecucion por cifra, Apple M2 Pro, CPU, 4 hilos, CrispASR v0.8.57, decodificacion greedy, idioma indicado, audio troceado en pausas de habla de maximo 30 s):

| Grabacion | Este GGUF Q8_0 (WER) | Pesos originales en Transformers float32 (WER) |
|---|---:|---:|
| FLEURS polaco, habla leida, 17,0 min (1.953 palabras) | 5,7 % | 5,3 % |
| Reunion en ingles AMI ES2004a 9:00–12:00, mezcla de auricular | 18,7 % | 18,7 % |
| La misma reunion, microfono de mesa lejano | 21,0 % | 21,2 % |

El autor advierte que no es una afirmacion general de precision y remite a la model card de Cohere para la evaluacion oficial del modelo. No se han publicado en esta informacion resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para CPU y no requiere GPU.
- GPU recomendadas: no disponibles; no se documenta uso en GPU.
- Cabe en hardware de consumo: si, verificado en CPU de Apple M2 Pro con 4 hilos; el archivo pesa 504.498.240 bytes (~0,5 GB), por lo que cabe en moviles Android y equipos de escritorio modestos.
- Opciones de despliegue: exclusivamente CrispASR con el backend `cohere_v2` (comando `crispasr --backend cohere_v2 -m cohere-transcribe-2-nano-q8_0.gguf -l en -f audio.wav`). llama.cpp y whisper.cpp no pueden cargarlo.
- Latencia y throughput: no disponibles; la model card no reporta tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este GGUF) | 456 M | segmentos ~30 s | 14 | Apache 2.0 | GGUF (CrispASR) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 456 M | segmentos ~30 s | 14 | Apache 2.0 | safetensors (Transformers) |
| Whisper small (referencia de categoria) | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento con otros modelos ASR de tamano similar, por lo que la comparativa cuantitativa queda limitada a la diferencia entre este GGUF y los pesos originales en float32 ya mostrada en la seccion de benchmarks.

## Limitaciones y advertencias

- Conversion no oficial: Cohere no ha revisado ni respalda este archivo; los problemas de conversion son responsabilidad del autor del repositorio.
- Solo funciona con CrispASR (backend `cohere_v2`); llama.cpp y whisper.cpp no lo cargan, lo que limita las opciones de despliegue.
- Silencio digital exacto: con audio de ceros exactos, CrispASR v0.8.57 genera texto inventado hasta su limite de tokens, mientras que el extractor de caracteristicas de Cohere anade un dither minimo y devuelve vacio. Hay que omitir el audio todo-ceros o anadir un dither pequeno antes de transcribir.
- Riesgo de alucinacion en segmentos sin habla o con ruido extremo, derivado del comportamiento anterior.
- Precision limitada en audio lejano: 21,0 % WER en microfono de mesa frente a 18,7 % con auricular en la reunion AMI evaluada.
- Las cifras de WER proceden de una sola ejecucion por grabacion y no constituyen una evaluacion general.
- Requiere indicar el idioma explicitamente entre los 14 codigos disponibles; no se documenta deteccion automatica de idioma.
- Licencia Apache 2.0 permite uso comercial, pero la titularidad del modelo corresponde a Cohere y Cohere Labs; deben conservarse los avisos de licencia.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PatrykT/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
