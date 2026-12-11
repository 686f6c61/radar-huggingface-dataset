# ysrdevs/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario ysrdevs. Su propósito es ejecutar transcripción de voz completamente en local sobre Apple Silicon (macOS 15 o superior) sin conexión a red, aprovechando el framework Core ML de Apple. El modelo base lo desarrolla Cohere Labs y esta conversión lo cuantiza a pesos de 8 bits para reducir el peso en disco a 2,1 GB.

La arquitectura es un modelo encoder-decoder de reconocimiento de voz exportado como tres programas Core ML independientes: un frontend de extracción de características log-mel, un encoder de audio con proyecciones de atención cruzada y un decoder autorregresivo de texto que genera un token por llamada. Soporta 14 idiomas con detección automática de idioma y produce salida con puntuación y mayúsculas, en modo literal o limpio.

Es relevante para desarrolladores que necesitan ASR privado y de baja latencia en aplicaciones de escritorio macOS, ya que elimina la dependencia de servicios en la nube y permite procesar audio sensible sin salir del dispositivo. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento de voz, exportado como tres programas Core ML (Frontend, Encoder8, Decoder8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 35 segundos por fragmento (560.000 muestras a 16 kHz); salida limitada a 512 tokens |
| Tipos de cuantizacion | Pesos de 8 bits (paleta k-means por tensor en el encoder; lineal simetrica por canal en el decoder); activaciones float16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas, con deteccion automatica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML: `.mlmodelc` compilado y `.mlpackage`; vocabulario en `vocab.json`; especificacion en `spec.json`; filtros mel en `mel_filters.f32` |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder clasico para ASR. El frontend (`Frontend`, 3,5 MB, float32) convierte audio mono a 16 kHz en características log-mel. El encoder (`Encoder8`, 2,0 GB, pesos de 8 bits con paleta k-means por tensor) procesa esas características y genera las proyecciones de atención cruzada `cross_k` y `cross_v`, ambas de forma (8, 8, 438, 128), junto con una máscara. El decoder (`Decoder8`, 135 MB, pesos de 8 bits lineales simétricos por canal) es autorregresivo y genera un token por llamada, manteniendo la caché de autoatención en un `MLState` de Core ML con 16 búferes de estado. La decodificación es voraz (greedy) y se detiene con el token de fin de texto (id 3).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta conversión no detalla el proceso de entrenamiento original; solo describe el proceso de exportación y cuantización. La innovación técnica destacable es el uso de modelos con estado (`MLState`) en Core ML para la caché del decoder, lo que permite decodificación incremental eficiente en dispositivo, y la separación en tres programas para asignar unidades de cómputo distintas (CPU para frontend y decoder, CPU+GPU para el encoder).

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma (id 21).
- Salida con puntuación y mayúsculas.
- Dos modos de salida: literal (verbatim) y limpio (cleaned up), seleccionables mediante el token de prompt correspondiente (221 o 222).
- Procesamiento totalmente offline en macOS 15 o superior sobre Apple Silicon.
- Entrada de audio mono a 16 kHz, en ventanas de hasta 35 segundos.
- Decodificación voraz con caché de estado persistente entre tokens.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo especializado exclusivamente en ASR.
- No se mencionan capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones en local: la aplicación captura audio del micrófono, lo divide en ventanas de hasta 35 segundos y usa el modelo para generar actas con puntuación, sin enviar audio a servidores externos.
- Subtitulado de vídeo en macOS: integración en herramientas de edición que transcriben pistas de audio y generan subtítulos en cualquiera de los 14 idiomas soportados, con detección automática del idioma de origen.
- Dictado por voz en aplicaciones de escritorio: el modelo se invoca desde un servicio Swift que recibe fragmentos de audio del usuario y devuelve texto limpio para insertar en campos de texto, aprovechando la latencia baja de la inferencia en dispositivo.
- Archivado y búsqueda de notas de voz: un pipeline que transcribe grabaciones históricas por lotes y las indexa para búsqueda textual, ejecutándose de noche en un Mac sin coste de API.
- Cumplimiento y privacidad en sectores regulados: despachos legales o clínicas que necesitan transcribir conversaciones confidenciales pueden usar el modelo porque el audio nunca abandona el dispositivo.
- Accesibilidad: aplicaciones de asistencia que transcriben en tiempo real el audio del sistema o del entorno para personas con discapacidad auditiva, con salida en el idioma detectado automáticamente.
- Transcripción multilingüe de pódcasts: el modelo detecta el idioma de cada ventana y produce texto con mayúsculas y puntuación, adecuado para generar transcripciones publicables sin revisión manual extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el encoder ocupa 2,0 GB y el decoder 135 MB en pesos de 8 bits; el frontend 3,5 MB. En Apple Silicon la memoria es unificada, por lo que se necesita al menos unos 2,5-3 GB de RAM libre para cargar los tres modelos y operar.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores). El encoder se ejecuta con `.cpuAndGPU`; el frontend y el decoder con `.cpuOnly`.
- No está pensado para GPU de NVIDIA ni AMD; es una conversión específica de Core ML para Apple.
- Cabe en cualquier Mac con Apple Silicon y macOS 15 o superior; no se especifica un mínimo de núcleos.
- Opciones de despliegue: Core ML nativo mediante `MLModel(contentsOf:)` en Swift; también se puede usar desde Python con coremltools para conversión o validación, aunque la inferencia en producción está orientada a Swift/macOS.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación es token a token con una llamada al decoder por token, lo que condiciona la latencia según la longitud de la transcripción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (este) | no disponible | 35 s por ventana | 14 | Apache 2.0 | Hugging Face, Core ML |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por ventana | ~99 | MIT | Hugging Face, múltiples runtimes |
| Whisper small | 244 M | 30 s por ventana | ~99 | MIT | Hugging Face, múltiples runtimes |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | 14 | Apache 2.0 | Hugging Face |

La comparación con Whisper es la más directa por categoría (ASR multilingüe encoder-decoder). Whisper ofrece más idiomas y un ecosistema de despliegue más amplio (llama.cpp, faster-whisper, WhisperKit), mientras que esta conversión está optimizada para Core ML en Apple Silicon con pesos de 8 bits y un tamaño en disco de 2,1 GB. No se dispone de datos de precisión (WER) para comparar rendimiento real entre ambos.

## Limitaciones y advertencias

- Ventana máxima de 35 segundos por fragmento: audios más largos deben dividirse, lo que puede cortar palabras en los límites si no se solapan los fragmentos.
- Salida limitada a 512 tokens por invocación, lo que restringe la longitud de transcripción por ventana.
- Requiere macOS 15 o superior y Apple Silicon; no funciona en Intel ni en otras plataformas.
- El decoder usa modelos con estado de Core ML, una funcionalidad relativamente reciente que limita la compatibilidad con versiones anteriores del sistema.
- Riesgo de alucinación en silencios o audio de baja calidad: la model card advierte que sin dither el silencio digital puede transcribirse como palabras, por lo que es necesario aplicar el ruido indicado (1e-5 × normal estándar).
- No se dispone de información sobre sesgos por idioma, acento o dominio; al ser una conversión cuantizada a 8 bits, puede haber una degradación de precisión respecto al modelo base en float16 o float32, no cuantificada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base CohereLabs/cohere-transcribe-2.0.
- El repositorio tiene muy pocas descargas (20) y ningún like, por lo que no hay validación comunitaria amplia; conviene evaluar el WER en el dominio propio antes de producción.
- No se especifican limitaciones de idioma más allá de los 14 soportados; idiomas fuera de esa lista no están cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysrdevs/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- coremltools: https://github.com/apple/coremltools
