# strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4 es una cuantización en formato GGUF (Q4_K) del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab para su uso con el runtime audio.cpp (versión 0.9.8 o posterior). El modelo base, de 2.000 millones de parámetros, está orientado a transcripción de voz a texto multilingüe en 14 idiomas, incluyendo español, inglés, alemán, francés, japonés o vietnamita, y esta variante cuantizada reduce el peso del fichero un 47,4 % respecto al Q8_0 de 2B, quedando en 1.245.481.824 bytes (aproximadamente 1,16 GiB).

La relevancia de esta ficha radica en que permite ejecutar un modelo de transcripción de 2B en hardware de consumo y Apple Silicon (se han publicado pruebas en un Apple M4 con backend Metal), con un WER de 6,85 % en un subconjunto mixto de MLS y VoxPopuli en francés, inglés, alemán y español, ligeramente mejor que el 6,95 % del Q8_0. Es una alternativa práctica para integraciones locales de Home Assistant, pipelines offline y aplicaciones de subtitulado o dictado sin depender de APIs en la nube.

La licencia Apache 2.0 del modelo base se mantiene en la cuantización, lo que facilita el uso comercial. El repositorio tiene 6.341 descargas y 0 likes en el momento de la consulta, y fue actualizado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de voz de 2B; el repositorio no detalla la arquitectura interna del base) |
| Parametros totales | 2B (según referencias del autor al "2B Q8_0") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta ficha); el autor referencia Q8_0 de 2B como comparación |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería gguf, runtime audio.cpp) |

## Arquitectura y entrenamiento

El repositorio no proporciona detalles sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO). Lo único inferible es que se trata de un modelo de 2B parámetros para transcripción automática de voz (pipeline `automatic-speech-recognition`) y que el autor de la cuantización lo ha empaquetado en GGUF Q4_K para el runtime audio.cpp en Apple Silicon.

La innovación técnica destacable de esta ficha concreta es la cuantización Q4_K: reduce el fichero un 47,4 % respecto al Q8_0 de 2B y mantiene (o mejora ligeramente) la calidad en el subconjunto MLS/VoxPopuli evaluado, con un tiempo mediano de 1,15 s por clip frente a 1,163 s del Q8_0 en el mismo entorno M4 Metal. El modelo soporta además alineamiento forzado con texto proporcionado (timestamps a nivel de palabra) y decodificación con múltiples haces y troceado de audio, según los experimentos publicados por el autor.

## Capacidades

- Transcripción de voz a texto offline en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Alineamiento forzado con texto suministrado (word timestamps): 1.072 fronteras de palabra evaluadas en clips de reuniones en inglés, con 735 dentro de 50 ms.
- Decodificación con múltiples haces (five beams) y troceado en fragmentos de 15 segundos como modo de reintento para mitigar repeticiones en japonés.
- Ejecución en audio.cpp con backend Metal en Apple Silicon y modo CPU nativo.
- Orientado a integración con Home Assistant (etiqueta `home-assistant` en el repositorio).
- No se declaran capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- **Asistente de voz local en Home Assistant**: el modelo se integra como backend de reconocimiento de voz en instalaciones domóticas, transcribiendo comandos en 14 idiomas sin enviar audio a la nube, con un peso de 1,16 GiB y latencia mediana en torno a 1,15 s por clip en un M4.
- **Subtitulado offline de reuniones en inglés**: gracias al alineamiento forzado con texto suministrado (1.072 fronteras evaluadas, 735 dentro de 50 ms), permite generar subtítulos sincronizados a nivel de palabra sin depender de servicios externos.
- **Transcripción de audio de dos micrófonos mezclado en mono**: en el experimento HCRC Map Task (24 clips de 24 s, 1.753 palabras de referencia) el Q4_K emparejó 1.433 palabras, prácticamente igual que el Q8_0 completo (1.434) y por encima del Nano Q8 (1.406), lo que lo hace apto para grabaciones de reuniones con equipos de auriculares.
- **Dictado multilingüe en aplicaciones de escritorio**: con soporte de 14 idiomas y ejecución en Apple Silicon vía Metal, puede usarse como motor de dictado en herramientas locales para usuarios que cambian de idioma frecuentemente.
- **Transcripción de contenido en vietnamita**: en FLEURS vi_vn, dos muestras de 50 clips arrojaron WER del 3,25 % y 2,88 % respectivamente, lo que lo hace viable para pipelines de subtitulado o análisis de audio en vietnamita sin infraestructura GPU dedicada.
- **Procesado por lotes en servidores CPU**: el modo CPU nativo de audio.cpp permite desplegar transcripción en máquinas sin GPU, útil para digitalización de archivos de audio o generación de actas en entornos con requisitos de privacidad.
- **Reintento de transcripciones con repeticiones en japonés**: el patrón de cinco haces y troceado a 15 s reduce drásticamente las repeticiones patológicas (de 449 a 25 ocurrencias en un clip de 119 s de gameplay, y de una racha de 511 caracteres ハ a 0 en un clip de 709 s), útil en contenido japonés con voces superpuestas o ruido de fondo.

## Benchmarks y rendimiento

Datos declarados por el autor de la cuantización (no verificados por un tercero):

