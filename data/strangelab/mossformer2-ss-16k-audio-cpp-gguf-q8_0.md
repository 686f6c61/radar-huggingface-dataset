# strangelab/MossFormer2-SS-16K-audio.cpp-GGUF-Q8_0

## Resumen

MossFormer2-SS-16K-audio.cpp-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0 mixto) del modelo de separación de fuentes de voz MossFormer2 SS 16K, desarrollado originalmente por Alibaba Speech Lab (alibabasglab) y empaquetado por el usuario strangelab para su uso con la librería audio.cpp. El modelo resuelve la tarea de separación de hablantes en mezclas mono: recibe una grabación con dos voces solapadas y devuelve dos pistas WAV independientes a 16 kHz.

Con 55,7 millones de parámetros y un tamaño de descarga de 69 MB, esta versión Q8 reduce un 38,15 % el peso frente al F16 oficial (112 MB) manteniendo una calidad de separación prácticamente idéntica (diferencia media de 0,04 dB en la métrica SI-SDR). Está pensada para escenarios donde se necesita salida a 16 kHz para editar o doblar líneas solapadas, y se ejecuta en Apple Silicon vía Metal, con builds oficiales para macOS arm64.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MossFormer2 (red de separación de habla con atención eficiente; detalles exactos no disponibles en la información proporcionada) |
| Parámetros totales | 55.736.034 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa clips de audio; la evaluación usó clips de 8 segundos) |
| Tipos de cuantización | Q8_0 mixto (GGUF); el modelo base también existe en F16 y F32 |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp) |
| Tamaño de descarga Q8 | 69.325.572 bytes (~69 MB) |
| Tamaño F16 de referencia | 112.087.204 bytes (~112 MB) |
| Tamaño F32 de referencia | 223.123.620 bytes (~223 MB) |
| Frecuencia de muestreo | 16 kHz |
| Pipeline | audio-to-audio |
| Librería | audio.cpp |

## Arquitectura y entrenamiento

El modelo base es MossFormer2 SS 16K de Alibaba Speech Lab, una arquitectura de separación de habla diseñada para separar dos hablantes en mezclas mono. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de ajuste fino con RLHF/DPO; estos datos no están disponibles en la model card.

La versión publicada por strangelab es una cuantización Q8_0 mixta en formato GGUF para audio.cpp. La model card documenta explícitamente que la cuantización Q8 conserva la calidad del modelo original: en la evaluación sobre HCRC Map Task, la mejora media SI-SDR de Q8 (5,63 dB) es prácticamente idéntica a la de F16 (5,62 dB) y F32 (5,60 dB), con una diferencia máxima de 0,04 dB entre las tres. El autor advierte que el procesamiento de clips completos (whole clip) reduce los posibles intercambios de pista (track swaps) de 13 a 5 clips frente al procesamiento por ventanas por defecto, a costa de un mayor uso de memoria.

## Capacidades

- Separación de dos hablantes en mezclas mono de audio.
- Salida de dos pistas WAV independientes a 16 kHz.
- Procesamiento de clips de audio (la evaluación se realizó con clips de 8 segundos).
- Modo de procesamiento "whole clip" que reduce los intercambios de pista frente al modo por ventanas.
- Ejecución en Apple Silicon mediante Metal (build oficial para macOS arm64).
- No es un modelo de generación de texto ni de visión; no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica (modelo de audio).

## Casos de uso

- Edición de pódcast y entrevistas: separar dos voces solapadas en una grabación mono para poder editar o doblar cada intervención por separado, aprovechando la salida a 16 kHz y el bajo peso de 69 MB.
- Doblaje y postproducción: aislar la voz de un hablante frente a la de otro en escenas con solapamiento para sustituir una línea por doblaje sin arrastrar la voz original.
- Transcripción asistida (diarización previa): preprocesar audio de reuniones o llamadas separando dos hablantes antes de pasar cada pista a un sistema ASR, mejorando la precisión en segmentos solapados.
- Limpieza de grabaciones de campo: separar una voz principal de una voz de fondo en entrevistas grabadas con un solo micrófono.
- Investigación en separación de fuentes: punto de partida ligero y cuantizado para reproducir experimentos de separación de habla en hardware de consumo (Apple Silicon) sin necesidad de GPU dedicada.
- Evaluación y benchmarking de pipelines de audio: usar el modelo como componente de referencia en comparativas de separación de hablantes, con métricas SI-SDR documentadas sobre HCRC Map Task.
- Aplicaciones de accesibilidad: mejorar la inteligibilidad de grabaciones con dos voces solapadas separándolas en pistas independientes para su reproducción o subtitulado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), evaluados sobre HCRC Map Task con audio.cpp en M4 Metal, clips de 8 segundos:

