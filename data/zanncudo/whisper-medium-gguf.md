# ZannCudo/whisper-medium-gguf

## Resumen

`ZannCudo/whisper-medium-gguf` es una conversión a formato GGUF del modelo `openai/whisper-medium` de OpenAI, preparada para su uso con el motor de inferencia `transcribe.cpp`. El modelo original es un transformer encoder-decoder especializado en reconocimiento automático del habla (ASR), con 763.874.400 parámetros de pesos completos y ventanas de audio de 30 segundos con decodificación por fragmentos para audio largo.

La conversión mantiene la licencia Apache 2.0 del modelo base y añade metadatos específicos de `transcribe.cpp` (schema_version 2) con tasas de error por palabra (WER) y por carácter (CER) medidas sobre FLEURS para más de 90 idiomas, además de resultados sobre LibriSpeech test-clean para seis cuantizaciones distintas (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M). Su relevancia práctica radica en que permite ejecutar un modelo ASR multilingüe de tamaño medio en CPU y GPU de consumo con cuantizaciones de entre 504 MB y 3,06 GB, manteniendo un WER de 2,59 % a 2,64 % en inglés limpio, ligeramente mejor que el 2,90 % autoinformado por OpenAI para el modelo original.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 28 de diciembre de 2026. El modelo está validado frente a la referencia de `transformers` en el commit `0a26478` de `transcribe.cpp` (13 de septiembre de 2026) y portado desde el commit `abdf7c3` de `openai/whisper-medium` (fijado el 25 de abril de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 763.874.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos con decodificacion por fragmentos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

Tamaños de los ficheros GGUF por cuantización:

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---|---|
| F32 | 3,06 GB | 2,64 % |
| F16 | 1,54 GB | 2,63 % |
| Q8_0 | 832 MB | 2,64 % |
| Q6_K | 648 MB | 2,59 % |
| Q5_K_M | 583 MB | 2,62 % |
| Q4_K_M | 504 MB | 2,59 % |

## Arquitectura y entrenamiento

El modelo base es `openai/whisper-medium`, un transformer encoder-decoder de la familia Whisper de OpenAI. Procesa audio en ventanas de 30 segundos y utiliza decodificación por fragmentos (chunked long-form decoding) para transcripciones más largas que esa ventana. El modelo es multilingüe, con soporte de detección de idioma, transcripción y traducción de voz a texto en inglés.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la conversión se realizó desde el commit `abdf7c3` de `openai/whisper-medium` y se validó frente a la implementación de referencia en `transformers` usando el commit `0a26478` de `transcribe.cpp`. Como innovación técnica destacable de esta conversión, los metadatos incluyen el campo `schema_version: 2` con métricas por idioma y por cuantización, lo que permite seleccionar la cuantización adecuada según el idioma objetivo.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con WER medido por idioma sobre FLEURS.
- Detección automática de idioma (`lang_detect: true`).
- Traducción de voz a texto en inglés desde cualquier idioma soportado (`translate: true`).
- Marcas de tiempo a nivel de segmento (`timestamps: segment`).
- Decodificación por fragmentos para audio de más de 30 segundos.
- No soporta streaming (`streaming: false`).
- No se mencionan capacidades de tool calling, agentes, visión ni audio bidireccional; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas largas: el modelo procesa audio en ventanas de 30 segundos con decodificación por fragmentos, lo que permite transcribir grabaciones de varias horas con marcas de tiempo por segmento.
- Subtitulado automático multilingüe: con soporte de 99 idiomas y marcas de tiempo por segmento, puede generar subtítulos para vídeo en el idioma detectado automáticamente.
- Atención al cliente con análisis de llamadas: transcribir grabaciones de llamadas en castellano (WER 3,8 % en FLEURS según los metadatos) para alimentar sistemas de análisis de calidad y detección de temas.
- Traducción de audio a inglés: la capacidad `translate: true` permite convertir entrevistas, conferencias o notas de voz en cualquiera de los idiomas soportados a texto en inglés.
- Procesamiento en dispositivos con recursos limitados: la cuantización Q4_K_M ocupa 504 MB y puede ejecutarse en CPU, lo que habilita transcripción local en portátiles o servidores sin GPU dedicada.
- Pipelines de accesibilidad: transcripción de contenido de audio a texto para personas con discapacidad auditiva, con detección de idioma automática para contenido multilingüe.
- Extracción de datos de grabaciones de campo: transcripción de entrevistas o notas de voz en idiomas con menor representación (por ejemplo, catalán con WER 8,02 % o gallego con 22,24 % en FLEURS) para su posterior análisis.

## Benchmarks y rendimiento

Resultados de WER sobre LibriSpeech test-clean (2.620 enunciados, batch size 1, sin marcas de tiempo):

| Cuantizacion | WER LibriSpeech test-clean |
|---|---|
| F32 | 2,64 % |
| F16 | 2,63 % |
| Q8_0 | 2,64 % |
| Q6_K | 2,59 % |
| Q5_K_M | 2,62 % |
| Q4_K_M | 2,59 % |

El número autoinformado por OpenAI para el mismo split es 2,90 %.

Resultados de WER sobre FLEURS (cuantización Q8_0) para una selección de idiomas:

| Idioma | WER FLEURS (Q8_0) |
|---|---|
| Español | 3,80 % |
| Inglés | 4,64 % |
| Italiano | 4,17 % |
| Alemán | 6,23 % |
| Francés | 8,07 % |
| Catalán | 8,02 % |
| Portugués | 5,07 % |
| Ruso | 7,30 % |
| Polaco | 8,59 % |
| Neerlandés | 10,40 % |
| Turco | 9,35 % |
| Vietnamita | 13,74 % |
| Árabe | 21,90 % |
| Hindi | 26,09 % |
| Coreano (CER) | 5,46 % |
| Japonés (CER) | 7,35 % |
| Chino (CER) | 13,13 % |
| Tailandés (CER) | 16,08 % |

Idiomas con WER superior al 100 % en FLEURS (Q8_0): am (116,27 %), as (101,63 %), bn (102,52 %), gu (104,11 %), ka (128,01 %), kn (87,30 %), ml (101,00 %), mn (110,55 %), pa (103,19 %), ps (105,77 %), sd (132,27 %), sn (134,28 %), so (102,63 %), te (102,69 %), uz (115,02 %), yo (109,00 %). CER superior al 100 %: km (108,92 %), lo (101,16 %), my (117,51 %).

Rendimiento en tiempo real (RTF, factor de tiempo real):

| Plataforma | CPU | Acelerador |
|---|---|---|
| M4 Max | 7,25 | Metal: 33,33 |
| Ryzen 4750U | 1,92 | Vulkan: 4,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 504 MB (Q4_K_M) y 3,06 GB (F32) de pesos; el consumo adicional de memoria depende del búfer de audio y del motor de inferencia.
- GPU recomendadas: no se especifican modelos concretos de GPU en la información disponible; los metadatos reportan mediciones en Metal (Apple M4 Max) y Vulkan (Ryzen 4750U).
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M (504 MB) a Q8_0 (832 MB) es viable en GPUs de consumo con 4 GB o más de VRAM; F32 (3,06 GB) requiere al menos 4 GB.
- Opciones de despliegue: `transcribe.cpp` (librería nativa del repositorio), con soporte de CPU, Metal y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 7,25 en CPU y 33,33 en Metal sobre M4 Max; RTF de 1,92 en CPU y 4,08 en Vulkan sobre Ryzen 4750U. Un RTF superior a 1 indica procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-gguf (esta ficha) | 763.874.400 | Ventanas de 30 s con fragmentacion | 2,59 % - 2,64 % (segun cuantizacion) | Apache 2.0 | Hugging Face (ZannCudo y handy-computer) |
| openai/whisper-medium (original) | 763.874.400 | Ventanas de 30 s con fragmentacion | 2,90 % (autoinformado) | Apache 2.0 | Hugging Face |
| whisper-small | no disponible | Ventanas de 30 s | no disponible | Apache 2.0 | Hugging Face |
| whisper-large-v3 | no disponible | Ventanas de 30 s | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de los modelos comparables distintos del valor autoinformado de OpenAI para `whisper-medium`.

## Limitaciones y advertencias

- Riesgo de alucinación en idiomas con WER muy alto: en FLEURS, más de 15 idiomas superan el 100 % de WER con Q8_0 (por ejemplo, am, ka, sd, sn, uz, yo), lo que indica que la transcripción en esos idiomas es inutilizable en producción.
- Idiomas con CER superior al 100 % (km, lo, my) presentan el mismo problema en sistemas de escritura no latinos.
- El modelo no soporta streaming (`streaming: false`), por lo que no es adecuado para transcripción en tiempo real de flujos de audio continuos.
- Las marcas de tiempo son a nivel de segmento, no a nivel de palabra, lo que limita la precisión en aplicaciones de subtitulado fino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de OpenAI y la conversión es de terceros (ZannCudo y handy-computer); conviene verificar la procedencia y el mantenimiento del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- Los resultados de WER en LibriSpeech test-clean se midieron con batch size 1 y sin marcas de tiempo; el rendimiento puede variar con otras configuraciones.
- No se dispone de información sobre sesgos específicos del modelo en la documentación proporcionada.

## Enlaces

- Hugging Face (ZannCudo): https://huggingface.co/ZannCudo/whisper-medium-gguf
- Hugging Face (handy-computer, origen de los ficheros GGUF): https://huggingface.co/handy-computer/whisper-medium-gguf
- Modelo base: https://huggingface.co/openai/whisper-medium
- Commit del modelo base: https://huggingface.co/openai/whisper-medium/commit/abdf7c3
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
