# Yehor/conmamba-uk-37m

## Resumen

ConMamba-uk-37M es un modelo de reconocimiento automático del habla (ASR) de 37,2 millones de parámetros desarrollado por Yehor, diseñado para transcribir audio en ucraniano, ruso e inglés, incluyendo cambios de idioma dentro de una misma grabación (code-switching). Es el hermano pequeño de Yehor/conmamba-uk (107M): emplea la misma arquitectura y receta de entrenamiento sobre 1313 horas de audio de YouTube, pero con un tercio de los parámetros y un 44 % del tamaño en ONNX int8 (44 MB frente a 157 MB en fp32).

La arquitectura, denominada Attentive ConMamba, sustituye la self-attention de un bloque Conformer por un mezclador Mamba bidireccional con atención local por canal, compartido entre ambas direcciones. El modelo transcribe con mayúsculas y puntuación e inserta etiquetas de idioma (`<uk>`, `<ru>`, `<en>`) al inicio de cada tramo, lo que permite marcar cambios de idioma. Su relevancia radica en que ofrece una alternativa CPU-friendly (factor de tiempo real 0,022 en int8 con 8 hilos) para despliegues de ASR multilingüe con requisitos de tamaño y latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Attentive ConMamba (Conformer con mezclador Mamba bidireccional y atención local por canal en lugar de self-attention) |
| Parametros totales | 37.153.160 (37,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio recomendada: hasta ~1 minuto por llamada; el scan interno es cuadrático en longitud) |
| Tipos de cuantizacion | fp32 (ONNX y safetensors), int8 (pesos lineales en ONNX) |
| Idiomas soportados | Ucraniano (uk), ruso (ru), inglés (en); soporta code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32 e int8) y safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en bloques Conformer en los que la self-attention se reemplaza por un mezclador Mamba bidireccional con atención local por canal (Attentive Mamba, Chien et al., Interspeech 2026), compartido entre las dos direcciones. La capa ConMamba original procede de Jiang et al. (ICASSP 2025). La configuración es de 6 capas × 448 de dimensión, con 37,2M de parámetros. Las características log-mel se calculan dentro del grafo ONNX, y el modelo produce log-probabilidades sobre 1804 tokens (blank = 0, ids 1801-1803 para las etiquetas de idioma), con frames de 40 ms.

El entrenamiento se realizó desde cero sobre 1313 horas de audio de YouTube (datasets speech-uk/yodas-tinyasr-50h, 650h y 820h, más google/fleurs), con la misma receta que el modelo de 107M. El tokenizador es el SentencePiece de 1801 piezas de w2v-bert-v6. La decodificación CTC puede combinarse con un modelo de lenguaje KenLM (lm-wiki de w2v-bert-v6) mediante búsqueda por haces (beam 64, alpha 0,3, beta 0). El autor desglosa el efecto de datos frente a tamaño: de los 19,5 puntos de WER (greedy, ucraniano) entre el modelo de 37M con 156 h y el de 107M con 1313 h, 15,3 puntos provienen de los datos y 4,2 del tamaño.

## Capacidades

- Reconocimiento automático del habla en ucraniano, ruso e inglés con salida CTC.
- Transcripción con mayúsculas y puntuación.
- Detección e marcado de idioma por tramo mediante etiquetas `<uk>`, `<ru>`, `<en>` al inicio de cada racha de idioma.
- Soporte de code-switching: en clips de YODAS con 2-3 piezas de idioma de hasta 60 s, la secuencia de etiquetas es exacta en el 96,8 % de las piezas (WER 26,4).
- Decodificación con modelo de lenguaje KenLM opcional (búsqueda por haces) para reducir el WER.
- Inferencia en CPU mediante ONNX Runtime (fp32 e int8) y en GPU mediante PyTorch con kernels mamba-ssm (CUDA).
- No dispone de tool calling, capacidades de agente, visión ni audio generativo: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de audio en CPU para aplicaciones de bajo consumo: con un factor de tiempo real de 0,022 en int8 sobre 8 hilos, puede transcribir una hora de audio en aproximadamente 80 segundos en un servidor sin GPU, lo que lo hace adecuado para procesamiento por lotes de archivos de audio.
- Subtitulado multilingüe de contenido de YouTube: el modelo marca los cambios de idioma con etiquetas y transcribe con puntuación, lo que facilita la generación de subtítulos en vídeos donde los hablantes alternan ucraniano y ruso.
- Atención al cliente en centros de contacto de Europa del Este: permite transcribir llamadas en ucraniano y ruso con un modelo de 44 MB desplegable en el propio servidor, reduciendo costes de infraestructura frente a modelos de mayor tamaño.
- Integración en pipelines de búsqueda y análisis de audio: al ser ONNX int8 y ejecutarse en CPU, puede incrustarse en servicios existentes sin GPU para indexar grabaciones y hacer búsqueda por texto.
- Evaluación comparativa de arquitecturas Mamba para ASR: el modelo sirve como referencia reproducible (código, logs y receta en GitHub) para investigar el efecto de datos frente a tamaño en modelos ConMamba.
- Transcripción de reuniones y notas de voz en dispositivos con recursos limitados: el tamaño de 44 MB en int8 permite desplegarlo en entornos edge o contenedores pequeños, siempre que los clips se corten a ~1 minuto por la naturaleza cuadrática del scan.
- Detección de idioma en grabaciones largas: las etiquetas de idioma por tramo permiten segmentar automáticamente audios multilingües antes de enviarlos a otros sistemas.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, reglas de puntuación de w2v-bert-v6: minúsculas, sin puntuación, ё = е, apóstrofos unificados; LM: lm-wiki de w2v-bert-v6, beam 64, alpha 0,3, beta 0):