| Archivo y ajuste | Descarga | Ganancia media SI-SDR (dB) | Mejorados sobre la mezcla | Posibles intercambios de pista |
|---|---:|---:|---:|---:|
| Q8 mixto, clip completo | 69 MB | 5,63 | 14/20 | 5/20 |
| F16, clip completo | 112 MB | 5,62 | 14/20 | 5/20 |
| F32, clip completo | 223 MB | 5,60 | 14/20 | 5/20 |
| F32, ventanas por defecto | 223 MB | 0,68 | 10/20 | 13/20 |

Comparación adicional con TF-GridNet (33 MB, salida 8 kHz):

| Modelo y condición | Ganancia media SI-SDR (dB) | Mejorados sobre la mezcla |
|---|---:|---:|
| TF-GridNet, clips completos, puntuado a 8 kHz | 8,43 | No disponible |
| Q8, clips completos, puntuado a 8 kHz | 5,70 | No disponible |
| TF-GridNet con entrada 16 kHz y salida 8 kHz restaurada a 16 kHz | 6,02 | 17/20 |
| Q8, clips completos, entrada 16 kHz | 5,63 | 14/20 |

Notas del autor: seis de los 20 clips obtuvieron peor puntuación que la entrada con Q8; Q8 superó a TF-GridNet en 13 de 20 clips cuando ambos recibieron entrada a 16 kHz, pero las pérdidas mayores en los otros siete hicieron que la media de Q8 quedara por debajo de la de TF-GridNet. No se probó la velocidad ni grabaciones largas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el archivo Q8 ocupa 69 MB en disco y el procesamiento de clips completos puede requerir más memoria que el modo por ventanas.
- GPU recomendadas: la evaluación se realizó en Apple Silicon (M4) con Metal; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: sí, el tamaño de 69 MB permite ejecutarlo en equipos con poca memoria, incluidos portátiles Apple Silicon.
- Opciones de despliegue: audio.cpp (librería nativa); build oficial para macOS arm64 con Metal (versión v0.9.8-mr3-acemusic). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto, no aplicables a este modelo de audio).
- Latencia y throughput: no disponibles; el autor indica explícitamente que no probó velocidad ni grabaciones largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (SI-SDR, HCRC Map Task) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MossFormer2-SS-16K Q8 (este) | 55,7 M | Clips de audio, 16 kHz | 5,63 dB (14/20 mejorados) | Apache 2.0 | GGUF vía audio.cpp |
| MossFormer2-SS-16K F16 | 55,7 M | Clips de audio, 16 kHz | 5,62 dB (14/20 mejorados) | Apache 2.0 | Formato original del modelo base |
| TF-GridNet (audio.cpp) | No disponible | Clips de audio, 8 kHz (entrada 16 kHz opcional) | 8,43 dB a 8 kHz; 6,02 dB con entrada 16 kHz | No disponible | GGUF vía audio.cpp, ~33 MB |

El autor recomienda TF-GridNet primero si la salida a 8 kHz es suficiente, ya que obtiene mayor ganancia media (8,43 dB frente a 5,70 dB de Q8 a la misma tasa de puntuación) y mejora en 17 de 20 casos frente a los 14 de Q8.

## Limitaciones y advertencias

- Riesgo de intercambio de pista (track swaps): los números de hablante pueden cambiar durante una grabación; en la evaluación Q8, 5 de 20 clips mostraron asignaciones de pista inconsistentes.
- Seis de los 20 clips evaluados obtuvieron peor puntuación que la mezcla original con Q8; conviene escuchar ambas pistas antes de silenciar una.
- El modelo está entrenado y evaluado para separar dos hablantes; no se documenta comportamiento con más de dos voces.
- La evaluación se limitó a clips cortos de 8 segundos; no se probaron grabaciones largas ni velocidad de inferencia.
- El procesamiento de clips completos puede requerir más memoria que el modo por ventanas.
- El modelo base está orientado a 16 kHz; si se necesita 8 kHz, TF-GridNet ofrece mejor rendimiento según el autor.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base es de terceros (alibabasglab) y conviene verificar los términos del modelo original.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni rendimiento fuera del dominio HCRC Map Task.
- Es un modelo de audio especializado; no sirve para tareas de texto, visión ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/MossFormer2-SS-16K-audio.cpp-GGUF-Q8_0
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Documentación de TF-GridNet en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/d6b1e19fcf02f825031b11e610f482010e424bb9/docs/models/tf_gridnet.md
- Build oficial para macOS arm64 (Metal): https://github.com/0xShug0/audio.cpp/releases/download/v0.9.8-mr3-acemusic/audio-v0.9.8-mr3-acemusic-bin-macos-arm64-metal.tar.gz
- Ejemplos de audio de ClearerVoice-Studio: https://github.com/modelscope/ClearerVoice-Studio/tree/6b3774dc79c46ae8bed2a4fa5f706f0ac8c75c61/clearvoice/samples/path_to_input_wavs_ss
