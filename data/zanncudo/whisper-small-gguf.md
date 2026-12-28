# ZannCudo/whisper-small-gguf

## Resumen

`ZannCudo/whisper-small-gguf` es una conversión a formato GGUF del modelo `openai/whisper-small` para su uso con el runtime [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp). Whisper es un sistema de reconocimiento automático del habla (ASR) de OpenAI, publicado en el artículo arXiv:2212.04356, que resuelve transcripción multilingüe, detección de idioma y traducción de voz a inglés.

La conversión mantiene la arquitectura original encoder-decoder transformer de Whisper small, con aproximadamente 241,75 millones de parámetros de pesos, y la adapta al formato GGUF para ejecución local en CPU y GPU a través de transcribe.cpp. El interés principal de esta ficha radica en que permite desplegar Whisper small en hardware modesto (incluso portátil o Raspberry Pi) con cuantizaciones desde F32 hasta Q4_K_M.

La conversión está portada del commit upstream `973afd2` de `openai/whisper-small` (fijado el 2026-04-25) y validada contra la referencia de transformers en el commit `0a26478` de transcribe.cpp (2026-09-13). El modelo conserva la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper small) |
| Parametros totales | 241.751.392 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos con decodificacion de audio largo por chunks |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 97 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

Whisper small es un transformer encoder-decoder entrenado por OpenAI para tareas de ASR multilingüe, detección de idioma y traducción de voz a inglés. El modelo consume espectrogramas Mel de audio en ventanas de 30 segundos y produce secuencias de tokens de texto. Para audio de mayor duración, transcribe.cpp aplica decodificación por chunks (long-form decoding) con segmentación temporal.

Los datos de entrenamiento originales pertenecen a OpenAI (680.000 horas de audio etiquetado, según el artículo arXiv:2212.04356); esta ficha no dispone de los detalles específicos del dataset empleado en whisper-small. El modelo soporta detección automática de idioma (`lang_detect: true`), traducción a inglés (`translate: true`) y timestamps a nivel de segmento (`timestamps: segment`, sin soporte de streaming: `streaming: false`).

La conversión a GGUF ha sido validada frente a la implementación de referencia de transformers en el commit `0a26478` de transcribe.cpp (2026-09-13). La tabla de descargas del autor reporta únicamente el tamaño de cada cuantización y el WER en LibriSpeech test-clean, sin detalles adicionales sobre el proceso de cuantización.

## Capacidades

- Transcripción de voz a texto en 97 idiomas.
- Detección automática del idioma del audio (`lang_detect: true`).
- Traducción de voz a inglés desde cualquier idioma soportado (`translate: true`).
- Timestamps a nivel de segmento.
- Decodificación de audio largo más allá de la ventana de 30 segundos mediante chunks.
- Ejecución en CPU y GPU (backend CPU, Metal y Vulkan, según las métricas del autor).
- No soporta streaming en tiempo real (`streaming: false`).
- No dispone de capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- **Transcripción de reuniones y entrevistas**: el modelo procesa audio de larga duración mediante chunking y devuelve transcripciones con marcas de tiempo por segmento, útil para actas automáticas. Su tamaño reducido (172–270 MB en cuantizaciones bajas) permite ejecutarlo en un portátil sin GPU.
- **Subtitulado multilingüe**: dado su soporte de 97 idiomas y timestamps por segmento, se puede emplear en pipelines de generación de subtítulos para vídeo y material educativo, con detección automática de idioma.
- **Traducción de voz a inglés**: la opción `translate: true` permite integrar el modelo en aplicaciones de transcripción que traducen directamente audio en otros idiomas a texto en inglés, sin un pipeline de traducción posterior.
- **Transcripción local en dispositivos con recursos limitados**: cuantizaciones Q4_K_M (172 MB) y Q8_0 (270 MB) caben en Raspberry Pi, portátiles o sistemas sin GPU dedicada, con RTF medido por el autor de 20,63 en CPU en un M4 Max.
- **Procesado en servidores sin acelerador dedicado**: las métricas de RTF (5,86 en CPU y 11,7 en Vulkan sobre Ryzen 4750U; 20,63 en CPU y 88,77 en Metal sobre M4 Max) muestran que el modelo puede servir cargas moderadas en CPU sin necesidad de GPUs de datacenter.
- **Anonimización de audio para cumplimiento de privacidad**: al ejecutarse íntegramente en local con transcribe.cpp, permite transcribir grabaciones sensibles sin enviar el audio a servicios en la nube.
- **Integración en pipelines de archivo histórico**: la combinación de detección de idioma y traducción a inglés simplifica el procesado de archivos de audio con idiomas desconocidos de forma automática.

## Benchmarks y rendimiento

Los benchmarks reportados por el autor se centran en WER (LibriSpeech test-clean y FLEURS) y CER para idiomas sin separación por palabras. WER más bajo es mejor.

### WER en LibriSpeech test-clean por cuantizacion

