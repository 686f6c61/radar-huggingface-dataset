# Serkan007/openai-whisper-base

## Resumen

Whisper base es un modelo de reconocimiento automático del habla (ASR) y traducción de voz, desarrollado originalmente por OpenAI y publicado en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Esta ficha concreta corresponde a una republicación del checkpoint original `openai/whisper-base` bajo el identificador `Serkan007/openai-whisper-base`, que replica los pesos y la model card del modelo original. Se trata de la variante multilingüe de 74 millones de parámetros dentro de la familia Whisper, que abarca desde 39 M (tiny) hasta 1550 M (large-v2).

El modelo resuelve dos tareas fundamentales: transcripción de audio a texto en el mismo idioma del audio y traducción de voz a texto en inglés. Su principal valor reside en que fue entrenado con 680 000 horas de audio etiquetado mediante supervisión débil a gran escala, lo que le permite generalizar a dominios y datasets sin necesidad de fine-tuning. Frente a los sistemas ASR clásicos, que requerían ajuste específico por dominio, Whisper base ofrece un rendimiento razonable en condiciones acústicas variadas con un coste computacional muy bajo.

Arquitectónicamente es un transformer encoder-decoder (sequence-to-sequence) con 72,6 millones de parámetros, pensado para ejecutarse en hardware modesto, incluso en CPU. Esta variante base es la opción intermedia-baja de la familia: más precisa que tiny, pero mucho más ligera que small, medium o large. Es relevante para prototipado rápido, transcripción en dispositivos con recursos limitados y pipelines donde el coste por hora de audio es un factor crítico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 72.593.920 (72,6 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; contexto de texto del decoder limitado a 448 tokens |
| Tipos de cuantizacion | No especificados en la model card; al ser un modelo de 72 M de parámetros es convertible a int8 y fp16 sin dificultad |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; también disponible en pytorch, tf y jax según los tags del repositorio |

## Arquitectura y entrenamiento

Whisper base es un transformer encoder-decoder estándar. El encoder procesa espectrogramas log-Mel de 80 canales calculados sobre ventanas de audio de 30 segundos; el decoder genera tokens de texto de forma autorregresiva, guiado por tokens de contexto que indican idioma, tarea (transcribir o traducir) y control de timestamps. La familia Whisper se entrenó con 680 000 horas de audio etiquetado obtenido de fuentes web mediante supervisión débil, sin un pipeline de alineación manual. Los modelos multilingües, como esta variante base, se entrenaron conjuntamente en tareas de reconocimiento del habla y traducción de voz.

La innovación principal del trabajo original es demostrar que un único modelo entrenado a gran escala con etiquetas ruidosas puede generalizar a múltiples datasets y dominios sin fine-tuning, algo poco habitual en ASR tradicional. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales; el entrenamiento es puramente supervisado sobre pares audio-texto. La model card no detalla la composición exacta del dataset más allá de las 680 000 horas, ni el número exacto de tokens de texto procesados.

## Capacidades

- Transcripción automática del habla (ASR) en el mismo idioma del audio, en 99 idiomas.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados.
- Predicción de timestamps a nivel de segmento (activable o desactivable mediante el token de control correspondiente).
- Detección automática del idioma del audio a partir de los logits del token de idioma.
- Robustez ante ruido y acentos variables gracias al entrenamiento con datos web heterogéneos.
- Procesamiento de audio en ventanas de 30 segundos, con capacidad de segmentar audios más largos mediante chunking.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de secuencia a secuencia para audio.
- No dispone de modo "thinking" ni capacidades de visión o audio generativo.

## Casos de uso

- Prototipado rápido de transcripción: al tener solo 72,6 M de parámetros, se puede desplegar en una CPU moderna o en una GPU de gama baja para validar pipelines ASR antes de invertir en modelos mayores.
- Subtitulado automático de vídeos cortos: la predicción de timestamps permite generar subtítulos sincronizados para clips de hasta 30 segundos por segmento, útil en herramientas de edición.
- Transcripción de notas de voz en aplicaciones móviles: el reducido tamaño del modelo permite ejecución en el dispositivo o en servidores de bajo coste, con latencia baja por segmento.
- Traducción de voz a inglés en atención al cliente internacional: el modelo puede transcribir y traducir llamadas en cualquiera de los 99 idiomas soportados, aunque con menor precisión que variantes mayores.
- Generación de actas de reuniones: combinado con un sistema de diarización y chunking de audio, permite transcribir reuniones largas dividiendo el audio en ventanas de 30 segundos.
- Indexación y búsqueda de archivos de audio: transcripción masiva de podcasts o archivos históricos para alimentar motores de búsqueda, priorizando throughput sobre precisión máxima.
- Evaluación comparativa de modelos ASR: como baseline ligero en experimentos académicos que comparan arquitecturas o técnicas de cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Idioma | Métrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | WER | 5,01 % |
| LibriSpeech (other), test | en | WER | 12,85 % |
| Common Voice 11.0, test | hi | WER | 131 % |

El resultado en Common Voice 11.0 para hindi (131 % WER) es anómalo y probablemente refleja un problema de normalización, tokenización o configuración del pipeline de evaluación, no una incapacidad real del modelo. Se recomienda tratar ese dato con cautela y no extrapolarlo a otros idiomas. No se han publicado en la información disponible resultados de benchmarks adicionales (p. ej. FLEURS, MLS) para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los pesos (72,6 M de parámetros); en la práctica, el cuello de botella es el buffer de activaciones del encoder sobre ventanas de 30 segundos, que puede requerir 1-2 GB adicionales según el batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funciona bien en RTX 3060, RTX 4060, T4, e incluso en GPUs integradas.
- Cabe holgadamente en cualquier GPU de consumo actual; también es viable en CPU para transcripciones por lotes con throughput moderado.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), whisper.cpp, faster-whisper (CTranslate2), Ollama no soporta ASR de forma nativa, vLLM no está orientado a este tipo de modelo.
- Latencia y throughput: no se han publicado cifras específicas en la información disponible; en la práctica, faster-whisper con cuantización int8 permite decenas de veces tiempo real en CPU moderna para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | WER LibriSpeech clean | Disponibilidad |
|---|---|---|---|---|---|
| Whisper base (esta ficha) | 72,6 M | 99 | Apache 2.0 | 5,01 % (declarado) | Hugging Face |
| Whisper tiny | 39 M | 99 | Apache 2.0 | No disponible en esta información | Hugging Face |
| Whisper small | 244 M | 99 | Apache 2.0 | No disponible en esta información | Hugging Face |
| Whisper large-v2 | 1550 M | 99 | Apache 2.0 | No disponible en esta información | Hugging Face |

