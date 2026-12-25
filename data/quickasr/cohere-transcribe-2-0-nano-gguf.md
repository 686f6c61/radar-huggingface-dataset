# quickasr/cohere-transcribe-2.0-nano-GGUF

## Resumen

`quickasr/cohere-transcribe-2.0-nano-GGUF` es una cuantización en formato GGUF (Q8_0) del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, publicada por el proyecto quickasr. El modelo original lo desarrolla Cohere Labs y esta versión cuantizada la mantiene el equipo de quickasr, un runtime de speech-to-text para hardware de consumo que también alimenta livesub, un sistema de subtítulos bilingües en tiempo real. La cuantización reduce el peso del modelo de 1,3 GB a 0,9 GB en memoria de CPU (de 1,0 GB a 0,7 GB en GPU) sin degradar apreciablemente la tasa de error, según las mediciones del autor.

El modelo tiene 83.901.440 parámetros y soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino). Se distribuye en dos ficheros GGUF: un decodificador de 105 MB y un codificador de audio con cabecera CTC de 411 MB. Su relevancia ahora radica en que permite transcripción en streaming y en tiempo real (con latencias de aproximadamente 0,9–1,1 s en Apple M1 Pro) sobre hardware modesto, tanto en CPU como en GPU vía Metal o Vulkan.

La ficha se basa exclusivamente en la información disponible en el Hub y en la model card del autor; no se han publicado datos detallados sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder de audio + decoder de texto; el fichero mmproj incluye una cabecera CTC) |
| Parametros totales | 83.901.440 (83,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (matrices de peso a 8 bits con una escala por cada 32 pesos); embeddings de tokens y cabecera CTC en BF16 |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout compatible con llama.cpp y con el runtime quickasr) |

Datos adicionales: el repositorio ocupa 0,5 GB. Ficheros incluidos: `cohere-transcribe-2.0-nano-Q8_0.gguf` (105 MB, decodificador) y `mmproj-cohere-transcribe-2.0-nano-Q8_0.gguf` (411 MB, codificador de audio y cabecera CTC). Ambos son necesarios para la inferencia.

## Arquitectura y entrenamiento

La información disponible indica que el modelo se compone de un codificador de audio (empaquetado en el fichero `mmproj`, con salida CTC) y un decodificador de texto, siguiendo el patrón habitual de los modelos de transcripción multimodal. No se detalla el tipo exacto de arquitectura (transformer, híbrida, etc.), el número de capas, la dimensión de los estados ocultos ni la longitud de contexto. Tampoco se documentan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

La aportación relevante de esta versión es la cuantización a Q8_0: las matrices de peso del decodificador y del codificador de audio se almacenan como enteros de 8 bits con una escala por cada 32 pesos, mientras que los embeddings de tokens permanecen en BF16. Además, el fichero `mmproj` conserva la cabecera CTC (BF16) y el tokenizador, que el conversor de llama.cpp omite; quickasr emplea la cabecera CTC para obtener marcas temporales por palabra y reducir la ventana de streaming. llama.cpp puede cargar los ficheros e ignorar esos tensores extra (aunque pierde entonces las marcas temporales).

## Capacidades

- Reconocimiento automático de voz (ASR) en 14 idiomas con identificación opcional del idioma mediante el parámetro `--language`.
- Transcripción offline de ficheros de audio en distintos formatos (por ejemplo, `audio.m4a`).
- Transcripción en streaming: entrada de 16 kHz mono en s16le por stdin y salida en líneas JSON con texto confirmado y provisional.
- Marcas temporales a nivel de palabra mediante la cabecera CTC (disponible en quickasr; no en llama.cpp).
- Soporte de ejecución en CPU o GPU (Metal en macOS, Vulkan en otros sistemas) con `--device gpu`.
- Compatibilidad con llama.cpp mediante `llama-mtmd-cli` con `--audio` y `--mmproj`.
- Evaluación multilingüe documentada para japonés, chino, inglés, alemán, español, francés y coreano (ver benchmarks).

## Casos de uso

- **Subtitulado en directo de streams y videollamadas**: el modelo está pensado para alimentar livesub, que genera subtítulos bilingües en tiempo real; con chunks de 2 s y latencias de 0,9–1,1 s es adecuado para retransmisiones en directo.
- **Transcripción de grabaciones de reuniones**: procesar audio offline a velocidades de 63x (CPU) u 88x (GPU) sobre una docena de idiomas permite convertir horas de grabación en minutos.
- **Pipelines de transcripción en servidor modesto**: con 0,9 GB de memoria de CPU se puede desplegar ASR multiidioma en máquinas sin GPU dedicada, por ejemplo para ingestión de podcasts o archivado documental.
- **Transcripción en el dispositivo (edge)**: al cargar en 0,7–0,9 GB, puede ejecutarse en portátiles con Apple Silicon o en equipos con GPU de gama media vía Vulkan, sin depender de la nube.
- **Generación de subtítulos con marcas temporales**: usando la cabecera CTC de quickasr se obtienen tiempos por palabra útiles para exportar archivos de subtítulos sincronizados.
- **Integración en aplicaciones con llama.cpp**: mediante `llama-mtmd-cli` o APIs compatibles con endpoints, se puede añadir ASR a herramientas existentes sin un stack adicional.
- **Análisis de audio en varios idiomas**: traducción o clasificación posterior de transcripciones en 14 idiomas, incluyendo idiomas no cubiertos por muchos modelos ASR pequeños (griego, polaco, vietnamita, neerlandés).

