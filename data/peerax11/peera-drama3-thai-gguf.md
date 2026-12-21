# peerax11/peera-drama3-thai-gguf

## Resumen

Peera Drama3 Thai GGUF es una cuantización en formato GGUF del modelo de síntesis de voz Fish Audio Drama 3 (`fishaudio/drama-3`), adaptada y optimizada por el autor `peerax11` para la generación de voz en tailandés e inglés a 44,1 kHz. El modelo está empaquetado en un único archivo GGUF v3 autocontenido de 11,37 GiB que incluye tanto el modelo principal como el códec de audio de 44,1 kHz, reduciendo el tamaño original en más de un 53 % sin degradar la calidad de muestreo.

La ficha se publica en Hugging Face con la etiqueta `text-to-speech` y está pensada para su uso con el motor oficial `0xShug0/audio.cpp` (licencia Apache-2.0), que incorpora un sistema de caché inteligente en GPU ("Smart GPU Expert Cache") para ejecutar el modelo en tarjetas gráficas de 8, 12 y 16 GB o más. El modelo hereda la licencia Fish Audio Community License 1.0 del modelo base.

Su relevancia actual radica en que permite clonación de voz y generación de audio de calidad de estudio en tailandés, con soporte de etiquetas de emoción y efectos ([sighs], [chuckles], [laughs], [gasps], etiquetas think para susurro), en hardware de consumo, algo poco habitual en modelos TTS de alta fidelidad para idiomas del sudeste asiático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de `fishaudio/drama-3`, con códec de audio integrado a 44,1 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF v3 (mezcla de precisión mixta y compresión personalizada para tailandés/inglés); tamaño 11,37 GiB |
| Idiomas soportados | tailandés (`th`), inglés (`en`); la etiqueta de idioma del repo incluye también `lo` (lao) |
| Licencia | Fish Audio Community License 1.0 (`fish-audio-community-license-1.0`) |
| Formato de pesos | GGUF v3 (archivo único `peera_drama3_thai_12gb.gguf`, 11,37 GiB) |

## Arquitectura y entrenamiento

No se dispone de detalles públicos sobre la arquitectura interna del modelo base `fishaudio/drama-3` ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es que el modelo deriva del Drama 3 de Fish Audio, un sistema de síntesis de voz a 44,1 kHz mono con capacidad de clonación de voz, y que el autor ha aplicado una optimización de compresión y cuantización GGUF de precisión mixta específica para tailandés e inglés, logrando reducir el tamaño en más de un 53 % respecto al original manteniendo la calidad de audio a 44,1 kHz.

El archivo GGUF es autocontenido: integra el modelo principal y el códec de audio de 44,1 kHz en un único fichero, lo que simplifica el despliegue. El motor recomendado es `0xShug0/audio.cpp` (Apache-2.0), que implementa un sistema de caché por expertos en GPU para adaptar el uso de VRAM a tarjetas de 8, 12 y 16 GB o más sin pérdida de calidad de audio.

## Capacidades

- Síntesis de texto a voz (TTS) de alta fidelidad a 44,1 kHz en tailandés e inglés.
- Clonación de voz (voice cloning).
- Etiquetas de emoción y efectos de sonido: [sighs], [chuckles], [laughs], [gasps], y etiquetas think para susurro (`<whisper>`).
- Diálogo entre múltiples personajes con separación de voces (hasta 16 personajes según la documentación del estudio).
- Generación de audio de larga duración (10-60 minutos o más, libros de audio) mediante fragmentación automática en streaming con uso de VRAM constante.
- Mezcla de tailandés e inglés y lectura de números en el mismo enunciado.
- Sistema de normalización de pronunciación tailandesa con 199 palabras integrado en el estudio.
- Salida de subtítulos y karaoke con bloqueo de voz en formatos `.ASS`, `.SRT`, `.VTT`, `.LRC` y `.JSON`.
- Integración mediante MCP con 22 herramientas.

## Casos de uso

