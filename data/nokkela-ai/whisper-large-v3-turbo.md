# nokkela-ai/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz, publicado originalmente por OpenAI y redistribuido en este repositorio por nokkela-ai como una copia independiente (fork) del checkpoint oficial `openai/whisper-large-v3-turbo`. El modelo parte de Whisper large-v3, al que se le han podado las capas del decodificador de 32 a 4, lo que reduce drasticamente el coste de inferencia a cambio de una degradacion menor de calidad. Esta pensado para transcripcion multilingue de audio de duracion arbitraria con marcas de tiempo a nivel de frase y de palabra.

La relevancia de esta variante radica en su relacion calidad/latencia: mantiene el codificador completo de large-v3 (y por tanto su robustez en zero-shot sobre dominios y acentos diversos) mientras recorta el decodificador, lo que lo hace viable en GPUs de consumo y en pipelines de transcripcion de alto volumen. El repositorio es una copia sin cambios de pesos respecto al original, con licencia MIT.

Con 808,9 millones de parametros y un peso de repositorio de 1,6 GB, se distribuye en formato safetensors y es compatible con la libreria transformers. Cubre mas de 90 idiomas, incluidos el castellano, el catalan, el gallego y el euskera, y admite tanto transcripcion como traduccion al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador podado a 4 capas |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento; audio de duracion arbitraria mediante chunking |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones de la comunidad no listadas) |
| Idiomas soportados | mas de 90, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder con atencion estandar. El codificador procesa espectrogramas Mel de 30 segundos y el decodificador genera tokens de texto condicionados por el audio y por tokens especiales de tarea e idioma. En large-v3-turbo el codificador conserva la configuracion de large-v3, mientras que el decodificador se reduce de 32 a 4 capas, lo que rebaja el coste computacional de la generacion autoregresiva, que es el cuello de botella en ASR.

El entrenamiento original de Whisper se realizo sobre mas de 5 millones de horas de audio etiquetado, con una supervision debil a gran escala que le confiere una fuerte capacidad de generalizacion zero-shot. La informacion proporcionada no detalla el proceso de poda ni si hubo una fase adicional de ajuste fino tras el pruning, ni tampoco datos sobre RLHF o DPO, que no aplican de forma directa a un modelo ASR. Entre las heuristicas de decodificacion destacables que soporta la implementacion en transformers figuran el fallback por temperatura, el condicionamiento sobre tokens previos, el umbral de ratio de compresion y el umbral de no-habla.

## Capacidades

- Transcripcion automatica del habla en mas de 90 idiomas, con deteccion automatica del idioma de origen.
- Traduccion de voz a texto en ingles mediante la tarea `translate`.
- Generacion de marcas de tiempo a nivel de frase y a nivel de palabra.
- Procesamiento de audio de duracion arbitraria mediante segmentacion interna del pipeline.
- Decodificacion por lotes para transcribir varios archivos en paralelo.
- Heuristicas de decodificacion configurables: temperatura escalonada, umbral de log-probabilidad, umbral de no-habla y ratio de compresion.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente de voz a texto.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el pipeline acepta audio de duracion arbitraria y devuelve marcas de tiempo por frase, lo que permite generar actas alineadas con el audio y segmentar por intervencion.
- Subtitulado automatico de video: la salida con timestamps a nivel de palabra facilita la generacion de subtitulos SRT/VTT sincronizados en castellano y otros idiomas.
- Atencion al cliente y centros de contacto: transcripcion por lotes de grabaciones con `batch_size` para analitica de calidad, deteccion de temas y cumplimiento, aprovechando la velocidad del decodificador reducido.
- Traduccion de contenido audiovisual al ingles: la tarea `translate` convierte directamente audio en texto ingles, util para catalogos multilingues.
- Accesibilidad y dictado: integracion en aplicaciones de voz a texto en tiempo casi real sobre GPU de consumo gracias a los 808 millones de parametros.
- Archivado y busqueda de audio: transcripcion masiva de podcasts o archivos de radio con marcas de tiempo para indexacion y busqueda full-text.
- Investigacion en ASR: modelo de referencia ligero para experimentos de ajuste fino y evaluacion zero-shot en dominios y acentos diversos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la reduccion del decodificador de 32 a 4 capas produce una degradacion de calidad menor a cambio de una velocidad notablemente superior, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: en fp16 los pesos ocupan aproximadamente 1,6 GB, por lo que la inferencia cabe holgadamente en 4-6 GB de VRAM incluyendo buffers de activacion y audio.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; A100, H100 y L4 para despliegues de alto throughput; RTX 4090, RTX 3090 y RTX 4060 Ti para uso individual.
- Cabe en GPU de consumo: si, incluidas gamas medias con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con `pipeline` y `AutoModelForSpeechSeq2Seq`, aceleracion con `accelerate`, y despliegue como endpoint compatible con la infraestructura de Hugging Face (el repositorio esta marcado como `endpoints_compatible`). Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas para este modelo en la informacion disponible.
- Latencia y throughput: no se han publicado cifras concretas; la model card solo afirma que es "mucho mas rapido" que large-v3 gracias al decodificador de 4 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo (este fork) | 808,9 M | 30 s por segmento, audio arbitrario | mas de 90 | MIT | Hugging Face, transformers |
| openai/whisper-large-v3 | aproximadamente 1,55 mil millones | 30 s por segmento, audio arbitrario | mas de 90 | MIT | Hugging Face, transformers |
| openai/whisper-large-v2 | aproximadamente 1,55 mil millones | 30 s por segmento, audio arbitrario | mas de 90 | MIT | Hugging Face, transformers |

Frente a large-v3, este modelo reduce parametros y coste de decodificacion a cambio de una calidad ligeramente inferior; frente a large-v2, la poda del decodificador y las mejoras de large-v3 lo hacen mas rapido y, en general, mas preciso en zero-shot. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad respecto a large-v3 por la reduccion del decodificador de 32 a 4 capas, especialmente en audio ruidoso o con solapamiento de hablantes.
- Riesgo de alucinacion en segmentos sin habla o con musica; conviene ajustar `no_speech_threshold` y `logprob_threshold`.
- Ventana de 30 segundos por segmento: audios largos dependen del chunking del pipeline y pueden perder coherencia en los cortes.
- Rendimiento desigual entre idiomas; los idiomas con menos datos de entrenamiento presentan mayor tasa de error.
- Es una copia independiente (fork) sin cambios de pesos, pero el mantenimiento y las actualizaciones dependen de nokkela-ai, no de OpenAI.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo original de OpenAI.
- No apto para tareas de razonamiento, codigo o agentes; su unica funcion es voz a texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nokkela-ai/whisper-large-v3-turbo
- Modelo original: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper: https://huggingface.co/papers/2212.04356
- Discusion sobre la poda del decodificador: https://github.com/openai/whisper/discussions/2363
