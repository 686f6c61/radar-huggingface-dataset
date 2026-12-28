# turkishai/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es una versión podada y reajustada de Whisper large-v3, el modelo de reconocimiento automático del habla (ASR) y traducción de voz de OpenAI presentado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision". La variante turbo reduce el número de capas del decodificador de 32 a 4, lo que acelera notablemente la inferencia a costa de una degradación menor de la calidad. El repositorio `turkishai/whisper-large-v3-turbo` es una réplica de los pesos originales de `openai/whisper-large-v3-turbo` con material divulgativo en turco elaborado por Turkish AI.

El modelo emplea una arquitectura encoder-decoder de tipo transformer con unos 809 millones de parámetros en total (según los metadatos del Hub) y está entrenado con más de 5 millones de horas de audio etiquetado, lo que le permite generalizar en modo zero-shot a numerosos dominios y conjuntos de datos. Soporta alrededor de un centenar de idiomas, entre ellos el español, y cubre tanto transcripción como traducción de voz a texto en inglés.

Su relevancia actual radica en la relación velocidad-calidad: al recortar el decodificador, Whisper large-v3-turbo se convierte en una opción práctica para transcripción de audio de larga duración, subtitulado y pipelines de ASR en producción donde la latencia importa, manteniendo una licencia MIT permisiva y pesos en formato safetensors compatibles con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador podado de 32 a 4 capas |
| Parametros totales | 808.878.080 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, procesamiento con chunks para audio arbitrario) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ~100 idiomas, incluyendo en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Whisper es un modelo seq2seq de tipo transformer con un encoder de audio que procesa espectrogramas log-Mel y un decoder autorregresivo que genera tokens de texto. Whisper large-v3-turbo es una versión finetuneada de un Whisper large-v3 podado: mantiene el mismo diseño, pero el decoder pasa de 32 a 4 capas, lo que reduce drásticamente el coste de decodificación y aumenta la velocidad. Según la model card, el rendimiento es muy similar al de large-v3, con una degradación de calidad menor.

El entrenamiento original de Whisper se realizó con más de 5 millones de horas de datos etiquetados de forma débil (weak supervision), lo que proporciona una fuerte capacidad de generalización zero-shot. No se detallan en la información disponible datos sobre composición exacta del dataset, uso de RLHF/DPO ni técnicas adicionales de alineación para la variante turbo. La innovación técnica principal de la variante turbo es precisamente la poda y el reajuste del decodificador.

## Capacidades

- Reconocimiento automático del habla (ASR) en aproximadamente 100 idiomas, con soporte para audio de longitud arbitraria mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Traducción de voz a texto en inglés.
- Detección de idioma y soporte multilingüe amplio, incluyendo español, catalán, gallego, euskera y más de 90 idiomas o dialectos adicionales.
- Transcripción robusta en modo zero-shot gracias al entrenamiento con más de 5 millones de horas de audio etiquetado.
- Compatibilidad con la clase `pipeline` de `transformers` y con `AutoModelForSpeechSeq2Seq` / `AutoProcessor`.
- Uso de GPU o CPU con `torch.float16`/`torch.float32`.
- No soporta tool calling ni capacidades de agente, al no ser un modelo conversacional.
- No incorpora visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- **Subtitulado y transcripción de vídeo a escala**: con la misma ventana de 30 segundos por segmento y procesamiento por chunks, el modelo puede transcribir horas de audio en lotes; la reducción del decoder a 4 capas reduce el coste respecto a large-v3, lo que lo hace adecuado para plataformas de vídeo y podcasts.
- **Transcripción en producción con baja latencia**: para aplicaciones de dictado, reuniones o llamadas en tiempo real, el modelo turbo transcribe más rápido que large-v3 con una calidad muy cercana, lo que permite integrarlo en servidores de ASR con requisitos de latencia razonables.
- **Traducción de voz a inglés**: útil para enriquecer repositorios de audio en otros idiomas (por ejemplo, turco o español) convirtiendo directamente a texto en inglés para buscadores o sistemas de análisis.
- **Generación de subtítulos accesibles (SRT/VTT)**: combinando el modelo con código que agrupe segmentos y calcule marcas de tiempo, se pueden generar ficheros de subtítulos para contenido audiovisual.
- **Análisis de llamadas y atención al cliente**: transcripción masiva de grabaciones para minería de temas, detección de incidencias o auditoría de calidad, soportando mezcla de idiomas.
- **Búsqueda y indexación de archivos de audio**: convertir grabaciones de archivo histórico o entrevistas a texto indexable en motores de búsqueda o sistemas RAG.
- **Accesibilidad en tiempo real en dispositivos**: en entornos con GPU de gama media o incluso CPU potente, la variante turbo permite transcripciones más ágiles que large-v3 dentro de aplicaciones de asistencia para personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo es más rápido que large-v3 a costa de una degradación menor de calidad, pero no proporciona cifras numéricas de WER, MMLU ni similares en la información analizada.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors en `float16`, el modelo ocupa aproximadamente 1,6 GB, por lo que se puede cargar con alrededor de 2-4 GB de VRAM incluyendo activaciones y buffers de procesamiento; en `float32` se requiere aproximadamente el doble.
- GPU recomendadas: NVIDIA A100, H100 o L40S para servicios de alta concurrencia; RTX 4090, RTX 3090 o A10G para despliegue de un solo nodo con baja latencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070 y superiores), y también en CPU con tiempo de inferencia mayor.
- Opciones de despliegue: pipeline de `transformers` con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, `torch_dtype=torch.float16` en GPU, `use_safetensors=True`; `low_cpu_mem_usage=True` para reducir la memoria de carga. No se detallan en la información disponible configuraciones concretas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica cualitativamente que es más rápido que large-v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Whisper large-v3-turbo (turkishai / openai) | ~809 M | Segmentos de 30 s con procesamiento por chunks | MIT | Hugging Face (`turkishai/whisper-large-v3-turbo`, `openai/whisper-large-v3-turbo`) |
| Whisper large-v3 | ~1.550 M (decoder de 32 capas) | Segmentos de 30 s con procesamiento por chunks | MIT | Hugging Face (`openai/whisper-large-v3`) |
| Whisper large-v2 | ~1.550 M | Segmentos de 30 s | MIT | Hugging Face (`openai/whisper-large-v2`) |

