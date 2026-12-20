# turaco-research/turaco-asr-wes-small-v3

## Resumen

Turaco ASR Small V3 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Turaco Research, un proyecto centrado en modelos de voz para lenguas africanas. Consiste en un ajuste fino de `openai/whisper-small` para transcribir camerunés pidgin inglés (código de idioma `wes`), manteniendo la ortografía original de Pidgin empleada en Mozilla Common Voice. El modelo se distribuye como un checkpoint completo de Whisper con su processor y configuración de generación, listo para usarse con la librería `transformers`.

El modelo resuelve un problema concreto: la cobertura muy limitada que los modelos ASR generalistas ofrecen para variedades lingüísticas africanas de bajos recursos. Con 241,7 millones de parámetros y una ventana de audio de hasta 30 segundos a 16 kHz, está pensado para grabaciones cortas. En la evaluación publicada por el autor, alcanza un WER del 22,10 % con decodificación greedy y del 20,12 % con cinco haces (beams), frente al 37,10 % de la versión base anterior sobre el mismo conjunto de 454 grabaciones.

Su relevancia actual es doble: por un lado, demuestra que un ajuste fino relativamente económico sobre Whisper-small puede reducir el error de transcripción en más de 15 puntos porcentuales en una lengua de bajos recursos; por otro, se publica como modelo experimental, con datos de entrenamiento, métricas y limitaciones documentadas de forma explícita, lo que facilita su evaluación rigurosa antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos a 16 kHz (ventana estándar de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Camerunés pidgin inglés (`wes`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-small |
| Pipeline | automatic-speech-recognition |
| Librería | transformers |
| Tamaño del repositorio | 1,0 GB |
| Fecha de creación | 2026-12-19 |
| Fecha de actualización | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de `openai/whisper-small`, con 241,7 millones de parámetros. La entrada es audio mono a 16 kHz de hasta 30 segundos, y la salida es texto en ortografía Pidgin. El autor indica que se debe usar el token de idioma inglés (`language: "en"`) en la generación, ya que es el ajuste de idioma de Whisper empleado durante el entrenamiento, aunque la salida permanece en Pidgin.

El ajuste fino se realizó sobre el conjunto Cameroon Pidgin de Mozilla Common Voice 27.0. Los datos se dividieron en 8.464 grabaciones de entrenamiento (9,624 horas, 16 hablantes), 92 de validación (0,109 horas, 14 hablantes) y 454 de test (0,525 horas, 15 hablantes). Todas las grabaciones de una misma frase normalizada se mantuvieron en un único split. El entrenamiento se ejecutó en una NVIDIA H100 con AdamW, learning rate máximo de 7e-06 y batch efectivo de 32, aplicando time masking y frequency masking solo durante el entrenamiento. El checkpoint seleccionado fue el paso 795, elegido por minimizar la suma de WER y CER de validación (14,51 % y 7,34 % respectivamente). El autor enlaza el historial de entrenamiento (`training-history.csv`) y las métricas (`metrics.json`).

## Capacidades

- Transcripción de voz a texto en camerunés pidgin inglés con ortografía Pidgin.
- Procesamiento de grabaciones cortas: audio mono a 16 kHz de hasta 30 segundos.
- Decodificación greedy (por defecto) y búsqueda por haces configurable (`num_beams=5` mejora la precisión a costa de tiempo de decodificación).
- Integración directa con el pipeline `automatic-speech-recognition` de `transformers` (requiere Transformers 4.57.6 y SoundFile).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento: es un modelo ASR puro.
- Multilingüismo limitado a una única variedad lingüística (`wes`).

## Casos de uso

- Transcripción de entrevistas y encuestas de campo en Camerún: el modelo convierte grabaciones cortas de informantes en texto Pidgin, útil para proyectos de documentación lingüística y ciencias sociales con hablantes de esta variedad.
- Subtitulado de contenido audiovisual local: permite generar transcripciones automáticas de clips cortos en Pidgin para vídeos, pódcasts o material divulgativo dirigido a comunidades camerunesas.
- Accesibilidad para personas con discapacidad auditiva: transcripción de mensajes de voz y audios breves en aplicaciones de mensajería o servicios públicos locales.
- Procesamiento de respuestas de voz en encuestas ciudadanas: integración en pipelines que recogen respuestas habladas de participantes y las convierten a texto para su análisis posterior.
- Investigación en ASR para lenguas de bajos recursos: punto de partida o línea base reproducible para comparar técnicas de ajuste fino, aumento de datos o decodificación en variedades africanas.
- Prototipos de asistentes de voz de dominio restringido: transcripción de comandos o consultas breves en Pidgin dentro de aplicaciones locales, siempre que se validen nombres, números y palabras omitidas contra el audio.
- Anotación asistida de corpus: generación de transcripciones preliminares que revisores humanos corrigen, reduciendo el coste de etiquetado de nuevos datos de voz.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan Turaco ASR Small V3 con la versión anterior (`turaco-asr-wes-base`) sobre el mismo conjunto de 454 grabaciones de test. Las métricas ignoran mayúsculas y la mayor parte de la puntuación.

| Modelo | Decodificacion | WER | CER |
|---|---|---:|---:|
| turaco-asr-wes-base | Greedy | 37,10 % | 21,26 % |
| Turaco ASR Small V3 | Greedy | 22,10 % | 11,35 % |
| Turaco ASR Small V3 | 5 beams | 20,12 % | 10,35 % |

En validación, en el paso 795 seleccionado, el WER fue del 14,51 % y el CER del 7,34 %. El autor señala que también recargó los pesos publicados en una GPU L4 y probó decodificación con cinco haces sobre los mismos clips de test, con hardware distinto; el valor por defecto sigue siendo greedy. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 241,7 millones de parámetros en precisión completa (fp32) se sitúa en torno a 1 GB de pesos, por lo que en fp16/bf16 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor menciona entrenamiento en NVIDIA H100 y evaluación en NVIDIA L4. Para inferencia, cualquier GPU con suficiente VRAM para el checkpoint (por ejemplo, RTX 3090, RTX 4090, A10, L4) es adecuada; el modelo cabe en GPUs consumer de gama media.
- Cabe en GPU consumer: sí, dado el tamaño del checkpoint (repositorio de 1,0 GB) y la ventana de audio de 30 segundos.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`). El autor no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles. El autor solo indica que `num_beams=5` implica más tiempo de decodificación que greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento (WER test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turaco ASR Small V3 | 241,7 M | 30 s a 16 kHz | 22,10 % greedy / 20,12 % 5 beams (Pidgin, 454 clips) | no disponible | Hugging Face |
| turaco-asr-wes-base | no disponible | no disponible | 37,10 % greedy / CER 21,26 % (mismo test) | no disponible | Hugging Face |
| openai/whisper-small | 244 M (aprox.) | 30 s a 16 kHz | no disponible para Pidgin en la información proporcionada | ver licencia upstream de OpenAI Whisper | Hugging Face / OpenAI |

La comparación directa solo es posible con la versión base anterior del mismo autor, que usa el mismo conjunto de test. Frente a `openai/whisper-small`, el modelo es un ajuste fino del mismo, pero no hay métricas publicadas de Whisper-small original sobre este conjunto de Pidgin en la información disponible. No se dispone de datos de otros modelos ASR comparables para lenguas africanas en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test contiene 50 frases ausentes del entrenamiento, pero los hablantes se solapan entre splits: las métricas miden frases nuevas leídas por voces conocidas, no generalización a hablantes nuevos.
- Los resultados no establecen precisión en conversaciones, grabaciones con ruido ni audio largo; el modelo está pensado para grabaciones cortas de hasta 30 segundos.
- El scoring ignora mayúsculas y la mayor parte de la puntuación, por lo que las métricas no reflejan fidelidad en esos aspectos.
- Riesgo de errores en nombres, números y palabras omitidas: el autor recomienda verificar estos elementos contra la grabación antes de confiar en una transcripción.
- Sesgo de dominio y de hablantes: entrenado con solo 16 hablantes de entrenamiento y 9,624 horas de audio, lo que limita la diversidad acústica y demográfica.
- Licencia no disponible en los metadatos del Hub; el autor remite a la licencia del modelo upstream (OpenAI Whisper) y a los términos del dataset de Mozilla Common Voice. Es necesario revisar ambas antes de un uso comercial.
- Modelo marcado como experimental por el autor; no se documentan garantías de robustez para producción.
- El token de idioma debe fijarse en inglés (`language: "en"`) aunque la salida sea Pidgin; usar otro ajuste de idioma puede degradar la transcripción.
- No se documentan cuantizaciones oficiales ni soporte para runtimes distintos de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turaco-research/turaco-asr-wes-small-v3
- Organización Turaco Research: https://huggingface.co/turaco-research
- Versión anterior (turaco-asr-wes-base): https://huggingface.co/turaco-research/turaco-asr-wes-base
- Pesos publicados (revisión concreta): https://huggingface.co/turaco-research/turaco-asr-wes-small-v3/tree/01caa748e1d0d95835a85fc1a6979119787733d3
- Modelo base openai/whisper-small: https://huggingface.co/openai/whisper-small
- Revisión concreta de whisper-small: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Licencia upstream de Whisper: https://huggingface.co/openai/whisper-small/blob/main/README.md
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Dataset Mozilla Common Voice 27.0 — Cameroon Pidgin: https://mozilladatacollective.com/datasets/cmu61lm5800kco107ohj0e507
- Historial de entrenamiento: https://huggingface.co/turaco-research/turaco-asr-wes-small-v3/blob/main/training-history.csv
- Métricas de evaluación: https://huggingface.co/turaco-research/turaco-asr-wes-small-v3/blob/main/metrics.json
