# quickasr/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B-GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B, publicado por el usuario quickasr el 25 de diciembre de 2026. El modelo base lo desarrolla Qwen (Alibaba) y esta versión concreta está optimizada para el runtime quickasr, un motor de transcripción de audio para hardware de consumo, tanto en CPU como en GPU. El repositorio contiene únicamente el decoder cuantizado en Q8_0 (2,1 GB) y el encoder de audio en BF16 (642 MB).

El modelo resuelve transcripción de voz multiidioma con soporte de streaming en tiempo real, orientado a subtítulos bilingües en directos, vídeos y llamadas. La cuantización reduce el consumo de memoria de 5,8 GB a 3,2 GB en CPU (y de 4,1 GB a 2,8 GB en GPU) manteniendo tasas de error equivalentes a los pesos originales, además de ser entre un 9 % y un 30 % más rápido.

Con 1.720.574.976 parámetros totales y licencia Apache-2.0, es relevante para desarrolladores que necesitan transcripción de alta precisión en equipos sin GPU de datacenter, con compatibilidad directa con llama.cpp (commit 868803e).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer + encoder de audio (mmproj); formato GGUF compatible con llama.cpp |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (decoder, 8 bits con una escala por cada 32 pesos); encoder de audio en BF16 |
| Idiomas soportados | no disponible en metadatos; la model card reporta pruebas en inglés, chino, japonés, coreano, alemán, español, francés y cantonés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Qwen3-ASR-1.7B-Q8_0.gguf y mmproj-Qwen3-ASR-1.7B-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de reconocimiento de voz compuesta por un encoder de audio y un decoder de tipo transformer, empaquetada en dos ficheros GGUF: el decoder cuantizado en Q8_0 (`Qwen3-ASR-1.7B-Q8_0.gguf`, 2,1 GB) y el encoder de audio en BF16 (`mmproj-Qwen3-ASR-1.7B-BF16.gguf`, 642 MB), ambos necesarios para la inferencia. La cuantización solo afecta al decoder; el encoder se mantiene en BF16 para preservar la precisión de la transcripción.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La model card indica que el modelo base corresponde a la revisión `7278e1e70fe206f11671096ffdd38061171dd6e5` de Qwen/Qwen3-ASR-1.7B. El modelo emite primero el idioma detectado seguido de la etiqueta de texto de transcripción (`language English<asr_text>`) y después el texto transcrito. Soporta decodificación en modo streaming con chunks de 2 segundos y salida en líneas JSON con texto confirmado y provisional.

## Capacidades

- Reconocimiento automático de voz (ASR) offline y en streaming en tiempo real.
- Transcripción multiidioma: la model card reporta resultados en chino, inglés, japonés, coreano, alemán, español, francés y cantonés.
- Detección y etiquetado del idioma en la salida antes del texto transcrito.
- Modo streaming con chunks de 2 segundos y salida JSON con texto confirmado y provisional.
- Entrada de audio por fichero (por ejemplo, `audio.m4a`) o por stdin en formato 16 kHz mono s16le o WAV.
- Ejecución en CPU y GPU (Metal en macOS, Vulkan en el resto de plataformas mediante quickasr; también en llama.cpp).
- Compatibilidad con `llama-mtmd-cli` para inferencia de audio en llama.cpp.

## Casos de uso

- Subtítulos en tiempo real para directos y llamadas: el modelo procesa audio por stdin en modo `--stream --stream-json` con latencia mediana de 1,23-1,77 segundos, lo que permite generación de subtítulos provisionales y confirmados durante la emisión.
- Transcripción offline de grabaciones: con un rendimiento de 9,5x en CPU y 16,0x en GPU en un equipo Apple M1 Pro de 16 GB, permite transcribir un audio de 119 segundos en unos 12 segundos en CPU o 7,4 segundos en GPU.
- Sistemas de captions bilingües (livesub): el modelo base y esta cuantización alimentan livesub para subtítulos bilingües en directos, vídeos y llamadas, gestionando transcripción y detección de idioma en el mismo paso.
- Pipelines de transcripción en equipos sin GPU de datacenter: el consumo de 3,2 GB en CPU permite desplegar transcripción en portátiles y estaciones de trabajo modestas.
- Integración en aplicaciones de escritorio multiplataforma: la compatibilidad con llama.cpp y quickasr en Metal y Vulkan facilita el despliegue en macOS, Windows y Linux.
- Procesado de audio en lote para subtitulado de vídeo: la cuantización Q8_0 es entre un 9 % y un 30 % más rápida que BF16 y ocupa 3,2 GB frente a 5,8 GB, lo que reduce el coste por hora de audio procesado.
- Asistentes de voz con streaming: la salida JSON con texto provisional y confirmado permite alimentar interfaces que muestran transcripción incremental mientras el usuario habla.

## Benchmarks y rendimiento

