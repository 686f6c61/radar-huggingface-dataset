# rish-madan/whisper-large-v3-turbo

## Resumen

`rish-madan/whisper-large-v3-turbo` es un repositorio en Hugging Face que aloja una copia del modelo Whisper large-v3-turbo de OpenAI, un sistema de reconocimiento automático del habla (ASR) y traducción de voz. El modelo original fue propuesto en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., OpenAI) y se entrenó con más de 5 millones de horas de datos etiquetados, lo que le permite generalizar en zero-shot a numerosos dominios y conjuntos de datos.

La variante turbo es un ajuste fino de Whisper large-v3 en el que se ha podado el decodificador: el número de capas de decodificación se reduce de 32 a 4, lo que acelera notablemente la inferencia a cambio de una degradación menor de la calidad. El repositorio cuenta con 808.878.080 parámetros, un tamaño aproximado de 1,6 GB en safetensors y licencia MIT.

Su relevancia actual radica en que ofrece una alternativa mucho más rápida que large-v3 para transcripción y traducción de audio en más de 90 idiomas, con soporte nativo en la librería Transformers y compatibilidad con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador podado a 4 capas |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | más de 90 (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Whisper es un modelo transformer encoder-decoder diseñado para ASR y traducción de voz. El encoder procesa espectrogramas de audio y el decoder genera tokens de texto. En la variante large-v3-turbo, el decodificador se reduce de 32 a 4 capas respecto a large-v3, manteniendo el resto de la arquitectura. Este recorte reduce el coste computacional de la decodificación y acelera la inferencia.

El entrenamiento original de Whisper se realizó sobre más de 5 millones de horas de audio etiquetado de forma débil, lo que le confiere una capacidad de generalización zero-shot destacable. La información disponible no detalla el proceso de ajuste fino específico de la variante turbo ni si se aplicaron técnicas de RLHF o DPO. Whisper incluye mecanismos de decodificación como temperature fallback y condition on previous tokens, además de predicción automática del idioma y soporte para timestamps a nivel de frase y de palabra.

## Capacidades

- Reconocimiento automático del habla (transcripción) en más de 90 idiomas.
- Traducción de voz a inglés (task "translate").
- Predicción automática del idioma de origen, o especificación manual del idioma.
- Generación de timestamps a nivel de frase y de palabra.
- Decodificación con heurísticas: temperature fallback, condition on previous tokens, umbrales de compresión y de probabilidad.
- Procesamiento por lotes de múltiples audios en paralelo.
- Compatibilidad con la pipeline `automatic-speech-recognition` de Transformers.
- No dispone de capacidades de visión, tool calling ni razonamiento multi-paso; es un modelo específico de audio.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo convierte audio de larga duración en texto con timestamps por frase, útil para generar actas y subtítulos automáticos.
- Subtitulado de vídeo: gracias a los timestamps a nivel de palabra y frase, permite alinear subtítulos con precisión en plataformas de contenido.
- Atención al cliente con voz: transcripción de llamadas grabadas para análisis de calidad, búsqueda y cumplimiento normativo en más de 90 idiomas.
- Traducción de contenido audiovisual: la tarea "translate" permite convertir audio en otros idiomas a texto en inglés, útil para indexación y búsqueda multilingüe.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos educativos o corporativos.
- Procesamiento por lotes en pipelines de datos: la inferencia más rápida respecto a large-v3 lo hace adecuado para transcribir grandes volúmenes de audio en procesos batch.
- Asistentes de voz y dictado: integración en aplicaciones que requieren transcripción en tiempo casi real con latencia reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,6 GB en float16 para los pesos; el consumo real depende del tamaño del lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; la variante turbo es más rápida que large-v3 por la reducción de capas del decodificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rish-madan/whisper-large-v3-turbo | 808.878.080 | no disponible | no disponible | MIT | Hugging Face |
| openai/whisper-large-v3 | no disponible | no disponible | referencia base | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | no disponible | MIT | Hugging Face |

La información disponible no incluye datos de rendimiento comparativo entre estos modelos. La diferencia principal conocida es que la variante turbo reduce las capas del decodificador de 32 a 4, siendo más rápida con una degradación menor de calidad.

## Limitaciones y advertencias

- La reducción de capas del decodificador implica una degradación menor de la calidad respecto a Whisper large-v3.
- Riesgo de alucinación en audio con ruido, silencios o segmentos ambiguos, comportamiento conocido en modelos Whisper.
- La ventana de audio por segmento es de 30 segundos; audios más largos requieren segmentación.
- Sesgos conocidos: no se detallan en la información disponible, pero los modelos ASR pueden presentar sesgos por idioma, acento y dominio.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base openai/whisper-large-v3.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una copia o réplica de otro repositorio; conviene verificar la procedencia y el mantenimiento antes de usarlo en producción.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el proceso de ajuste fino de esta copia concreta.

## Enlaces

- Hugging Face: https://huggingface.co/rish-madan/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper: https://huggingface.co/papers/2212.04356
- Discusión sobre la variante turbo: https://github.com/openai/whisper/discussions/2363
