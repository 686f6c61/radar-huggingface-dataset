# nphearum/PsarAI-ASR-Khmer-0.06B

## Resumen

PsarAI-ASR-Khmer-0.06B es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer) con soporte de code-switching jemer-inglés, desarrollado por el usuario nphearum como fine-tuning de TelegramMessenger/TinyASR. Con 61,7 millones de parámetros y un archivo INT4 de aproximadamente 35 MB, está diseñado para ejecutarse en CPU en dispositivos de consumo, lo que lo hace adecuado para transcripción on-device en contextos con recursos limitados.

El modelo aborda un problema concreto: la transcripción de habla jemer que incluye palabras en inglés (por ejemplo, nombres de productos o términos técnicos como "laptop", "CPU" o "GPU"), un escenario frecuente en vídeos técnicos y conversaciones informales. Frente al modelo base, reduce el error de caracteres en audio mixto jemer-inglés del 23,96 % al 19,06 %, a costa de un ligero empeoramiento en dominios formales como noticias policiales.

Es relevante ahora porque demuestra que un modelo ASR de menos de 100 millones de parámetros puede ofrecer transcripción multilingüe de calidad razonable en CPU, con pesos en safetensors para reentrenamiento y un formato INT4 optimizado para el runtime TinyASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (según etiquetas del repositorio; arquitectura del modelo base TinyASR) |
| Parametros totales | 61.728.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (archivo `.tzf` para el runtime TinyASR); pesos completos en float32 |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (float32) y `.tzf` (INT4 para runtime TinyASR) |

## Arquitectura y entrenamiento

El modelo se basa en TinyASR, cuyo componente de reconocimiento utiliza una arquitectura Zipformer, según las etiquetas del repositorio. El fine-tuning parte del checkpoint float32 `en-km` de TinyASR y se ejecutó durante 6.000 pasos. Los tres últimos checkpoints se promediaron y después se mezclaron al 50/50 con los pesos originales; sin esta mezcla, el modelo olvidaba parte de su capacidad en inglés y en lectura de jemer.

Los datos de entrenamiento suman aproximadamente 141 horas de audio: 67,9 horas de jemer leído (DDD-Cambodia, CC-BY-SA-4.0), 10,2 horas de km-speech-corpus (CC-BY-4.0), 5,2 horas de FLEURS train (CC-BY-4.0), 22,2 horas de jemer conversacional de YODAS 3.1 (CC-BY-4.0), 29,6 horas de inglés (FLEURS, People's Speech y VoxPopuli) y 6,0 horas de audio sintético mixto jemer-inglés generado con VoxCPM2 (Apache-2.0). Las transcripciones de YODAS se generaron con TinyASR y se filtraron por coincidencia con el subtítulo del vídeo; las de People's Speech y VoxPopuli se generaron con cohere-transcribe-2.0. No se indica el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento de voz en jemer con salida en escritura natural: espacios entre frases, dígitos, puntuación y palabras en inglés en alfabeto latino.
- Code-switching jemer-inglés: transcribe correctamente parte de las palabras en inglés intercaladas en habla jemer.
- Reconocimiento de voz en inglés (modo explícito `en`).
- Detección de actividad de voz mediante Silero VAD integrado en el runtime precompilado para Linux x86_64.
- Ejecución en CPU con pesos INT4 de aproximadamente 35 MB.
- No detecta el idioma automáticamente: requiere indicar `km` o `en`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción on-device de notas de voz en jemer: el modelo cabe en un archivo INT4 de unos 35 MB y se ejecuta en CPU, por lo que puede integrarse en aplicaciones móviles o de escritorio sin GPU.
- Subtitulado de vídeos técnicos en jemer con términos en inglés: el fine-tuning mejora la tasa de acierto en palabras inglesas intercaladas (39 de 111 frente a 11 de 111 del modelo base) en el conjunto de prueba mixto.
- Procesamiento por lotes de audio jemer en servidores sin GPU: el runtime Linux x86_64 precompilado con Silero VAD permite transcribir ficheros WAV en entornos de CPU.
- Transcripción de audio en inglés cuando el despliegue ya usa TinyASR: basta invocar el modo `en` sin cambiar de modelo ni de runtime.
- Investigación y reentrenamiento: los pesos float32 en safetensors, el tokenizer y los scripts de `recipe/` permiten continuar el ajuste con datos propios.
- Prototipado de asistentes de voz bilingües jemer-inglés en entornos con restricciones de memoria, al no requerir GPU dedicada.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER) en porcentaje, menor es mejor. Ambos modelos se ejecutaron en el mismo runtime sobre los mismos clips; antes de puntuar se normalizaron variantes ortográficas y números, y se ignoraron espacios, puntuación y mayúsculas.

