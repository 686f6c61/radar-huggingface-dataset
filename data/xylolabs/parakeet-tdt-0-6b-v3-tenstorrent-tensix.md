# Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix

## Resumen

Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix es una exportación cuantizada y adaptada al hardware Tenstorrent Tensix del modelo de reconocimiento automático de voz NVIDIA Parakeet TDT 0.6B v3. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su objetivo es permitir la inferencia de ASR sobre aceleradores Tenstorrent (en concreto, se han publicado medidas sobre un chip Blackhole p300c) mediante el runner propio `tensix-runner`.

El modelo conserva la arquitectura TDT (Token-and-Duration Transducer) del original, con aproximadamente 0,6 mil millones de parámetros, y aplica un esquema de cuantización particular: las 271 matrices de pesos implicadas en multiplicaciones matriciales se redondean a 9 bits de mantisa en formato `fp32-rne9`, mientras que el resto de tensores (subsampling, convoluciones depthwise, normalizaciones, sesgos y embeddings del predictor) permanecen en float32. El repositorio ocupa 2,5 GB y soporta 25 idiomas, con licencia CC BY 4.0 heredada del modelo base.

Su relevancia radica en que demuestra que un modelo ASR de producción puede ejecutarse a velocidad muy superior al tiempo real (RTF de 0,0096, unas 104 veces más rápido que tiempo real en estado estacionario) sobre silicio alternativo a GPU, con un consumo de 46,7 W por chip y una degradación mínima de precisión (WER del 2,0 % frente al 2,03 % del float32 de referencia en test-clean).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), exportacion para Tenstorrent Tensix |
| Parametros totales | Aproximadamente 0,6 mil millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (medido con clips de hasta 30 s, 2,705 GB de memoria) |
| Tipos de cuantizacion | `fp32-rne9`: 271 matrices de matmul en float32 con 9 bits de mantisa; resto de tensores en float32 |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC BY 4.0 (heredada de nvidia/parakeet-tdt-0.6b-v3) |
| Formato de pesos | Safetensors (carpeta `fp32-rne9/`, 2,508 GB) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un sistema de reconocimiento de voz de arquitectura Token-and-Duration Transducer. En TDT, el decodificador predice simultáneamente el token y la duración, lo que reduce el número de pasos de decodificación frente a transductores clásicos. La exportación de Xylolabs mantiene los nombres y formas de tensor del modelo original (`EXPORT-FORMAT.md`) y solo modifica la precisión de las matrices de matmul, redondeándolas a 9 bits de mantisa. No se ha publicado información sobre el dataset de entrenamiento, el número de tokens, el proceso de alineación ni si hubo RLHF o DPO; esos datos corresponderían a la model card del modelo base de NVIDIA y no están incluidos en la información disponible.

La innovación destacable de esta versión es el empaquetado específico para Tensix y su integración con `tensix-runner`, que en la práctica permite ejecutar un ASR de 0,6 B en un único chip Blackhole p300c con caché de programas de longitud variable. La inferencia se hace en float32 para la mayoría de tensores, lo que evita artefactos de cuantización más agresivos a cambio de un mayor uso de memoria.

## Capacidades

- Reconocimiento automático de voz (ASR) en 25 idiomas europeos y de Europa del Este, con salida de transcripción.
- Decodificación greedy TDT con normalización de texto básica (`BasicTextNormalizer`).
- Funcionamiento en modo batch 1 sobre un único chip Tenstorrent Blackhole p300c.
- Procesamiento de audio de 16 kHz mono, con clips evaluados de hasta 30 s y 361,96 s de audio agregado en las pruebas de rendimiento.
- No se han documentado capacidades de traducción, diarización, puntuación avanzada, tool calling ni agentes en la información disponible.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede transcribir audio de 16 kHz en 25 idiomas con una ventana de hasta 30 s por clip y RTF de 0,0096, lo que permite procesar horas de grabación en minutos sobre un solo chip.
- Subtitulado y transcripción de medios: con 104 veces tiempo real en estado estacionario, un servidor con varios chips Tenstorrent podría generar transcripciones y subtítulos de archivos largos en paralelo.
- Atención al cliente con transcripción en tiempo real: el bajo consumo (46,7 W por chip) y la latencia de carga de 5,7 s lo hacen adecuado para despliegues en edge o en centros de datos con restricciones térmicas.
- Cumplimiento y archivado de audio: la licencia CC BY 4.0 permite uso comercial con atribución, útil para transcribir grabaciones reguladas en entornos europeos multilingües.
- Investigación en ASR sobre hardware alternativo: sirve como referencia reproducible para comparar rendimiento y precisión de Tensix frente a GPU en tareas de reconocimiento de voz.
- Integración en pipelines de datos: el formato safetensors y la coincidencia de nombres con el modelo original facilitan sustituir la inferencia en GPU por inferencia en Tensix sin reescribir el pipeline de pre/post-procesado.

