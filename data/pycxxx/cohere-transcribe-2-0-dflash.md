# pycxxx/cohere-transcribe-2.0-dflash

## Resumen

`pycxxx/cohere-transcribe-2.0-dflash` es un borrador de decodificacion especulativa (draft model) para el modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 de CohereLabs. No es un modelo de ASR autonomo: necesita el modelo objetivo y un motor que implemente el formato de borrador (`format_version` 1), como tsplash. Su funcion es proponer hasta 15 tokens en una sola pasada para que el modelo objetivo los verifique de una vez, acelerando la decodificacion sin cambiar la transcripcion final.

El borrador tiene 35,8 millones de parametros (72 MB en BF16) y solo 2 capas, que leen las claves y valores (K/V) de las capas 3 y 7 del decodificador del modelo objetivo (indexadas desde 0). Sus pesos iniciales parten de las capas del decodificador del target.

Es relevante ahora porque reduce de forma medible la latencia de decodificacion de un sistema de transcripcion multilingue (14 idiomas) en hardware consumer, con un artefacto muy pequeno y entrenado en unos 80 minutos en un Apple M5 Pro, lo que lo convierte en una pieza reutilizable y de bajo coste dentro de un pipeline de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (dflash) de 2 capas que lee las K/V de las capas 3 y 7 del decodificador del target |
| Parametros totales | 35.805.952 (35,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el motor tsplash usa pesos de decodificador en int8) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (72 MB en BF16; el repo ocupa 0,1 GB) |

## Arquitectura y entrenamiento

El borrador es una variante reducida del decodificador del modelo objetivo: 2 capas que consumen las claves y valores de las capas 3 y 7 del decodificador de Cohere Transcribe 2.0. Propone hasta 15 tokens por pasada y el modelo objetivo los verifica en una sola pasada; la transcripcion resultante es la transcripcion greedy del objetivo, salvo diferencias de redondeo entre pasadas anchas y de un token. El formato de borrador que debe soportar el motor es `format_version` 1.

El entrenamiento uso 20.000 pasos de AdamW en MLX sobre un Apple M5 Pro (alrededor de 80 minutos), con tasa de aprendizaje 6e-4 y decaimiento coseno, y 16 posiciones aleatorias por clip. El borrador aprendio a predecir las transcripciones greedy del propio objetivo (en modo literal y limpio), sin usar transcripciones del dataset; se conservo el checkpoint con mejor puntuacion de desarrollo (paso 19.000). Los datos de audio suman 195 horas: FLEURS (CC-BY-4.0, 97 h, 14 idiomas), Multilingual LibriSpeech (CC-BY-4.0, 49 h, 7 idiomas), Common Voice 22 (CC0-1.0, 42 h, 6 idiomas) y Zeroth-Korean (CC-BY-4.0, 7 h, coreano). Las particiones de entrenamiento, desarrollo y test provienen de los splits propios de cada dataset.

## Capacidades

- Aceleracion de la decodificacion especulativa de Cohere Transcribe 2.0 mediante propuestas de hasta 15 tokens por pasada.
- Verificacion en una sola pasada por parte del modelo objetivo, manteniendo su transcripcion greedy.
- Cobertura multilingue de 14 idiomas en ASR: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Integracion con el motor tsplash (C++ y Metal), que implementa el formato de borrador requerido.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de forma autonoma: es un componente auxiliar de ASR.

## Casos de uso