## Benchmarks y rendimiento

Rendimiento medido en Apple M1 Pro (16 GB) con quickasr sobre una grabación de 119 s. La velocidad se expresa como segundos de audio transcritos por segundo; la latencia es la mediana desde el final de una palabra hasta su primera aparición en modo live (chino / inglés); la memoria es el pico durante el streaming, modelo incluido.

| Configuración | Offline | `--stream` (chunks de 2 s) | Latencia live | Memoria |
|---|---|---|---|---|
| Q8_0, CPU | 63x | 9,0x | 0,95 / 1,13 s | 0,9 GB |
| Q8_0, GPU | 88x | 16,7x | 0,89 / 1,06 s | 0,7 GB |
| Original BF16 (referencia) | aprox. igual | no disponible | no disponible | 1,3 GB CPU / 1,0 GB GPU |

Tasas de error en streaming sobre GPU con chunks de 2 s e idioma fijado:

| Prueba | Original | Q8_0 |
|---|---|---|
| Japonés, conversaciones, 93 min (CER) | 8,3 % | 8,1 % |
| Chino, AISHELL-1 (CER) | 4,0 % | 4,0 % |
| Inglés, LibriSpeech (WER) | 2,9 % | 2,9 % |
| Alemán / español / francés, FLEURS (WER) | 5,0 / 4,6 / 6,5 % | 5,0 / 4,6 / 6,5 % |
| Japonés / coreano / chino, FLEURS (CER) | 5,3 / 3,0 / 9,8 % | 5,2 / 3,0 / 9,8 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval) en la información disponible, ya que el modelo es de ASR y no de texto general.

## Requisitos de hardware

- **VRAM / memoria estimada**: 0,9 GB en CPU y 0,7 GB en GPU durante el streaming (con Q8_0). El modelo original BF16 requiere 1,3 GB en CPU y 1,0 GB en GPU.
- **GPU recomendadas**: el autor menciona Apple M1 Pro (16 GB) con Metal; en el resto de sistemas se usa Vulkan. No se han publicado pruebas en A100, H100 ni RTX 4090.
- **Consumer GPU**: cabe con holgura en cualquier GPU con más de 1 GB de memoria, incluidas integradas con soporte Vulkan.
- **Opciones de despliegue**: quickasr 0.8.0 o superior (`npm install -g quickasr`, o compilación desde fuente), y llama.cpp (probado en el commit `868803e` con `llama-mtmd-cli`). No se documenta soporte de vLLM, TGI ni Ollama.
- **Latencia y throughput**: 63x offline y 9,0x en streaming en CPU; 88x offline y 16,7x en streaming en GPU (M1 Pro). Latencia live mediana de 0,89–1,13 s según CPU/GPU e idioma.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Cuantización / formato | Rendimiento documentado |
|---|---|---|---|---|---|
| quickasr/cohere-transcribe-2.0-nano-GGUF (Q8_0) | 83,9 M | 14 | Apache-2.0 | GGUF Q8_0 | CER/WER de la tabla anterior; 0,9 GB CPU |
| CohereLabs/cohere-transcribe-2.0-nano (original BF16) | 83,9 M | 14 | Apache-2.0 | safetensors (no confirmado en la info) | CER/WER equivalentes; 1,3 GB CPU |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye comparaciones con otros modelos ASR de terceros (por ejemplo, Whisper u otros), por lo que la única comparativa directa es contra los pesos originales del mismo modelo base.

## Limitaciones y advertencias

- Los ficheros están cuantizados (Q8_0): son pesos modificados, no idénticos al modelo original; el autor reporta errores equivalentes, pero conviene validar en el dominio de uso propio.
- llama.cpp no utiliza la cabecera CTC, por lo que no se obtienen marcas temporales por palabra en ese runtime.
- El autor indica que los resultados de velocidad y error se midieron con la misma build de quickasr; no se ha publicado una caracterización en otros sistemas (A100, H100, RTX 4090, ARM de servidor).
- No se especifica la longitud de contexto ni el comportamiento del modelo en audios muy largos fuera del modo streaming.
- Riesgo de alucinación habitual en ASR: en pasajes con ruido, música o silencios puede generar texto espurio; no se documentan métricas de falsos positivos en audio no verbal.
- Sesgos por idioma y acento: las métricas se reportan sobre datasets estándar (AISHELL-1, LibriSpeech, FLEURS); no hay datos sobre variedades regionales como el español de España frente a otras variantes.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso de cambios del modelo base; advertencia: los pesos han sido modificados respecto al original.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad más allá de las pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quickasr/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio quickasr: https://github.com/nexustar/quickasr
- Documentación de rendimiento: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
- Proyecto livesub: https://github.com/nexustar/livesub
- Revisión del modelo base usada: `d99838e261282b5198596c33d7a106ca66230ff0`
