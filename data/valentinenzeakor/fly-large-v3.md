# valentinenzeakor/fly-large-v3

## Resumen

fly-large-v3 es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario valentinenzeakor en Hugging Face. Por su arquitectura, tags y metadatos, se corresponde con la familia Whisper large-v3 de OpenAI, redistribuida bajo un identificador propio. El modelo resuelve la transcripción de audio a texto en más de 90 idiomas, con detección automática de idioma y capacidad de traducción al inglés.

Con 1.543 millones de parámetros y pesos disponibles en safetensors, pytorch y jax, se trata de un modelo encoder-decoder transformer entrenado sobre 680.000 horas de audio débilmente supervisado. Su relevancia radica en que Whisper large-v3 es uno de los sistemas ASR open source con mejor cobertura multilingüe y robustez ante ruido, y esta redistribución mantiene la licencia Apache 2.0 del original.

El repositorio está marcado como restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos. El tamaño del repo es de 24,7 GB, coherente con los pesos en precisión completa más los ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana fija de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se ofrecen en safetensors, pytorch y jax; existen conversiones GGUF de la comunidad para la familia Whisper) |
| Idiomas soportados | 90+ idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, pytorch, jax |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder con atención estándar, en la línea de Whisper large-v3: un encoder que procesa espectrogramas mel de 128 canales sobre ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto con marcas de tiempo. El modelo incorpora tokens especiales para detección de idioma, transcripción y traducción al inglés, y utiliza decodificación con timestamps a nivel de segmento.

El entrenamiento original de Whisper large-v3 se realizó sobre aproximadamente 680.000 horas de audio multilingüe y multitarea, con 1 millón de horas de audio débilmente etiquetado en total para la familia, combinando datos supervisados y no supervisados, y aplicando filtrado de calidad y aumentación de datos. No se dispone en la información proporcionada de detalles sobre un reentrenamiento o fine-tuning específico por parte de valentinenzeakor; los metadatos apuntan a una redistribución de los pesos originales (referencia arXiv:2212.04356, el paper de Whisper).

## Capacidades

- Transcripción de audio a texto en más de 90 idiomas con detección automática de idioma.
- Traducción de audio en cualquier idioma soportado al inglés.
- Marcas de tiempo a nivel de segmento para alineación con el audio.
- Robustez ante ruido de fondo, acentos y audio telefónico o de baja calidad.
- Manejo de audio de hasta 30 segundos por ventana; para audios más largos se requiere segmentación y procesamiento por bloques.
- Soporte de decodificación con temperatura, beam search y estrategias de fallback ante repeticiones.
- No soporta tool calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo procesa segmentos de 30 segundos con marcas de tiempo, lo que permite generar actas alineadas con el audio y atribuir fragmentos a intervalos concretos.
- Subtitulado automático de vídeo multilingüe: combinando la detección de idioma con la generación de timestamps, se pueden producir ficheros SRT para contenido en decenas de idiomas sin intervención manual.
- Traducción de audio al inglés para investigación: el modo translate del decoder permite obtener transcripciones en inglés de entrevistas, podcasts o grabaciones en otros idiomas.
- Atención al cliente: transcripción de llamadas para análisis de calidad, búsqueda de palabras clave y generación de resúmenes posteriores con un LLM.
- Accesibilidad: generación de subtítulos en tiempo casi real para personas con discapacidad auditiva, desplegando el modelo en servidores con GPU y segmentando el audio en streaming.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de un catálogo de audio para indexación full-text y recuperación semántica.
- Investigación lingüística y sociolingüística: análisis de corpus orales en idiomas de bajos recursos cubiertos por el modelo (por ejemplo, sw, yo, mi, haw) con una única infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los tags del repositorio incluyen hf-asr-leaderboard, pero no se aportan métricas concretas (WER por idioma, FLEURS, Common Voice, etc.) en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-7 GB en fp16 para los 1.543 millones de parámetros, más el overhead del encoder y del procesamiento de espectrogramas; en fp32, alrededor de 12-13 GB.
- GPU recomendadas: NVIDIA A100 o H100 para throughput alto por lotes; RTX 4090, RTX 3090, A10G o L4 para despliegues de producción de volumen medio.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en fp16; en GPUs de 8 GB conviene usar cuantización int8 o cargar el modelo con precisión reducida.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), faster-whisper (CTranslate2), whisper.cpp, vLLM con soporte de audio, Hugging Face TGI cuando haya backend de audio, y servidores propios con batching dinámico.
- Latencia y throughput: no disponibles en la información proporcionada; en la familia Whisper large, faster-whisper en una RTX 4090 suele procesar audio en tiempo real o más rápido por lote, pero no se aportan cifras verificadas para esta redistribución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fly-large-v3 (este) | 1.543 M | 30 s por ventana | 90+ | Apache 2.0 | Hugging Face, gated |
| openai/whisper-large-v3 | 1.543 M | 30 s por ventana | 90+ | Apache 2.0 (pesos publicados por OpenAI) | Hugging Face, abierto |
| openai/whisper-large-v2 | 1.550 M | 30 s por ventana | 90+ | MIT | Hugging Face, abierto |
| distil-whisper/distil-large-v3 | ~756 M | 30 s por ventana | inglés principalmente | MIT | Hugging Face, abierto |

La comparación se limita a la familia Whisper porque no se dispone de datos de rendimiento específicos de esta redistribución que permitan contrastarla con alternativas de otros fabricantes (por ejemplo, modelos ASR de Meta o NVIDIA) con cifras verificadas.

## Limitaciones y advertencias

- Riesgo de alucinación: Whisper puede generar texto plausible que no corresponde al audio, especialmente en silencios, música o ruido, y en idiomas de bajos recursos.
- Ventana fija de 30 segundos: audios más largos requieren segmentación manual o mediante pipeline; una segmentación incorrecta degrada la calidad de las marcas de tiempo.
- Sesgos: el entrenamiento débilmente supervisado puede infrarrepresentar variedades dialectales, habla con acentos marcados y audio de baja calidad.
- Limitaciones de idioma: aunque se listan más de 90 idiomas, el rendimiento es muy desigual; los idiomas de bajos recursos presentan tasas de error elevadas.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio está gated y requiere aceptar condiciones; conviene verificar que la redistribución cumple con los términos de Hugging Face y con la licencia del modelo original.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad; para producción es más prudente usar los pesos oficiales de OpenAI u otra redistribución verificada.
- El modelo no es un LLM: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; su único propósito es ASR y traducción de audio.

## Enlaces

- Hugging Face: https://huggingface.co/valentinenzeakor/fly-large-v3
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Pesos oficiales de Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
