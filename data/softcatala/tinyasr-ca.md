# softcatala/tinyasr-ca

## Resumen

TinyASR Catalan (softcatala/tinyasr-ca) es un modelo de reconocimiento automático del habla (ASR) en catalán desarrollado por Softcatalà mediante ajuste fino del modelo TinyASR de Telegram. Emplea una arquitectura Zipformer RNN-T de aproximadamente 60 millones de parámetros y está diseñado para funcionar en CPU con un pack cuantizado en INT4 de unos 29 MB, lo que lo hace adecuado para despliegues ligeros sin GPU.

El modelo resuelve la transcripción de voz en catalán con un enfoque orientado a la eficiencia: streaming y contexto completo con una precisión media de 10,73 % WER en cuatro evaluaciones (FLEURS y OpenSLR-69). Se entrenó sobre Common Voice Catalan 28 y ParlamentParla v3, reutilizando el encoder compartido, los pesos RNN-T en español y el tokenizador de TinyASR.

Es relevante ahora porque demuestra que es posible obtener ASR competitivo en una lengua minoritaria con menos de 60 M de parámetros y ejecución local en CPU, con licencia Apache 2.0 y audio que no sale del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer RNN-T |
| Parametros totales | ~60M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (pack .tzf.gz, ~29 MB); pesos FP32 en checkpoints |
| Idiomas soportados | Catalán (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, pack .tzf.gz (INT4), checkpoints FP32 |

## Arquitectura y entrenamiento

TinyASR Catalan usa Zipformer RNN-T, una variante encoder-decoder de reconocimiento del habla con decodificación RNN transductora, ajustada a partir de los pesos compartidos de TinyASR en español y tokenizador de Telegram. El modelo base procede de TelegramMessenger/TinyASR, y el ajuste se realizó en catalán bajo licencia Apache 2.0. La versión publicada principal es un pack INT4 de ~29 MB orientado a inferencia en CPU, y se ofrecen también checkpoints en FP32 con el tokenizador y la receta de entrenamiento.

El entrenamiento utilizó únicamente particiones de entrenamiento de dos datasets: Common Voice Catalan 28 (1.227.429 clips, 1.836,4 horas) y ParlamentParla v3 (344.510 clips, 1.021,7 horas). Common Voice dev se usó para validación. El checkpoint evaluado corresponde al paso 99.000. Los conjuntos FLEURS y OpenSLR-69 se emplearon para selección de checkpoint y fueron excluidos del entrenamiento. No se especifica el uso de RLHF o DPO en la información disponible.

## Capacidades

- Transcripción de voz en catalán, con soporte de modo streaming y modo full-context.
- Inferencia local en CPU mediante la librería tinyasr==0.3.0 y Hugging Face Hub.
- Detección de actividad de voz integrada (Silero VAD ONNX).
- Decodificación con beam width configurable (evaluado con beam width 4).
- Procesamiento local: el audio permanece en el dispositivo.
- No se documentan capacidades de traducción, diarización, puntuación ni tool calling.

## Casos de uso

- Transcripción de reuniones y actas en catalán: con el modo full-context se puede transcribir audio de 16 kHz mono en local sin GPU, adecuado para entornos con requisitos de privacidad.
- Subtitulado y generación de transcripciones de medios en catalán: el modo streaming permite procesar audio por bloques con baja huella de memoria (~29 MB en INT4).
- Actas parlamentarias y contenido institucional: entrenado con ParlamentParla v3, se orienta a discurso formal y sesiones parlamentarias en catalán.
- Aplicaciones de dictado en el navegador o escritorio: al requerir solo CPU y la librería tinyasr, puede integrarse en herramientas de escritorio o clientes ligeros.
- Evaluación de accesibilidad y búsqueda de audio: transcripción de archivos de audio para indexación y búsqueda textual en catalán.
- Prototipos de asistentes de voz: como componente ASR dentro de pipelines de voz en tiempo real con VAD integrado, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card con INT4 y beam width 4 (400 clips por dataset, audio mono a 16 kHz):

| Modo | FLEURS WER | FLEURS CER | OpenSLR-69 WER | OpenSLR-69 CER |
|---|---:|---:|---:|---:|
| Streaming | 9,16 % | 4,29 % | 12,16 % | 3,87 % |
| Full-context | 9,39 % | 4,38 % | 12,20 % | 3,90 % |

WER medio combinado de las cuatro métricas: 10,73 % en el paso 99.000. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el pack INT4 ocupa unos 29 MB y está diseñado para ejecutarse sin GPU.
- VRAM: no aplica en el modo CPU; no se dispone de cifras de uso de VRAM para ejecución en GPU.
- GPU recomendadas: no disponible.
- Cabe en cualquier equipo doméstico con CPU y Python 3.12+; no se requiere GPU.
- Despliegue: librería tinyasr==0.3.0 con huggingface_hub y VAD Silero ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI por estar orientado a CPU y a un runtime propio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Catalan (este) | ~60M | no disponible | 10,73 % medio (4 métricas) | Apache 2.0 | Hugging Face, CPU |
| TelegramMessenger/TinyASR (base, español) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros ASR en catalán | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos ASR concretos de tamaño similar en catalán.

## Limitaciones y advertencias

- Proyecto en curso: la propia model card advierte de que es el mejor modelo hasta la fecha y que el trabajo continúa.
- Riesgo de errores en nombres propios y palabras poco frecuentes; se recomienda revisar nombres y términos raros.
- Evaluado solo en catalán y sin datos de rendimiento en otros idiomas.
- No se documenta puntuación, diarización ni detección de mayúsculas; no se indican características de normalización de texto.
- Licencia Apache 2.0: permite uso comercial con atribución, pero debe respetarse el aviso y la procedencia del modelo base.
- Es necesario usar la versión específica tinyasr==0.3.0; el pack INT4 y el VAD tienen dependencias de librería y de descarga de archivos.
- Los conjuntos FLEURS y OpenSLR-69 se usaron para selección de checkpoint, aunque quedaron excluidos del entrenamiento.
- No se dispone de información sobre sesgos de género, acento o edad.

## Enlaces

- Hugging Face: https://huggingface.co/softcatala/tinyasr-ca
- Página del modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoints TinyASR (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/en-es-it-pt
- Código de entrenamiento: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/train
- Repositorio tinyasr-python: https://github.com/yshalsager/tinyasr-python
- Integración nativa: https://github.com/dkaraush/tinyasr/blob/main/INTEGRATION.md
- Dataset ParlamentParla v3: https://huggingface.co/datasets/projecte-aina/parlament_parla_v3
- Common Voice Catalan 28: https://mozilladatacollective.com/datasets/cmxnwzw8j00hr06mnps18sggt
- Evaluación Softcatalà: https://github.com/Softcatala/ai-eval-catalan/tree/8d64c47e4398ad9db6a6fcbc4b9cf3afbb5e875c/asr
- Licencia Apache 2.0: https://creativecommons.org/licenses/by/4.0/ (para el dataset ParlamentParla)
