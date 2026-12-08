# ysrdevs/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0 de Cohere al formato Core ML de Apple, realizada por el desarrollador independiente ysrdevs. Su propósito es permitir la transcripción de voz completamente en local en equipos macOS, sin depender de servicios en la nube ni de conexión a internet. La conversión se hizo originalmente para Dotspeak, una aplicación de dictado libre y de código abierto para macOS, aunque cualquier aplicación que ejecute Core ML puede utilizar estos pesos.

El paquete no es un único modelo, sino tres submodelos con formas fijas: un frontend que convierte audio en características mel, un encoder de 8 bits que procesa esas características y un decoder autorregresivo de 8 bits que genera el texto token a token. Soporta 14 idiomas además de la detección automática del idioma hablado, y está pensado para fragmentos de audio de hasta 35 segundos, con segmentación automática para grabaciones más largas.

Es relevante porque demuestra que un modelo ASR de Cohere puede ejecutarse íntegramente en hardware Apple con una fidelidad muy alta respecto al original en PyTorch: en las pruebas del autor, 143 de 148 ejecuciones produjeron exactamente el mismo texto que el modelo original. Requiere macOS 15 o posterior por el uso de estado persistente en Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR, convertido a Core ML en tres submodelos (Frontend, Encoder8, Decoder8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 35 segundos de audio por fragmento (560.000 muestras a 16 kHz); hasta 512 tokens de salida incluido el prompt |
| Tipos de cuantizacion | Pesos de 8 bits en encoder y decoder; frontend en 32 bits |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, mas deteccion automatica del idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc compilado y .mlpackage), mas vocab.json, spec.json y mel_filters.f32 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Cohere Transcribe 2.0 original, un sistema encoder-decoder para reconocimiento automático del habla entrenado por Cohere. La conversión divide el modelo en tres piezas con formas de entrada y salida fijas: el Frontend transforma hasta 35 segundos de audio mono a 16 kHz en 32 bits en características de entrada y una máscara; el Encoder8, con pesos de 8 bits y 2,0 GB, produce las claves y valores de atención cruzada (`cross_k`, `cross_v`) con forma (8, 8, 438, 128) y una máscara; y el Decoder8, con pesos de 8 bits y 135 MB, genera el siguiente token de forma autorregresiva manteniendo su memoria en un objeto MLState de 16 buffers.

El decoder utiliza un esquema de prompt de seis tokens en posiciones 0 a 5: los tokens 13764, 7, 4 y 5, seguidos de 221 (texto tal cual se dijo) o 222 (texto normalizado) y el token del idioma. La generación se detiene al alcanzar el token 3 o los 512 tokens con prompt. El vocabulario reserva los tokens 0 a 254 para marcas, los tokens 255 a 510 para los bytes individuales y el resto para secuencias UTF-8 con el carácter ▁ como espacio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla.

La innovación principal de esta ficha no está en el entrenamiento, sino en la conversión: se eliminaron las partes del modelo que estiman las marcas temporales de cada palabra, se fijaron las formas de entrada y salida, y se cuantizaron los pesos a 8 bits. El autor documenta que una cuantización a 6 bits alteraba la puntuación y ocasionalmente palabras, y que una a 4 bits producía palabras incorrectas, por lo que 8 bits fue el mínimo viable para preservar la fidelidad.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) más detección automática del idioma.
- Dos modos de salida: texto tal cual se dijo (token 221) y texto normalizado o "arreglado" (token 222), con puntuación y formato.
- Procesamiento de audio de hasta 35 segundos por fragmento; los audios más largos se cortan en momentos de silencio y cada parte se transcribe por separado.
- Ejecución completamente local en macOS, sin conexión de red.
- Uso mediante Core ML desde Swift (`MLModel(contentsOf:)`) o desde Python con coremltools.
- Distribución de cómputo entre unidades: el Frontend en la CPU, el Encoder8 en la GPU y el Decoder8 en la CPU (el autor indica que el decoder es lento en la GPU).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en aplicaciones de macOS: integración en editores de texto o apps de notas mediante el bucle de inferencia documentado, aprovechando la latencia baja (17 segundos de voz transcritos en unos 0,5 segundos en un Mac Studio M3 Ultra).
- Transcripción de reuniones y entrevistas: división automática del audio en fragmentos de 35 segundos cortados en silencios, con transcripción independiente de cada uno y posterior unión del texto.
- Subtitulado de vídeos en local: procesamiento por lotes de pistas de audio con el modo de texto normalizado para obtener puntuación y formato listos para publicar.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real sin enviar datos de audio a servidores externos, lo que reduce el riesgo de privacidad.
- Investigación en ASR multilingüe: evaluación de la fidelidad de la conversión Core ML frente al modelo PyTorch original usando los scripts de referencia incluidos en el repositorio de Dotspeak.
- Transcripción de notas de voz en dispositivos Apple: uso en apps de macOS que ya dependen de Core ML, sin necesidad de empaquetar Python ni PyTorch.
- Procesamiento por lotes de archivos de audio en un Mac: automatización con el bucle de referencia en Python (`reference.py`) para transcribir carpetas completas de grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card incluye únicamente una comparación de fidelidad frente al modelo original en PyTorch sobre 148 ejecuciones con clips de prueba:

| Metrica | Resultado |
|---|---|
| Coincidencia exacta de texto con el original (bucle de referencia en Python) | 143 de 148 ejecuciones |
| Coincidencia exacta de texto con el original (implementación en Dotspeak, Swift) | 141 de 148 ejecuciones |
| Clips con diferencias | 3 (una cita al final de un clip en inglés; puntuación y una abreviatura en dos clips en polaco) |
| Latencia en Mac Studio M3 Ultra | 17 segundos de voz transcritos en aproximadamente 0,5 segundos |
| Memoria requerida | Aproximadamente 3 GB |

## Requisitos de hardware

- Memoria: aproximadamente 3 GB según el autor.
- Almacenamiento: 2,1 GB para los tres `.mlmodelc` más `vocab.json`.
- Sistema operativo: macOS 15 o posterior, obligatorio por el uso de estado persistente (MLState) en el decoder.
- GPU: el autor probó en un Mac Studio con M3 Ultra. No se documentan requisitos mínimos de chip; el Encoder8 se ejecuta en la GPU y el Decoder8 en la CPU.
- No cabe en GPUs de consumo tipo NVIDIA porque el formato es Core ML y está atado al ecosistema Apple; no hay versiones GGUF ni para llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: Core ML nativo desde Swift (`MLModel(contentsOf:)`) o desde Python con coremltools; los scripts de conversión y referencia están en el repositorio de Dotspeak.
- Latencia y throughput: 17 segundos de audio en unos 0,5 segundos en M3 Ultra; no se documentan cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (esta ficha) | no disponible | 35 s por fragmento | 14 + deteccion automatica | Apache 2.0 | Core ML |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | no disponible | 14 | Apache 2.0 | PyTorch |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por fragmento | ~99 | MIT | PyTorch, GGUF, Core ML |
| Whisper small (OpenAI) | 244 M | 30 s por fragmento | ~99 | MIT | PyTorch, GGUF, Core ML |

La comparación con Whisper se ofrece como referencia de categoría (ASR multilingüe ejecutable en local), pero no se dispone de datos de benchmarks que permitan comparar la precisión de Cohere Transcribe 2.0 frente a Whisper en esta información. No se conocen otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona en macOS 15 o posterior; no es portable a Linux, Windows ni a GPUs NVIDIA.
- El audio debe ser mono, 16 kHz y en flotantes de 32 bits, con un máximo de 560.000 muestras (35 segundos) y relleno de ceros; los audios más largos requieren segmentación externa.
- El autor advierte que el silencio perfecto puede transcribirse como palabras si no se añade un ruido leve (0,00001 veces una normal estándar) a las muestras con sonido.
- La cuantización a 8 bits es el mínimo que preserva la fidelidad; 6 y 4 bits degradan puntuación y palabras, por lo que no se recomienda reducir más los pesos.
- Se eliminaron las marcas temporales de cada palabra, de modo que no se obtienen timestamps por palabra.
- Las diferencias observadas frente al original se concentran en una cita al final de un clip en inglés y en puntuación y una abreviatura en dos clips en polaco, lo que sugiere posibles fallos en citas y abreviaturas.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se dispone de información sobre el rendimiento en chips Apple distintos del M3 Ultra ni sobre el consumo energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysrdevs/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de Dotspeak: https://github.com/ysrdevs/dotspeak
- Bucle de referencia en Python: https://github.com/ysrdevs/dotspeak/blob/main/Scripts/convert/reference.py
- Implementación en Swift: https://github.com/ysrdevs/dotspeak/blob/main/Sources/Dotspeak/Speech/Nano.swift
- Scripts de conversión: https://github.com/ysrdevs/dotspeak/tree/main/Scripts/convert