## Benchmarks y rendimiento

Precisión (decodificación greedy TDT sobre LibriSpeech, referencia CPU float32, `transformers 5.27.0`):

| Pesos | 13 clips dev-clean | 200 clips test-clean |
|---|---:|---:|
| `fp32-rne9/` | 2,27 % WER (4/176) | 2,03 % WER (94/4.634) |

Rendimiento en un chip Tenstorrent Blackhole p300c (batch 1, relojes de fábrica, `ttnn 0.83.0`, `tensix-runner` del 18-12-2026, 40 clips test-clean, 361,96 s de audio):

| Carpeta | Chips | RTF estacionario | RTF en frío (pasada 1) | Velocidad estacionaria | WER (40 clips) | Potencia de chip (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `fp32-rne9/` | 1 | 0,0096 | 0,87 | 104,2x tiempo real | 2,00 % | 46,7 | 5,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: 2,705 GB en inferencia con clips de 30 s; el repositorio pesa 2,5 GB (carpeta `fp32-rne9/` de 2,508 GB).
- Hardware objetivo: un chip Tenstorrent Blackhole p300c (batch 1). No se han publicado medidas para Wormhole ni para configuraciones multi-chip.
- GPU consumer: no aplica; el export está orientado a Tensix y no se documenta ejecución en GPU.
- Despliegue: `tensix-runner` (repositorio GitHub de Xylolabs) con `ttnn 0.83.0`; descarga mediante `hf download` incluyendo el patrón `fp32-rne9/*`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga de 5,7 s; RTF en frío de 0,87 en la primera pasada (calentamiento de la caché de programas de longitud variable) y RTF estacionario de 0,0096 (104,2x tiempo real) en la segunda pasada. Consumo medido de 46,7 W por chip mediante `hwmon` de TT-KMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix | ~0,6 B | Clips de hasta 30 s evaluados | WER 2,03 % test-clean; 104,2x tiempo real en Blackhole p300c | CC BY 4.0 | Hugging Face, `tensix-runner` |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | No disponible en la informacion | Modelo base; el export reporta 2,03 % WER en float32 de referencia | CC BY 4.0 | Hugging Face |
| Otros ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar con el modelo base de NVIDIA; no se aportan datos de otros sistemas ASR de tamano similar para una comparativa cuantitativa.

## Limitaciones y advertencias

- El proyecto es una exportacion comunitaria independiente y no cuenta con el respaldo ni la afiliacion de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La cuantizacion `fp32-rne9` introduce un pequeno incremento de WER (2,03 % frente a la referencia float32) que debe verificarse en el dominio de aplicacion.
- La ventana de contexto de audio no esta documentada formalmente; las medidas se limitan a clips de hasta 30 s.
- No se documentan sesgos, comportamiento de alucinacion ni calidad por idioma mas alla del WER global en ingles (LibriSpeech); los 25 idiomas comparten la misma cabecera de salida y no hay evaluaciones por idioma en la informacion disponible.
- La licencia CC BY 4.0 permite uso comercial con atribucion y requiere mantener los avisos de licencia (`LICENSE` y `NOTICE`).
- El rendimiento medido depende de una version concreta de `ttnn` (0.83.0) y de `tensix-runner` (18-12-2026); cambios de version pueden alterar latencias y RTF.
- La primera ejecucion tiene un coste alto de calentamiento (RTF 0,87) por la compilacion de la cache de programas de longitud variable; en produccion hay que precalentar el modelo.
- No hay evidencia publicada de ejecucion en GPU ni en otros chips Tenstorrent distintos del Blackhole p300c.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/parakeet-tdt-0.6b-v3-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de assets y cuantizacion (`tensix-bfp-gptq`): https://github.com/XylolabsInc/tensix-bfp-gptq
