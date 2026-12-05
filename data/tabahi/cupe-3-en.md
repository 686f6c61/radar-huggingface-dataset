# Tabahi/CUPE-3-en

## Resumen

CUPE-3-en (también referido como p3cupe en el repositorio de código) es un codificador de fonemas convolucional (CNN) sin contexto, desarrollado por el autor Tabahi, orientado a tareas de alineamiento forzado (forced alignment), reconocimiento y segmentación de fonemas en inglés. El modelo produce una distribución de probabilidad sobre un inventario de 66 fonemas (etiqueta ph66, con 67 salidas incluyendo SIL) cada 5 ms, y deriva los límites de fonema mediante un decodificador de Viterbi segmentario sobre la secuencia de fonemas conocida.

Se trata de un modelo compacto, con 13.544.596 parámetros totales y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero para despliegue en CPU. Su campo receptivo es de 38,9 ms y cada fotograma ve como máximo 120 ms de audio, lo que refuerza su carácter local y sin contexto de largo alcance. Está entrenado sobre LibriSpeech (libri_500h, aproximadamente 497 horas) durante una época, con un calentamiento progresivo desde checkpoints anteriores.

El modelo resulta relevante para pipelines de procesamiento de habla que necesitan alineamiento fonético preciso y ligero, aunque el propio autor indica que ha sido superado por p4mbfa (modelos Tabahi/mbfa-<grupo de idioma>), y se mantiene únicamente por compatibilidad con el pipeline ph66 de BFA. La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN convolucional sin contexto (context-free CNN phoneme encoder) |
| Parámetros totales | 13.544.596 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (campo receptivo de 38,9 ms; ventana máxima de 120 ms por fotograma) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (pesos principales); checkpoint PyTorch Lightning en formato pickle (.ckpt) |
| Entrada | audio a 16 kHz, normalizado a RMS unitario por clip |
| Salida | logits de fonemas (67 clases) y de grupos fonéticos (17 clases) cada 5 ms |
| Resolución temporal | fotogramas de 5 ms (frame_stride) |
| Checkpoint | experimento pa07f, época 0 |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional sin contexto que procesa ventanas de audio de 120 ms con un solapamiento definido (slice_windows con 16000 muestras, ventana de 120 y salto de 80), y cuyos fotogramas de salida se cosen mediante stitch_windows. Cada fotograma tiene un campo receptivo de 38,9 ms, lo que limita la información disponible a un entorno local y evita dependencias de largo alcance. La salida se compone de dos cabezas: una de fonemas con 67 etiquetas ph66 (índice 0 = SIL, la última posición "noise" nunca se entrena) y otra de grupos fonéticos con 17 clases.

El entrenamiento se realizó sobre LibriSpeech libri_500h (~497 horas) durante una época, con un calentamiento progresivo desde checkpoints previos: pa07a (MLS, 7 idiomas, 100 h) → pa07b (libri_360h) → pa07c, pa07d, pa07e (libri_500h) → pa07f. Se emplearon los hiperparámetros min_phone_frames 3, soft 10, onset bonus 30 y ramp 3. Los límites de fonema se obtienen mediante un decodificador de Viterbi segmentario sobre la secuencia de fonemas conocida, leyendo el cruce de posteriores vecinas; el decodificador configurado en config.json usa mínimo 6 fotogramas, soft 10 y bonus de onset log-mel de 30,0.

## Capacidades

- Reconocimiento de fonemas: genera una distribución sobre 66 fonemas (ph66) cada 5 ms.
- Segmentación de fonemas: produce límites fonéticos mediante decodificación de Viterbi segmentaria.
- Alineamiento forzado: alinea una secuencia de fonemas conocida con la señal de audio (PeakLoss.align en p3cupe.loss).
- Clasificación de grupos fonéticos: cabeza auxiliar con 17 grupos.
- Procesamiento por ventanas: soporta audio de duración arbitraria mediante troceado y cosido de ventanas.
- Inferencia en CPU: el modelo es lo bastante pequeño para ejecutarse en CPU.
- No soporta tool calling, agentes, visión, audio generativo ni capacidades multilingües más allá del inglés.

## Casos de uso

