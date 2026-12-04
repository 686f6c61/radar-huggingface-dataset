# sakasegawa/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF

## Resumen

Nemotron 3.5 Transcribe es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA, publicado originalmente como `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B`. Esta ficha cubre la cuantización GGUF publicada por el usuario sakasegawa, empaquetada específicamente para el runtime speech.cpp (versión 0.9.1 o superior). El modelo combina un frontend log-mel, un encoder Transformer para ASR, una rama de hablante (speaker branch) con su fusión y un modelo de lenguaje con arquitectura híbrida de capas Mamba-2, atención y MoE. Con 33.697.122.591 parámetros totales y aproximadamente 4B activos, transcribe voz palabra por palabra en 40 idiomas, incluyendo puntuación, mayúsculas, muletillas y repeticiones tal como se pronuncian.

La relevancia de esta publicación reside en dos factores. Primero, permite ejecutar un modelo ASR de 30B con 4B activos en hardware de consumo: el archivo IQ4_NL ocupa 19 GB y, según la model card, funciona íntegramente en la GPU de un Apple M5 con 32 GB. Segundo, añade capacidades poco habituales en ASR open source: diarización de hablantes, marcas temporales a nivel de palabra (o de carácter en japonés y chino) mediante una cabeza CTC, condicionamiento contextual con nombres y términos propios, y procesamiento de hasta una hora de audio en una sola pasada.

