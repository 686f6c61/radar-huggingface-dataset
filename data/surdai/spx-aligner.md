# SurdAI/spx-aligner

## Resumen

SPX Aligner es un modelo de alineamiento forzado (forced alignment) desarrollado por SurdAI para mandarín, inglés y habla mixta (code-switching). Dada una grabación de audio y su transcripción, devuelve las marcas temporales de inicio y fin de cada carácter chino y cada palabra inglesa, incluso cuando el hablante alterna idiomas dentro de una misma frase.

El modelo se distribuye como un paquete completo con pesos en formato safetensors, runtime Python y audio de ejemplo, con un tamaño de repositorio de 0,9 GB. Ofrece tres presets de inferencia (`fast`, `balanced` y `pro`) que comparten los mismos pesos y permiten intercambiar velocidad por precisión, con soporte tanto de CPU como de GPU.

Su relevancia radica en el rendimiento declarado en su benchmark interno SPX Align Bench: el preset Balanced alcanza un 85,16 % de aciertos con tolerancia de 80 ms sobre 320.991 unidades puntuadas, frente al 75,99 % del mejor sistema externo comparado. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de alineamiento forzado con pesos en safetensors; el preset Pro usa un modelo aprendido para combinar predicciones de fronteras) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) y habla mixta (code-switching zh-en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se indica si se trata de un transformer, un modelo acústico híbrido o una combinación con un cabezal de alineamiento, ni se publican el número de parámetros ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO).

Lo que sí se documenta es el mecanismo de inferencia en tres modos que comparten pesos: `fast` alinea cada ventana en una sola pasada; `balanced` combina tres pasadas con pequeñas variaciones en la velocidad de reproducción; y `pro` emplea un modelo aprendido para combinar las predicciones de fronteras. El modo `balanced` es el que obtiene la mejor puntuación en el benchmark interno (85,16 % a 80 ms), seguido muy de cerca por `pro` (85,07 %) y `fast` (84,84 %).

## Capacidades

- Alineamiento forzado de audio con transcripción para obtener marcas temporales de inicio y fin por unidad (carácter chino o palabra inglesa).
- Soporte de habla mixta chino-inglés con detección de cambio de idioma dentro de una misma frase; el parámetro `language` acepta `auto`, `en`, `zh` o `mixed`.
- Exportación de resultados en JSON, CSV, SRT y WebVTT para subtítulos.
- Procesamiento por lotes mediante ficheros JSONL con campos `audio`, `text`, `id` y `language`.
- Ejecución en CPU y GPU, con selección automática de dispositivo (`device="auto"`).
- Tres presets de calidad intercambiables sin cambiar de pesos.
- Demo interactiva local (`spxalign-demo`) que permite escuchar cada palabra al hacer clic sobre ella.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Generación de subtítulos SRT y WebVTT: el modelo exporta directamente los tiempos por palabra o carácter, lo que permite producir subtítulos sincronizados a nivel de palabra para vídeo en chino, inglés o contenido mixto.
- Transcripción de reuniones bilingües: en escenarios como el ejemplo de la model card ("明天的 design review，改到下午三点。"), el modo `mixed` alinea correctamente frases que mezclan mandarín e inglés, algo habitual en equipos técnicos internacionales.
- Indexación y búsqueda de audio: las marcas temporales por palabra permiten construir índices que localizan el instante exacto en que se pronuncia un término, útil para búsqueda dentro de archivos de audio o vídeo.
- Doblaje y edición de vídeo: los tiempos por unidad facilitan el ajuste de pistas de voz, la sincronización de doblajes y el corte preciso de clips por frase.
- Análisis de corpus lingüísticos: la salida CSV con tiempos por palabra permite estudios de duración, pausas y ritmo del habla sobre grabaciones etiquetadas.
- Evaluación de sistemas ASR: al disponer de transcripción de referencia, el alineador sirve para medir errores de temporización de otros sistemas de reconocimiento de voz.
- Procesamiento masivo en servidor: el modo por lotes con `--batch-size 8` y el rendimiento declarado de 631,48× en tiempo real (13,7 horas de audio en 78,1 segundos con tres workers en una RTX 4090) lo hacen adecuado para pipelines de transcripción a gran escala.

## Benchmarks y rendimiento

Resultados del benchmark interno SPX Align Bench (35,3 horas, 391 grabaciones, 320.991 unidades puntuadas; referencias automáticas con acuerdo de al menos tres de cuatro sistemas; se excluyen fronteras a menos de 250 ms del borde del clip):

| Puesto | Configuracion | 80 ms ↑ | 20 ms F1 ↑ | Missing ↓ | Over 1 s ↓ | Drift ↓ |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | SPX Balanced | 85,16 % | 37,77 | 0 | 542 | 7 |
| 2 | SPX Pro | 85,07 % | 37,68 | 0 | 597 | 8 |
| 3 | SPX Fast | 84,84 % | 37,64 | 0 | 658 | 8 |
| 4 | Nemotron Ultra V2 | 75,99 % | 34,00 | 166 | 1.444 | 18 |
| 5 | Qwen Ultra + Local Head | 75,93 % | 30,85 | 0 | 2.412 | 33 |
| 6 | Zyphra FuseAlign 60k | 68,52 % | 25,41 | 13.872 | 3.832 | 45 |
| 7 | Cohere 2B (split) | 62,14 % | 20,57 | 0 | 742 | 6 |
| 8 | Cohere Nano 450M (split) | 61,41 % | 20,30 | 0 | 938 | 16 |
| 9 | Cohere 2B | 58,71 % | 20,08 | 17.946 | 257 | 4 |
| 10 | Qwen3 ForcedAligner 0.6B | 57,89 % | 22,22 | 32.506 | 1.029 | 3 |
| 11 | Qwen3 ASR 1.7B (attention) | 10,09 % | 4,41 | 4.515 | 1.655 | 31 |

