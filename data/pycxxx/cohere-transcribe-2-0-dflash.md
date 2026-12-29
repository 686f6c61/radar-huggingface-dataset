# pycxxx/cohere-transcribe-2.0-dflash

## Resumen

`pycxxx/cohere-transcribe-2.0-dflash` es un modelo borrador (draft) de decodificacion especulativa para el modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 de CohereLabs. No es un modelo ASR autonomo: propone bloques de hasta 15 tokens en una sola pasada que el modelo objetivo verifica tambien en una pasada, manteniendo la transcripcion final identica a la del objetivo greedy salvo diferencias de redondeo. Lo publica el usuario pycxxx bajo licencia Apache 2.0.

La innovacion principal es anadir cross-attention hacia la salida del encoder de audio del modelo objetivo. En ASR, las palabras siguientes dependen de audio aun no transcrito, por lo que un borrador solo textual adivina mal; leyendo las claves y valores ya calculados por el objetivo, el borrador "escucha hacia delante" y multiplica los tokens aceptados por pasada (de 1,75 a 7,00 en habla leida con 5 capas). Con solo 2 capas y 44,9 M de parametros, la velocidad por token en MLX resulta mayor que con 5 capas.

Es relevante ahora porque reduce los tiempos de transcripcion entre un 28 % y un 86 % frente a implementaciones sin borrador como transcribe.cpp o mlx-audio, con un modelo objetivo de 8 capas de decoder y soporte para 14 idiomas. El proyecto es experimental y su formato (format_version 2) no es compatible con checkpoints DFlash 2 estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de decodificacion especulativa (DFlash 2 con cross-attention) |
| Parametros totales | 44,9 M (44.861.184 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; propone bloques de hasta 15 tokens por pasada |
| Tipos de cuantizacion | No especificados para el borrador; los pesos se publican en BF16 (90 MB) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador sigue el diseno DFlash 2: un bloque enmascarado cuyas posiciones se ven entre si, K/V propios derivados de los estados ocultos de cinco capas del objetivo ([1, 2, 3, 4, 5], indices 0-based), dos convoluciones dinamicas de dos taps alrededor de cada subcapa y un selector sobre 16 candidatos con rango 256. Consta de 2 capas que leen el encoder del objetivo mediante cross K/V de las capas [3, 7] del decoder objetivo, e inicializa sus pesos a partir de esas mismas capas. El formato de checkpoint es `format_version` 2, distinto del DFlash 2 estandar.

Los datos de entrenamiento no se detallan en la informacion disponible; los tags apuntan a FLEURS, Multilingual LibriSpeech, Common Voice 22.0, Zeroth Korean, YODAS, VoxPopuli y People's Speech como fuentes del ecosistema del modelo objetivo. El autor reporta experimentos de 2.500 pasos sobre 56 horas y evaluaciones sobre 11,1 horas reservadas. La decodificacion especulativa se implementa en la herramienta tsplash (version 0.1.0 o superior), que requiere tanto el modelo objetivo como el borrador.

## Capacidades

- Generacion de propuestas de tokens para transcripcion en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Propuesta de hasta 15 tokens por pasada (por defecto 7 en tsplash) verificados en una pasada por el objetivo.
- Aprovechamiento del audio mediante cross-attention a la salida del encoder, sin recalcular el encoder.
- Compatibilidad con modo por lotes (medido con batch 8) y con audio largo (podcast de 40 minutos).
- No realiza transcripcion autonoma: no es utilizable sin Cohere Transcribe 2.0 ni sin un motor que implemente `format_version` 2.
- No dispone de tool calling, agentes ni otras capacidades conversacionales por si mismo.

## Casos de uso

- Transcripcion masiva de audio: integrado en tsplash acelera el proceso entre un 28 % y un 86 % frente a transcribe.cpp o mlx-audio, lo que abarata el coste de procesar grandes volumenes de grabaciones en 14 idiomas.
- Subtitulado en tiempo casi real en local: la reduccion de latencia (135 ms para 35,3 s de audio en ingles en un M5 Pro) facilita la generacion de subtitulos en flujos interactivos.
- Procesado de podcasts y reuniones largas: un podcast chino de 40 minutos se transcribe en 8,9 s con carga incluida, adecuado para ingestas periodicas en pipelines de datos.
- Servicios de transcripcion por lotes en produccion: el soporte de batch 8 con solo 93,0 ms frente a 99,0 ms sin borrador mejora el throughput en colas de trabajo compartidas.
- Investigacion sobre decodificacion especulativa multimodal: el proyecto incluye codigo de entrenamiento y formato en un repositorio publico, util para experimentar con cross-attention en borradores ASR.
- Despliegue en hardware Apple Silicon: probado sobre MLX en un M5 Pro, encaja en entornos sin GPU NVIDIA para transcripciones privadas.
- Filtrado de contenido en idiomas con recursos limitados: los idiomas de menor cobertura (por ejemplo griego o vietnamita) mantienen around 9-10 tokens por pasada en habla leida, reduciendo el tiempo de transcripcion sin sacrificar el resultado del objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU o HumanEval (no aplicables a ASR). Se ofrecen, sin embargo, metricas propias de decodificacion especulativa y velocidad.

Tokens por pasada de verificacion (audio reservado de 11,1 horas, propuestas de 15):

| Idioma | Habla leida | Habla espontanea |
|---|---:|---:|
| ar | 11,87 | 5,54 |
| de | 10,89 | 11,57 |
| el | 9,24 | 9,96 |
| en | 8,94 | 11,71 |
| es | 10,88 | 11,85 |
| fr | 10,52 | 11,49 |
| it | 10,12 | 10,81 |
| ja | 9,74 | 9,67 |
| ko | 10,04 | 9,47 |
| nl | 9,56 | 11,99 |
| pl | 10,52 | 10,70 |

Comparativa de disenos (56 horas, 2.500 pasos, tokens por pasada):

| Diseno | Leida | Espontanea |
|---|---:|---:|
| DFlash, 5 capas | 1,71 | 1,58 |
| DFlash 2, 5 capas | 1,75 | 1,59 |
| DFlash con cross-attention, 5 capas | 5,27 | 4,42 |
| DFlash 2 con cross-attention, 5 capas | 7,00 | 5,44 |
| Este diseno (2 capas) | 5,99 | 4,54 |

Velocidad total por grabacion (pesos de 8 bits, MacBook Pro M5 Pro de 20 nucleos GPU y 64 GB):

| Grabacion | Batch | transcribe.cpp | mlx-audio | tsplash sin borrador | tsplash con borrador |
|---|---:|---:|---:|---:|---:|
| Ingles, 35,3 s | 1 | 380,2 ms | 338,8 ms | 228,2 ms | 135,0 ms |
| Chino, 31,1 s | 1 | 269,4 ms | 230,2 ms | 162,0 ms | 100,8 ms |
| Chino, 31,1 s | 8 | 266,0 ms | no disponible | 99,0 ms | 93,0 ms |

## Requisitos de hardware

- El borrador ocupa 90 MB en BF16, por lo que la VRAM adicional sobre el modelo objetivo es minima (menos de 200 MB con estados intermedios).
- Hardware recomendado: la documentacion solo reporta pruebas en un MacBook Pro con M5 Pro de 20 nucleos GPU y 64 GB de memoria; no hay datos para A100, H100 ni RTX 4090.
- Es compatible con consumer GPU por su tamano, pero la via de ejecucion documentada es tsplash con MLX, orientada a Apple Silicon; no se confirma soporte CUDA.
- Opciones de despliegue: tsplash (unica herramienta que implementa el formato de borrador documentada), transcribe.cpp y mlx-audio pueden usar el modelo, pero sin el borrador.
- Latencia reportada: 135,0 ms para 35,3 s de ingles (batch 1) y 8,9 s para un podcast chino de 40 minutos con carga; throughput no detallado aparte de los valores por batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Estado |
|---|---|---|---|---|---|
| Este borrador (`cohere-transcribe-2.0-dflash`) | 44,9 M | Propuestas de hasta 15 tokens | Borrador especulativo para Cohere Transcribe 2.0 | Apache 2.0 | Experimental |
| DFlash 2 estandar | No disponible | Propuestas similares | Borrador para LLM, sin cross-attention | No disponible | Referencia de diseno |
| Cohere Transcribe 2.0 | No disponible | No disponible | Modelo ASR base, objetivo de este borrador | Aparece en el ecosistema como CohereLabs | Base |
| transcribe.cpp / mlx-audio sin borrador | No disponible | No disponible | Implementacion ASR directa | No disponible | Herramientas de inferencia |

No hay modelos equivalentes de borrador ASR con cross-attention publicados en la informacion disponible para comparar rendimiento directamente.

## Limitaciones y advertencias

- Proyecto experimental en desarrollo y pruebas: el diseno, los pesos y el formato de borrador pueden cambiar sin aviso; se recomienda fijar una revision.
- No es un modelo de reconocimiento del habla; necesita Cohere Transcribe 2.0 y un motor compatible con `format_version` 2 (actualmente tsplash).
- Incompatible con checkpoints DFlash 2 estandar por incluir cross-attention.
- La transcripcion final es la del objetivo greedy; no corrige errores de reconocimiento, solo acelera.
- El rendimiento medido solo cubre Apple Silicon con MLX; no hay datos para GPU NVIDIA ni para otros backends.
- En habla espontanea el arabe obtiene 5,54 tokens por pasada, notablemente por debajo del resto de idiomas.
- Los resultados de evaluacion excluyeron 99 clips cuyo texto aparece en entrenamiento; YODAS no identifica canales, por lo que puede haber solapamiento de hablantes entre entrenamiento y evaluacion.
- La licencia Apache 2.0 permite uso comercial, pero el estado inestable del formato implica riesgo de compatibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pycxxx/cohere-transcribe-2.0-dflash
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de entrenamiento y formato: https://github.com/pycxxx/cohere-transcribe-2.0-dflash
- Herramienta tsplash: https://github.com/pycxxx/tsplash
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Blog DFlash 2: https://inco.ai/blog/dflash2/