- Transcripcion en tiempo casi real en portatil Apple Silicon: con tsplash, el borrador reduce el tiempo total de una grabacion de 35,3 s en ingles de 233,8 ms a 145,2 ms (1,61x) con batch 1, util para subtitulado o dictado interactivo.
- Procesamiento por lotes de archivos en escritorio: para un lote de 28 clips de FLEURS en 14 idiomas, el tiempo total baja de 114,3 ms a 70,9 ms con batch 1 (1,61x), lo que acelera la transcripcion masiva de corpus.
- Pipelines de evaluacion de ASR: permite obtener las mismas transcripciones greedy del objetivo con menor latencia, util para iterar rapido en pruebas de calidad sobre FLEURS, MLS o Common Voice.
- Subtitulado multilingue en aplicaciones de edicion: la ventana de idiomas (14) y el coste bajo del borrador (72 MB en BF16) permiten incluirlo en herramientas de escritorio sin penalizar el tamano del instalador.
- Integracion en servidores de transcripcion con GPU: en batch 8 el beneficio es menor (1,07x-1,14x), pero sigue ayudando en colas de trabajos con poca concurrencia.
- Investigacion sobre decodificacion especulativa: el codigo de entrenamiento y el formato, publicados en el repositorio del autor, permiten reproducir el procedimiento y adaptarlo a otros targets o idiomas.

## Benchmarks y rendimiento

Tokens verificados por pasada (audio de test oficial, 2,6 horas, 15 propuestas; un valor de 1 equivale a ninguna ganancia). Se comparan dos modos del borrador (verbatim y clean) con la linea base "CTC head", que usa la cabeza de marcas de tiempo de palabras del objetivo como proponente:

| Idioma | Verbatim | Clean | CTC head, verbatim | CTC head, clean |
| --- | ---: | ---: | ---: | ---: |
| ar | 9.36 | 9.33 | 1.00 | 1.00 |
| de | 6.38 | 6.38 | 1.00 | 1.00 |
| el | 6.24 | 6.32 | 1.00 | 1.00 |
| en | 5.20 | 5.26 | 1.01 | 1.01 |
| es | 7.26 | 7.17 | 1.00 | 1.00 |
| fr | 6.70 | 6.70 | 1.00 | 1.00 |
| it | 6.71 | 6.70 | 1.01 | 1.01 |
| ja | 6.15 | 6.20 | 1.00 | 1.00 |
| ko | 6.69 | 6.67 | 1.01 | 1.01 |
| nl | 6.22 | 6.16 | 1.00 | 1.00 |
| pl | 7.00 | 7.04 | 1.00 | 1.00 |
| pt | 6.28 | 6.29 | 1.00 | 1.00 |
| vi | 6.11 | 6.14 | 1.01 | 1.01 |
| zh | 5.20 | 5.23 | 1.00 | 1.00 |
| **All** | 6.51 | 6.52 | 1.00 | 1.00 |

Por fuente: FLEURS 6,46; Multilingual LibriSpeech 7,05; Common Voice 22 5,48.

Velocidad medida en tsplash (C++ y Metal, pesos de decodificador en int8), 7 propuestas, Apple M5 Pro, macOS 27.0.1, 2026-12-26 (milisegundos por grabacion; el total incluye el codificador):

| Grabacion | Batch | Decoder, plain | Decoder, draft | Total, plain | Total, draft | Total speedup |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ingles, 35,3 s | 1 | 119,7 | 32,0 | 233,8 | 145,2 | 1,61x |
| Chino, 31,1 s | 1 | 79,7 | 20,2 | 162,4 | 102,3 | 1,59x |
| FLEURS, 28 clips | 1 | 62,9 | 19,5 | 114,3 | 70,9 | 1,61x |
| Ingles, 35,3 s | 8 | 35,2 | 17,6 | 144,9 | 127,5 | 1,14x |
| Chino, 31,1 s | 8 | 15,0 | 9,1 | 94,0 | 88,2 | 1,07x |

Medianas de 6 ejecuciones; la fila de FLEURS es la media de 28 clips de test en 14 idiomas, 2 ejecuciones por clip. Las transcripciones fueron identicas con y sin borrador en todas las ejecuciones; 11 y 15 propuestas resultaron mas lentas que 7 en todas las filas.

Estimaciones de MLX (no medidas en motor) en BF16 sobre M5 Pro, con decodificacion de un token a 1,83 ms:

