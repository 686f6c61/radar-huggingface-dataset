# PageEcho/phonon-31m-en-coreml

## Resumen

Phonon 31m (English) es un modelo de síntesis de voz (text-to-speech) de 31 millones de parámetros desarrollado originalmente por Gradium, empaquetado en formato Core ML por PageEcho para su ejecución en el Neural Engine de dispositivos Apple. El modelo genera audio de voz a 24 kHz mono a partir de texto en inglés, sin necesidad de conexión de red, lo que lo hace adecuado para aplicaciones de lectura en voz alta totalmente offline en iOS, iPadOS y macOS. Esta ficha describe la versión Core ML alojada en el repositorio `PageEcho/phonon-31m-en-coreml`, que es un espejo del bundle oficial publicado por Gradium en su release v0.8.0 de `xn-ptts`.

El modelo sigue una arquitectura de transformer con flow-matching que predice latentes de audio desde texto, frame a frame (80 ms por frame), y un decodificador del códec Mimi (de Kyutai) que convierte esos latentes en audio PCM. Está construido sobre Pocket TTS y Mimi, ambos de Kyutai. Incluye 37 voces en inglés (estadounidense y británico) generadas mediante Voice Design, ninguna de ellas grabación de una persona real.

Su relevancia actual radica en que demuestra que un modelo TTS de calidad razonable puede ejecutarse íntegramente en el Neural Engine de un iPhone con un consumo de memoria moderado (unos 95 MB residentes según el autor original, cifra no verificada por PageEcho) y con latencia baja tras la compilación inicial de Core ML. La licencia Apache 2.0 tanto del modelo como de las voces facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow-matching para predicción de latentes de audio + decodificador Mimi (códec neuronal de Kyutai) |
| Parametros totales | 31M (sin contar el códec de audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1200 (contexto del transformer flow-matching, según nombre del paquete `flow-c1200`) |
| Tipos de cuantizacion | no disponible (bundle Core ML con pesos en `.mlpackage` y `host.safetensors`; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | inglés (variantes US y UK) |
| Licencia | Apache 2.0 (modelo y voces) |
| Formato de pesos | Core ML (`.mlpackage`), safetensors para pesos de host y embeddings de voz |

## Arquitectura y entrenamiento

El modelo es un transformer de flow-matching que, dado un texto tokenizado, predice latentes de audio de forma autorregresiva a nivel de frame, con un frame de 80 ms. Estos latentes se decodifican a audio PCM de 24 kHz mono mediante el decodificador Mimi de Kyutai. La arquitectura se apoya en Pocket TTS (de Kyutai) como base para el componente de síntesis. El bundle Core ML separa el transformer (`flow-c1200.mlpackage`, 55,6 MB) del decodificador Mimi (`mimi-c266.mlpackage`, 41,3 MB), y mantiene en el lado CPU ciertos pesos en `host.safetensors` (8,3 MB).

No se dispone de información detallada sobre el dataset de entrenamiento (número de tokens, composición, si hubo RLHF o DPO) en la información proporcionada. Las voces se generaron con Voice Design de Gradium, lo que implica que son sintéticas y no grabaciones de personas reales. El bundle no incluye codificador de hablante, por lo que no es posible la clonación de voz. Los checkpoints de origen son `gradium/phonon-31m-en@92741c5b` y `gradium/phonon-voices@da6c9ec0`. La innovación técnica destacable es la ejecución íntegra en Neural Engine vía Core ML, con compilación en el primer arranque y streaming de audio por chunks.

## Capacidades

- Síntesis de voz a partir de texto en inglés (US y UK), con salida a 24 kHz mono en PCM float.
- 37 voces predefinidas: 6 femeninas US, 6 masculinas US, 7 femeninas UK, 6 masculinas UK y 12 voces de personaje (fantasía, narración).
- Generación de audio en streaming: el runtime permite iterar sobre chunks de audio mientras se sigue sintetizando el resto.
- Ejecución totalmente offline en dispositivo, sin llamadas de red tras la descarga inicial del bundle.
- Ejecución en Neural Engine de iPhone, iPad y Mac (y en CPU en el simulador de iOS sobre Mac con Apple silicon).
- No soporta clonación de voz (no hay codificador de hablante).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS puro).
- No soporta otros idiomas distintos del inglés en este bundle (los modelos 40m de Gradium para francés, alemán, español, portugués y multilingüe son CC BY-NC 4.0 y no forman parte de este repositorio).

## Casos de uso

- Lectura en voz alta de libros y documentos en apps iOS/iPadOS: PageEcho lo usa como motor de voz de su app de lectura offline; el modelo sintetiza párrafos completos en el dispositivo sin enviar texto a servidores, lo que preserva la privacidad del contenido.
- Audiolibros y contenido largo con streaming: gracias a la API `stream`, la app puede empezar a reproducir audio mientras el resto se sigue generando, reduciendo el tiempo hasta el primer sonido (unos 4,6 s tras instalación limpia en iPhone 15 Pro, inmediato en arranques posteriores).
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o apps de asistencia que necesitan síntesis local con baja latencia y sin dependencia de red.
- Narración de contenido de fantasía y ficción: las 12 voces de personaje (Fairy Godmother, Sir Bramwell, Captain Silas Blackwater, etc.) permiten dar variedad a la narración de cuentos y novelas.
- Aprendizaje de idiomas: reproducción de texto en inglés US y UK con distintas voces para practicar comprensión auditiva, funcionando offline en el dispositivo.
- Prototipado de interfaces de voz en macOS: el bundle puede cargarse en el simulador de iOS sobre un Mac con Apple silicon (compilación y carga en 1,85 s, factor de tiempo real 0,30–0,35 en CPU) para desarrollo y pruebas sin necesidad de dispositivo físico.
- Aplicaciones de kiosco o demos offline: cualquier app que requiera TTS embebido sin conectividad, con un bundle de 115,2 MB y sin dependencias de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los benchmarks de la model card original (`gradium/phonon-31m-en#benchmarks`) para resultados de pruebas de escucha y word-error-rate, pero no se incluyen cifras en la información proporcionada.

Las únicas mediciones disponibles son de rendimiento de ejecución, realizadas por PageEcho el 3 de diciembre de 2026 con el bundle y el runtime xn-ptts 0.8.0, en ejecuciones únicas por dispositivo (no constituyen un benchmark):

| Escenario | Medición |
|---|---|
| iPhone 15 Pro, Neural Engine, build release: descarga del bundle completo por Wi-Fi | ~55 s |
| iPhone 15 Pro: primer sonido tras instalación limpia (incluye compilación Core ML) | ~4,6 s |
| iPhone 15 Pro: arranque tras cerrar y reabrir la app (modelos ya compilados en disco) | inmediato, sin espera apreciable |
| iPhone 15 Pro: reproducción con pantalla bloqueada | síntesis y reproducción continuaron durante los 3 minutos observados |
| Simulador iOS en Mac Apple silicon, solo CPU: compilación y carga | 1,85 s |
| Simulador iOS en Mac Apple silicon, solo CPU: síntesis de 4,48 s de audio | 1,35–1,57 s (factor de tiempo real 0,30–0,35, ~3× más rápido que tiempo real) |

No medidos aún: velocidad de síntesis y memoria en Neural Engine como cifras, reproducción en segundo plano más allá de 3 minutos, y dispositivos anteriores al iPhone 15 Pro. El autor original declara ~95 MB de memoria residente para un modelo cargado, cifra no verificada por PageEcho.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos comparables de la misma categoría (TTS de tamaño similar u orientados a ejecución en dispositivo). Los modelos 40m de Gradium (francés, alemán, español, portugués, multilingüe) son de la misma familia pero con licencia CC BY-NC 4.0 y no se detallan sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés (US y UK); no hay soporte de otros idiomas en este bundle.
- No puede clonar voces: el bundle carece de codificador de hablante.
- Las 37 voces son sintéticas (Voice Design de Gradium), no grabaciones de personas reales; pueden existir sesgos de prosodia o naturalidad no documentados.
- Riesgo de alucinación o errores de pronunciación en texto fuera de dominio (nombres propios, siglas, texto técnico) no cuantificado en la información disponible.
- El bundle ocupa 115,2 MB en 46 archivos; tras la compilación Core ML en el primer arranque, el tamaño instalado crece aproximadamente al doble de la descarga, y la carpeta del bundle debe ser escribible.
- La compilación inicial de Core ML añade latencia en el primer arranque (~4,6 s en iPhone 15 Pro con instalación limpia).
- No se han medido rendimiento ni memoria en dispositivos anteriores al iPhone 15 Pro; el soporte en hardware más antiguo no está verificado.
- No se ha verificado la reproducción en segundo plano más allá de 3 minutos.
- La cifra de ~95 MB de memoria residente procede del autor original y no ha sido comprobada por PageEcho.
- Licencia Apache 2.0 para modelo y voces, lo que permite uso comercial, pero conviene revisar los términos del runtime `xn-ptts` y de las dependencias (Pocket TTS, Mimi) por separado.
- Este repositorio es un espejo del bundle oficial; la fuente de verdad es el release v0.8.0 de `gradium-ai/xn-ptts`. Se recomienda descargar en la revisión verificada `33f587f88fbc8794b68c1b74ff21df23e0c2e780`.
- El zip original tiene SHA-256 `843f9b39bed2068861777b121f12b9a233c2595d0175317ed2f12c55ea78217f`; conviene verificar la integridad tras la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PageEcho/phonon-31m-en-coreml
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Benchmarks del modelo original: https://huggingface.co/gradium/phonon-31m-en#benchmarks
- Voces y muestras: https://huggingface.co/gradium/phonon-voices
- Release oficial del bundle (xn-ptts v0.8.0): https://github.com/gradium-ai/xn-ptts/releases/tag/v0.8.0
- Runtime xn-ptts: https://github.com/gradium-ai/xn-ptts
- Guía del módulo Swift PhononTTS: https://github.com/gradium-ai/xn-ptts/blob/main/ios/PhononTTS/README.md
- Pocket TTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- App PageEcho en App Store: https://apps.apple.com/app/id6755965837
