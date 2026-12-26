# pycxxx/cohere-transcribe-2.0-nano-dflash

## Resumen

`cohere-transcribe-2.0-nano-dflash` no es un modelo de reconocimiento automático del habla (ASR) autónomo, sino un *draft model* de decodificación especulativa diseñado para acelerar la inferencia de `CohereLabs/cohere-transcribe-2.0-nano`, el modelo ASR multilingüe de referencia publicado por Cohere Labs. Lo desarrolla el usuario de Hugging Face `pycxxx` como componente auxiliar del ecosistema `dflash`, y requiere obligatoriamente el modelo objetivo y un motor de inferencia compatible con el formato de draft (`format_version` 1), como `tsplash`.

Su mecanismo es el de la decodificación especulativa clásica: el draft propone hasta 15 tokens en una sola pasada y el modelo objetivo los verifica en otra pasada única, manteniendo la transcripción final idéntica a la decodificación voraz (greedy) del objetivo salvo diferencias de redondeo. El interés actual reside en que permite reducir las milisegundos por decodificación en un factor medido de entre 1,05x y 1,80x en el motor `tsplash` (C++ y Metal, pesos del decoder en int8) sobre un Apple M5 Pro, con un coste en parámetros de solo 35,8 millones (72 MB en BF16) y entrenamiento en unas 75 minutos en un solo equipo.