Es importante subrayar que estos archivos GGUF usan el formato propio de speech.cpp y no son compatibles con llama.cpp, LM Studio, Ollama ni otros lectores GGUF convencionales. La licencia es OpenMDW 1.1, con el aviso de copyright de NVIDIA incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: frontend log-mel + encoder Transformer ASR + rama de hablante (speaker branch) con fusión + modelo de lenguaje MoE con capas Mamba-2 y atención + cabeza CTC de timestamps |
| Parametros totales | 33.697.122.591 (dato de safetensors); la model card indica 30B con 4B activos |
| Parametros activos | Aproximadamente 4B (MoE) |
| Longitud de contexto | Hasta una hora de audio por pasada (según model card); contexto en tokens no disponible |
| Tipos de cuantizacion | F16 (67,42 GB), Q8_0 (35,84 GB), IQ4_NL (19,00 GB, 4,5 bits por peso) |
| Idiomas soportados | 40 idiomas: ar, bg, bn, cs, da, de, el, en, es, et, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, mr, mt, nl, pl, pt, ro, ru, sk, sl, sv, ta, te, th, tl, tr, uk, vi, zh |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (formato propio de speech.cpp; incompatible con llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

El modelo integra cinco componentes en un único checkpoint: un frontend log-mel para extracción de características acústicas, un encoder Transformer para ASR, una rama de hablante que permite diarización, la fusión de ambas ramas, y un modelo de lenguaje con mezcla de expertos que combina capas Mamba-2, capas de atención y capas MoE. Sobre el modelo de lenguaje se añade un tokenizador y una cabeza CTC que proporciona los timestamps, alineados del mismo modo que en NeMo. Además, el checkpoint incluye capas de predicción multi-token (multi-token prediction) que speech.cpp no carga.

En cuanto a la cuantización, todos los componentes sensibles a precisión se mantienen en F32: el frontend, las normas (norms), los sesgos, los routers, las convoluciones y decaimientos de las capas Mamba, la cabeza de hablante y el kernel de la fusión. El resto de matrices y embeddings adoptan el tipo del archivo. Las filas del modelo de lenguaje tienen 2688 y 1856 valores, que no son bloques completos de 256 de una K-quant, por lo que se usa IQ4_NL (4,5 bits por peso) en lugar de Q4_K. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción literal palabra por palabra en 40 idiomas, incluyendo muletillas y repeticiones tal como se pronuncian, con puntuación y mayúsculas automáticas.
- Procesamiento de hasta una hora de audio en una sola pasada.
- Diarización de hablantes mediante la bandera `--speakers`, que produce segmentos con formato FILE, START, END, SPEAKER, TEXT.
- Timestamps a nivel de palabra (y de carácter en japonés y chino) mediante la cabeza CTC, con salida en JSON.
- Condicionamiento contextual mediante `--prompt`, que permite indicar nombres y términos presentes en el audio para mejorar la transcripción.
- Integración con VAD (Silero VAD) y con un modelo de diarización separado (`nemotron-3-diarization`) para pipelines más completos.
- Servidor compatible con la API de transcripción de OpenAI mediante `speech serve`.
- Tareas adicionales del checkpoint original (traducción, preguntas sobre el audio) no están expuestas en esta implementación.

## Casos de uso

- Transcripción de reuniones con múltiples participantes: la combinación de `--speakers` y `--timestamps` permite generar actas con atribución de intervenciones y marcas temporales por palabra, procesando reuniones de hasta una hora en una sola pasada.
- Subtitulado automático de vídeo: la salida JSON con inicio y fin de cada palabra (o carácter en ja/zh) se integra directamente en pipelines de generación de subtítulos SRT/VTT con sincronización precisa.
- Transcripción de entrevistas y periodismo: el condicionamiento contextual con `--prompt` permite introducir nombres propios, cargos y terminología específica para reducir errores en nombres y entidades.
- Atención al cliente y análisis de llamadas: la diarización y las marcas temporales permiten separar agente y cliente, calcular tiempos de habla y auditar conversaciones; el servidor compatible con la API de OpenAI facilita la integración con sistemas existentes.
- Documentación clínica o legal dictada: la transcripción literal con puntuación y la capacidad de una hora de audio por pasada son adecuadas para dictados largos, aunque requiere revisión humana por el riesgo de alucinación.
- Investigación lingüística multilingüe: con 40 idiomas y transcripción literal que preserva muletillas y repeticiones, resulta útil para corpus de habla espontánea y estudios de variación.
- Despliegue en local con privacidad: el archivo IQ4_NL de 19 GB funciona en un Apple M5 con 32 GB según la model card, lo que permite procesar audio sensible sin enviarlo a servicios en la nube.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (WER, MMLU, etc.) sino verificaciones de fidelidad numérica frente a NeMo (commit `040574f`) y a la implementación NemotronH de Transformers, sobre siete peticiones con clips de FLEURS (una locución en japonés, una en inglés, una reunión de 98 s con cinco voces, pausas y solapamientos, y ruido de fondo suave).

| Comprobacion | F32 en CPU | F32 en GPU de Apple M5 (Metal) |
|---|---|---|
| Filas de audio que recibe el modelo de lenguaje | 79,2 dB SNR | 52,3 dB SNR |
| 52 capas del modelo de lenguaje, cada una desde su entrada | 115,4 dB sobre el prompt, 97,4 dB en decodificación | 67,8 dB sobre el prompt, 74,0 dB en decodificación |
| Reconocimiento de las cinco peticiones (instrucciones verbatim y contextual) | Tokens y texto oficiales en todas | No disponible |
| Tiempos de 2.573 palabras del transcript | Tiempos de NeMo en todas las palabras | Tiempos de NeMo en todas menos 10 |

Además, la model card indica que en 45 de 76.521 filas (CPU) y 1.550 filas (Metal) dos expertos puntúan dentro del redondeo de float32, por lo que la implementación puede elegir el otro experto sin que ello constituya un error. No se han publicado resultados de benchmarks estándar de precisión (WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada: F16 requiere unos 67,4 GB; Q8_0 unos 35,8 GB; IQ4_NL unos 19,0 GB (tamaños de archivo, el modelo necesita el archivo completo en memoria).
- El modelo debe residir íntegro en memoria: una GPU con capacidad suficiente lo computa por completo; según la model card, un Apple M5 con 32 GB ejecuta el archivo IQ4_NL en la GPU vía Metal.
- Si la GPU no puede alojar el archivo completo, se mantienen en GPU los expertos de tantas capas como permita la memoria libre y la CPU computa el resto, con mayor latencia.
- GPU recomendadas: no disponibles de forma explícita en la información; por tamaño de archivo, IQ4_NL encaja en GPUs de 24 GB o más (por ejemplo, RTX 4090 de 24 GB) y Q8_0/F16 requieren GPUs de clase profesional (A100 80 GB, H100).
- Cabe en GPU de consumo: sí, con IQ4_NL en GPUs de 24 GB o más, y en Apple Silicon de 32 GB o más.
- Opciones de despliegue: exclusivamente speech.cpp 0.9.1 o superior (CLI `speech asr` y servidor `speech serve` con API compatible con OpenAI). No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| Nemotron 3.5 Transcribe 30B-A4B (esta ficha, GGUF) | 33,7B totales, ~4B activos | Hasta 1 hora | 40 | OpenMDW 1.1 | speech.cpp |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s por ventana | ~99 | MIT | whisper.cpp, faster-whisper, Transformers |
| Whisper large-v3-turbo | 809M | 30 s por ventana | ~99 | MIT | whisper.cpp, faster-whisper |
| Parakeet TDT 0.6B v2 (NVIDIA) | 0,6B | No disponible | Inglés (v2) | CC-BY-4.0 | NeMo |

La comparativa se limita a datos de conocimiento general: no se dispone de resultados de WER comparativos en la información proporcionada. Frente a Whisper, Nemotron 3.5 Transcribe ofrece contexto de audio mucho mayor (una hora frente a ventanas de 30 s), diarización integrada y timestamps por palabra, a costa de un tamaño muy superior y un runtime específico. Parakeet es mucho más pequeño y ligero, pero con cobertura de idiomas más limitada y sin las capacidades de diarización descritas aquí.

## Limitaciones y advertencias

- Formato propietario: los GGUF solo funcionan en speech.cpp 0.9.1 o superior; no cargan en llama.cpp, LM Studio, Ollama ni otros lectores GGUF.
- Requiere el archivo completo en memoria; si no cabe en GPU, la ejecución parcial en CPU degrada la latencia notablemente.
- Solo se exponen las tareas de transcripción, diarización y timestamps; las tareas de traducción y preguntas sobre el audio del checkpoint original no están disponibles.
- Las capas de predicción multi-token del checkpoint no se cargan en speech.cpp.
- Riesgo de alucinación y de errores en nombres propios, mitigable parcialmente con `--prompt`, pero sin garantías; se recomienda revisión humana en usos críticos (clínico, legal).
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado por NVIDIA, pueden persistir sesgos de los datos de entrenamiento, especialmente en variedades dialectales y acentos poco representados.
- Diferencias numéricas entre CPU y GPU Metal documentadas (por ejemplo, 79,2 dB frente a 52,3 dB SNR en las filas de audio), con posible selección distinta de expertos en casos de empate por redondeo float32.
- Licencia OpenMDW 1.1: es necesario revisar el texto de la licencia para confirmar las condiciones de uso comercial antes de desplegar en producción.
- La cuantización IQ4_NL a 4,5 bits por peso puede introducir degradación adicional en comparación con F16, no cuantificada en WER en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/sakasegawa/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Repositorio de speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación del modelo en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/nemotron-transcribe.md
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