| Conjunto | uk | ru | en |
|---|---:|---:|---:|
| FLEURS test, greedy | 20,61 | 26,88 | 39,34 |
| FLEURS test + LM | 12,43 | 15,28 | 26,41 |
| FLEURS dev, greedy | 21,43 | 25,03 | 40,57 |
| FLEURS dev + LM | 12,66 | 14,17 | 27,47 |
| YODAS test (vídeos held-out), greedy | 20,30 | 30,02 | 27,71 |

Comparación con modelos entrenados con los mismos datos (FLEURS test WER %, uk / ru / en):

| Modelo | Parámetros | Datos de entrenamiento | Greedy | + LM |
|---|---:|---|---|---|
| Attentive ConMamba 37M | 37M | 156 h (yodas-tinyasr-50h) | 35,93 / 43,75 / 49,29 | 20,99 / 25,66 / 34,36 |
| Attentive ConMamba 37M (este modelo) | 37M | 1313 h | 20,61 / 26,88 / 39,34 | 12,43 / 15,28 / 26,41 |
| Attentive ConMamba 107M | 107M | 1313 h | 16,43 / 21,87 / 33,95 | 10,81 / 13,43 / 22,60 |

Otros datos declarados: ONNX int8 en FLEURS uk obtiene 20,68 greedy en test y 21,79 en dev; con LM ajustado para int8 (alpha 0,4, beta 1) alcanza 12,29 en test y 12,80 en dev. La precisión de idioma por enunciado es del 99,95 % en FLEURS test. Velocidad: factor de tiempo real 0,023 (fp32) y 0,022 (int8) en ONNX con 8 hilos de CPU, frente a 0,041 y 0,039 del modelo de 107M en la misma CPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el modelo ocupa 157 MB (fp32) o 44 MB (int8) de pesos. En GPU, el consumo es mínimo (por debajo de 1 GB en inferencia con lotes pequeños).
- GPU recomendadas: cualquiera con CUDA para la ruta PyTorch (kernels mamba-ssm); para ONNX Runtime basta CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en equipos sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con script transcribe.py incluido), PyTorch con kernels mamba-ssm en CUDA, y decodificación KenLM con flashctc 0.7.1 y camel-kenlm.
- Latencia y throughput: factor de tiempo real 0,022 (int8) y 0,023 (fp32) con 8 hilos de CPU y un clip cada vez; aproximadamente 1,8 veces más rápido que el modelo de 107M en la misma CPU.
- Restricción de longitud: el scan interno es cuadrático en la longitud, por lo que se recomienda procesar clips de hasta ~1 minuto y cortar grabaciones más largas. Con int8, alimentar un enunciado cada vez para obtener salida reproducible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER FLEURS uk (greedy / +LM) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ConMamba-uk-37M (este modelo) | 37M | hasta ~1 min por llamada | 20,61 / 12,43 | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| ConMamba-uk-107M (Yehor/conmamba-uk) | 107M | hasta ~1 min por llamada | 16,43 / 10,81 | Apache 2.0 | Hugging Face |
| Attentive ConMamba 37M (156 h) | 37M | hasta ~1 min por llamada | 35,93 / 20,99 | Apache 2.0 | misma receta, menos datos |
| w2v-bert-v6 (referencia de puntuación y LM) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El WER en inglés es notablemente peor que en ucraniano y ruso (39,34 greedy y 26,41 con LM en FLEURS test), por lo que no es adecuado como modelo principal para inglés.
- El scan interno es cuadrático en la longitud: no procesar clips de más de ~1 minuto sin segmentar.
- Con cuantización int8, las activaciones se cuantizan por lote; alimentar un enunciado cada vez para salida reproducible.
- La ruta PyTorch requiere kernels mamba-ssm y CUDA; en CPU debe usarse ONNX Runtime.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no vistos o vocabulario técnico fuera del dominio de YouTube y FLEURS.
- El modelo inserta etiquetas de idioma en la salida; los consumidores deben filtrarlas si no se desean en el texto final.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo se distribuye sin garantías.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El modelo no incluye capacidades de agente, tool calling ni generación de texto libre; su uso está limitado a ASR.

## Enlaces

- Hugging Face: https://huggingface.co/Yehor/conmamba-uk-37m
- Modelo hermano de 107M: https://huggingface.co/Yehor/conmamba-uk
- Código, logs y receta de entrenamiento: https://github.com/PositiveLoss/conmamba-ukrainian
- Modelo de referencia y LM: https://huggingface.co/speech-uk/w2v-bert-v6
- Paper ConMamba (Jiang et al., ICASSP 2025): https://doi.org/10.1109/ICASSP49660.2025.10889391
- Paper Attentive Mamba (Chien et al., Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-1708