- Audiolibros en tailandés: el modelo genera narraciones de 10 a 60 minutos o más mediante fragmentación automática en streaming, manteniendo el uso de VRAM constante y sin timeouts, lo que lo hace adecuado para producción de libros de audio completos.
- Doblaje y dramatización multi-personaje: con soporte de hasta 16 personajes con separación de voz, se pueden producir escenas de radionovela o audiodramas con diálogos entre personajes y etiquetas de emoción ([gasps], [chuckles]).
- Clonación de voz para locutores: la función de clonación permite generar locuciones con la voz de un actor o presentador concreto, útil para vídeos corporativos o publicidad en tailandés.
- Atención al cliente con voz sintética: al soportar tailandés e inglés en el mismo enunciado, puede generar respuestas de voz para IVR o asistentes telefónicos bilingües.
- Generación de contenido para redes sociales: combinado con el estudio, produce vídeos verticales 9:16 con subtítulos karaoke (`.ASS`, `.SRT`, `.VTT`) y bloqueo de voz, adecuado para creadores de contenido en tailandés.
- Accesibilidad y lectura de documentos: conversión de texto a voz de calidad de estudio para personas con discapacidad visual o para lectura de artículos y documentos largos en tailandés.
- Trailer y locución publicitaria: las etiquetas de emoción permiten generar locuciones con suspiros, risas o susurros para piezas de marketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se documentan métricas de rendimiento de inferencia según el hardware (con el motor `audio.cpp`):

| Hardware | VRAM usada | Velocidad |
|---|---|---|
| RTX 8 GB | ~5,5 GiB | ~1,17× tiempo real (RT) |
| RTX 12 GB | ~7,2 GiB | ~1,20× RT |
| RTX 16 GB+ | carga completa en GPU | 2-3× RT o más |

## Requisitos de hardware

- VRAM estimada: ~5,5 GiB en GPU de 8 GB; ~7,2 GiB en GPU de 12 GB; carga completa en GPU de 16 GB o más.
- GPU recomendadas: NVIDIA RTX 20, 30, 40 y 50 Series; también AMD e Intel mediante Vulkan.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM (RTX 20/30/40/50 Series).
- RAM del sistema: mínimo 16 GB; recomendado 32 GB (especialmente con 8-12 GB de VRAM para habilitar Smart GPU Expert Cache).
- Opciones de despliegue: `0xShug0/audio.cpp` (v0.9.8+, Apache-2.0), con backend Vulkan para AMD/Intel y modo CPU de reserva; el estudio web Peera Drama3 Thai Studio (Windows x64 + Node.js 18+) y servidor MCP con 22 herramientas.
- Latencia y throughput: ~1,17× RT en 8 GB, ~1,20× RT en 12 GB, 2-3× RT o más en 16 GB+; en modo CPU es significativamente más lento (solo como reserva).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Peera Drama3 Thai GGUF | TTS + clonación de voz, 44,1 kHz | th, en (etiqueta lo) | Fish Audio Community License 1.0 | Hugging Face, GGUF único de 11,37 GiB |
| fishaudio/drama-3 (base) | TTS + clonación de voz, 44,1 kHz | no disponible | Fish Audio Community License 1.0 | Hugging Face |
| Otros modelos TTS tailandeses | no disponible | th | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia Fish Audio Community License 1.0 puede imponer restricciones al uso comercial; es necesario revisar el texto completo de la licencia antes de un despliegue en producción.
- El modelo está optimizado específicamente para tailandés e inglés; el rendimiento en otros idiomas (como el lao, presente en la etiqueta de idioma) no está documentado.
- No se dispone de información sobre sesgos del modelo ni sobre tasas de alucinación o artefactos de audio.
- El modo CPU es significativamente más lento y solo se recomienda como reserva.
- El rendimiento en GPU de 8-12 GB depende de disponer de 32 GB de RAM del sistema para el Smart GPU Expert Cache; con menos RAM la velocidad puede degradarse.
- La calidad de la clonación de voz depende de la muestra de referencia y puede plantear consideraciones éticas y legales sobre el uso de voces de terceros.
- El proyecto depende del motor `audio.cpp` (v0.9.8+) y del estudio Peera Drama3 Thai Studio, ambos mantenidos por el autor; cambios en esas dependencias pueden afectar al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/peerax11/peera-drama3-thai-gguf
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Motor audio.cpp: https://github.com/0xShug0/audio.cpp
- Estudio (ZIP): https://huggingface.co/peerax11/peera-drama3-thai-gguf/resolve/main/Peera-Drama3-Thai-Studio.zip?download=true
- Muestras de audio: https://huggingface.co/peerax11/peera-drama3-thai-gguf/resolve/main/samples/demo_01_story_male.mp3 (y demo_02, demo_03, demo_04 en la misma ruta)
- Licencia: https://huggingface.co/peerax11/peera-drama3-thai-gguf/blob/main/LICENSE