Resultados por conjunto de datos (porcentaje de unidades con ambos extremos dentro de 80 ms; se muestran los grupos publicados en la model card):

| Dataset | Clips | Fast | Pro | Mejor externo | Puntuacion externa |
| --- | ---: | ---: | ---: | --- | ---: |
| THCHS-30 / Mandarin reading | 2.495 | 96,95 | 96,98 | Qwen Ultra | 95,50 |
| MELI / All | 276 | 90,91 | 90,95 | Qwen Ultra | 89,61 |
| MELI / Mandarin | 126 | 94,59 | 94,54 | Qwen Ultra | 92,81 |
| MELI / English | 131 | 87,80 | 87,97 | Qwen Ultra | 86,92 |
| MELI / Code-switching | 19 | 83,22 | 83,01 | Nemotron Ultra V2 | 83,66 |
| AMI / English meetings | 106 | 85,59 | 85,67 | Nemotron Ultra V2 | 76,0 |

Rendimiento de velocidad declarado: el preset Fast procesó 13,7 horas de audio en 78,1 segundos (631,48× tiempo real) en una RTX 4090, con tres workers, lotes de ocho y 4.582 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio de pesos ocupa 0,9 GB, por lo que la huella en memoria queda acotada por ese tamaño más el runtime.
- GPU recomendadas: la model card cita una RTX 4090 para la prueba de velocidad end-to-end; no se publican pruebas con A100, H100 ni otras GPU.
- Ejecución en consumer GPU: el modelo funciona en CPU (el ejemplo de inicio rápido se ejecuta con `--device cpu`) y en GPU con `device="auto"`, de modo que cabe en GPU de consumo.
- Opciones de despliegue: paquete Python propio (`pip install .` desde el repositorio descargado con `huggingface_hub`), CLI `spxalign`, modo JSONL por lotes y demo local `spxalign-demo`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 631,48× tiempo real con el preset Fast en RTX 4090 (13,7 horas en 78,1 segundos); el resto de cifras de latencia y memoria está en el documento SPEED.md del repositorio, no incluido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 80 ms (SPX Align Bench) | Licencia | Disponibilidad |
| --- | --- | --- | ---: | --- | --- |
| SPX Aligner (Balanced) | no disponible | no disponible | 85,16 % | MIT | Hugging Face (SurdAI/spx-aligner) |
| Nemotron Ultra V2 | no disponible | no disponible | 75,99 % | no disponible | no disponible |
| Qwen Ultra + Local Head | no disponible | no disponible | 75,93 % | no disponible | no disponible |
| Qwen3 ForcedAligner 0.6B | 0,6 B | no disponible | 57,89 % | no disponible | no disponible |
| Zyphra FuseAlign 60k | no disponible | no disponible | 68,52 % | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los sistemas comparados no aparecen en la información proporcionada; las cifras de rendimiento proceden del benchmark interno del propio autor, por lo que deben interpretarse con cautela.

## Limitaciones y advertencias

- El benchmark principal (SPX Align Bench) es interno y usa referencias automáticas generadas por acuerdo de al menos tres de cuatro sistemas, no anotaciones humanas verificadas; los resultados pueden estar sesgados hacia el propio modelo.
- El conjunto de code-switching de MELI solo tiene 19 clips, por lo que la comparativa en ese escenario es estadísticamente débil (el mejor sistema externo supera ligeramente a SPX en esa fila).
- Solo se documentan chino, inglés y habla mixta; no hay soporte declarado para otros idiomas.
- La transcripción debe contener únicamente las palabras pronunciadas: hay que omitir etiquetas de eventos como `[laugh]`, lo que exige preprocesar la entrada.
- El procesamiento por lotes puede desplazar algunas fronteras; para igualar el procesamiento de un solo fichero hay que usar `--batch-size 1`.
- No se documentan parámetros totales, arquitectura interna ni datos de entrenamiento, lo que dificulta evaluar sesgos acústicos o de dominio.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos de los modelos de terceros citados en las comparativas si se integran en el mismo pipeline.
- Riesgo de alucinación no aplicable en el sentido generativo (el modelo no produce texto libre), pero sí puede asignar tiempos erróneos si la transcripción no coincide con el audio.

## Enlaces

- Hugging Face: https://huggingface.co/SurdAI/spx-aligner
- Documento de velocidad de inferencia (SPEED.md): referenciado en la model card dentro del repositorio
- Resultados completos (BENCHMARKS.md): referenciado en la model card dentro del repositorio
- Metodología del benchmark (SPX-Align-Bench.md): referenciado en la model card dentro del repositorio
- Puntuaciones internas en CSV (spx-align-bench.csv): referenciado en la model card dentro del repositorio
- Script de reproducción (evaluation/reproduce.py): referenciado en la model card dentro del repositorio
