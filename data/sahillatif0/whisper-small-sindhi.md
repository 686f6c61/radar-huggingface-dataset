# sahillatif0/whisper-small-sindhi

## Resumen

`whisper-small-sindhi` es un ajuste fino completo (*full fine-tune*) de `openai/whisper-small`, un modelo de reconocimiento automático del habla (ASR) de la familia Whisper con unos 241,7 millones de parámetros. Lo publica el usuario de Hugging Face `sahillatif0` y está especializado en transcripción de sindhi en escritura perso-árabe (سنڌي), un idioma con muy pocos recursos en el ecosistema ASR abierto.

El problema que resuelve es la transcripción de audio en sindhi con un modelo lo bastante pequeño para ejecutarse en local. Según el autor, se mantiene cerca en precisión de `whisper-medium-sindhi` (19,97 % WER en FLEURS) con aproximadamente un tercio del tamaño, lo que facilita el despliegue en CPU o en GPUs de gama media mediante cuantización INT8 (variante CTranslate2 de 249,6 MB publicada aparte).

Su relevancia radica en que cubre una lengua de bajos recursos con licencia permisiva (Apache 2.0), pesos en safetensors compatibles con `transformers` y un recetario de entrenamiento documentado. Se publica junto a una variante TTS de sindhi y el código de entrenamiento en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, seq2seq) |
| Parametros totales | 241.734.912 (metadatos del Hub; ~244M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | FP16 (487,5 MB), INT8 CTranslate2 (249,6 MB, variante `faster-whisper-small-sindhi-int8`); pesos base en FP32 segun el repo (0,5 GB) |
| Idiomas soportados | Sindhi (código `sd`, escritura perso-árabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`); variante CTranslate2 INT8 |

## Arquitectura y entrenamiento

La arquitectura es la de `openai/whisper-small`: un transformer encoder-decoder orientado a ASR que consume características log-Mel de 16 kHz y genera tokens de texto. El ajuste es completo (no LoRA), con entrenamiento en `float32`, sobre un total de 7.924 clips: el conjunto de entrenamiento `sd_in` de `google/fleurs` más 4.500 clips de Rasa en sindhi perso-árabe, con partición bloqueada y sin fuga de datos entre entrenamiento y evaluación.

Hiperparámetros: tasa de aprendizaje 1,5e-5 con planificador coseno, 300 pasos de calentamiento, tamaño de lote efectivo 16 (4×4), `dropout=0.1`, `attention_dropout=0.05`, `weight_decay=0.01` y SpecAugment (`mask_time_prob=0.075`, `mask_feature_prob=0.10`). El mejor checkpoint se sitúa en el paso 2000, con 16,41 % WER y 6,23 % CER sobre un conjunto de evaluación de 300 ejemplos (`val_loss=0.205`). No se indica en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en sindhi perso-árabe con ventanas de audio de 30 s (estándar Whisper).
- Decodificación con haces (`num_beams=5`), control de repetición (`no_repeat_ngram_size=6`, `repetition_penalty=1.05`), según el ejemplo de uso de la model card.
- Salida de texto sin puntuación garantizada ni marcas de tiempo; no se documentan capacidades de diarización.
- No hay soporte documentado de tool calling, function calling ni modo agente.
- Multilingüismo limitado: la model card solo declara el idioma `sd`. El subconjunto inglés/dígitos de FLEURS (n=243) obtiene 30,55 % WER porque el modelo deletrea acrónimos y números en perso-árabe sindhi.
- No dispone de visión, audio de entrada distinto del habla, ni salida de audio. La conversión a voz se ofrece como modelo aparte (`sahillatif0/sindhi-tts`).

## Casos de uso

- Transcripción de archivos de audio en sindhi en aplicaciones educativas: el modelo procesa clips de hasta 30 s con decodificación por haces y puede transcribir grabaciones de clase para generar apuntes indexables.
- Subtitulado y archivado de contenido de radio o televisión en sindhi: al pesar 487,5 MB en FP16 y 249,6 MB en INT8, es viable desplegar lotes de transcripción en servidores sin GPU de gama alta.
- Atención al cliente en sindhi: reconocimiento de voz como primer paso de un flujo de atención telefónica, transcribiendo la consulta para pasarla a un sistema de búsqueda o a un motor de respuestas.
- Investigación en idiomas de bajos recursos: el recetario de entrenamiento y el particionado bloqueado proporcionan una línea base reproducible para comparar modelos y cuantizaciones sobre FLEURS `sd_in`.
- Traducción indirecta de audio sindhi a texto: la salida ASR puede canalizarse a un modelo de traducción, útil para documentación de campo y proyectos de preservación lingüística.
- Transcripción en dispositivos locales o sin conexión: la variante INT8 de CTranslate2 permite ejecutar el modelo en CPU para aplicaciones de campo donde no hay GPU disponible.
- Gestión de reuniones o entrevistas en sindhi: flujos de grabación y transcripción diferida con segmentación previa en ventanas de 30 s, aplicables en contextos administrativos o de ONG.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), sobre `google/fleurs` `sd_in` split `test` (n=980). La métrica inicial es WER en porcentaje y CER en porcentaje:

| Modelo | Subconjunto | WER | CER | Huella |
|---|---|---:|---:|---:|
| `whisper-small-sindhi` | Sindhi puro (n=737) | 19,44 % | 6,88 % | 487,5 MB FP16 / 249,6 MB INT8 |
| `whisper-small-sindhi` | Todos (n=980, haz 5, por lotes) | 22,48 % | 9,12 % | 487,5 MB FP16 / 249,6 MB INT8 |
| `whisper-small-sindhi` | Todos (n=980, haz 5 rápido) | 21,27 % | 9,54 % | 487,5 MB FP16 / 249,6 MB INT8 |
| `whisper-medium-sindhi` (LoRA) | Todos (n=980, haz 5) | 19,97 % | 8,60 % | 738 MB INT8 |

Estabilidad en los 980 clips de test: un bucle de repetición y un clip truncado. Sobre el subconjunto inglés/dígitos (n=243) el WER es 30,55 % por el deletreo fonético de acrónimos y cifras en perso-árabe sindhi. En evaluación interna del paso 2000: 16,41 % WER y 6,23 % CER sobre 300 ejemplos. No hay comparación en la información disponible con Whisper-small base ni con otros modelos ASR en sindhi.

## Requisitos de hardware

- Inferencia FP16: en torno a 500 MB de pesos más activaciones; la model card indica 487,5 MB FP16. En tarjetas de 8 GB cabe de sobra.
- Inferencia INT8 vía CTranslate2: 249,6 MB, apta para CPU y para GPUs de gama baja.
- GPUs recomendadas: cualquiera con al menos 4-8 GB (RTX 3060, RTX 4060, RTX 4090) sirve para FP16; en A100 o H100 el factor limitante será la tasa de conversión de audio, no la memoria.
- Cabe en GPU consumer actual y también en CPU con la variante INT8.
- Opciones de despliegue: `transformers` (referencia, `WhisperForConditionalGeneration` + `WhisperProcessor`), CTranslate2 / `faster-whisper` (variante publicada `sahillatif0/faster-whisper-small-sindhi-int8`), y despliegue sobre `llama.cpp` o vLLM no documentado en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS sd) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sahillatif0/whisper-small-sindhi` | ~242M | no disponible (ventana 30 s) | 22,48 % (todos); 19,44 % (sindhi puro) | Apache 2.0 | HF Hub, safetensors; variante CTranslate2 INT8 |
| `sahillatif0/whisper-medium-sindhi` (LoRA) | no disponible (basado en Whisper-medium) | no disponible (ventana 30 s) | 19,97 % (todos) | no disponible en los datos | HF Hub; 738 MB INT8 |
| `openai/whisper-small` (base) | ~242M | no disponible (ventana 30 s) | no disponible para FLEURS sd en los datos | Apache 2.0 | HF Hub |
| `openai/whisper-medium` (base) | no disponible | no disponible (ventana 30 s) | no disponible para FLEURS sd en los datos | Apache 2.0 | HF Hub |

Notas: la comparación muestra que, dentro de los datos proporcionados, el modelo de ~242M tiene menos de 2 puntos porcentuales de penalización en WER respecto a la variante medium ajustada con LoRA, con un tamaño de pesos sustancialmente menor. No hay resultados publicados en la información disponible para los modelos base de OpenAI en sindhi.

## Limitaciones y advertencias

- Cobertura de idioma limitada al sindhi (`sd`); no incluye otros idiomas del modelo base, y el comportamiento en texto latino o cifras romanas es deficiente (30,55 % WER en el subconjunto inglés/dígitos).
- La transcripción de acrónimos y números se realiza por deletreo fonético en perso-árabe sindhi, lo cual puede no ser deseable en salidas orientadas a datos estructurados.
- Riesgo de bucles de repetición: el autor reporta un bucle y un clip truncado sobre 980 clips; se recomienda usar `no_repeat_ngram_size` y `repetition_penalty` en producción.
- Las métricas de la model card están marcadas como no verificadas; el volumen de datos de entrenamiento (7.924 clips) es pequeño, lo que limita la robustez ante ruido, acentos y canales de audio distintos al de los conjuntos usados.
- Sesgos: no se documenta un análisis de sesgo por variedad dialectal, género del hablante ni dominio de audio.
- Licencia Apache 2.0 permisiva para uso comercial; conviene revisar las condiciones de los datos de entrenamiento (FLEURS y Rasa perso-árabe) si se redistribuye el modelo.
- La ventana de audio se limita a 30 s según la arquitectura Whisper; para audios largos se debe segmentar según la documentación disponible.
- La información disponible no incluye soporte documentado para marcas de tiempo ni diarización.

## Enlaces

- Hugging Face: https://huggingface.co/sahillatif0/whisper-small-sindhi
- Variante INT8/CTranslate2: https://huggingface.co/sahillatif0/faster-whisper-small-sindhi-int8
- Variante medium: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- TTS de sindhi relacionado: https://huggingface.co/sahillatif0/sindhi-tts
- Código y scripts de entrenamiento: https://github.com/Sahillatif0/sindhi-asr
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/google/fleurs
