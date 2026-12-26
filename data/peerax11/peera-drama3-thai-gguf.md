# peerax11/peera-drama3-thai-gguf

## Resumen

Peera Drama3 Thai (v3) es una cuantización GGUF del modelo de síntesis de voz Fish Audio Drama 3 (`fishaudio/drama-3`), adaptada y optimizada por el usuario peerax11 para la generación de voz y doblaje en tailandés e inglés a 44,1 kHz. El paquete distribuye un único archivo GGUF autocontenido de 11,37 GiB que integra tanto el modelo principal como el códec de audio de 44,1 kHz, reduciendo el tamaño original en más de un 53 % según la model card.

El modelo está pensado para clonación de voz y doblaje dramático: incluye etiquetas de emoción y efectos de sonido (por ejemplo `[sighs]`, `[laughs]`, `[gasps]`), etiquetas de énfasis a nivel de palabra (`<whisper>`, `<emphasis>`, `<slow>`) y soporte para diálogos con múltiples personajes. Se ejecuta mediante el motor `0xShug0/audio.cpp` (Apache-2.0), con soporte de GPU NVIDIA, Vulkan (AMD/Intel) y modo CPU de respaldo.

Su relevancia radica en que ofrece una alternativa local y cuantizada de un modelo TTS de calidad de estudio para tailandés, un idioma con menos recursos en el ecosistema TTS open source, con requisitos de VRAM moderados (desde unos 5,5 GiB en GPU de 8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de `fishaudio/drama-3`; incluye códec de audio 44,1 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF v3 optimizado con compresión mixta personalizada para tailandés/inglés (11,37 GiB) |
| Idiomas soportados | tailandés (`th`), inglés (`en`); la metadata de Hugging Face lista también `lo` |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | GGUF (archivo único autocontenido, `peera_drama3_thai_12gb.gguf`) |
| Frecuencia de muestreo | 44,1 kHz mono |
| Motor compatible | `0xShug0/audio.cpp` v0.9.8+ (Apache-2.0) |
| Modelo base | `fishaudio/drama-3` |
| Tamano del repositorio | 12,3 GB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `fishaudio/drama-3` en la información proporcionada (tipo de red, número de parámetros, mecanismo de atención o códec). La model card únicamente indica que el modelo genera voz a 44,1 kHz mono y que la versión publicada es una optimización GGUF con compresión y precisión mixta específicas para tailandés e inglés realizadas por Peera Ai.

El archivo GGUF integra en un solo fichero el modelo principal y el códec de audio de 44,1 kHz, lo que simplifica el despliegue. La model card menciona funcionalidades añadidas en la capa de aplicación (no en los pesos): clonación de voz con "Calm-Ref Breakthrough" y "Timbre-Lock Guard", 29 voces de estudio predefinidas, 8 presets de emoción y un sistema de troceado en streaming para síntesis de larga duración sin crecimiento de VRAM. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en tailandés e inglés a 44,1 kHz mono.
- Clonación de voz a partir de audio de referencia, con control de timbre ("Timbre-Lock Guard").
- Etiquetas de efectos de sonido: `[sighs]`, `[laughs]`, `[crying]`, `[sobbing]`, `[gasps]`, `[chuckles]` (14 etiquetas en total según la model card).
- Etiquetas de emoción a nivel de frase: `[angry]`, `[sad]`, `[excited]`, `[whispering]`, entre otras (9 en total).
- Etiquetas de control a nivel de palabra: `<whisper>`, `<emphasis>`, `<soft>`, `<forceful>`, `<slow>`, `<fast>`.
- Diálogo con múltiples personajes y separación de voces.
- Síntesis de audio de larga duración (10–60 minutos o más) mediante troceado y streaming con VRAM constante.
- Procesado posterior de audio: normalización a -14,0 dBFS y filtro paso alto de 65 Hz.
- No dispone de tool calling, razonamiento ni capacidades de visión: es un modelo exclusivamente de texto a audio.

## Casos de uso

- Audiolibros en tailandés: el modelo permite narrar capítulos completos de 10–60 minutos mediante troceado en streaming, manteniendo la VRAM constante y sin timeouts, con voces de narrador predefinidas.
- Doblaje de drama y ficción: con etiquetas de emoción (`[angry]`, `[sad]`, `[whispering]`) y efectos (`[sighs]`, `[gasps]`), se pueden generar escenas interpretadas con matices, adecuadas para series cortas o contenido de ficción.
- Diálogos de varios personajes: la separación de voces permite producir conversaciones entre dos o más personajes en un mismo clip, útil para audiodramas y podcasts narrativos.
- Contenido bilingüe tailandés-inglés: el soporte de ambos idiomas en el mismo modelo facilita la locución de material mixto, como tutoriales técnicos o vídeos con terminología en inglés.
- Clonación de voz para marcas o creadores: a partir de una muestra de referencia se puede mantener un timbre consistente en series de contenido, con el control de timbre para evitar derivas entre clips.
- Atención al cliente y avisos automatizados: generación de mensajes de voz en tailandés con calidad de estudio para sistemas IVR o notificaciones, ejecutable en GPU de 8 GB.
- Karaoke y separación de pistas: la model card menciona una función de corte de pista ("ตัดซับ") para generar versiones tipo karaoke a partir del audio producido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta cifras de rendimiento de inferencia: aproximadamente 1,17× tiempo real en GPU de 8 GB con unos 5,5 GiB de VRAM, 1,20× tiempo real en GPU de 12 GB con unos 7,2 GiB, y 2–3× tiempo real o más en GPU de 16 GB o superior.

## Requisitos de hardware

- VRAM estimada: unos 5,5 GiB en GPU de 8 GB; unos 7,2 GiB en GPU de 12 GB; carga completa en GPU de 16 GB o más (según la model card).
- GPU recomendadas: NVIDIA RTX serie 20, 30, 40 y 50; también AMD e Intel mediante Vulkan (8 GB o más).
- RAM del sistema: mínimo 16 GB, recomendado 32 GB (necesario para el Smart GPU Expert Cache en GPUs de 8–12 GB).
- Cabe en GPU de consumo: sí, en RTX de 8 GB o más.
- Opciones de despliegue: motor `0xShug0/audio.cpp` v0.9.8+ (Apache-2.0); modo CPU de respaldo disponible pero mucho más lento.
- Latencia y throughput: aproximadamente 1,17–1,20× tiempo real en GPUs de 8–12 GB y 2–3× tiempo real o más en GPUs de 16 GB o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Peera Drama3 Thai v3 (este) | no disponible | no disponible | th, en (metadata: lo) | fish-audio-community-license-1.0 | GGUF único, 11,37 GiB |
| fishaudio/drama-3 (base) | no disponible | no disponible | no disponible | fish-audio-community-license-1.0 | no disponible |
| Alternativas TTS open source (XTTS, Bark, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de parámetros, contexto ni benchmarks frente a otros modelos TTS, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Licencia: fish-audio-community-license-1.0, una licencia comunitaria con condiciones específicas; es necesario revisar sus términos antes de cualquier uso comercial.
- Idiomas: el modelo está optimizado para tailandés e inglés; el resto de idiomas no están garantizados, aunque la metadata liste `lo`.
- Alucinación y artefactos de audio: como todo modelo TTS, puede producir pronunciaciones incorrectas, entonación anómala o artefactos en textos fuera de dominio; no se han publicado tasas de error.
- Clonación de voz: implica riesgos de suplantación y uso indebido; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable.
- Dependencia de motor: requiere `0xShug0/audio.cpp` v0.9.8+; no es compatible directamente con llama.cpp, vLLM u Ollama.
- Datos ausentes: no hay información pública sobre arquitectura interna, número de parámetros, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Rendimiento en CPU: el modo CPU es funcional pero considerablemente más lento que la inferencia en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/peerax11/peera-drama3-thai-gguf
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Motor de inferencia: https://github.com/0xShug0/audio.cpp
- Muestras de audio: https://huggingface.co/peerax11/peera-drama3-thai-gguf/resolve/main/samples/demo_01_story_male.mp3 (y `demo_02_bilingual_female.mp3`, `demo_03_trailer_drama.mp3`, `demo_04_dialogue_2ch.mp3`)