Rendimiento medido en Apple M1 Pro (16 GB) con quickasr, sobre una grabación de 119 segundos (velocidad expresada en segundos de audio transcritos por segundo):

| Configuracion | Offline | `--stream` | Latencia en vivo | Memoria |
|---|---|---|---|---|
| Q8_0, CPU | 9,5x | 2,1x | 1,77 / 2,02 s | 3,2 GB |
| Q8_0, GPU | 16,0x | 5,1x | 1,23 / 1,43 s | 2,8 GB |

Los pesos originales en BF16 necesitan 5,8 GB en CPU y 4,1 GB en GPU; la cuantización Q8_0 es además entre un 9 % y un 30 % más rápida.

Tasas de error en streaming en GPU con chunks de 2 segundos y idioma fijado:

| Prueba | Original (BF16) | Q8_0 |
|---|---|---|
| Japonés, conversaciones, 93 min (CER) | 11,1 % | 10,8 % |
| Chino, AISHELL-1 (CER) | 1,2 % | 1,2 % |
| Inglés, LibriSpeech (WER) | 2,9 % | 2,9 % |
| Alemán / español / francés, FLEURS (WER) | 4,0 / 5,0 / 9,2 % | 3,9 / 4,9 / 9,4 % |
| Japonés / coreano / chino, FLEURS (CER) | 6,0 / 3,7 / 9,1 % | 6,3 / 3,7 / 9,4 % |
| Cantonés, FLEURS (CER) | 5,5 % | 5,5 % |

## Requisitos de hardware

- Memoria estimada: 3,2 GB en CPU y 2,8 GB en GPU en pico durante streaming (modelo incluido), según las mediciones en Apple M1 Pro.
- Comparativa con BF16: los pesos originales requieren 5,8 GB en CPU y 4,1 GB en GPU.
- Caben en GPU de consumo: sí; se ha probado en Apple M1 Pro de 16 GB mediante Metal. En Linux y Windows, quickasr usa Vulkan.
- Opciones de despliegue: quickasr 0.8.0 o superior (`npm install -g quickasr` o compilación desde fuente) y llama.cpp (probado en el commit 868803e con `llama-mtmd-cli`).
- Rendimiento medido: 9,5x offline y 2,1x en streaming en CPU; 16,0x offline y 5,1x en streaming en GPU; latencia en vivo de 1,77/2,02 s (chino/inglés) en CPU y 1,23/1,43 s en GPU.
- No se dispone de datos de VRAM exacta para GPUs NVIDIA/AMD concretas, ni de rendimiento en A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| quickasr/Qwen3-ASR-1.7B-GGUF (Q8_0) | 1.720.574.976 | no disponible | Apache-2.0 | GGUF (decoder Q8_0, encoder BF16) | Disponible en el Hub |
| Qwen/Qwen3-ASR-1.7B (original) | 1.720.574.976 | no disponible | Apache-2.0 | no disponible en esta ficha | Disponible en el Hub |
| Otros ASR comparables (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los únicos datos comparativos disponibles en la documentación son las propias mediciones del autor frente a los pesos originales BF16 de Qwen3-ASR-1.7B: la cuantización Q8_0 mantiene tasas de error prácticamente idénticas (variaciones de ±0,3 puntos en los casos peores, como FLEURS español 5,0 % a 4,9 % y francés 9,2 % a 9,4 %) con menor memoria y mayor velocidad. No se han publicado comparaciones con otros modelos ASR en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se reportan tasas ni advertencias específicas; como modelo ASR, la precisión depende de la calidad del audio y del idioma.
- Limitaciones de idioma: la model card solo reporta pruebas en chino, inglés, japonés, coreano, alemán, español, francés y cantonés; los idiomas oficialmente soportados por el modelo base no están listados en los metadatos.
- Limitación de contexto: no se especifica longitud de contexto; el streaming está limitado a chunks de 2 segundos en las pruebas realizadas.
- Los pesos del decoder están cuantizados (Q8_0) respecto al modelo original, lo que puede introducir diferencias menores en transcripciones no medidas en los benchmarks.
- Licencia Apache-2.0: permite uso comercial, modificación y distribución con atribución y avisos de licencia.
- Estado del repositorio: solo 1.190 descargas y 0 likes; creado y actualizado el 25 de diciembre de 2026, por lo que el ecosistema de herramientas alrededor de quickasr es reciente.
- En inferencia con llama.cpp se requiere `--temp 0 --jinja` y la plantilla `--audio` con `<__media__>` como prompt; el modelo escribe primero el idioma y la etiqueta `<asr_text>`.
- No se dispone de datos de rendimiento en GPUs NVIDIA o AMD, solo en Apple M1 Pro (Metal) y CPU.

## Enlaces

- Hugging Face: https://huggingface.co/quickasr/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio quickasr: https://github.com/nexustar/quickasr
- Documentación de rendimiento: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
- livesub (subtítulos bilingües en tiempo real): https://github.com/nexustar/livesub
