# sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2

## Resumen

SpeakOP-Whisper-Turbo-BN-HI-EN-CT2 es la exportación preconvertida a CTranslate2 en `float16` del modelo de reconocimiento automático de voz (ASR) SpeakOP-Whisper-Turbo-BN-HI-EN, un ajuste fino sobre `openai/whisper-large-v3-turbo` orientado a dictado local de baja latencia. Lo publica el usuario sudiptaroy07 en Hugging Face y está pensado para integrarse en SpeakOP, una aplicación de dictado por voz que cubre bengalí, hinglish, hindi e inglés.

El problema que resuelve es el rendimiento deficiente de Whisper large-v3-turbo en idiomas indostánicos: en el conjunto de evaluación de 500 clips del autor, el modelo base obtiene un WER del 104,37 % en bengalí y del 46,09 % en hindi, mientras que el ajuste fino los reduce al 47,76 % y al 25,06 % respectivamente, y un 26,73 % en hinglish frente al 39,16 % base. La exportación CT2 elimina la necesidad de convertir los pesos manualmente para usar `faster-whisper`, lo que permite desplegarlo en GPU NVIDIA con `float16` o en CPU con `int8`.

Es relevante ahora porque ofrece un pipeline de dictado multilingüe local (ASR más un LLM de limpieza de etapa 2, SpeakOP-Cleaner-2B-GGUF) sin depender de APIs en la nube, con licencia MIT y un tamaño de repositorio de 1,6 GB. No obstante, el impacto actual es muy bajo: el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) exportado a CTranslate2 |
| Parametros totales | no disponible (el modelo base es whisper-large-v3-turbo; el repo ocupa 1,6 GB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | float16 (CT2); la model card sugiere int8 para CPU en tiempo de carga |
| Idiomas soportados | bn (bengalí), hi (hindi), en (inglés); hinglish de forma implícita |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`faster-whisper`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de ASR que procesa ventanas de audio de 30 segundos y genera transcripciones token a token, con detección automática de idioma integrada. La versión publicada aquí no es el checkpoint original en safetensors, sino su conversión a CTranslate2 en `float16`, el formato que consume la librería `faster-whisper` para inferencia optimizada. El repositorio enlaza como modelo base el ajuste fino intermedio `sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN`, del que esta exportación CT2 es el paso final de despliegue.

No se detalla en la model card el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o decodificación especulativa. La única evidencia empírica de entrenamiento es la tabla de evaluación sobre 500 clips con detección automática de idioma, que muestra mejoras sustanciales en bengalí, hindi y hinglish y una mejora marginal en inglés (de 5,30 % a 4,88 % de WER). El pipeline propuesto empareja este ASR con un modelo de limpieza posterior, SpeakOP-Cleaner-2B-GGUF, que actúa como etapa 2 de corrección de transcripciones.

## Capacidades

- Reconocimiento automático de voz en bengalí, hindi, inglés y hinglish, con detección automática de idioma (`info.language` y `info.language_probability`).
- Modo dictado: la model card lo describe explícitamente para "local voice dictation" en la aplicación SpeakOP.
- Segmentación de audio con timestamps por segmento y filtrado de voz con VAD (`vad_filter=True`).
- Decodificación configurable: la model card usa `beam_size=5` (se pueden ajustar parámetros de búsqueda de haz).
- Inferencia en GPU NVIDIA (`device="cuda"`, `compute_type="float16"`) y en CPU (`device="cpu"`, `compute_type="int8"`).
- Compatible con el ecosistema `faster-whisper` / CTranslate2.
- Soporte de tool calling, agentes, visión, audio generativo o modo de razonamiento: no disponible (modelo exclusivamente ASR).

## Casos de uso

- Dictado en tiempo real en escritorio y móvil: la exportación CT2 en `float16` reduce la latencia de transcripción, adecuada para escribir correos, notas y mensajes por voz en bengalí, hindi o inglés sin enviar audio a la nube.
- Atención al cliente multilingüe en regiones indias: con detección automática de idioma y VAD, el modelo transcribe llamadas o mensajes de voz en hindi, bengalí y hinglish en el propio servidor, evitando costes de API.
- Subtitulado y transcripción de contenido educativo: los segmentos con timestamps permiten generar subtítulos alineados para vídeos y clases grabadas, con corrección posterior mediante SpeakOP-Cleaner-2B-GGUF.
- Limpieza de actas y notas de reuniones grabadas: combinando la transcripción con el LLM de etapa 2 se obtienen actas sin muletillas ni errores de puntuación.
- Prototipado de aplicaciones de voz para desarrolladores: `faster-whisper` se instala con un único paquete y el modelo se carga desde Hugging Face, lo que simplifica pipelines de ASR en Python.
- Evaluación de ASR en entornos con recursos limitados: al caber en CPU con `int8`, permite ejecutar experimentos en portátiles o servidores sin GPU.
- Transcripción de correos de voz y mensajes de WhatsApp: reduce el WER en hinglish al 26,73 %, un caso de uso específico frente al 39,16 % del modelo base.

## Benchmarks y rendimiento

| Idioma | WER base | WER SpeakOP | Delta WER | CER base | CER SpeakOP |
|---|---:|---:|---:|---:|---:|
| Bengalí | 104,37 % | 47,76 % | -56,61 % | 82,85 % | 25,23 % |
| Hinglish | 39,16 % | 26,73 % | -12,43 % | 27,76 % | 17,79 % |
| Hindi | 46,09 % | 25,06 % | -21,03 % | 26,78 % | 11,29 % |
| Inglés | 5,30 % | 4,88 % | -0,42 % | 2,91 % | 2,34 % |
| **Global** | 49,34 % | 27,20 % | -22,14 % | 37,68 % | 15,64 % |

Datos tomados de la model card sobre un conjunto de evaluación de 500 clips con detección automática de idioma. En bengalí persiste un WER del 47,76 %, lo que indica que el idioma sigue siendo problemático incluso tras el ajuste.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,6 GB para los pesos en `float16`; sumar overhead de runtime y memoria de activaciones, aproximadamente 2-3 GB en total.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (RTX 3050, GTX 1660, RTX 4090, A100, H100). En arquitecturas Ampere o superiores se puede usar `compute_type="float16"`.
- Cabe en GPU de consumo: sí, en GPU de portátil y escritorio desde 4 GB; incluso en CPU con `compute_type="int8"` si no hay GPU.
- Opciones de despliegue: `faster-whisper` (recomendado, es el formato del repo), CTranslate2 nativo; no está publicado en GGUF, por lo que no es directamente compatible con llama.cpp u Ollama sin conversión adicional.
- Latencia y throughput: no disponibles de forma cuantitativa en la información proporcionada; la model card solo indica que la exportación `float16` está orientada a baja latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER evaluado | Licencia | Formato |
|---|---|---|---|---|---|
| SpeakOP-Whisper-Turbo-BN-HI-EN-CT2 | no disponible (base large-v3-turbo) | bn, hi, en, hinglish | 27,20 % global (500 clips) | MIT | CTranslate2 float16 |
| openai/whisper-large-v3-turbo | ~809 M | 99 idiomas | 49,34 % en el mismo conjunto | MIT | safetensors |
| SpeakOP-Whisper-Turbo-BN-HI-EN | no disponible | bn, hi, en, hinglish | misma evaluación | MIT | safetensors |
| openai/whisper-large-v3 | ~1550 M | 99 idiomas | no disponible | MIT | safetensors |

La comparación más directa es con `openai/whisper-large-v3-turbo`, del que esta exportación es un ajuste fino: la mejora es de 22,14 puntos porcentuales de WER global en el conjunto del autor, concentrada en bengalí e hindi. Frente a whisper-large-v3 completo, no hay datos de evaluación en la información disponible.

## Limitaciones y advertencias

- En bengalí el WER sigue siendo del 47,76 %, por lo que las transcripciones requieren revisión humana o post-procesado con un LLM.
- En inglés la mejora es mínima (0,42 puntos de WER) y el rendimiento absoluto es cercano al del modelo base; el ajuste está optimizado para idiomas surasiáticos.
- No se proporciona información sobre sesgos específicos, datos de entrenamiento ni composición del dataset, lo que dificulta auditar el comportamiento en dominios concretos.
- Riesgo de alucinación típico de Whisper en segmentos con silencio o ruido: se recomienda activar `vad_filter=True` para mitigar transcripciones inventadas.
- Licencia MIT, lo que permite uso comercial sin restricciones, pero procede de un modelo base MIT; conservar la atribución a openai/whisper-large-v3-turbo y al autor.
- El repositorio cuenta con 0 descargas y 0 likes, sin evidencia de uso en producción por parte de terceros.
- El formato CTranslate2 no es portable a todos los runtimes; si se necesita GGUF u ONNX hay que reconvertir desde el modelo de safetensors original.
- El modelo cubre solo ASR: no incluye corrección ortográfica, puntuación automática ni detección de intención, funciones que delega en SpeakOP-Cleaner-2B-GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2
- Modelo base del ajuste fino: https://huggingface.co/sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN
- Modelo base original: https://huggingface.co/openai/whisper-large-v3-turbo
- LLM de limpieza de etapa 2: https://huggingface.co/sudiptaroy07/SpeakOP-Cleaner-2B-GGUF
- Perfil del autor: https://huggingface.co/sudiptaroy07
