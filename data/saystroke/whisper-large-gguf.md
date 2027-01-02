# Saystroke/whisper-large-gguf

## Resumen

Whisper Large v1 en formato GGUF es una redistribución cuantizada a Q8_0 de `openai/whisper-large`, empaquetada por Saystroke para su uso con el runtime `transcribe.cpp` y su aplicación de transcripción local. El modelo resuelve reconocimiento automático del habla (ASR) y traducción de audio a texto en 99 códigos de idioma, con detección automática de idioma y marcas de tiempo, ejecutándose íntegramente en el equipo del usuario sin depender de servicios en la nube.

La arquitectura es la del Whisper Large original de OpenAI, un transformer encoder-decoder de tipo seq2seq con unos 1.500 millones de parámetros (1.543.321.440 según los metadatos del Hub). El repositorio ocupa 1,7 GB y contiene un único archivo `whisper-large-Q8_0.gguf` de 1,67 GB. La relevancia práctica reside en que permite inferencia local de un modelo ASR de gama alta en hardware de consumo, con una tasa de error de palabra del 2,74 % en LibriSpeech test-clean según mediciones upstream citadas por el autor, y con licencia Apache 2.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) de Whisper |
| Parámetros totales | 1.543.321.440 (aproximadamente 1,5B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s inherente a Whisper; el repositorio no publica el dato) |
| Tipos de cuantización | Q8_0 (única incluida en el repositorio) |
| Idiomas soportados | 99 códigos: af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `whisper-large-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base `openai/whisper-large` es un transformer encoder-decoder entrenado por OpenAI para transcripción y traducción de voz. La entrada de audio se convierte en espectrograma log-Mel y se procesa por el encoder, mientras que el decoder genera texto token a token de forma autorregresiva. No hay información en la documentación disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO.

Este repositorio concreto no aporta entrenamiento adicional: es una conversión a GGUF realizada por handy-computer y redistribuida sin cambios por Saystroke, cuantizada a Q8_0. No se documentan innovaciones técnicas adicionales ni técnicas de decodificación especulativa; el valor diferencial es exclusivamente el empaquetado en GGUF para `transcribe.cpp` y la integración en la app Saystroke.

## Capacidades

- Transcripción de voz a texto en 99 idiomas (pipeline `automatic-speech-recognition`).
- Detección automática del idioma del audio.
- Traducción de audio a texto (incluida la tarea de traducción de Whisper).
- Generación de marcas de tiempo (timestamps).
- Ejecución local en el equipo del usuario, sin envío de audio a servidores externos.
- Integración en la aplicación Saystroke: descarga desde el catálogo de modelos y transcripción al detener la grabación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo específico de ASR.

## Casos de uso

- Transcripción local de reuniones y entrevistas: el modelo procesa el audio grabado y devuelve texto con marcas de tiempo, manteniendo los datos en el equipo, algo relevante para contenido confidencial o sujeto a protección de datos.
- Subtitulado y accesibilidad: las marcas de tiempo permiten generar subtítulos sincronizados para vídeos y material formativo en cualquiera de los 99 idiomas soportados.
- Dictado por voz en aplicaciones de escritorio: la integración con la app Saystroke convierte grabaciones en transcripciones sin infraestructura en la nube.
- Traducción de contenido audiovisual: la capacidad de traducción del modelo base permite generar transcripciones traducidas de audio en idiomas distintos al original.
- Archivado y indexación de grabaciones: transcripciones con timestamps de archivos de audio extensos para posterior búsqueda y catalogación documental.
- Transcripción para entornos sin conectividad: al ejecutarse localmente con `transcribe.cpp`, es viable en equipos aislados o en redes con restricciones de salida.

## Benchmarks y rendimiento

| Evaluación | Tasa de error de palabra |
|---|---:|
| LibriSpeech test-clean | 2,74 % |

Las cifras proceden de mediciones upstream de la cuantización citadas por Saystroke; el autor indica explícitamente que no las ha reproducido de forma independiente. No hay más resultados publicados en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q8_0 ocupa 1,67 GB; hay que reservar memoria adicional para el motor y los búferes de audio, por lo que se recomienda disponer de al menos 2-3 GB de memoria libre.
- Cabe en GPUs de consumo: sí, dado el tamaño de 1,67 GB es viable en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y también en inferencia sobre CPU.
- GPUs de gama alta (A100, H100): no son necesarias para este tamaño de modelo; aportarían sobre todo mayor throughput en procesamiento por lotes.
- Despliegue: runtime `transcribe.cpp` (según la documentación del repositorio) y la aplicación Saystroke. No se documenta compatibilidad con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-large-gguf | 1,5B | no disponible | WER 2,74 % en LibriSpeech test-clean (medición upstream) | Apache 2.0 | Hugging Face, GGUF Q8_0 |
| openai/whisper-large | 1,5B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face (formato original) |
| handy-computer/whisper-large-gguf | 1,5B | no disponible | WER 2,74 % en LibriSpeech test-clean | Apache 2.0 | Hugging Face (conversión GGUF de origen) |

El repositorio de Saystroke es, de hecho, una redistribución de la conversión de handy-computer, por lo que coincide con ella en pesos y resultados; la diferencia está en el empaquetado para la app Saystroke.

## Limitaciones y advertencias

- Los sesgos del modelo base Whisper Large no se documentan en la información disponible.
- Riesgo de alucinación en transcripción: Whisper pueden generar texto plausible en segmentos con silencio, ruido o audio poco claro; conviene validar en producción.
- La cuantización Q8_0 puede introducir ligeras diferencias frente a los pesos originales en float; solo hay medición upstream en inglés (LibriSpeech).
- La tasa de error del 2,74 % corresponde a LibriSpeech test-clean (inglés); en otros idiomas y condiciones de audio el error será previsiblemente mayor, pero no hay datos publicados.
- Licencia Apache 2.0 heredada, independiente de la licencia MIT de la app Saystroke; es preciso aplicar la licencia del modelo al redistribuir o usar el archivo.
- El repositorio no publica guía de integración para runtimes distintos de `transcribe.cpp` ni información sobre el formato exacto de tokens o metadatos GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/whisper-large-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/whisper-large-gguf/resolve/main/whisper-large-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-large-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/whisper-large-gguf/blob/main/NOTICE
- Catálogo de modelos de speech de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Modelo base: https://huggingface.co/openai/whisper-large
- Conversión GGUF de origen: https://huggingface.co/handy-computer/whisper-large-gguf/blob/1b99acc257d1a605153c9e4d818a065569a3fdcd/README.md
- SHA-256 del archivo Q8_0: `0b9c63f73c68327d6ba2386e40c4a4dc46a9e7114a78c93a464b48b72c001547`
