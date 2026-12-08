# ysrdevs/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere. La conversión la firma el usuario ysrdevs y está pensada para ejecutar la transcripción de voz de forma local en equipos macOS, sin depender de servicios en la nube. El paquete se distribuye como tres submodelos Core ML (Frontend, Encoder8 y Decoder8) con pesos cuantizados a 8 bits, más un vocabulario y un fichero de especificación.

El modelo resuelve el problema de la transcripción y el dictado multilingüe en local, con una latencia muy baja: según la model card, 17 segundos de audio se transcriben en unos 0,2 segundos en un Mac Studio con M3 Ultra. Soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y permite tanto transcripción literal como texto "ordenado" (con puntuación y formato).

Es relevante ahora porque ofrece una alternativa de inferencia privada en el dispositivo para dictado y subtitulado, con licencia Apache 2.0 y sin necesidad de GPU dedicada. Su integración de referencia es Dotspeak, una aplicación de dictado libre para macOS, aunque cualquier runtime compatible con Core ML puede cargar los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (conversión a Core ML en tres submodelos: Frontend, Encoder8, Decoder8) |
| Parametros totales | no disponible (repo de 0,4 GB; pesos en 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 35 segundos de audio por ventana (560.000 muestras a 16 kHz); audio más largo se trocea en silencios |
| Tipos de cuantizacion | Pesos a 8 bits (Encoder8 y Decoder8); Frontend en 32 bits |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh; opción de detección automática (token 21) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc compilado y .mlpackage), más vocab.json, spec.json y mel_filters.f32 |
| Requisitos de sistema | macOS 15 o superior (el decoder usa estado persistente de Core ML) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

La model card del autor no detalla la arquitectura interna del modelo original más allá de describir el pipeline de inferencia. El modelo base es CohereLabs/cohere-transcribe-2.0-nano, de Cohere, y esta conversión lo divide en tres piezas con tamaños fijos. El Frontend convierte hasta 35 segundos de audio mono a 16 kHz en representaciones tipo mel (32 bits, 3,3 MB). El Encoder8 procesa esas representaciones y genera las claves y valores de atención cruzada (cross_k, cross_v) con forma (4, 8, 438, 128), con pesos cuantizados a 8 bits (352 MB). El Decoder8 genera el texto token a token, con pesos a 8 bits (73 MB) y un estado de Core ML de 8 búferes que mantiene la memoria de la generación.

El proceso de conversión se realizó en la revisión 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8 del modelo original. Se eliminaron las partes que estiman la marca temporal de cada palabra. La decodificación es autorregresiva: se alimenta primero un prompt de seis tokens (13764, 7, 4, 5, luego 221 para texto literal o 222 para texto ordenado, y después el token de idioma) y se reinyecta cada next_token en la posición siguiente hasta el token de parada 3 o hasta 512 tokens con el prompt. El vocabulario reserva los tokens 0 a 254 para marcas, 255 a 510 para bytes individuales y el resto para UTF-8 con ▁ como separador de espacio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con opción de detección automática del idioma.
- Dos modos de salida: transcripción literal ("as said") y texto ordenado ("tidied"), con token dedicado para cada uno.
- Procesamiento local en el dispositivo mediante Core ML, sin envío de audio a servidores externos.
- Segmentación automática de audio largo: los clips de más de 35 segundos se cortan en momentos de silencio y se transcriben por partes.
- Inferencia de baja latencia: 17 segundos de voz en unos 0,2 segundos en un Mac Studio M3 Ultra.
- Reproducibilidad verificada: 80 de 80 ejecuciones sobre los mismos clips dieron el mismo texto que el modelo original en PyTorch.
- No incluye marcas de tiempo por palabra (se eliminaron en la conversión).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es específicamente de ASR.

## Casos de uso

