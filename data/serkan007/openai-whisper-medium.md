# Serkan007/openai-whisper-medium

## Resumen

Whisper medium es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado originalmente por OpenAI, publicado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El repositorio analizado, `Serkan007/openai-whisper-medium`, es una réplica de los pesos oficiales de `openai/whisper-medium` alojada por un tercero, con licencia Apache 2.0 y 763,8 millones de parámetros.

El modelo emplea una arquitectura transformer encoder-decoder (sequence-to-sequence) entrenada sobre 680.000 horas de audio etiquetado mediante supervisión débil a gran escala. Su principal valor es la capacidad de generalizar a dominios y datasets sin fine-tuning, lo que lo convierte en una base sólida para transcripción multilingüe y traducción de voz a texto en producción.

Con 769 millones de parámetros, se sitúa en el punto medio de la familia Whisper (tiny, base, small, medium, large), ofreciendo un equilibrio entre precisión y coste computacional. Soporta 99 idiomas y dos tareas: transcripción (mismo idioma que el audio) y traducción (a otro idioma). Es relevante ahora como alternativa ligera frente a modelos ASR más grandes, desplegable en GPUs de consumo con cuantización adecuada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 763.857.920 (aproximadamente 769 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

Whisper medium es un transformer encoder-decoder. El encoder procesa espectrogramas log-Mel del audio de entrada y el decoder genera tokens de texto de forma autorregresiva. El modelo se controla mediante tokens de contexto al inicio de la decodificación: token de inicio de transcripción, token de idioma, token de tarea (transcribir o traducir) y token de ausencia de timestamps. Esta secuencia permite al mismo modelo realizar tanto ASR como traducción de voz sin cambiar de pesos.

El entrenamiento se realizó sobre 680.000 horas de audio etiquetado mediante supervisión débil a gran escala, combinando datos multilingües y de múltiples dominios. Los checkpoints de la familia Whisper se entrenaron con datos solo en inglés o multilingües; el medium multilingüe (objeto de esta ficha) cubre ambas tareas. La model card no detalla el uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal. El modelo original se distribuye en cinco configuraciones (tiny, base, small, medium, large) y diez checkpoints en total.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas, con transcripción en el mismo idioma del audio.
- Traducción de voz a texto: transcribe audio en un idioma y genera texto en otro idioma distinto.
- Predicción opcional de timestamps a nivel de segmento (activable o desactivable mediante token de contexto).
- Generalización a dominios y datasets sin fine-tuning, gracias al entrenamiento con supervisión débil a gran escala.
- Procesamiento de audio en ventanas de 30 segundos, con segmentación para audios más largos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de audio a texto.
- No dispone de modo de razonamiento (thinking mode), visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo convierte audio de hasta 30 segundos por segmento en texto, con segmentación automática para grabaciones largas, y su cobertura de 99 idiomas permite actas multilingües sin fine-tuning.
- Subtitulado automático de vídeo: la predicción de timestamps permite alinear los subtítulos con el audio; se usaría el token de timestamps activado y un pipeline de segmentación para vídeos de larga duración.
- Traducción de voz a texto para medios: un audio en un idioma se transcribe directamente a otro idioma mediante el token de tarea de traducción, útil para doblaje o localización de contenido.
- Atención al cliente por voz: transcripción de llamadas en tiempo casi real con un modelo de 769 M desplegable en GPU de consumo, adecuado para entornos con presupuesto limitado.
- Generación de actas y notas clínicas: transcripción de consultas o entrevistas en varios idiomas, con la ventaja de no requerir fine-tuning por dominio.
- Indexación y búsqueda de archivos de audio: convertir archivos de audio a texto para alimentar motores de búsqueda o sistemas RAG, aprovechando el soporte multilingüe.
- Accesibilidad: subtitulado en directo de eventos o clases para personas con discapacidad auditiva, con despliegue local en GPUs consumer.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | Test WER | 2,9 |
| LibriSpeech (other), test | en | Test WER | 5,9 |
| Common Voice 11.0 (hi), test | hi | Test WER | 53,87 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP32: aproximadamente 3 GB solo para pesos (763,8 M de parámetros), más overhead de activaciones y buffers de audio.
- En FP16/BF16: aproximadamente 1,5-2 GB de VRAM, adecuado para GPUs de consumo.
- GPU recomendadas: NVIDIA RTX 3060/4060 o superiores para FP16; A100/H100 no son necesarias para este tamaño, aunque aceleran el throughput en lote.
- Cabe en GPUs consumer: sí, en tarjetas con 4 GB o más de VRAM en FP16, y en 8 GB con margen para lotes mayores.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration + WhisperProcessor), llama.cpp (soporte de Whisper), faster-whisper (CTranslate2), WhisperX, y servidores compatibles con la API de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER LibriSpeech clean |
|---|---|---|---|---|---|
| Whisper medium (este) | 769 M | 30 s por segmento | 99 | Apache 2.0 | 2,9 |
| Whisper small | 244 M | 30 s por segmento | 99 | Apache 2.0 | no disponible en la informacion |
| Whisper large-v2 | 1550 M | 30 s por segmento | 99 | Apache 2.0 | no disponible en la informacion |
| Whisper large | 1550 M | 30 s por segmento | 99 | Apache 2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Riesgo de alucinación: en segmentos con silencio, ruido o audio ininteligible, el modelo puede generar texto inventado o repetir frases.
- Rendimiento desigual entre idiomas: el WER de 53,87 en hindi (Common Voice 11.0) frente a 2,9 en inglés clean evidencia una calidad muy inferior en idiomas de bajos recursos.
- Ventana de audio limitada a 30 segundos por segmento; audios más largos requieren segmentación externa y pueden perder coherencia entre segmentos.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso está acotado a audio a texto.
- Sesgos: al entrenarse con datos web a gran escala, puede heredar sesgos de dominio, acento y género presentes en el corpus.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio es una réplica de terceros; se recomienda verificar la integridad de los pesos frente al checkpoint oficial de OpenAI.
- El autor del repositorio no ha verificado los benchmarks declarados (`verified: false`); los valores deben tomarse como referencia, no como garantía.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/openai-whisper-medium
- Modelo oficial de OpenAI: https://huggingface.co/openai/whisper-medium
- Artículo original: https://arxiv.org/abs/2212.04356
- Repositorio de código original: https://github.com/openai/whisper
- Familia de modelos Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
- Documentación de WhisperProcessor: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
