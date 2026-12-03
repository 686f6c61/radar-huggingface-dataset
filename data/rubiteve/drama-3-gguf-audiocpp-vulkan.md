# RubiTeVe/Drama-3-GGUF-audiocpp-Vulkan

## Resumen

Drama-3-GGUF-audiocpp-Vulkan es una conversión comunitaria a GGUF del modelo de síntesis de voz `fishaudio/drama-3`, publicada por el usuario RubiTeVe. El objetivo es hacer viable la inferencia del modelo en una única GPU de consumo mediante el runtime audio.cpp con backend Vulkan, reduciendo los requisitos de memoria de los 44 GB del checkpoint oficial en PyTorch a unos 24,5 GB. No se trata de un lanzamiento oficial de Fish Audio.

El modelo base Drama 3 es un sistema de text-to-speech expresivo de Fish Audio, diseñado para generar voz con control de estilo a partir de descripciones textuales. Esta conversión conserva la arquitectura completa y la cabeza de salida, y cuantiza únicamente los pesos de los expertos del mixture-of-experts a Q4_K, dejando el backbone, los embeddings y la cabeza en Q8_0. El resultado es un fichero único de unos 24,6 GB.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un TTS de gran tamaño en hardware AMD con memoria unificada (Ryzen AI Max+ 395 con Radeon 8060S), alcanzando aproximadamente 1 segundo de proceso por segundo de audio generado, frente a los 15,6 segundos del checkpoint original sin optimizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Drama 3 de Fish Audio; pesos en formato GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base emplea mixture-of-experts, según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K en expertos enrutados, Q8_0 en backbone, embeddings y cabeza |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | GGUF (fichero `drama-3-light-Q4_K_S.gguf`, 24.603.392.288 bytes) |

## Arquitectura y entrenamiento

El modelo base `fishaudio/drama-3` (revisión `78e5ab79`, del 29 de octubre de 2026) es un sistema de text-to-speech de Fish Audio. Según la model card de la conversión, emplea una arquitectura con mixture-of-experts, ya que la cuantización se aplica específicamente a los "expertos enrutados" y se menciona el uso de `fused_moe` en las opciones de sesión. No se detalla en la información disponible el número total de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

El proceso de conversión consistió en descargar el checkpoint oficial, exportarlo a GGUF en F16 mediante el script `tools/community_models/convert_fish_drama3.py` de audio.cpp (commit `2597b300`) y cuantizarlo con `--expert` (el texto de la model card se corta en este punto). La innovación técnica principal es la combinación de cuantización selectiva (Q4_K solo en expertos, Q8_0 en el resto) con el backend Vulkan de audio.cpp, que permite ejecutar el modelo en GPUs AMD, NVIDIA e Intel. Se emplean las opciones de sesión `fish_drama3.cpu_expert_layers=0`, `fused_moe=true`, `device_sampling=true` y `kv_cache_alignment=256`.

## Capacidades

- Síntesis de voz (text-to-speech) expresiva a partir de texto.
- Diseño de voces a partir de descripciones textuales: la model card muestra dos voces (Mara y Teo) creadas desde una descripción, sin imitar a personas reales.
- Generación de audio multi-voz: escenas con dos interlocutores y diálogos tipo podcast.
- Narración de estilo audiolibro con un solo narrador.
- Generación de capítulos largos: se documenta un capítulo de 113 párrafos generado de extremo a extremo.
- Ejecución en GPUs AMD, NVIDIA e Intel mediante el backend Vulkan de audio.cpp.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Producción de audiolibros: el modelo mantiene una generación sostenida de aproximadamente 1,0 a 1,3 segundos de proceso por segundo de audio en capítulos largos (se documenta un capítulo de 113 párrafos), lo que lo hace adecuado para narrar textos extensos con una sola voz.
- Creación de podcasts con múltiples voces: las voces se pueden diseñar desde descripciones textuales, y la model card demuestra escenas de dos presentadores con diálogo fluido, útil para generar episodios ficticios o borradores de guion.
- Prototipado de doblaje y voces para medios: al permitir diseñar voces desde texto sin imitar personas reales, encaja en flujos de preproducción de animación o videojuegos donde se necesita una voz temporal antes del casting definitivo.
- Accesibilidad y lectura de documentos: la capacidad de narrar pasajes largos con calidad de audiolibro permite convertir artículos, informes o libros en audio para personas con dificultades de lectura.
- Generación de contenido educativo: escenas dialogadas entre dos voces permiten producir material formativo en formato conversación (pregunta-respuesta entre instructor y alumno).
- Despliegue en hardware AMD de consumo o estaciones compactas: al reducir los requisitos a unos 24,5 GB de memoria gráfica y funcionar sobre Vulkan, permite montar un servicio de TTS local en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, sin depender de GPUs de datacenter.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se midieron en una máquina AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 128 GB de memoria unificada, Linux y audio.cpp Vulkan (RADV), sobre un mismo pasaje de 214 palabras:

| Runtime y precisión | Segundos por segundo de voz | Memoria gráfica |
|---|---:|---:|
| PyTorch oficial, FP8 weight-only | 15,6 | 44 GB |
| PyTorch con ajuste AMD | 2,15 | 45 GB |
| audio.cpp, este fichero (expertos Q4_K) | 1,05 | 24,5 GB |
| audio.cpp, expertos Q8_0 | 1,21 | 40 GB |