- Dictado en macOS: integrado en Dotspeak, permite escribir texto en cualquier aplicación del sistema mediante voz, con la ventaja de que el audio no sale del equipo y la latencia es de décimas de segundo.
- Subtitulado local de vídeo: procesar pistas de audio en lotes, troceando los clips largos en ventanas de 35 segundos cortadas en silencios, para generar subtítulos en cualquiera de los 14 idiomas soportados.
- Transcripción de reuniones y notas de voz: convertir grabaciones en actas o notas de texto sin depender de APIs externas, útil en entornos con requisitos de privacidad o sin conectividad.
- Accesibilidad: dictado por voz para usuarios con movilidad reducida o para personas que necesitan escribir en otro idioma, con detección automática del idioma hablado.
- Aplicaciones de atención al cliente o asistentes de voz en local: como componente ASR dentro de un pipeline mayor que después pase el texto a un LLM, manteniendo el audio en el dispositivo.
- Investigación y evaluación de ASR: al ser una conversión fiel y verificada del modelo original, sirve para comparar el rendimiento de PyTorch frente a Core ML en el mismo hardware, o para experimentar con cuantización a 8 bits.
- Herramientas de transcripción para periodistas o investigadores de campo: procesar entrevistas en un portátil Mac sin conexión y sin subir material sensible a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una métrica de fidelidad y latencia:

| Metrica | Resultado |
|---|---|
| Coincidencia con el modelo original en PyTorch | 80 de 80 ejecuciones con el mismo texto |
| Latencia en Mac Studio (M3 Ultra) | 17 s de audio transcritos en ~0,2 s |

## Requisitos de hardware

- Almacenamiento: 448 MB para los tres .mlmodelc más vocab.json; el repo completo ocupa 0,4 GB.
- Memoria: no se especifica un mínimo; el decoder mantiene 8 búferes de estado en Core ML, por lo que se recomienda un Mac con al menos 8 GB de RAM unificada.
- Hardware: cualquier Mac con macOS 15 o superior. La model card recomienda ejecutar Frontend y Decoder8 en la CPU y Encoder8 en la GPU; el decoder es lento en la GPU.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el paquete es exclusivamente Core ML para Apple Silicon y macOS.
- Consumer GPU: no aplica en el sentido de GPUs NVIDIA/AMD; el equivalente es el chip Apple (M1 en adelante) con Neural Engine y GPU integrada.
- Opciones de despliegue: Core ML mediante MLModel(contentsOf:) en Swift, o coremltools en Python; la aplicación de referencia es Dotspeak.
- Throughput: aproximadamente 85 veces más rápido que tiempo real en un M3 Ultra (17 s en 0,2 s); no se dispone de cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Core ML (este) | no disponible (8 bits) | 35 s por ventana | 14 | Apache 2.0 | Core ML |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | 35 s por ventana | 14 | Apache 2.0 | PyTorch |
| Whisper (variantes de OpenAI) | 39 M a 1,55 B según variante | 30 s por ventana | ~99 | MIT | PyTorch, GGUF, Core ML, etc. |

La comparación con Whisper se ofrece como referencia de categoría, pero no se dispone de datos de benchmarks que permitan comparar la precisión de ambos modelos en la información proporcionada. La ventaja principal de esta conversión frente al original es la ejecución nativa en macOS con Core ML y pesos a 8 bits; frente a Whisper, el soporte de idiomas es menor (14 frente a ~99).

## Limitaciones y advertencias

- Solo funciona en macOS 15 o superior; no es portable a Linux, Windows ni GPUs NVIDIA.
- Ventana máxima de 35 segundos por segmento; los audios largos dependen de un troceado correcto en silencios, lo que puede partir palabras si no hay pausas claras.
- No genera marcas de tiempo por palabra, lo que limita su uso en subtitulado con sincronización fina.
- El audio debe ser mono, 16 kHz y flotante de 32 bits; hay que añadir un ruido gaussiano muy leve (0,00001 × normal estándar) sobre las muestras de voz, porque el silencio perfecto puede producir palabras espurias.
- Riesgo de alucinación en pasajes de silencio o ruido, inherente a los modelos ASR autorregresivos.
- No se documentan sesgos específicos por idioma o acento; al ser una conversión fiel del original, hereda los sesgos del modelo de Cohere.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Cohere por si hubiera condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- El autor no publica métricas de WER ni comparativas de precisión frente al original más allá de la coincidencia exacta en 80 ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysrdevs/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicación Dotspeak: https://github.com/ysrdevs/dotspeak
- Scripts de conversión: https://github.com/ysrdevs/dotspeak/tree/main/Scripts/convert
- Referencia en Python: https://github.com/ysrdevs/dotspeak/blob/main/Scripts/convert/reference.py
- Implementación en Swift: https://github.com/ysrdevs/dotspeak/blob/main/Sources/Dotspeak/Speech/Nano.swift