La comparativa se limita a la propia familia Whisper porque la información proporcionada no incluye datos de modelos alternativos (p. ej. Wav2Vec2, Conformer, Parakeet). En términos cualitativos, whisper base ofrece un equilibrio entre precisión y coste: es más preciso que tiny y notablemente más ligero que small, medium y large-v2.

## Limitaciones y advertencias

- El WER declarado en Common Voice 11.0 para hindi (131 %) es sospechosamente alto y sugiere un fallo en la configuración de evaluación; no debe interpretarse como rendimiento real del modelo en hindi.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos con silencio, ruido o música, especialmente en variantes pequeñas como base.
- Precisión limitada en comparación con variantes mayores: para aplicaciones de producción con requisitos estrictos de WER, se recomienda evaluar small o medium.
- El contexto por segmento está limitado a 30 segundos de audio; audios más largos requieren segmentación manual y pueden perder coherencia entre segmentos.
- El rendimiento varía notablemente entre idiomas; los idiomas con menos datos de entrenamiento presentan WER mucho más altos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset de entrenamiento original (680 000 horas de audio web) por posibles implicaciones sobre derechos de autor del audio fuente.
- Este repositorio es una republicación no oficial del checkpoint de OpenAI; para producción se recomienda usar el repositorio original `openai/whisper-base`, que cuenta con mayor trazabilidad y soporte.
- El modelo no realiza diarización de hablantes ni detección de eventos de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/openai-whisper-base
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-base
- Paper: https://arxiv.org/abs/2212.04356
- Repositorio de código original: https://github.com/openai/whisper
- Familia Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
- Documentación de WhisperProcessor: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
