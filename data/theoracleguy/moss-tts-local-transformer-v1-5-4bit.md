# theoracleguy/MOSS-TTS-Local-Transformer-v1.5-4bit

## Resumen

MOSS-TTS-Local-Transformer-v1.5-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de síntesis de voz OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5, publicada por el usuario theoracleguy. Se trata de un sistema text-to-speech orientado a generación de voz de alta fidelidad, clonación de voz zero-shot, narración de formato largo y síntesis en streaming, pensado para ejecutarse en local sobre Apple Silicon (macOS) mediante la librería `mlx` y el ecosistema `mlx-audio`.

El modelo original se apoya en un backbone Qwen3 combinado con una arquitectura de transformer local y el tokenizador de audio MOSS Audio Tokenizer v2, y genera audio estéreo nativo a 48 kHz. La versión 4-bit reduce el espacio de almacenamiento y la memoria de pesos (el repositorio ocupa 2,6 GB) para hacer viable la inferencia en equipos Apple Silicon compatibles, sin depender de servicios en la nube.

Su relevancia actual radica en que ofrece una alternativa offline y privada a plataformas comerciales de generación de voz, con soporte declarado de 31 idiomas en el modelo base y licencia Apache 2.0, lo que facilita su integración en productos y flujos de producción de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer local con backbone Qwen3 y MOSS Audio Tokenizer v2 (etiqueta `moss_tts_local`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | 31 idiomas en el modelo base: ar, yue, zh, cs, da, nl, en, fi, fr, de, el, he, hi, hu, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card describe el modelo original como un sistema de síntesis de voz construido sobre un backbone Qwen3 y una arquitectura de transformer local, acoplado al MOSS Audio Tokenizer v2 para la representación y decodificación del audio. La salida es audio estéreo nativo a 48 kHz, lo que sitúa al modelo en el segmento de alta fidelidad frente a generadores a 16 o 24 kHz. El checkpoint publicado es una conversión cuantizada a 4 bits en formato MLX del modelo base de OpenMOSS-Team, con el objetivo explícito de reducir el almacenamiento y la memoria de pesos para inferencia local en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se detallan innovaciones concretas de decodificación (por ejemplo, decodificación especulativa) más allá del soporte de generación en streaming mencionado en la model card. La model card asocia el modelo a un artículo con identificador arXiv 2603.18090, que no se ha podido consultar en la información proporcionada.

## Capacidades

- Generación de voz de alta fidelidad a 48 kHz en estéreo.
- Clonación de voz zero-shot a partir de grabaciones de referencia autorizadas.
- Síntesis multilingüe con 31 idiomas en el modelo base (entre ellos español, inglés, chino, japonés, coreano, alemán, francés, italiano, ruso y portugués).
- Generación en streaming, adecuada para reproducción en tiempo real o por fragmentos.
- Narración de formato largo para audiolibros, documentales y guiones extensos.
- Generación de diálogos con múltiples hablantes (podcasts, entrevistas, conversaciones entre personajes).
- Doblaje multilingüe mediante flujos basados en subtítulos.
- Ejecución completamente offline en el dispositivo, sin servicios en la nube.
- Integración con la aplicación OpenVox AI (Mac y Windows) para uso sin programación.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso; el modelo es exclusivamente de síntesis de voz.

## Casos de uso

- Audiolibros y narración de formato largo: el modelo está diseñado para generar audio de guiones extensos con consistencia de voz, y su salida a 48 kHz estéreo reduce la necesidad de posprocesado para publicaciones comerciales.
- Doblaje multilingüe de vídeo: combinando el modelo con un flujo de subtítulos se pueden generar pistas de voz en los 31 idiomas soportados por el modelo base, manteniendo la voz clonada del hablante original.
- Producción de podcasts y diálogos: la generación de conversaciones multi-hablante permite construir entrevistas o ficciones sonoras con varias voces clonadas en una misma sesión local.
- Asistentes de voz offline y privados: al ejecutarse íntegramente en Apple Silicon sin conexión, es adecuado para aplicaciones donde los guiones y las grabaciones de referencia no deben salir del dispositivo.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o correos a voz mediante síntesis en streaming, con latencia baja al generar por fragmentos.
- Prototipado de voces para videojuegos y animación: la clonación zero-shot permite iterar sobre personajes con grabaciones de referencia cortas antes de contratar locución final.
- Integración en pipelines de audio en macOS: la librería `mlx` y el formato MLX permiten invocar el modelo desde scripts de Python en flujos de generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 2,6 GB en disco, lo que da una cota superior del espacio de pesos en formato 4-bit; la VRAM/memoria unificada necesaria para inferencia es mayor por el estado del tokenizador de audio y los búferes de generación.
- Plataforma objetivo: Apple Silicon (macOS). La model card indica explícitamente que este checkpoint MLX está pensado para Macs con Apple Silicon.
- No se especifican modelos concretos de chip (M1, M2, M3, M4) ni cantidades mínimas de memoria unificada.
- No se indica compatibilidad con GPU NVIDIA ni con CUDA; el formato MLX no es directamente portable a ese entorno.
- Opciones de despliegue: librería `mlx` / `mlx-audio` en Python, y la aplicación de escritorio OpenVox AI (Mac y Windows, esta última con backends compatibles con la plataforma).
- No se proporcionan datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TTS-Local-Transformer-v1.5-4bit (este) | no disponible | no disponible | 48 kHz estéreo | Apache 2.0 | MLX, Apple Silicon |
| OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5 | no disponible | no disponible | 48 kHz estéreo | Apache 2.0 | Checkpoint original, sin cuantizar |
| Alternativas comerciales de TTS en la nube (p. ej. ElevenLabs) | no disponible | no disponible | no disponible | Propietaria | Servicio en la nube |

La comparativa con otros modelos open source de TTS no está disponible en la información proporcionada; no se han encontrado datos de parámetros, contexto ni benchmarks de alternativas en la búsqueda realizada.

## Limitaciones y advertencias

- No se han publicado datos de sesgos del modelo; al ser un sistema de clonación de voz, existe riesgo de uso indebido para suplantación de identidad si no se aplican controles sobre las grabaciones de referencia.
- Riesgo de alucinación no evaluado: no hay información sobre errores de pronunciación, omisiones de texto o artefactos en pasajes largos.
- La longitud de contexto no está documentada, por lo que el comportamiento en guiones muy extensos debe validarse empíricamente.
- La model card está orientada a promocionar la aplicación OpenVox AI; parte del contenido tiene carácter comercial y debe contrastarse con la documentación del modelo base.
- El checkpoint está limitado a Apple Silicon; no es directamente utilizable en entornos Linux con GPU NVIDIA sin una conversión adicional.
- Aunque la licencia es Apache 2.0, la clonación de voz puede estar sujeta a normativa sobre derechos de imagen y voz en distintas jurisdicciones; el uso comercial de voces clonadas requiere consentimiento del hablante original.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir del tamaño del repositorio.
- Los datos de benchmarks y de rendimiento no están disponibles, por lo que no se puede comparar objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/MOSS-TTS-Local-Transformer-v1.5-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5
- Artículo asociado (arXiv): https://arxiv.org/abs/2603.18090
- OpenVox AI: https://openvoxai.com/
- OpenVox AI para Mac: https://openvoxai.com/text-to-speech-for-mac
- OpenVox AI para Windows: https://openvoxai.com/offline-tts-for-windows
- Guía del modelo en OpenVox: https://openvoxai.com/models/moss-tts-1-5
- Tutorial de ejecución local: https://openvoxai.com/blog/moss-tts-1-5-local-voice-cloning
- Catálogo de modelos de OpenVox: https://openvoxai.com/models
- Precios de OpenVox: https://openvoxai.com/pricing
- Repositorio MLX: https://github.com/ml-explore/mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