| Cuantizacion | Tamaño | WER |
|---|---:|---:|
| F32 | 969 MB | 3,34 % |
| F16 | 493 MB | 3,33 % |
| Q8_0 | 270 MB | 3,33 % |
| Q6_K | 212 MB | 3,33 % |
| Q5_K_M | 194 MB | 3,37 % |
| Q4_K_M | 172 MB | 3,40 % |

Referencia de OpenAI (modelo sin cuantizar): 3,432 %.

### Seleccion de resultados FLEURS (q8_0)

| Idioma | Metrica | Valor |
|---|---|---:|
| Ingles | WER | 6,51 |
| Espanol | WER | 5,92 |
| Portugues | WER | 7,65 |
| Italiano | WER | 7,97 |
| Aleman | WER | 9,86 |
| Ruso | WER | 11,90 |
| Frances | WER | 13,30 |
| Catalan | WER | 14,19 |
| Turco | WER | 15,95 |
| Ucraniano | WER | 20,42 |
| Japones | CER | 12,81 |
| Coreano | CER | 7,70 |
| Chino | CER | 23,06 |

El autor publica WER/CER para todos los idiomas que cubre; los valores varían desde un WER de 5,92 en español hasta superar el 100 % en idiomas de bajos recursos (por ejemplo, 142,37 % en mongol y 132,90 % en shona).

### Rendimiento (RTF)

| Plataforma | Backend | RTF |
|---|---|---:|
| M4 Max | CPU | 20,63 |
| M4 Max | Metal | 88,77 |
| Ryzen 4750U | CPU | 5,86 |
| Ryzen 4750U | Vulkan | 11,70 |

## Requisitos de hardware

- **VRAM/almacenamiento**: desde 172 MB (Q4_K_M) hasta 969 MB (F32). La inferencia puede ejecutarse sin GPU dedicada mediante CPU.
- **GPU recomendadas**: no disponibles en la información; los backends reportados son CPU, Metal (Apple Silicon) y Vulkan (AMD/Ryzen 4750U).
- **Capacidad en consumer**: cabe en cualquier equipo moderno, incluyendo portátiles y placas tipo Raspberry Pi con al menos 1 GB de RAM/VRAM disponible.
- **Opciones de despliegue**: transcribe.cpp (runtime nativo del formato GGUF); no se reporta soporte directo de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia/throughput**: RTF de 20,63 en CPU y 88,77 en Metal sobre M4 Max; 5,86 en CPU y 11,70 en Vulkan sobre Ryzen 4750U (batch size 1).
- **Nota sobre streaming**: el modelo no soporta streaming (`streaming: false`), por lo que la latencia percibida dependerá del tamaño del bloque de audio procesado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ZannCudo/whisper-small-gguf` | 241,75 M | 97 | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face |
| `openai/whisper-small` (original) | ~241,75 M | 97 | safetensors/PyTorch | Apache 2.0 | Hugging Face |
| `handy-computer/whisper-small-gguf` | ~241,75 M | 97 | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos ASR (por ejemplo, whisper-medium o modelos no-whisper). Esta ficha se limita a la información publicada por el autor.

## Limitaciones y advertencias

- **Idiomas de bajos recursos**: el WER en FLEURS supera el 100 % en varios idiomas (mongol 142,37 %, shona 132,90 %, georgiano 130,64 %, amárico 128,30 %). Para esos idiomas, la transcripción no es fiable.
- **Ventana de 30 segundos**: las predicciones se realizan por ventanas de 30 s; el chunking de audio largo puede introducir errores en los bordes de segmento.
- **Sin streaming**: `streaming: false` impide su uso en aplicaciones de transcripción en tiempo real con baja latencia sin procesamiento por bloques.
- **Especialización**: es un modelo estrictamente ASR; no cubre razonamiento, tool calling, agentes ni multimodalidad más allá del audio.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y avisos correspondientes.
- **Procedencia**: la conversión está portada del commit `973afd2` de `openai/whisper-small` (fijado el 2026-04-25) y validada; cualquier cambio en el modelo base posterior no se reflejará en esta conversión.
- **Riesgo de errores en nombres propios y terminología doméstica**: no hay datos publicados sobre este aspecto, pero es una limitación habitual de whispers-small no mitigada en la conversión.
- **Backends evaluados**: las métricas de RTF solo cubren CPU, Metal y Vulkan; no se reportan CUDA u otras opciones.

## Enlaces

- [ZannCudo/whisper-small-gguf en Hugging Face](https://huggingface.co/ZannCudo/whisper-small-gguf)
- [openai/whisper-small en Hugging Face](https://huggingface.co/openai/whisper-small)
- [transcribe.cpp (repositorio GitHub)](https://github.com/handy-computer/transcribe.cpp)
- [commit 0a26478 de transcribe.cpp](https://github.com/handy-computer/transcribe.cpp/tree/0a26478)
- [commit 973afd2 de openai/whisper-small](https://huggingface.co/openai/whisper-small/commit/973afd2)
- [handy-computer/whisper-small-gguf en Hugging Face](https://huggingface.co/handy-computer/whisper-small-gguf)
- [Paper de Whisper (arXiv:2212.04356)](https://arxiv.org/abs/2212.04356)