El modelo turbo reduce a la mitad aproximadamente los parámetros respecto a large-v3 y acelera la inferencia; la licencia MIT es la misma en toda la familia Whisper, por lo que la elección entre turbo y large-v3 es principalmente una cuestión de equilibrio entre velocidad y calidad de transcripción. No se dispone en la información proporcionada de comparativas cuantitativas con modelos externos a la familia Whisper.

## Limitaciones y advertencias

- La reducción del decoder a 4 capas implica una degradación menor de calidad frente a large-v3, más apreciable en audios ruidosos, acentos fuertes o idiomas con pocos datos.
- El modelo puede alucinar texto en segmentos sin voz o en silencios largos; es recomendable aplicar detección de voz (VAD) antes de la transcripción.
- El sesgo y las características del dataset de entrenamiento pueden afectar al rendimiento en dominios muy específicos (jerga técnica, nombres propios, audio muy deteriorado).
- Aunque soporta alrededor de 100 idiomas, la calidad es desigual y puede ser notablemente inferior en idiomas con poca representación (por ejemplo, lenguas minoritarias o dialectos).
- El modelo original está entrenado en modo weakly supervised; puede presentar errores en fronteras de segmento y perder repeticiones o palabras cuando el contexto es ambiguo, aspecto que la propia model card invita a comprobar experimentalmente con repeticiones.
- Se desconoce el uso comercial de esta réplica concreta más allá de la licencia MIT declarada; conviene remitirse al repositorio original de OpenAI para atender a las condiciones y a las notas de atribución.
- La model card advierte de que parte del contenido fue escrito por el equipo de Hugging Face y parcialmente copiado de la model card original; la información técnica específica de la variante turbo en esta réplica es limitada.
- Es importante verificar la procedencia de los pesos y la versión exacta (commit) para evaluaciones reproducibles; la copia enlaza al commit `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/whisper-large-v3-turbo
- Modelo base (Whisper large-v3): https://huggingface.co/openai/whisper-large-v3
- Modelo original Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Commit de referencia de los pesos: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Artículo de Whisper: https://huggingface.co/papers/2212.04356
- Disusión sobre la variante turbo: https://github.com/openai/whisper/discussions/2363
- Licencia MIT: https://opensource.org/license/mit
- Dataset de experimentación con audio en turco: https://huggingface.co/datasets/ymoslem/MediaSpeech
- Tarjeta divulgativa de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/whisper-large-v3-turbo.html
- Blog sobre datos de voz en turco: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Catálogo de modelos Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