| Propuestas | Tokens por pasada | Pasada de verificacion, ms | Borrador y verificacion, ms | Aceleracion estimada del decodificador |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 3,47 | 2,10 | 3,22 | 2,0x |
| 5 | 4,63 | 2,16 | 3,36 | 2,5x |
| 7 | 5,42 | 2,24 | 3,54 | 2,8x |
| 9 | 5,93 | 2,18 | 3,79 | 2,9x |
| 11 | 6,25 | 2,13 | 3,91 | 2,9x |
| 15 | 6,51 | 2,09 | 4,10 | 2,9x |

## Requisitos de hardware

- VRAM del borrador: 72 MB en BF16 (0,1 GB de repositorio); el modelo objetivo Cohere Transcribe 2.0 anade su propio consumo, no disponible en la informacion proporcionada.
- GPU recomendadas: el autor midio con Apple M5 Pro (Metal); no se publican mediciones en GPU NVIDIA o AMD.
- Cabida en GPU consumer: el borrador cabe en cualquier GPU consumer, pero el sistema completo depende del target y de un motor con soporte del formato de borrador.
- Despliegue: motor tsplash (C++ y Metal, `format_version` 1); tambien hay decodificacion en MLX para estimaciones. vLLM, llama.cpp, Ollama y TGI no estan listados como soportados en la informacion disponible.
- Latencia y throughput: con 7 propuestas en batch 1, 145,2-233,8 ms totales para grabaciones de 31-35 s; en batch 8, 88,2-127,5 ms totales. La estimacion de decodificador es de 1,83 ms por token en BF16 en M5 Pro.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pycxxx/cohere-transcribe-2.0-dflash | Borrador de decodificacion especulativa para ASR | 35,8 M | No disponible | 6,51 tokens verificados por pasada (15 propuestas); 1,61x medido en batch 1 | Apache-2.0 | Hugging Face y GitHub |
| CohereLabs/cohere-transcribe-2.0 | Modelo objetivo ASR (base del borrador) | No disponible | No disponible | No disponible en la informacion proporcionada | Apache-2.0 (segun el borrador) | Hugging Face |
| CTC head del target | Linea base de proponente sin entrenamiento | No disponible | No disponible | 1,00-1,01 tokens por pasada | Apache-2.0 (segun el borrador) | Integrada en el target |

No se dispone en la informacion proporcionada de otros borradores de decodificacion especulativa comparables para este target.

## Limitaciones y advertencias

- No es un modelo de ASR autonomo: requiere el modelo objetivo y un motor que implemente el formato de borrador `format_version` 1 (por ejemplo, tsplash).
- Entrenado y evaluado con habla leida; se esperan menos tokens aceptados en audio espontaneo, con ruido, largo o con cambio de codigo.
- La velocidad solo se ha medido en un Mac (M5 Pro); en lotes la ganancia es mucho menor (1,07x-1,14x en batch 8).
- El conjunto de entrenamiento es pequeno (195 horas) frente a lo habitual para este tipo de borradores.
- Usar 11 o 15 propuestas fue mas lento que 7 en todas las filas medidas en tsplash.
- No se documentan sesgos por idioma o dialecto, ni riesgo de alucinacion especifico; la transcripcion es la del objetivo greedy, sujeto a sus propios errores.
- Las licencias de los audios de entrenamiento (CC-BY-4.0, CC0-1.0) deben respetarse en caso de redistribucion del conjunto de datos derivado.
- Al ser Apache-2.0, el uso comercial esta permitido; no obstante, la disponibilidad y calidad del target Cohere Transcribe 2.0 condicionan el uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pycxxx/cohere-transcribe-2.0-dflash
- Modelo objetivo: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor tsplash: https://github.com/pycxxx/tsplash
- Codigo de entrenamiento y formato: https://github.com/pycxxx/cohere-transcribe-2.0-dflash
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset Zeroth-Korean: https://huggingface.co/datasets/kresnik/zeroth_korean