Pruebas adicionales documentadas:

| Prueba | Resultado |
|---|---|
| Escena de 4 párrafos (34 s de voz) | 0,96 s por segundo de voz, GPU al 92 % de uso |
| Capítulo de 8 párrafos, 435 palabras | 152 s de voz; a partir de la primera escena, 1,0 a 1,3 s por segundo de voz |
| Capítulo de 113 párrafos | aproximadamente 1,3 s de tiempo real por segundo de voz, de extremo a extremo |
| Verificación de dicción (reconocimiento de voz sobre cada toma) | todas las palabras del guion reconocidas; una variante ortográfica ("harbour" oído como "harbor") |

No se han publicado resultados de benchmarks estándar (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que se trata de un modelo de síntesis de voz.

## Requisitos de hardware

- VRAM estimada: unos 24,5 GB de memoria gráfica para narración de una sola voz; hasta 28,8 GiB de memoria mapeada a GPU en la escena de dos voces más grande.
- Recomendación del autor: tarjeta gráfica o sistema de memoria unificada con al menos 32 GB disponibles para la GPU.
- GPU recomendadas: se han medido resultados en una Radeon 8060S (gfx1151) integrada en un Ryzen AI Max+ 395 con 128 GB de memoria unificada. El backend Vulkan es compatible con GPUs AMD, NVIDIA e Intel, aunque no se aportan cifras para otras tarjetas.
- ¿Cabe en GPU de consumo? No en tarjetas con 24 GB o menos de VRAM dedicada; sí en sistemas de memoria unificada con 32 GB o más disponibles para la GPU.
- Opciones de despliegue: audio.cpp compilado con Vulkan y el backend `fish_drama3` (por ejemplo, `audiocpp_server`). Los runtimes GGUF de propósito general como llama.cpp no pueden cargar este fichero.
- Latencia y throughput: aproximadamente 1,05 s de proceso por segundo de voz en estado estacionario; de 2,8 a 3,6 s de tiempo real por segundo de voz de extremo a extremo en una aplicación completa (arranque del servidor, carga del modelo, escenas y comprobaciones incluidas). La primera carga desde un disco externo lento tardó unos tres minutos.
- Almacenamiento: el fichero GGUF ocupa unos 24,6 GB; se recomienda SSD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-GGUF-audiocpp-Vulkan (esta conversión) | no disponible | no disponible | 1,05 s por segundo de voz (Vulkan, Q4_K) | Fish Audio Community License 1.0 | GGUF en Hugging Face |
| fishaudio/drama-3 (checkpoint oficial) | no disponible | no disponible | 15,6 s por segundo de voz (PyTorch FP8); 2,15 s con ajuste AMD | Fish Audio Community License 1.0 | PyTorch en Hugging Face |
| Drama-3 GGUF Q8_0 (audio.cpp) | no disponible | no disponible | 1,21 s por segundo de voz; 40 GB de memoria | Fish Audio Community License 1.0 | GGUF en Hugging Face |

No se dispone en la información proporcionada de datos sobre otros modelos de TTS comparables (parámetros, contexto o benchmarks) para ampliar la comparativa.

## Limitaciones y advertencias

- Es una conversión comunitaria, no una versión oficial de Fish Audio; el autor indica que Fish Audio no patrocina ni respalda esta conversión.
- Los requisitos de memoria siguen siendo altos: unos 24,5 GB de VRAM en el mejor caso, con picos de 28,8 GiB, por lo que no cabe en GPUs de consumo con 24 GB o menos de memoria dedicada.
- Solo es compatible con audio.cpp con backend Vulkan; no se puede cargar en llama.cpp ni en otros runtimes GGUF de texto.
- El texto de la model card se interrumpe en el paso de cuantización (`--expert`), por lo que no se detalla la receta completa de cuantización.
- No se especifican los idiomas soportados ni el tamaño de contexto del modelo.
- La licencia Fish Audio Community License 1.0 impone condiciones de uso que deben revisarse antes de cualquier explotación comercial; no es una licencia de código abierto estándar.
- Riesgo de alucinación o de errores de pronunciación: la propia model card documenta una variante ortográfica detectada por reconocimiento de voz ("harbour" oído como "harbor").
- Las cifras de rendimiento proceden de una única máquina (Ryzen AI Max+ 395, Radeon 8060S, Linux, RADV) y no son extrapolables a otro hardware.
- No se documentan sesgos del modelo base en la información disponible.

## Enlaces

- [RubiTeVe/Drama-3-GGUF-audiocpp-Vulkan en Hugging Face](https://huggingface.co/RubiTeVe/Drama-3-GGUF-audiocpp-Vulkan)
- [fishaudio/drama-3 (modelo base)](https://huggingface.co/fishaudio/drama-3)
- [Repositorio audio.cpp](https://github.com/0xShug0/audio.cpp)
- [Guía de Drama 3 en audio.cpp](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/fish_drama3.md)
- [Fichero GGUF](https://huggingface.co/RubiTeVe/Drama-3-GGUF-audiocpp-Vulkan/resolve/main/drama-3-light-Q4_K_S.gguf)
