# SurdAI/spx-aligner

## Resumen

SPX Aligner es un modelo de alineamiento forzado (forced alignment) desarrollado por SurdAI para mandarín, inglés y habla mixta (code-switching). Recibe audio junto con su transcripción y devuelve marcas de inicio y fin para cada carácter chino y cada palabra inglesa, incluso cuando el hablante cambia de idioma a mitad de frase. Está publicado bajo licencia MIT en Hugging Face con un repositorio de 0,9 GB en formato safetensors.

Su relevancia inmediata radica en que cubre un hueco poco atendido: el alineamiento a nivel de palabra en escenarios bilingües chino-inglés, con exportación directa a SRT/WebVTT y ejecución tanto en CPU como en GPU. El autor publica un benchmark interno propio (SPX Align Bench, 35,3 horas y 320.991 unidades puntuadas) en el que sus tres modos de inferencia superan a sistemas externos como Nemotron Ultra V2, Qwen3 ForcedAligner 0.6B o Cohere 2B.

No se dispone de información pública sobre arquitectura interna, número de parámetros ni longitud de contexto: la model card describe únicamente el comportamiento de inferencia, los presets de calidad y los resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh), inglés (en) y habla mixta zh-en |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo, el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica el número de parámetros. El único dato técnico disponible sobre el funcionamiento interno es que los tres presets de calidad (`fast`, `balanced`, `pro`) comparten un único conjunto de pesos y se diferencian en el procedimiento de inferencia.

El modo `fast` alinea cada ventana en una sola pasada. El modo `balanced` combina tres pasadas con pequeñas variaciones en la velocidad de reproducción. El modo `pro` utiliza un modelo aprendido para combinar predicciones de fronteras. El despliegue se distribuye como paquete Python (`spxalign`) que se instala junto con los pesos desde el repositorio de Hugging Face.

## Capacidades

- Alineamiento forzado de audio con transcripción a nivel de carácter chino y palabra inglesa.
- Soporte de habla mixta (code-switching zh-en): detecta y alinea cambios de idioma dentro de una misma frase.
- Selección de idioma mediante el parámetro `--language`: `auto`, `en`, `zh` o `mixed`.
- Tres presets de calidad (`fast`, `balanced`, `pro`) sobre los mismos pesos.
- Exportación de resultados en JSON (con la transcripción original en el campo `text`), CSV de tiempos por palabra y subtítulos SRT y WebVTT.
- Ejecución en CPU y en GPU.
- Procesamiento por lotes mediante ficheros JSONL con campos `audio`, `text`, `id` y `language`, y control de `batch-size`.
- Interfaz de línea de comandos (`spxalign`), API Python (`ForcedAligner`) y demo web local (`spxalign-demo`).
- Comando de verificación de instalación (`spxalign --check`).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: el modelo es específico de alineamiento.

## Casos de uso

- Subtitulado automático de vídeo bilingüe: a partir de un audio y su transcripción, el modelo genera SRT o WebVTT con tiempos precisos por palabra; es adecuado porque exporta subtítulos de forma nativa y maneja frases conmezcla de chino e inglés sin segmentación previa.
- Transcripción con marcas de tiempo en reuniones internacionales: el modelo procesa audio de reuniones con hablantes que alternan inglés y chino, y el modo por lotes vía JSONL permite alinear horas de grabación en una única ejecución.
- Edición y recorte de audio basado en texto: al disponer de inicio y fin por palabra, se pueden recortar clips exactos a partir de una búsqueda en la transcripción, útil en producción de pódcast y archivo audiovisual.
- Evaluación y control de calidad de sistemas ASR: los timestamps por palabra permiten comparar la salida de un ASR contra una referencia y medir errores de frontera o palabras ausentes.
- Alineamiento de corpus para investigación en fonética y ASR: la salida CSV por palabra facilita construir datasets de entrenamiento alineados con precisión de milisegundos en inglés, chino y habla mixta.
- Doblaje y sincronización de locuciones: los tiempos por carácter chino permiten ajustar el ritmo de una locución doblada a la duración de la frase original.
- Indexación y búsqueda en archivos de audio a nivel de palabra: con timestamps exactos, un índice puede apuntar a la posición exacta de una palabra en un audio largo.
- Generación rápida a escala en CPU: el modo `fast` está diseñado para ejecutarse en CPU, lo que permite alinear grandes volúmenes sin GPU; como referencia de rendimiento, el autor reporta 13,7 horas de audio procesadas en 78,1 segundos (631,48×) en una RTX 4090 con tres workers, lotes de ocho y 4.582 clips.

## Benchmarks y rendimiento

Resultados del benchmark interno SPX Align Bench (35,3 horas, 391 grabaciones, 320.991 unidades puntuadas; referencias con acuerdo de al menos tres de cuatro sistemas):