El modelo cubre los 14 idiomas del objetivo (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye con licencia Apache-2.0, la misma que el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft de decodificación especulativa sobre decoder de target: 2 capas que leen los K/V de las capas 1 y 3 (0-based) del target `CohereLabs/cohere-transcribe-2.0-nano`; tipo `cohere_asr_v2_dflash` |
| Parametros totales | 35.805.952 (35,8 M; 72 MB en BF16) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en BF16; de manera indirecta, el motor `tsplash` ejecuta pesos del decoder en int8 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas, los mismos que el target) |
| Licencia | apache-2.0 (la misma que el target cuyos pesos inicia) |
| Formato de pesos | safetensors (pesos BF16, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El draft replica el decoder del target con solo 2 capas y se inicializa desde las capas del decoder de `CohereLabs/cohere-transcribe-2.0-nano`. Durante la decodificación especulativa, ese draft propone hasta 15 tokens en una pasada y el target verifica todas las propuestas de una vez; el resultados de la verificación es siempre la transcripción voraz del target, hasta diferencias de redondeo entre pasadas de un token y pasadas anchas. El entrenamiento se realizó con objetivo de predecir las transcripciones greedy del target (variante verbatim y variante clean), sin usar las transcripciones de los datasets como etiqueta directa: 20.000 pasos de AdamW en MLX sobre un único Apple M5 Pro, aproximadamente 75 minutos, learning rate 6e-4 con cosine decay y 16 posiciones aleatorias por clip; se guardó el checkpoint de mejor puntuación en desarrollo (paso 19.000).

El corpus de audio de entrenamiento suma 195 horas (FLEURS, 97 h; Multilingual LibriSpeech, 49 h; Common Voice 22, 42 h; Zeroth-Korean, 7 h), tomando las particiones propias de cada dataset para entrenamiento, desarrollo y test. Es un volumen pequeño en comparación con los datos habituales para este tipo de draft. La innovación destacable es precisamente su ligereza: 35,8 M de parámetros frente al modelo completo, con una tasa de aceptación medida en torno a 4,4 a 9,3 tokens por pasada de verificación según el idioma (media de 6,05 tokens por pasada en los splits oficiales de test, 2,6 horas de audio, con 15 propuestas).

## Capacidades

- Propuesta especulativa de hasta 15 tokens por pasada sobre el decoder del target ASR `cohere-transcribe-2.0-nano`.
- Mantener la transcripción idéntica a la greedy del target (verificado en todas las ejecuciones de medición, tanto con como sin draft).
- Cobertura multilingüe de 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Compatible con el formato de draft `format_version` 1 consumido por el motor `tsplash`.
- Aceleración de la fase de decoder del ASR, no de la fase de encoder (el encoder no se beneficia del draft).
- Parámetros de control ajustables: número de propuestas (óptimo medido en 7 para el motor `tsplash`; las estimaciones MLX muestran máximo en torno a 9-11 propuestas para el decoder aislado).

## Casos de uso

- Transcripción en tiempo real o casi real en aplicaciones de ASR de bajo perfil: al reducir el tiempo de decoder a menos de la mitad (por ejemplo, de 67,2 ms a 25,4 ms para un clip de inglés de 35,3 s), el modelo permite streaming de transcripciones con menor latencia total (de 97,5 ms a 56,0 ms de extremo a extremo).
- Aceleración de pipelines de ASR por lotes pequeños en producción: con batch 1 y 8, la ganancia medida en `tsplash` es de 1,80x en FLEURS (decoder de 35,3 ms a 13,6 ms por clip, total de 49,1 ms a 27,3 ms), útil para servicios de transcripción con baja concurrencia.
- Despliegue en portátiles o equipos Edge con Apple Silicon: el repo de 0,1 GB y el motor en C++ y Metal permiten correr transcripción multilingüe local sobre un Mac sin GPU dedicada, con mejoras medidas en M5 Pro.
- Transcripción multilingüe en contact centers y atención al cliente: los 14 idiomas cubiertos permiten procesar conversaciones en varios idiomas con un único par draft+target, sin cambiar de modelo.
- Integración en herramientas de subtitulado y actas automáticas en español, francés, alemán o inglés: la fidelidad verbatim del resultado (mismo transcript que el target) evita regresiones de calidad respecto a la decodificación no acelerada.
- Investigación en decodificación especulativa aplicada a ASR: el repo incluye datos de tasas de aceptación por idioma, por número de propuestas y comparativa frente a una línea base sin entrenamiento (la cabeza CTC de timestamps de palabras, que rinde 1,00 token por pasada), lo que sirve como referencia reproducible.
- Evaluación de eficiencia de motores de inferencia personalizados (`tsplash` o equivalentes que implementen el formato `format_version` 1).

## Benchmarks y rendimiento

Tokens aceptados por pasada de verificación (propuestas = 15; media por idioma; test oficiales, 2,6 horas de audio, excluidos 33 clips de Common Voice cuya frase aparece en entrenamiento; "1" significa sin ganancia):

| Idioma | Verbatim | Clean | CTC head (verbatim) | CTC head (clean) |
|---|---:|---:|---:|---:|
| ar | 9,31 | 9,34 | 1,00 | 1,00 |
| de | 6,37 | 6,35 | 1,00 | 1,00 |
| el | 5,84 | 5,82 | 1,00 | 1,00 |
| en | 4,81 | 4,86 | 1,00 | 1,00 |
| es | 7,11 | 7,03 | 1,00 | 1,00 |
| fr | 6,22 | 6,25 | 1,00 | 1,00 |
| it | 6,25 | 6,27 | 1,00 | 1,00 |
| ja | 5,63 | 5,57 | 1,00 | 1,00 |
| ko | 6,05 | 6,02 | 1,00 | 1,00 |
| nl | 5,81 | 5,80 | 1,00 | 1,00 |
| pl | 6,46 | 6,43 | 1,00 | 1,00 |
| pt | 5,91 | 5,90 | 1,00 | 1,00 |
| vi | 5,35 | 5,34 | 1,00 | 1,00 |
| zh | 4,38 | 4,38 | 1,00 | 1,00 |
| **Todos** | 6,05 | 6,04 | 1,00 | 1,00 |

Por fuente: FLEURS 6,03; Multilingual LibriSpeech 6,46; Common Voice 22 5,03.

Velocidad medida en el motor `tsplash` (C++ y Metal, pesos del decoder en int8), 7 propuestas, Apple M5 Pro, macOS 27.0.1, 2026-12-26. Milisegundos por grabación (medianas de 6 ejecuciones; fila FLEURS: media de 28 clips de test en 14 idiomas, 2 ejecuciones cada uno):

| Grabación | Batch | Decoder plain | Decoder draft | Total plain | Total draft | Speedup total |
|---|---:|---:|---:|---:|---:|---:|
| Inglés, 35,3 s | 1 | 67,2 | 25,4 | 97,5 | 56,0 | 1,74x |
| Chino, 31,1 s | 1 | 45,3 | 16,3 | 66,4 | 37,5 | 1,77x |
| FLEURS, 28 clips | 1 | 35,3 | 13,6 | 49,1 | 27,3 | 1,80x |
| Inglés, 35,3 s | 8 | 19,8 | 13,8 | 46,7 | 40,6 | 1,15x |
| Chino, 31,1 s | 8 | 8,5 | 7,3 | 26,6 | 25,4 | 1,05x |

Las transcripciones fueron idénticas con y sin draft en todas las ejecuciones. Con 11 y 15 propuestas, el resultado fue más lento que con 7 en todas las filas. Las estimaciones de aceleración del decoder por número de propuestas (MLX, BF16, un clip, 1,15 ms por token en decodificación de un token; solo decoder, no encoder): 1,5x con 3 propuestas; 1,9x con 5; 2,1x con 7; 2,2x con 9; 2,2x con 11; 2,1x con 15. No se publican métricas de precisión (WER) en la información disponible porque el draft no altera el transcript del target.

## Requisitos de hardware

- VRAM estimada para inferencia: el draft ocupa 72 MB en BF16 (35,8 M de parámetros); debe sumarse la memoria del target `cohere-transcribe-2.0-nano` (no especificada en la información disponible).
- GPU recomendadas: no disponible. Las únicas mediciones se realizaron sobre un Apple M5 Pro con Metal.
- Capacidad en GPU de consumo: el draft cabe en cualquier GPU consumer o en memoria unificada de Apple Silicon; no hay datos de rendimiento en tarjetas RTX, A100 o H100.
- Opciones de despliegue: motor `tsplash` (C++ y Metal), con soporte obligatorio del formato de draft `format_version` 1; se requiere el paquete `hf` para descargar target y draft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 56,0 ms totales para un clip de inglés de 35,3 s con batch 1 (97,5 ms sin draft); 27,3 ms totales por clip en FLEURS con batch 1 (49,1 ms sin draft); 40,6 ms totales con batch 8 en inglés (46,7 ms sin draft); la ganancia se diluye en lotes grandes (1,05x en chino con batch 8).
- Configuración óptima: 7 propuestas en `tsplash`; con 11 o 15 propuestas el rendimiento empeora en todas las filas medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| `pycxxx/cohere-transcribe-2.0-nano-dflash` | Draft de decodificación especulativa para ASR | 35,8 M | No disponible | 6,05 tokens/pasada; hasta 1,80x de aceleración total en `tsplash` | Apache-2.0 | Hugging Face, 0 descargas, 0 likes (en la información disponible) |
| Cabeza CTC del target como proponente sin entrenamiento | Línea base (sin entrenamiento) | No disponible | No disponible | 1,00 token/pasada (sin ganancia) | — | Incluida en la comparativa del autor |
| `CohereLabs/cohere-transcribe-2.0-nano` | Modelo ASR objetivo | No disponible en la información | No disponible | Es el modelo que el draft acelera; no se publican WER en la información disponible | Apache-2.0 | Hugging Face Labs de CohereLabs |
| Otros drafts DFlash para ASR | Draft de decodificación especulativa | No disponible | No disponible | No disponible | No disponible | No se han encontrado modelos comparables en la información disponible |

## Limitaciones y advertencias

- No es un modelo ASR: requiere obligatoriamente el target `CohereLabs/cohere-transcribe-2.0-nano` (commit `d99838e261282b5198596c33d7a106ca66230ff0` en la model card) y un motor que implemente el formato `format_version` 1; sin `tsplash` o equivalente, el repo no es utilizable.
- Entrenado y probado solo con habla leída; se espera menor tasa de aceptación (menos tokens aceptados por pasada) con habla espontánea, con ruido, con grabaciones largas o con cambios de idioma dentro de un mismo audio.
- Velocidad medida solo en un Mac (M5 Pro); en lotes grandes la ganancia se reduce drásticamente (1,05x en chino con batch 8). No hay mediciones en GPU NVIDIA ni AMD.
- El conjunto de entrenamiento es de 195 horas con 20.000 pasos optimizados en 75 minutos; es pequeño frente a lo habitual para drafts de este tipo, con posible infrautilización en dominios no leídos.
- Las estimaciones de aceleración por número de propuestas proceden de MLX en BF16 (decoder únicamente) y no son mediciones del motor `tsplash`; los costes de un motor optimizado difieren.
- El resultado del ASR no se degrada por el uso del draft (mismo transcript greedy), pero la calidad final depende por completo del target; cualquier sesgo, alucinación o limitación de idioma del target se hereda.
- Licencia Apache-2.0 y datos de entrenamiento CC-BY-4.0, CC0-1.0 y CC-BY-4.0: se debe cumplir la atribución de los datasets y la licencia del target.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/pycxxx/cohere-transcribe-2.0-nano-dflash
- Modelo base (target): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor de inferencia `tsplash`: https://github.com/pycxxx/tsplash
- Código de entrenamiento y formato del draft: https://github.com/pycxxx/cohere-transcribe-2.0-dflash
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset Zeroth-Korean: https://huggingface.co/datasets/kresnik/zeroth_korean