| Evaluación | Métrica | Q4_K | Q8_0 2B | Notas |
|---|---|---|---|---|
| MLS + VoxPopuli (24 + 84 clips, fr/en/de/es, M4 Metal, audio.cpp 0.9.8) | WER (%) | 6,85 | 6,95 | 108 clips, 3.008 palabras de referencia |
| MLS + VoxPopuli | Coincidencia de palabras normalizadas | 102/108 clips | — | 3 clips con menos ediciones, 1 con más |
| MLS + VoxPopuli | Tiempo mediano CLI por clip (s) | 1,15 | 1,163 | Apple M4 Metal |
| MLS + VoxPopuli | Tamaño de fichero (bytes) | 1.245.481.824 | — | Reducción del 47,4 % frente a Q8_0 2B |
| FLEURS vi_vn (muestra 1, 50 clips, 1.444 palabras) | WER (%) | 3,25 | — | M4 Metal; solapamiento con entrenamiento desconocido |
| FLEURS vi_vn (muestra 2, 50 clips, 1.424 palabras) | WER (%) | 2,88 | — | M4 Metal; solapamiento con entrenamiento desconocido |
| HCRC Map Task (24 clips de 24 s, mono, 1.753 palabras) | Palabras emparejadas | 1.433 | 1.434 (Q8_0) / 1.406 (Nano Q8) | Emparejamiento 1:1 dentro de 750 ms; 219 palabras emitidas sin emparejar; 113/188 palabras cortas emparejadas; 33/86 solapadas |
| Reuniones en inglés (67 clips, 536 palabras, 1.072 fronteras) | Fronteras dentro de 50 ms | 735/1.072 | — | 47/1.072 con error > 200 ms o ausentes; CPU nativo M4 |
| Gameplay japonés (clip 119 s) | Ocurrencias de dos expresiones | 449 (por defecto) / 25 (5 haces + 15 s) | — | Coincidencias con 5 pasajes reportados: 0 → 5 |
| Gameplay japonés (clip 709 s) | Racha máxima de ハ en el texto | 511 (por defecto) / 0 (reintento) | — | El reintento elimina la racha patológica |

## Requisitos de hardware

- **VRAM/RAM estimada**: el fichero Q4_K pesa 1,16 GiB; la inferencia requiere cargar ese peso más overhead del runtime (buffer de audio y estado del decodificador), por lo que se estima un consumo en torno a 1,5-2 GB de RAM/VRAM, aunque el autor no publica la cifra exacta.
- **GPU recomendadas**: Apple Silicon con Metal (M4 probado explícitamente por el autor); el autor también reporta ejecución en modo CPU nativo en Apple M4. No se han publicado resultados en GPU NVIDIA o AMD.
- **Cabe en consumer GPU**: sí, por tamaño (1,16 GiB) cabe en cualquier GPU con más de 2 GB de VRAM, pero el backend publicado es audio.cpp con soporte Metal; no se documenta soporte CUDA en la información disponible.
- **Opciones de despliegue**: audio.cpp (versión 0.9.8 o posterior), tanto en modo CPU nativo como Metal; se menciona la etiqueta `home-assistant` para integración en Home Assistant. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 1,15 s medianos por clip en el subconjunto MLS/VoxPopuli en un M4 Metal; el Q8_0 de 2B tarda 1,163 s medianos por clip en el mismo entorno, por lo que el Q4_K no parece ofrecer una ventaja de latencia significativa en ese hardware, aunque sí una gran reducción de tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4 (esta ficha) | 2B (cuantizado Q4_K, 1,16 GiB) | no disponible | WER 6,85 % en MLS/VoxPopuli fr/en/de/es; WER 2,88-3,25 % en FLEURS vi_vn | Apache 2.0 | GGUF en Hugging Face, runtime audio.cpp |
| CohereLabs/cohere-transcribe-2.0 (Q8_0 de 2B, según datos del autor) | 2B (Q8_0) | no disponible | WER 6,95 % en MLS/VoxPopuli; 1.434/1.753 palabras en HCRC Map Task | Apache 2.0 (base) | Repositorio base del modelo |
| Nano Q8 (referida por el autor) | no disponible | no disponible | 1.406/1.753 palabras emparejadas en HCRC Map Task (vs. 1.433 del Q4_K) | no disponible | no disponible |

No se dispone de comparativa con otros modelos ASR de la categoría (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El Q4_K mantiene o mejora ligeramente el WER del Q8_0 en la evaluación publicada, pero el autor no ha publicado una evaluación exhaustiva con verificaciones independientes; las métricas del model-index aparecen como `verified: false`.
- Riesgo de repeticiones patológicas en japonés con la decodificación por defecto (hasta 449 ocurrencias de expresiones repetidas en un clip de 119 s y una racha de 511 caracteres ハ en un clip de 709 s); el autor recomienda usar cinco haces y troceado a 15 s como modo de reintento.
- El solapamiento con los datos de entrenamiento es desconocido en las evaluaciones realizadas por el autor (se indica explícitamente en FLEURS vi_vn, HCRC Map Task y alineamiento en inglés).
- En la mezcla mono de dos micrófonos (HCRC Map Task), el emparejamiento 1:1 es notablemente peor en palabras solapadas (33/86) y en respuestas cortas (113/188), lo que sugiere limitaciones con solapamientos de habla.
- En alineamiento forzado en inglés, 47 de 1.072 fronteras tienen error superior a 200 ms o están ausentes.
- La longitud de contexto del modelo no está documentada en esta ficha; no se puede recomendar para audios muy largos sin troceado previo.
- El backend de ejecución es audio.cpp con foco en Apple Silicon; no se documenta compatibilidad probada con CUDA, ROCm, llama.cpp, vLLM u Ollama, lo que limita el despliegue en GPUs NVIDIA/AMD.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se cumplan los términos de atribución de Apache 2.0.
- El modelo es exclusivamente ASR (voz a texto); no soporta traducción, diarización, tool calling ni otras modalidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- Sección de reintento en japonés: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#retry-japanese-speech-when-the-transcript-repeats
- Sección de timestamps por palabra en inglés: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#word-timestamps-for-an-english-transcript
- Sección de transcripción de reuniones con dos micrófonos: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#local-meeting-transcription-with-two-microphones
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
