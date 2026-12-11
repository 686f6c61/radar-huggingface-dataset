# ysrdevs/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano (Core ML) es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario ysrdevs, para su ejecución local en Apple Silicon mediante Core ML. El modelo original lo desarrolla Cohere Labs y esta conversión lo empaqueta en tres programas Core ML (frontend de extracción de características, encoder y decoder) más un cuarto opcional para marcas de tiempo por palabra, con pesos de 8 bits y un peso total de 448 MB en disco. El objetivo es ofrecer transcripción de voz totalmente offline en macOS, sin dependencias de servicios en la nube ni de frameworks de Python en tiempo de ejecución.

La arquitectura es un modelo encoder-decoder de reconocimiento de voz, con entrada de audio mono a 16 kHz en ventanas de hasta 35 segundos y salida de tokens de texto decodificados de forma voraz. Soporta 14 idiomas con detección automática de idioma, salida con puntuación y mayúsculas, y modo verbatim o texto limpio. La licencia Apache 2.0 facilita su integración en aplicaciones comerciales.

Su relevancia radica en que traslada un modelo ASR multilingüe a inferencia puramente on-device en Mac, un escenario donde las alternativas suelen depender de Whisper en formatos GGUF o de APIs externas. Con 448 MB y requisitos de macOS 15 o superior, es una opción ligera para aplicaciones nativas Swift que necesiten transcripción privada y de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento del habla, exportado como tres programas Core ML (Frontend, Encoder8, Decoder8) más Timing8 opcional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 35 segundos (560.000 muestras a 16 kHz); decodificación limitada a 512 tokens |
| Tipos de cuantizacion | Pesos de 8 bits (paleta k-means por tensor en encoder y timing; lineal simétrica por canal en decoder); activaciones en float16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas, con detección automática) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc compilado y .mlpackage), más vocab.json, spec.json, mel_filters.f32 y timing.json |

## Arquitectura y entrenamiento

El modelo base es un sistema encoder-decoder de reconocimiento automático del habla. La conversión Core ML lo divide en cuatro componentes: `Frontend` (extracción de log-mel a partir de audio crudo, float32, 3,3 MB), `Encoder8` (encoder de audio y proyecciones de atención cruzada, 352 MB con cuantización de paleta k-means de 8 bits por tensor), `Decoder8` (decoder autorregresivo de texto, un token por llamada, 73 MB con cuantización lineal simétrica de 8 bits por canal) y `Timing8` (opcional, puntuaciones para marcas de tiempo por palabra, una cada 80 ms de audio, 153 MB con paleta de 8 bits y última capa en float32). El decoder usa modelos con estado de Core ML para mantener la caché de autoatención, lo que exige macOS 15 o superior.

La decodificación es voraz, con un prompt fijo de seis tokens que incluye el modo de salida (verbatim o limpio) y el identificador de idioma; el id 21 activa la detección automática. El vocabulario tiene 16.384 entradas y la detokenización distingue ids especiales (0-254), bytes crudos (255-510) y piezas UTF-8 con el prefijo ▁ para espacios. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas con detección automática de idioma.
- Salida con puntuación y mayúsculas, en modo verbatim o en modo texto limpio.
- Marcas de tiempo por palabra opcionales mediante el modelo Timing8, con resolución de 80 ms.
- Procesamiento de ventanas de audio de hasta 35 segundos, con regla de troceado descrita en spec.json.
- Ejecución totalmente offline en Apple Silicon mediante Core ML, sin llamadas a red.
- Inferencia con pesos de 8 bits y activaciones float16, con reparto de cómputo configurable por componente (CPU, GPU o ambos).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en local: una aplicación macOS puede capturar audio del sistema, trocearlo en ventanas de 35 segundos y transcribir con el encoder y decoder Core ML, manteniendo los datos en el dispositivo.
- Subtitulado de vídeo con marcas de tiempo: el modelo Timing8 proporciona puntuaciones cada 80 ms, lo que permite alinear subtítulos por palabra en editores de vídeo nativos de Mac.
- Dictado por voz en aplicaciones de escritorio: la integración en Swift mediante `MLModel(contentsOf:)` permite añadir dictado multilingüe a editores de texto sin depender de servicios externos.
- Actas y notas de voz en entornos con requisitos de privacidad: al ejecutarse completamente offline, es adecuado para sectores como salud o legal donde no se permite enviar audio a la nube.
- Búsqueda y indexación de archivos de audio: la transcripción por lotes con detección automática de idioma permite generar índices de texto sobre grabaciones en 14 idiomas.
- Herramientas de accesibilidad: transcripción en tiempo real de conversaciones para personas con dificultades auditivas, con salida puntuada y limpia para su lectura.
- Aplicaciones de investigación lingüística: el modo verbatim y las marcas de tiempo facilitan el análisis de corpus orales con alineación temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Espacio en disco: 448 MB para los pesos en 8 bits; el repositorio completo ocupa 0,6 GB.
- Memoria: no se especifica un requisito de RAM o VRAM; el encoder y el decoder se cargan como modelos Core ML independientes.
- Hardware: Apple Silicon (Mac con chip M1 o posterior); la model card indica ejecución en Apple Silicon.
- Sistema operativo: macOS 15 o superior, necesario por el uso de modelos Core ML con estado en el decoder.
- Reparto de cómputo recomendado en el ejemplo: Frontend en CPU, Encoder8 en CPU y GPU, Decoder8 en CPU.
- Despliegue: Core ML de forma nativa; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR convertido a Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML) | Encoder-decoder ASR, 8 bits | 14 | 35 s por ventana | Apache 2.0 | Core ML |
| CohereLabs/cohere-transcribe-2.0-nano (original) | Encoder-decoder ASR | 14 | no disponible | Apache 2.0 | no disponible |
| Whisper (variantes GGUF/Core ML) | Encoder-decoder ASR | multilingüe | 30 s por ventana | MIT | GGUF, Core ML, etc. |

La comparación se limita a los datos disponibles; no se dispone de cifras de rendimiento del modelo original ni de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo procesa ventanas de hasta 35 segundos; audios más largos requieren troceado según la regla de spec.json, con riesgo de errores en las fronteras.
- La decodificación está limitada a 512 tokens por ventana, lo que acota la longitud de transcripción por segmento.
- Requiere macOS 15 o superior y Apple Silicon; no es portable a otros sistemas operativos ni a GPU no Apple.
- El ejemplo de uso añade dither (ruido gaussiano de 1e-5) a las muestras válidas; sin él, el silencio digital puede degradar la transcripción.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación por idioma en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- Al ser una conversión comunitaria (ysrdevs), no está respaldada oficialmente por Cohere Labs; conviene validar la calidad frente al modelo original antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysrdevs/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base usada: 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
