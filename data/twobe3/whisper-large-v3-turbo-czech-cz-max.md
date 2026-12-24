# twobe3/whisper-large-v3-turbo-czech-cz-max

## Resumen

Whisper Large v3 Turbo CZ MAX es un ajuste fino del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3-turbo, especializado en transcripción de checo con diacríticos. Lo desarrolla Libor Kovář (usuario twobe3) en diciembre de 2026 y mantiene la arquitectura Whisper original con 32 capas de codificador y 4 de decodificador, totalizando 808,88 millones de parámetros.

El problema que resuelve es la baja precisión del Whisper multilingual original en checo: en el conjunto de desarrollo de 4 409 grabaciones checas, el ajuste reduce el WER del 18,71 % al 9,81 %, lo que equivale a un 47,6 % menos de errores por palabra. En dos conjuntos adicionales alcanza WER del 6,73 % (cinco fuentes, 4 229 clips) y del 4,04 % (predominantemente discurso parlamentario, 4 326 clips).

Es relevante porque ofrece transcripción local de checo de calidad competitiva con pesos de 3,24 GB en safetensors, entrenados en el supercomputador LUMI con aceleradores AMD Instinct MI250X, y una licencia que permite uso interno gratuito en toda una empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), 32 capas de codificador y 4 de decodificador |
| Parametros totales | 808 878 080 (808,88 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por pasada; sin ventana de texto declarada. No disponible un valor de tokens de contexto |
| Tipos de cuantizacion | No disponible en la documentacion; el ejemplo oficial usa torch.float32. Al ser safetensors estandar de transformers, admite las cuantizaciones habituales de la libreria (por ejemplo, fp16/bf16), aunque el autor no las documenta |
| Idiomas soportados | Checo (cs) |
| Licencia | whisper-large-v3-turbo-czech-cz-max-1.0 (licencia propia, categorizada como "other") |
| Formato de pesos | safetensors (model.safetensors, 3,24 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de openai/whisper-large-v3-turbo: un codificador de audio de 32 capas y un decodificador de 4 capas, con 808,88 millones de parámetros totales. La entrada es audio mono a 16 kHz de hasta 30 segundos, y la salida es texto checo con diacríticos. El ajuste fino se realizó sobre el modelo base openai/whisper-large-v3-turbo (revision 41f01f3fe87f28c78e2fbf8b568835947dd65ed9) en el supercomputador LUMI con AMD Instinct MI250X.

Los conjuntos de datos declarados en la model card son ufal/parczech4speech-segmented, google/fleurs, espnet/yodas-granary y facebook/voxpopuli, además de Common Voice según la descripción de los conjuntos de evaluación. No se especifica el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO; el modelo es de ASR, por lo que esas técnicas no aplican de forma habitual. El autor recomienda una decodificación con beam search de 4 candidatos, repetition_penalty de 1,08, no_repeat_ngram_size de 5 y max_new_tokens de 444, configuración registrada en el fichero beam4_safe.json.

## Capacidades

- Reconocimiento automático del habla en checo con salida de texto con diacríticos.
- Transcripción de audio mono a 16 kHz en segmentos de hasta 30 segundos.
- Decodificación en modo transcribe con idioma forzado a "cs".
- Ajuste de estrategia de generación: sampling activado o desactivado, beam search, penalizaciones de repetición y límite de tokens nuevos.
- Compatibilidad con la librería transformers (WhisperForConditionalGeneration y WhisperProcessor).
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones internas en checo: dividiendo el audio en segmentos de hasta 30 segundos en pausas naturales, el modelo produce actas con diacríticos correctos y WER por debajo del 10 % en habla general, suficiente para generar resúmenes posteriores.
- Subtitulado de vídeo corporativo o educativo en checo: el procesado por lotes de clips cortos con la configuración beam4_safe.json reduce errores en palabras numéricas y nombres propios respecto al modelo original de OpenAI.
- Anotación de corpus lingüísticos checos: el modelo sirve para pretranscribir grabaciones de campo y acelerar la revisión humana, con CER del 1,35 % en el conjunto de reserva.
- Archivado y búsqueda de sesiones parlamentarias: el ajuste rinde especialmente bien en discurso parlamentario (WER del 4,04 % en 4 326 clips con predominio de ParCzech), lo que permite indexar hemiciclos y generar búsquedas por texto.
- Atención al cliente con grabaciones telefónicas: la ventana de 30 segundos encaja con turnos de conversación, y el uso en local evita enviar audio de clientes a servicios en la nube.
- Despliegue en instalaciones sin conexión: con la variable de entorno HF_HUB_OFFLINE=1 y pesos de 3,24 GB, el modelo funciona en entornos aislados, útil en administraciones públicas con requisitos de residencia de datos.
- Prototipado de asistentes de voz en checo: al ser compatible con transformers y con el pipeline automatic-speech-recognition, se integra rápidamente en cadenas ASR más LLM para aplicaciones de dictado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, "verified": false).

Comparación con el modelo base de OpenAI en el conjunto de desarrollo (4 409 grabaciones, 29 899 palabras de referencia):

| Modelo | Errores por palabra (con normalización de números) | WER con normalización de números | WER estándar | CER |
|---|---:|---:|---:|---:|
| openai/whisper-large-v3-turbo | 5 594 | 18,71 % | 19,16 % | 7,38 % |
| Whisper Large v3 Turbo CZ MAX | 2 934 | 9,81 % | 9,93 % | 3,68 % |

Resultados en los otros dos conjuntos evaluados:

| Conjunto | Clips | Palabras de referencia | WER con normalización de números | WER estándar | CER |
|---|---:|---:|---:|---:|---:|
| Cinco fuentes (czech-asr-max-broad) | 4 229 | 42 922 | 6,73 % | 6,84 % | 2,27 % |
| Grabaciones adicionales (czech-asr-max-reserve) | 4 326 | 67 220 | 4,04 % | 4,07 % | 1,35 % |

Notas del autor: el conjunto de desarrollo se usó también para seleccionar el modelo, por lo que sus cifras pueden ser más favorables que en datos nuevos. El conjunto de reserva se evaluó tras cerrar la selección e incluye 3 746 clips de ParCzech, 453 de VoxPopuli y 127 de Common Voice, con predominio de discurso parlamentario. Según la model card, en los cinco fuentes la variante turbo obtiene WER del 6,73 % frente al 5,93 % de la variante completa Large v3 CZ MAX.

## Requisitos de hardware

- Pesos en safetensors de 3,24 GB; en el ejemplo oficial se cargan en float32, lo que ronda 3,2 GB de memoria para pesos y algo más con la caché de inferencia.
- Cabe en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3070, RTX 4060 Ti, RTX 4070 o superiores) en fp32; en fp16/bf16 el consumo de pesos se reduce a unos 1,6 GB.
- GPU recomendadas para producción o procesado por lotes: A100, H100, L4 o RTX 4090, con mayor margen para batch grande y beam search de 4 candidatos.
- Entrenado en AMD Instinct MI250X; el autor no publica soporte específico para ROCm, aunque el código de ejemplo es independiente de la GPU.
- Opciones de despliegue: transformers (combinación verificada PyTorch 2.11.0 y Transformers 5.17.0), pipeline automatic-speech-recognition y modo sin conexión con HF_HUB_OFFLINE=1. El autor no documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | WER en checo (referencia del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Large v3 Turbo CZ MAX (twobe3) | 808,88 M | Ajuste fino checo del Whisper turbo | 9,81 % (desarrollo), 6,73 % (cinco fuentes), 4,04 % (reserva) | Propia: whisper-large-v3-turbo-czech-cz-max-1.0 | Hugging Face, transformers, safetensors 3,24 GB |
| openai/whisper-large-v3-turbo | No disponible en la información (modelo base del ajuste) | Whisper multilingual original | 18,71 % en el mismo conjunto de desarrollo | No disponible en la información (categoría "other" en el Hub) | Hugging Face, transformers |
| Whisper Large v3 CZ MAX (variante completa citada por el autor) | No disponible en la información | Ajuste fino checo del Whisper Large v3 completo | 5,93 % en los cinco fuentes | No disponible en la información | Citado por el autor, sin enlace en los datos proporcionados |

No se han proporcionado datos de otros modelos ASR en checo (por ejemplo, sistemas de ESPnet o wav2vec2), por lo que la comparativa se limita a las referencias mencionadas por el propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datasets de fuentes específicas (ParCzech, FLEURS, YODAS, VoxPopuli, Common Voice), puede estar sesgado hacia discurso parlamentario y voces de esos corpus.
- Riesgo de alucinación: propio de los modelos Whisper en segmentos con silencio, ruido o música; el autor no publica evaluación de ese comportamiento.
- Límite de audio: la ventana es de 30 segundos por pasada; grabaciones más largas deben dividirse en pausas y revisar la coherencia entre segmentos.
- Cobertura lingüística: solo checo; no se garantiza traducción ni soporte de otros idiomas.
- Licencia: permite uso gratuito e interno en toda una empresa, pero si los clientes pagan principalmente por el modelo o por la transcripción, se requiere consentimiento previo por escrito del autor. El texto completo está en el fichero LICENSE del repositorio.
- Los resultados de benchmarks no están verificados de forma independiente ("verified": false) y el conjunto de desarrollo se usó también para seleccionar el modelo.
- El modo de generación por defecto devuelve un único candidato y puede producir textos distintos de los de la configuración de medición; para reproducir las cifras del autor se debe aplicar beam4_safe.json.
- Modelo recién subido al Hub (descargas y likes a 0 en el momento de la ficha): no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twobe3/whisper-large-v3-turbo-czech-cz-max
- Página del autor: https://huggingface.co/twobe3
- Licencia: https://huggingface.co/twobe3/whisper-large-v3-turbo-czech-cz-max/blob/main/LICENSE
- Pesos: https://huggingface.co/twobe3/whisper-large-v3-turbo-czech-cz-max/blob/main/model.safetensors
- Configuración de decodificación recomendada: https://huggingface.co/twobe3/whisper-large-v3-turbo-czech-cz-max/blob/main/beam4_safe.json
- Discusiones (consentimiento para uso comercial): https://huggingface.co/twobe3/whisper-large-v3-turbo-czech-cz-max/discussions
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Revisión concreta del modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
- Supercomputador LUMI: https://www.lumi-supercomputer.eu/
- Datasets: https://huggingface.co/datasets/ufal/parczech4speech-segmented · https://huggingface.co/datasets/google/fleurs · https://huggingface.co/datasets/espnet/yodas-granary · https://huggingface.co/datasets/facebook/voxpopuli