- Alineamiento forzado en corpus de habla: dado un texto transcrito y su secuencia fonética, el modelo alinea los fonemas con la señal usando el decodificador de Viterbi, útil para construir corpus fonéticamente anotados a partir de LibriSpeech u otros audios en inglés.
- Anotación fonética automática para investigación lingüística: la salida cada 5 ms y los límites derivados permiten estudiar duraciones y patrones fonéticos en grabaciones en inglés.
- Preprocesamiento para sistemas de síntesis de voz (TTS): los límites y duraciones fonéticas extraídos pueden alimentar modelos acústicos que requieran alineamientos temporales.
- Evaluación de pronunciación: la detección de fonemas y sus límites permite comparar la producción del hablante con la secuencia esperada, aunque el modelo no está diseñado como evaluador de pronunciación de extremo a extremo.
- Segmentación para reconocimiento de habla: los alineamientos fonéticos pueden servir como característica auxiliar o para post-procesar salidas de ASR.
- Extracción de características en pipelines ligeros: con 13,5 M de parámetros y ejecución en CPU, es adecuado para entornos con recursos limitados o procesamiento por lotes sin GPU.
- Compatibilidad con el pipeline BFA ph66: el modelo se mantiene específicamente para este pipeline, por lo que encaja en flujos existentes que dependan de las etiquetas ph66.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| timit_lev_f1_25ms_tune | 76,1 |
| timit_lev_f1_25ms_holdout | 75,58 |
| timit_lev_f1_25ms_bonus0_holdout | 73,77 |
| timit_phone_hit_25ms_bonus0_holdout | 73,07 |
| timit_phone_hit_25ms_holdout | 68,73 |

Las métricas se calcularon sobre TIMIT (400 clips en inglés, nunca usados en entrenamiento), divididos en una mitad tune (para seleccionar checkpoint y decodificador) y una mitad holdout. lev_f1_25ms es la F1 de límites fonéticos con tolerancia de 25 ms; phone_hit_25ms es la proporción de fonemas cuyo inicio cae dentro de 25 ms. bonus0 indica el mismo decodificador sin el bonus de onset.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precisión completa, dado el tamaño de 13,5 M de parámetros y pesos de ~0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria; también en CPU.
- Opciones de despliegue: PyTorch nativo mediante el código del repositorio github.com/tabahi/bfa_models (directorio p3cupe/); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CUPE-3-en (Tabahi) | 13,5 M | ventana de 120 ms | fonemas/alineamiento | AGPL-3.0 | Hugging Face |
| p4mbfa (Tabahi/mbfa-*) | no disponible | no disponible | fonemas/alineamiento multilingüe | no disponible | Hugging Face |
| Otros alineadores fonéticos | no disponible | no disponible | alineamiento forzado | no disponible | no disponible |

El propio autor indica que p4mbfa supera a CUPE-3-en y emplea etiquetas standard_g2p en múltiples idiomas; CUPE-3-en se conserva por compatibilidad con el pipeline ph66 de BFA. No se dispone de datos de benchmarks de p4mbfa en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo superado: el autor lo declara reemplazado por p4mbfa; no se recomienda para nuevos desarrollos salvo que se requiera el pipeline ph66 de BFA.
- Solo inglés: el campo language declara únicamente en; no hay soporte multilingüe.
- Contexto local limitado: campo receptivo de 38,9 ms y ventana máxima de 120 ms por fotograma; no modela dependencias de largo alcance.
- Requiere secuencia de fonemas conocida para el alineamiento forzado; no es un sistema de reconocimiento de habla libre.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar a su uso en productos propietarios o servicios en red.
- Checkpoint en formato pickle (.ckpt): solo debe cargarse si se confía en el repositorio, por riesgo de ejecución de código.
- La etiqueta "noise" del inventario ph66 nunca se entrena, por lo que esa clase no es fiable.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; el rendimiento depende del dominio acústico (entrenado en LibriSpeech, lectura de audiolibros).
- No disponible información sobre cuantizaciones, latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Tabahi/CUPE-3-en
- Repositorio de código: https://github.com/tabahi/bfa_models (directorio p3cupe/)
- DOI: doi:10.57967/hf/12103