| Puesto | Configuración | 80 ms ↑ | 20 ms F1 ↑ | Missing ↓ | Over 1 s ↓ | Drift ↓ |
|---:|---|---:|---:|---:|---:|---:|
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

Comparativas por dataset (ambos extremos dentro de 80 ms, en porcentaje):

| Dataset | Clips | Fast | Pro | Mejor externo | Puntuación externa |
|---|---:|---:|---:|---|---:|
| THCHS-30 / mandarín leído | 2.495 | 96,95 | **96,98** | Qwen Ultra | 95,50 |
| MELI / todos | 276 | 90,91 | **90,95** | Qwen Ultra | 89,61 |
| MELI / mandarín | 126 | **94,59** | 94,54 | Qwen Ultra | 92,81 |
| MELI / inglés | 131 | 87,80 | **87,97** | Qwen Ultra | 86,92 |
| MELI / code-switching | 19 | 83,22 | 83,01 | Nemotron Ultra V2 | **83,66** |
| AMI / reuniones en inglés | 106 | 85,59 | **85,67** | Nemotron Ultra V2 | 76,0 |

Rendimiento extremo a extremo reportado por el autor: 13,7 horas de audio en 78,1 segundos (631,48×) con el preset `fast` en una RTX 4090, usando tres workers, lotes de ocho y 4.582 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,9 GB en safetensors.
- GPU recomendadas: no se especifica una GPU mínima; el autor reporta throughput en RTX 4090.
- Ejecución en CPU: soportada y documentada, con `--device cpu`; el modo `fast` está pensado para CPU.
- Cabe en GPU consumer: sí, sin cuantización adicional aparente, dado el tamaño de 0,9 GB del repositorio, aunque la VRAM exacta no se indica.
- Opciones de despliegue: paquete Python `spxalign` (CLI y API `ForcedAligner`), demo local `spxalign-demo`, procesamiento por lotes con ficheros JSONL; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son frameworks de generación de texto y no aplican a este modelo).
- Latencia y throughput: 631,48× en `fast` con RTX 4090 y lotes de ocho; latencias detalladas en el documento SPEED.md incluido en el repositorio, cuyos valores no se han proporcionado en esta información.

## Comparativa con modelos similares

| Modelo | Tipo | 80 ms (bench interno) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| SPX Balanced (SurdAI) | Forced alignment | 85,16 % | MIT | Hugging Face |
| Nemotron Ultra V2 | Forced alignment | 75,99 % | no disponible | no disponible en esta información |
| Qwen Ultra + Local Head | Forced alignment | 75,93 % | no disponible | no disponible en esta información |
| Cohere 2B (split) | Forced alignment | 62,14 % | no disponible | no disponible en esta información |
| Cohere Nano 450M (split) | Forced alignment | 61,41 % | no disponible | no disponible en esta información |
| Qwen3 ForcedAligner 0.6B | Forced alignment | 57,89 % | no disponible | no disponible en esta información |

Parámetros, longitud de contexto y requisitos de hardware de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No hay información pública sobre sesgos del modelo, datos de entrenamiento ni composición del dataset.
- Riesgo de alucinación no aplicable en el sentido clásico (no genera texto), pero existe riesgo de fronteras erróneas: el benchmark interno registra 542 unidades con error superior a un segundo en el preset `balanced` y 7 segmentos con deriva.
- Solo se soportan chino, inglés y mezcla zh-en; no hay evidencia de rendimiento en otros idiomas.
- El uso por lotes puede desplazar algunas fronteras; el autor recomienda `--batch-size 1` para reproducir exactamente el procesamiento de un solo fichero.
- El benchmark SPX Align Bench es interno, con referencias automáticas (acuerdo de tres de cuatro sistemas) y elaborado por el propio autor; no es una evaluación independiente.
- La entrada de texto debe contener únicamente las palabras pronunciadas; hay que omitir etiquetas de eventos como `[laugh]`.
- En el dataset MELI / code-switching (19 clips), el mejor sistema externo (Nemotron Ultra V2, 83,66 %) supera ligeramente a los modos Fast y Pro de SPX Aligner.
- No se han publicado métricas de arquitectura ni parámetros, lo que dificulta estimar costes de despliegue a priori.
- Licencia MIT: permite uso comercial sin restricciones de copyleft; no obstante, no hay declaración explícita del autor sobre fines comerciales ni sobre garantías en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/SurdAI/spx-aligner
- SPEED.md (velocidad de inferencia): citado en la model card como `SPEED.md`, incluido en el repositorio
- BENCHMARKS.md (resultados completos): citado en la model card como `BENCHMARKS.md`, incluido en el repositorio
- SPX-Align-Bench.md (intervalos de confianza y definiciones de error): citado en la model card como `SPX-Align-Bench.md`, incluido en el repositorio
- spx-align-bench.csv (puntuaciones internas): citado en la model card como `spx-align-bench.csv`, incluido en el repositorio
- Script de reproducción: `evaluation/reproduce.py`, incluido en el repositorio
