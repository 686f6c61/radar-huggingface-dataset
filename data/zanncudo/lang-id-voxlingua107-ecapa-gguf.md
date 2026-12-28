# ZannCudo/lang-id-voxlingua107-ecapa-gguf

## Resumen
`lang-id-voxlingua107-ecapa-gguf` es una conversion a formato GGUF del modelo `speechbrain/lang-id-voxlingua107-ecapa`, un clasificador de idioma hablado basado en la arquitectura ECAPA-TDNN originalmente disenada para reconocimiento de hablante. El modelo identifica el idioma de una locucion entre 107 lenguas distintas, devolviendo una lista de etiquetas de idioma ordenadas por probabilidad. No es un modelo de transcripcion: no genera texto, solo diagnostica la lengua hablada.

El problema que resuelve es el enrutamiento y filtrado de audio multilingue previo a etapas de transcripcion o traduccion. Con 21.244.679 parametros totales y un tamaño de repositorio de 0.2 GB, es un modelo ligero que cabe en CPU y en GPU de consumo. La conversion esta mantenida por ZannCudo para su uso con `transcribe.cpp`, una libreria de inferencia de audio en C/C++.

La relevancia actual radica en que permite ejecutar identificacion de idioma de forma local y sin dependencias de Python, con cuantizaciones de 27 MB (Q8_0), 45 MB (F16) y 85 MB (F32), lo que facilita su integracion en pipelines embebidos, aplicaciones de escritorio y despliegues en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (SpeechBrain) |
| Parametros totales | 21.244.679 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; puntua hasta los primeros 30 s de audio |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | 107 lenguas (ab, af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, ceb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, gl, gn, gu, gv, ha, haw, hi, hr, ht, hu, hy, ia, id, is, it, iw, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sco, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, war, yi, yo, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento
El modelo emplea ECAPA-TDNN, una variante de red neuronal convolucional con atencion sobre caracteristicas temporales que SpeechBrain habia usado previamente para reconocimiento de hablante. Para esta tarea de identificacion de idioma se añaden capas ocultas totalmente conectadas adicionales tras la capa de embedding y se entrena con perdida de entropia cruzada, lo que segun la model card original mejora la calidad de los embeddings de locucion para tareas posteriores.

El entrenamiento se realizo sobre el dataset VoxLingua107, con grabaciones muestreadas a 16 kHz en un solo canal. La model card original indica que el codigo de SpeechBrain normaliza automaticamente el audio (remuestreo y seleccion mono) al invocar `classify_file`. En esta conversion GGUF la entrada debe ser directamente WAV mono a 16 kHz; la conversion previa puede hacerse con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Identificacion de idioma hablado sobre 107 lenguas, devolviendo etiquetas ordenadas por probabilidad.
- Restriccion opcional del conjunto de candidatos mediante `--allow` (por ejemplo, `--allow en,de,fr`).
- Puntuacion de hasta los primeros 30 s de un clip de audio.
- Salida con indice de etiqueta y probabilidad (por ejemplo, `language: de index=18 p=0.999998`).
- Integracion mediante API C (`include/transcribe/langid.h`, rol LANGID).
- No soporta streaming (`streaming: false`), no soporta traduccion (`translate: false`), no realiza deteccion de idioma por texto (`lang_detect: false`) y no produce timestamps (`timestamps: none`).
- No es un modelo de transcripcion: no genera texto transcrito.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-paso.

## Casos de uso
- Enrutamiento previo a transcripcion: dado un audio entrante, identificar el idioma antes de seleccionar el modelo de ASR adecuado, evitando cargar modelos innecesarios en el pipeline.
- Filtrado de contenido por idioma: en un sistema de atencion al cliente, descartar o derivar llamadas segun la lengua detectada usando `--allow` para restringir a los idiomas soportados por el equipo.
- Analisis de corpus multilingues: clasificar automaticamente miles de grabaciones de un archivo para segmentar el dataset por lengua antes de procesos de anotacion o entrenamiento.
- Aplicaciones de escritorio y embebidas: al pesar 27 MB en Q8_0 y ejecutarse en CPU con transcribe.cpp, es viable integrarlo en herramientas locales sin Python ni GPU.
- Verificacion de calidad en pipelines de datos: detectar audios mal etiquetados o con idioma inesperado comparando la etiqueta declarada con la prediccion del modelo.
- Moderacion y cumplimiento: comprobar que un audio cumple la politica de idiomas permitidos en un servicio antes de su publicacion o procesamiento posterior.
- Preprocesado en sistemas de subtitulado: decidir si un video requiere traduccion o solo transcripcion en funcion del idioma detectado en la pista de audio.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| Top-1 accuracy (FLEURS multilingue) | 85.23% | 85.17% | 86.30% |
| Tamaño del fichero | 85 MB | 45 MB | 27 MB |

La exactitud top-1 se midio sobre FLEURS multilingue (3.000 locuciones) en CPU, con una media sobre 15 lenguas de FLEURS, evaluando los primeros 5 s de cada clip sin recorte de silencios. Los datos de rendimiento (RTF) declarados en los metadatos de transcribe.cpp son:

| Plataforma | CPU | Aceleracion |
|---|---:|---|
| Apple M4 Max | 122,91 | Metal: 1319,2 |
| Ryzen 4750U | 42,16 | Vulkan: 101,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de texto ni de generacion.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente nula; el modelo mas grande (F32) ocupa 85 MB y Q8_0 solo 27 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Con aceleracion, los datos disponibles cubren Apple M4 Max con Metal y Ryzen 4750U con Vulkan.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en CPU de gama baja.
- Opciones de despliegue: `transcribe.cpp` (CLI `transcribe-cli` y API C con rol LANGID). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: los RTF indicados (122,91 en CPU M4 Max, 1319,2 con Metal; 42,16 en CPU Ryzen 4750U, 101,7 con Vulkan) reflejan el rendimiento relativo al tiempo real de audio procesado.
- Entrada obligatoria: WAV mono a 16 kHz; conversion previa con `ffmpeg`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ZannCudo/lang-id-voxlingua107-ecapa-gguf` (este) | 21,24 M | hasta 30 s | 107 | Apache-2.0 | GGUF para transcribe.cpp |
| `speechbrain/lang-id-voxlingua107-ecapa` (base) | 21,24 M | hasta 30 s | 107 | Apache-2.0 | PyTorch / SpeechBrain |
| Otros clasificadores de idioma hablado | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base de SpeechBrain, del que esta conversion hereda arquitectura, pesos y licencia; la diferencia esta en el formato (GGUF frente a checkpoint PyTorch) y en el runtime (transcribe.cpp frente a SpeechBrain). No se dispone en la informacion proporcionada de otros modelos comparables con datos verificables.

## Limitaciones y advertencias
- No es un modelo de transcripcion: no produce texto, solo etiquetas de idioma con probabilidad.
- No soporta streaming; el audio debe entregarse completo (hasta 30 s puntuados).
- No realiza deteccion de idioma sobre texto ni traduccion.
- La precision top-1 sobre FLEURS multilingue es del orden del 85-86%, por lo que existe un porcentaje no trivial de clasificaciones erroneas, especialmente en lenguas poco representadas o clips cortos.
- La evaluacion se realizo sobre los primeros 5 s sin recorte de silencios; clips con silencios iniciales o ruido pueden degradar la prediccion.
- Requiere audio WAV mono a 16 kHz; otras frecuencias o canales deben convertirse antes.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el dataset VoxLingua107 condiciona la cobertura y el equilibrio entre las 107 lenguas.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos; el repositorio incluye `LICENSE` y `NOTICE` con la trazabilidad de la derivacion.
- Caveat de produccion: al ser una conversion de terceros (ZannCudo) sobre el modelo de SpeechBrain, conviene validar la concordancia numerica con la referencia antes de desplegar en sistemas criticos; la model card indica que se valido contra SpeechBrain en el commit `aa4d0f47` de transcribe.cpp.

## Enlaces
- Hugging Face (esta conversion): https://huggingface.co/ZannCudo/lang-id-voxlingua107-ecapa-gguf
- Modelo base en Hugging Face: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/lang-id-voxlingua107-ecapa.md
- Dataset VoxLingua107: https://cs.taltech.ee/staff/tanel.alumae/data/voxlingua107/
- Paper de referencia (arXiv 2106.04624): https://arxiv.org/abs/2106.04624
- Commit upstream fijado: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa/commit/0253049
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/aa4d0f47
