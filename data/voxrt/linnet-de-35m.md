# VoxRT/linnet-de-35m

## Resumen

Linnet `linnet-de-35m` es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por VoxRT, diseñado para ejecución local en dispositivos ("on-device") con capacidad de streaming. Se distribuye como pesos de un modelo autorregresivo de flujo que emite un latente continuo de 48 dimensiones cada 80 ms (dos tramas de códec de 24 dimensiones a 25 Hz) y un decodificador neuronal de estilo Vocos que convierte los latentes en audio a 24 kHz. El repositorio indica 41 M de parámetros y un tamaño de 0,3 GB.

Su relevancia radica en que ofrece una alternativa ligera y de código abierto (Apache-2.0) para TTS en alemán con runtime en Rust y bindings para Linux C, Python (`linnet-tts`), Android (AAR) e iOS (Swift package), lo que permite integrarlo en aplicaciones móviles y sistemas embebidos sin depender de servicios en la nube. El modelo incluye normalización de texto en alemán (por ejemplo, expandir "16:30" a "sechzehn Uhr dreißig") y cuatro voces integradas (dos femeninas y dos masculinas).

La versión publicada es un espejo del release `weights-de-v1` del repositorio GitHub de LinnetTTS, con ficheros idénticos byte a byte y sumas SHA256 verificables. Requiere el runtime `linnet-tts` 0.4.0 o superior, ya que el fichero de pesos declara el idioma (`lang: de`) y el hash del tokenizador, y las versiones anteriores no aplican la normalización alemana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo de flujo con decodificador de códec neuronal estilo Vocos |
| Parametros totales | 41 M (según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (runtime) y fp32 (referencia PyTorch) |
| Idiomas soportados | alemán (`de`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`linnet-de-35m.fp16.safetensors`, `linnet-de-35m.safetensors`) |

Datos adicionales de la model card: frecuencia de muestreo de 24 kHz, emisión de un latente de 48 dimensiones cada 80 ms (dos tramas de códec de 24 dimensiones a 25 Hz), tokenizador SentencePiece alemán (`tokenizer.model`), `default_cfg` 1.0 (guidance destilada en el modelo), y cuatro voces integradas en formato NumPy float32 con forma `[T, 48]`.

## Arquitectura y entrenamiento

Linnet es un modelo autorregresivo de flujo que genera, paso a paso, un latente continuo de 48 dimensiones por cada 80 ms de audio, con una única evaluación de flujo por paso. Ese latente se interpreta como dos tramas de códec de 24 dimensiones a 25 Hz y se decodifica mediante un decodificador neuronal de estilo Vocos que produce audio a 24 kHz. El modelo comparte runtime y decodificador de códec con el modelo inglés `linnet-en-35m`, pero no el tokenizador: cada idioma tiene su propio modelo SentencePiece.

El fichero de pesos declara metadatos que el runtime utiliza para configurar la inferencia: el idioma (`lang: de`, que selecciona el normalizador de texto alemán), el hash del tokenizador (`tokenizer_sha256`) y los valores por defecto de muestreo (`default_cfg` 1.0). La guía de condicionamiento (classifier-free guidance) está destilada en el modelo, de modo que no requiere doble pasada en inferencia. El repositorio no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Síntesis de voz en alemán a 24 kHz con salida en streaming (un latente cada 80 ms).
- Normalización de texto en alemán: expansión de horas, números y símbolos monetarios (por ejemplo, "16:30" se pronuncia "sechzehn Uhr dreißig" y "19,99 €" como "neunzehn Euro neunundneunzig").
- Cuatro voces integradas: `linnet-de-f1`, `linnet-de-f2` (femeninas) y `linnet-de-m1`, `linnet-de-m2` (masculinas).
- Control de muestreo mediante `temp`, `cfg` y `seed`; el umbral de EOS y el `cfg` por defecto provienen de los pesos.
- Soporte de voces personalizadas mediante clonación a partir de una grabación corta a través de VoxRT Studio (el codificador de voz no forma parte del release).
- Ejecución on-device con runtime en Rust y bindings para Linux C, Python, Android e iOS.
- No dispone de capacidades de visión, audio de entrada, tool calling ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en aplicaciones móviles Android e iOS: el modelo se integra mediante el AAR de Android o el Swift package de iOS y sintetiza respuestas en alemán en streaming, con latencia baja al emitir latentes cada 80 ms y sin conexión a la nube.
- Lectura de notificaciones y accesibilidad: la normalización alemana permite leer en voz alta horas, importes y números de forma natural, lo que resulta adecuado para lectores de pantalla y alertas del sistema.
- Sistemas de megafonía y anuncios en transporte: la expansión correcta de "Gleis 7" o "16:30" y la disponibilidad de voces masculinas y femeninas permiten generar anuncios de estación o aeropuerto de forma automática.
- Atención al cliente telefónica en alemán: el streaming de audio facilita respuestas de baja latencia en IVR y contestadores, y el runtime en Rust reduce el consumo de recursos en servidores de borde.
- Generación de audiolibros y contenido bajo demanda: con 41 M de parámetros y pesos fp16, el modelo puede ejecutarse en CPU y generar narraciones por lotes con control de semilla para reproducibilidad.
- Integración en pipelines de CI/CD para pruebas de voz: el wheel de Python `linnet-tts` permite sintetizar clips de referencia en tests automatizados y comparar su md5 con el valor publicado en `MANIFEST.json`.
- Prototipado de interfaces conversacionales en alemán: el tamaño reducido y la licencia Apache-2.0 permiten incrustar el modelo en productos comerciales cerrados sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye clips de ejemplo con las cuatro voces y dos frases (una genérica y otra con horas, números y moneda) para demostrar la normalización de texto, pero no reporta métricas objetivas como MOS, WER ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 41 M de parámetros, los pesos fp16 ocupan aproximadamente 82 MB y los fp32 unos 164 MB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna (RTX 4090, A100, H100) es sobrada, y el caso de uso principal es la ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en dispositivos móviles, según los bindings publicados (Android AAR, iOS Swift package).
- Opciones de despliegue: runtime en Rust de LinnetTTS (0.4.0 o superior), wheel de Python `linnet-tts`, binding C para Linux, AAR de Android y Swift package de iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la demo Space ejecuta el modelo inglés en CPU y que el streaming emite un latente cada 80 ms, pero no publica cifras de latencia ni de factor de tiempo real.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos TTS en la información disponible. Como referencia estructural, el propio repositorio menciona el modelo hermano `VoxRT/linnet-en-35m` (inglés, mismo runtime y decodificador de códec, tokenizador distinto), pero no ofrece métricas comparativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxRT/linnet-de-35m | 41 M | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face y GitHub |
| VoxRT/linnet-en-35m | no disponible (misma familia) | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta alemán; el tokenizador y el normalizador están específicos para `de` y el runtime rechaza un tokenizador que no coincida con el hash declarado en los pesos.
- Requiere `linnet-tts` 0.4.0 o superior; versiones anteriores no leen el campo de idioma y tokenizan el texto alemán sin normalización, lo que degrada la pronunciación de números y horas.
- El codificador de voz no forma parte del release; las voces personalizadas generadas con VoxRT Studio se rigen por unos términos específicos distintos de la licencia Apache-2.0 del modelo.
- La licencia Apache-2.0 permite uso comercial y redistribución, pero exige incluir la licencia, marcar los ficheros modificados, conservar los avisos de copyright, patentes, marcas y atribución, y transmitir las atribuciones de `NOTICE` (sección 4 de la licencia).
- No se han publicado benchmarks objetivos (MOS, WER, latencia), por lo que la calidad de síntesis no puede evaluarse más allá de los clips de ejemplo.
- Riesgo de alucinación y sesgos: no hay información publicada sobre sesgos de las voces integradas ni sobre el comportamiento ante texto fuera de dominio o caracteres no alemanes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación comunitaria.
- El tamaño del repo es de 0,3 GB, mayor que el de los pesos en sí, debido a los ficheros auxiliares (tokenizador, voces, ejemplos y sumas de verificación).

## Enlaces

- Hugging Face: https://huggingface.co/VoxRT/linnet-de-35m
- Modelo inglés: https://huggingface.co/VoxRT/linnet-en-35m
- Demo Space: https://huggingface.co/spaces/VoxRT/linnet-tts
- Repositorio GitHub: https://github.com/VoxRT/LinnetTTS
- VoxRT Studio (voces personalizadas): https://app.voxrt.com/signup?product=linnet
- Términos de voces personalizadas: https://app.voxrt.com/terms#custom-voices
- Ejemplos de audio: https://huggingface.co/VoxRT/linnet-de-35m/resolve/main/examples/linnet-de-f1_plain.wav (y equivalentes para `f1_numbers`, `f2_plain`, `f2_numbers`, `m1_plain`, `m1_numbers`, `m2_plain`, `m2_numbers`)
