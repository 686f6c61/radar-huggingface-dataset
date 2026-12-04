# Serkan007/openai-whisper-large

## Resumen

Whisper large es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por OpenAI, publicado originalmente en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El repositorio `Serkan007/openai-whisper-large` es una réplica de los pesos originales de `openai/whisper-large` alojada por un tercero, con los formatos PyTorch, TensorFlow, JAX y safetensors disponibles.

El modelo resuelve el problema de la transcripción y traducción de audio multilingüe sin necesidad de ajuste fino: fue entrenado con 680.000 horas de audio etiquetado mediante supervisión débil a gran escala, lo que le permite generalizar a dominios y acentos no vistos durante el entrenamiento. Es un transformer encoder-decoder de tipo secuencia a secuencia con 1.550 millones de parámetros (1.543.304.960 según los safetensors del repositorio).

Es relevante ahora como referencia de ASR multilingüe de código abierto con licencia Apache 2.0, aunque OpenAI recomienda usar `whisper-large-v2` en su lugar, ya que se entrenó durante 2,5 veces más épocas con regularización y supera al modelo original sin cambios de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia) |
| Parametros totales | 1.543.304.960 (1.550 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin), TensorFlow, JAX |
| Tamano del repositorio | 24,7 GB |

## Arquitectura y entrenamiento

Whisper large es un transformer encoder-decoder entrenado sobre 680.000 horas de audio etiquetado con supervisión débil a gran escala. El encoder procesa espectrogramas log-Mel del audio y el decoder genera tokens de texto de forma autorregresiva. El modelo se entrena conjuntamente en dos tareas: reconocimiento del habla (transcripción en el mismo idioma del audio) y traducción del habla (transcripción a un idioma distinto del audio). La tarea y el idioma se controlan mediante tokens de contexto que se pasan al decoder.

Los checkpoints de Whisper se publican en cinco configuraciones (tiny, base, small, medium y large); solo la variante large es exclusivamente multilingüe, mientras que las cuatro inferiores tienen versiones solo en inglés y multilingües. El modelo large original fue posteriormente superado por `large-v2`, entrenado durante 2,5 veces más épocas con regularización y sin cambios arquitectónicos. No se detalla en la información disponible la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 99 idiomas.
- Traducción de voz a texto: transcribe audio en un idioma y lo emite en otro (por ejemplo, audio en español a texto en inglés).
- Transcripción robusta a dominios y acentos no vistos, gracias al entrenamiento con supervisión débil a gran escala.
- Procesamiento por segmentos de audio de 30 segundos, con encadenamiento de segmentos para audios más largos.
- Detección de actividad de voz y marcas de tiempo a nivel de segmento mediante los tokens de contexto del decoder.
- No soporta tool calling, function calling ni razonamiento multi-step; es un modelo puramente de voz.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y actas: el modelo convierte grabaciones de audio en texto con marcas de tiempo, adecuado para generar resúmenes posteriores en pipelines de productividad.
- Subtitulado automático de vídeo multilingüe: con la tarea de traducción de voz, se puede generar una pista de subtítulos en otro idioma a partir del audio original.
- Atención al cliente basada en voz: transcripción de llamadas para su análisis, clasificación y almacenamiento, aprovechando el soporte de 99 idiomas para operaciones internacionales.
- Archivado y búsqueda de contenido audiovisual: indexación de podcasts, entrevistas y clases magistrales mediante transcripción por segmentos de 30 segundos.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos educativos o institucionales.
- Investigación lingüística y de ASR: evaluación comparativa de sistemas de reconocimiento en distintos idiomas y acentos, usando el modelo como línea base sin ajuste fino.
- Generación de datos para entrenamiento: transcripción de corpus de audio para construir datasets de texto alineado con voz.

## Benchmarks y rendimiento

Resultados declarados por el autor del repositorio en la model card (no verificados):

| Tarea | Dataset | Idioma | Metrica | Valor |
|---|---|---|---|---|
| ASR | LibriSpeech (clean), test | en | Test WER | 3,0 |
| ASR | LibriSpeech (other), test | en | Test WER | 5,4 |
| ASR | Common Voice 11.0, test | hi | Test WER | 54,8 |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, FLEURS, MLS o CoVoST2) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para los pesos; con cachés y buffers de activación, en torno a 6-8 GB en la práctica.
- En fp32: unos 6,2 GB solo para pesos; se recomienda fp16 o bf16 para reducir memoria.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para throughput alto; RTX 3090, RTX 4080 o RTX 3080 para uso individual.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores; en GPUs de 8 GB requiere cuantización o fp16 con batch pequeño.
- Opciones de despliegue: Transformers con `WhisperProcessor`, `faster-whisper` (basado en CTranslate2), `whisper.cpp`, vLLM (soporte experimental de audio), TGI y endpoints de Hugging Face Inference.
- Latencia y throughput: no disponibles en la información proporcionada; dependen en gran medida del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-large (este repo) | 1.550 M | 30 s por segmento | 99 | Apache 2.0 | Checkpoint original; OpenAI recomienda large-v2 |
| whisper-large-v2 | 1.550 M | 30 s por segmento | 99 | Apache 2.0 | Entrenado 2,5 veces más épocas con regularización; mejor WER |
| whisper-large-v3 | 1.550 M | 30 s por segmento | 99 | Apache 2.0 | Versión posterior con mejoras en ASR multilingüe y traducción |
| whisper-medium | 769 M | 30 s por segmento | 99 | Apache 2.0 | Menor huella de memoria, mayor WER que large |

## Limitaciones y advertencias

- El propio OpenAI recomienda usar `whisper-large-v2` en lugar de este checkpoint, ya que lo supera en rendimiento sin cambios de arquitectura.
- Riesgo de alucinación: en segmentos con silencio, ruido o audio de baja calidad, el modelo puede generar texto inventado o repetir frases.
- El WER en idiomas de bajos recursos es elevado: 54,8 en Common Voice 11.0 para hindi, lo que limita su uso en producción para esos idiomas.
- Ventana de audio de 30 segundos por segmento; audios más largos requieren segmentación y encadenamiento, con posible pérdida de contexto entre segmentos.
- No es un modelo conversacional ni de razonamiento: no soporta tool calling ni agentes.
- Sesgos conocidos: el entrenamiento con datos web débilmente supervisados puede introducir sesgos de dominio, acento y género en las transcripciones; no se detallan en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales de OpenAI.
- Repositorio alojado por un tercero (`Serkan007`): para producción se recomienda usar el repositorio oficial `openai/whisper-large` o `openai/whisper-large-v2`.
- El tamaño del repositorio (24,7 GB) incluye múltiples formatos de pesos; descargar solo los safetensors reduce el consumo de disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/openai-whisper-large
- Repositorio oficial: https://huggingface.co/openai/whisper-large
- Versión recomendada: https://huggingface.co/openai/whisper-large-v2
- Artículo original: https://arxiv.org/abs/2212.04356
- Código original: https://github.com/openai/whisper
- Listado de checkpoints Whisper: https://huggingface.co/models?search=openai/whisper
- Documentación de WhisperProcessor: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