| Prueba | Clips | TinyASR en-km | Este modelo |
|---|---|---|---|
| Jemer + inglés mixto (vídeo técnico de YouTube) | 48 | 23,96 | **19,06** |
| Jemer conversacional (YouTube) | 97 | **2,58** | 2,62 |
| Jemer leído, FLEURS test | 644 | 7,43 | **7,19** |
| Noticias y partes policiales en jemer (grkpp) | 300 | **4,62** | 5,12 |
| Inglés, FLEURS test | 200 | **3,65** | 3,75 |

Palabras inglesas escritas correctamente en la prueba mixta: 39 de 111 para este modelo frente a 11 de 111 para TinyASR. Las diferencias en jemer conversacional, jemer leído e inglés están dentro del ruido; la pérdida en partes policiales y noticias es real, según el autor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 35 MB para el archivo INT4 `.tzf`; el modelo está pensado para CPU, sin requisitos de GPU documentados.
- GPU recomendadas: no disponibles; el runtime precompilado es para Linux x86_64 y ejecuta en CPU.
- Compatibilidad con GPU de consumo: no documentada; el caso de uso principal es ejecución en CPU.
- Opciones de despliegue: runtime TinyASR precompilado (`runtime/` en el repositorio) con Silero VAD; `transcribe.py` como ejemplo de uso; pesos float32 en safetensors para entrenamiento con el código de TinyASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER mixto km+en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PsarAI-ASR-Khmer-0.06B | 61,7 M | No disponible | 19,06 | Apache-2.0 | Hugging Face (nphearum) |
| TelegramMessenger/TinyASR (en-km) | No disponible (base de este modelo) | No disponible | 23,96 | Apache-2.0 | Hugging Face |
| Otros modelos ASR para jemer | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base documentado en la model card; no se dispone de datos de otros sistemas ASR para jemer en la información proporcionada.

## Limitaciones y advertencias

- Alrededor de dos tercios de las palabras inglesas en habla mixta siguen siendo incorrectas, a menudo nombres de productos y abreviaturas como ASUS, CPU, GPU o RTX.
- Confunde con frecuencia អាវុធហត្ថ con អាវុធហាត់; para noticias policiales o militares, el TinyASR original es mejor opción (CER 4,62 frente a 5,12).
- La prueba mixta es pequeña (48 clips de un único vídeo) y la mezcla final se eligió usando esas pruebas, por lo que se esperan resultados algo peores en audio nuevo.
- No detecta el idioma automáticamente: hay que pasar `km` o `en`.
- El runtime precompilado solo cubre Linux x86_64; en otros sistemas hay que compilar el runtime de TinyASR y cargar el archivo `.tzf`.
- Los scripts de `recipe/` contienen rutas locales y requieren el código de entrenamiento de TinyASR; son referencia, no un paquete listo para usar.
- Riesgo de alucinación y sesgos: no documentado en la model card.
- Licencia Apache-2.0: permite uso comercial; los datasets de entrenamiento tienen licencias propias (CC-BY-SA-4.0, CC-BY-4.0, CC0) que conviene revisar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nphearum/PsarAI-ASR-Khmer-0.06B
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime TinyASR: https://github.com/dkaraush/tinyasr
- Dataset km-speech-corpus: https://huggingface.co/datasets/seanghay/km-speech-corpus
- Dataset khmer_grkpp_speech: https://huggingface.co/datasets/seanghay/khmer_grkpp_speech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS 3.1: https://huggingface.co/datasets/espnet/yodas3.1
