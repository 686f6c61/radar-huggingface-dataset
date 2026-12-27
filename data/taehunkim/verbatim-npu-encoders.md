# taehunkim/verbatim-npu-encoders

## Resumen

Verbatim NPU Encoders es un paquete de binarios QNN publicados por el usuario taehunkim que contiene únicamente los codificadores (encoder) de cuatro modelos de reconocimiento automático del habla: Cohere Transcribe 2.0, Cohere Transcribe 2.0 Nano, Qwen3-ASR 1.7B y Qwen3-ASR 0.6B. Los grafos están compilados en fp16 para el NPU Hexagon HTP v79 (SoC SM8750) de los Snapdragon 8 Elite, con el SDK QAIRT 2.53.0, y se distribuyen como context binaries de Qualcomm AI Runtime para su uso en Android.

La utilidad del paquete es acotada y muy específica: permite acelerar la fase de codificación del audio en el NPU de móviles concretos mientras el decodificador se sigue ejecutando en CPU a partir de los GGUF originales. El autor no ha reentrenado los pesos, sino que ha extraído el encoder de los GGUF de handy-computer, lo ha reescrito con entradas de longitud fija (hasta 30 segundos de audio) y lo ha compilado para el chip. Los modelos proceden de CohereLabs y Qwen y conservan la licencia Apache-2.0.

El proyecto surge del desarrollo de la aplicación de dictado Android Verbatim, que elige automáticamente el NPU si detecta los archivos y el hardware compatibles, y recurre a CPU si la salida no es coherente. Es relevante como ejemplo reproducible de despliegue de ASR en NPU mediante QNN, pero no es un modelo autónomo: sin el GGUF correspondiente no puede transcribir nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de los modelos base (red neuronal transformer para ASR) compilado como grafo QNN de longitud fija; el decodificador no se incluye y se ejecuta en CPU desde GGUF |
| Parametros totales | No disponible en la informacion proporcionada (dependen del modelo base: Cohere Transcribe 2 / Nano y Qwen3-ASR 1.7B / 0.6B) |
| Parametros activos | No aplica (no se indica que los modelos base sean MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 segundos por inferencia (mel 3001x128 para Cohere; 128x3000 para Qwen) |
| Tipos de cuantizacion | Grafos QNN compilados en fp16; se recomiendan los GGUF parejos en Q8_0 y, en Cohere Transcribe 2, tambien Q4_K_M |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh), japones (ja) |
| Licencia | Apache-2.0 (pesos); uso adicional sujeto a la licencia del SDK de Qualcomm y del QNN runtime |
| Formato de pesos | Context binaries QNN (encoder_0.bin, encoder_1.bin, encoder_2.bin) junto a los GGUF originales de handy-computer |

## Arquitectura y entrenamiento

El paquete no es un modelo entrenado de cero, sino una conversión. Se toman los GGUF publicados por handy-computer (Cohere Transcribe 2 y Nano en F16; Qwen3-ASR en Q8_0), se aísla el codificador, se reescribe como un grafo de entrada fija con enmascaramiento de longitud válida y se compila en fp16 con QAIRT SDK 2.53.0 para `soc_model` 69 y `dsp_arch` v79. Los pesos no se reentrenan ni se modifica el entrenamiento original.

Los grafos exponen entradas y salidas concretas. En Cohere Transcribe 2 Nano hay un único `encoder_0` con entrada `mel` [1, 1, 3001, 128] y tres máscaras (1501, 751 y 376) que devuelve `enc_dec` [1, 376, 1024] y las salidas `ctc_hidden` y `wbh_hidden` [1, 376, 768]. Cohere Transcribe 2 reparte el trabajo en `encoder_0`, `encoder_1` y `encoder_2`, con `ctc_hidden` de anchura 1280 y salida final `enc_dec` [1, 376, 1024]. Los modelos Qwen3-ASR usan un único `encoder_0` que recibe `mel` [1, 1, 128, 3000] y `mask` [1, 1, 1, 390], y devuelve `enc_out` de dimensión 2048 (1.7B) o 1024 (0.6B). Los metadatos de dimensiones y SHA-256 se publican por carpeta en `encoder.json` y `SHA256SUMS`.

## Capacidades

- Codificacion de audio (características mel) en NPU para reconocimiento automático del habla en coreano, ingles, chino y japones.
- Solo cubre la parte encoder: la transcripcion completa requiere el GGUF del mismo modelo ejecutado en CPU como decoder.
- Soporte de audio de hasta 30 segundos por pasada; las muestras mas cortas se rellenan con ceros y se senalan mediante mascaras.
- Integracion con la aplicacion Verbatim 0.9.x: deteccion automatica de compatibilidad NPU y verificacion inicial con una frase conocida, con fallback a CPU si el resultado es incorrecto.
- No se proporcionan capacidades de generacion de texto, razonamiento, tool calling ni agentes: el alcance es exclusivamente la codificacion acustica.

## Casos de uso

- Dictado en movil Android sobre Snapdragon 8 Elite: la aplicacion Verbatim usa estos binarios para ejecutar el encoder en el NPU y reduce el uso de memoria frente a ejecutar todo en CPU, lo que resulta util en sesiones de dictado largas.
- Investigacion sobre despliegue de ASR en NPU Hexagon: sirve como referencia reproducible de extraccion de encoders desde GGUF, reescritura de grafos a longitud fija y compilacion con QAIRT SDK 2.53.0.
- Evaluaciones comparativas CPU frente a NPU en dispositivos Galaxy S25: el paquete publica mediciones (transcripcion de 21,5 segundos) que permiten contrastar latencia y RSS entre ambas rutas.
- Integracion en asistentes de voz offline en Android: al ejecutar el encoder en NPU y el decoder en CPU, se puede mantener la transcripcion local sin depender de la nube en escenarios de privacidad.
- Educacion y pruebas de transcripcion multilingue en coreano, chino, japones e ingles sobre dispositivos concretos.
- Base para portar los mismos encoders a otros chips Snapdragon mas recientes mediante las herramientas `tools/npu` del proyecto Verbatim, recompilando para el destino adecuado.
- Prototipado de aplicaciones de accesibilidad (subtitulacion en directo) que requieren latencia baja en hardware de consumo con cuantizacion Q8_0 o Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (cer/WER) en la informacion disponible. El autor indica que no midio el error de transcripcion y que solo verifico que una muestra en coreano coincidia con la transcripcion por CPU.

Se dispone de mediciones de velocidad y memoria en un Galaxy S25 (SM-S931N, Android 17) con Verbatim 0.9.0, transcripcion de un audio de 21,5 segundos:

| Modelo | Transcipcion CPU | Transcipcion NPU | Memoria CPU | Memoria NPU |
|---|---:|---:|---:|---:|
| Cohere Transcribe 2 Nano Q8_0 | 0,36 s | 0,25 s | 731 MB | 354 MB |
| Cohere Transcribe 2 Q8_0 | 1,29 s | 1,24 s | 2.322 MB | 279 MB |
| Qwen3-ASR 0.6B Q8_0 | 1,59 s | 1,51 s | 1.032 MB | 825 MB |
| Qwen3-ASR 1.7B Q8_0 | 3,77 s | 3,70 s | 2.305 MB | 1.950 MB |

El autor advierte que la columna de memoria NPU refleja el RSS de la aplicacion despues de transcribir y no incluye, aparentemente, la memoria del encoder cargado en el NPU. Tambien señala que el arranque de Cohere Transcribe 2 con NPU tarda 5,6 s frente a 0,7 s en CPU, y que no se ha medido el consumo energetico.

## Requisitos de hardware

- Chip obligatorio: Snapdragon 8 Elite (SM8750, Hexagon HTP v79). El autor solo ha probado en un Galaxy S25 (SM-S931N, Android 17) con QNN runtime 2.53.0.
- No funciona en otros Snapdragon como el Hexagon v81 del Galaxy S26 Ultra sin recompilar, ni en Exynos, Tensor o Dimensity.
- Tamano de los binarios por modelo: Cohere Transcribe 2 Nano 755 MB (`encoder_0.bin`); Cohere Transcribe 2 4,11 GB (`encoder_0` a `encoder_2`); Qwen3-ASR 1.7B 660 MB; Qwen3-ASR 0.6B 390 MB. Hay que sumar el GGUF correspondiente (Q8_0 o Q4_K_M).
- Memoria RSS medida en dispositivo tras transcribir: entre 279 MB y 1.950 MB segun el modelo y la ruta NPU, con la salvedad de que el uso del NPU no parece reflejarse en el RSS.
- Despliegue: aplicacion Verbatim en Android (version posterior a 0.9.0 para la descarga integrada) o copia manual de los archivos mediante `adb push` al directorio de modelos de la aplicacion. No se contemplan vLLM, llama.cpp en el lado NPU, TGI ni Ollama, porque estos binarios son context binaries de QNN, no pesos portables.
- Dependencias: QNN runtime 2.53.0 y, para recompilar, QAIRT SDK 2.53.0 y el codigo `tools/npu` del repositorio Verbatim.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se ofrecen datos de precisión ni comparaciones en error de transcripcion frente a los modelos base u otros ASR ejecutados en NPU.

## Limitaciones y advertencias

- Es una conversión no oficial realizada por un particular; Cohere, Qwen y Qualcomm no la han creado, revisado ni respaldado.
- No es un modelo completo: solo contiene el encoder y no puede transcribir sin el GGUF correspondiente en CPU.
- Dependencia estricta del chip: los graficos estan compilados para SM8750 con Hexagon v79 y solo se han verificado con QNN runtime 2.53.0; otros chips o versiones del runtime requieren recompilacion o no funcionan.
- No se ha medido la calidad de transcripcion (tasa de error); la unica verificacion publicada es cualitativa y sobre una muestra en coreano.
- Ventana fija de 30 segundos por pasada, sin gestion de audio mas largo indicada en la informacion disponible.
- Riesgo de alucinacion del decoder subyacente no evaluado en este paquete; la aplicacion hace un fallback a CPU si la primera transcripcion no cuadra.
- Licencias: los pesos son Apache-2.0, pero el uso exige QNN runtime con su propia licencia. El SDK de Qualcomm prohibe usos como engaño o manipulacion de personas, puntuacion social, prediccion criminal, reconocimiento emocional en trabajo y escuela, y exige cumplir regulaciones de exportacion (LICENSE.pdf, secciones 2(d) y 10(f)).
- Se entrega tal cual, sin garantias.
- Sesgos linguisticos y culturales de los modelos base no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/taehunkim/verbatim-npu-encoders
- Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio Verbatim: https://github.com/PubCyBerry/Verbatim
- Herramientas de conversion NPU: https://github.com/PubCyBerry/Verbatim/tree/main/tools/npu
- Mediciones de rendimiento: https://github.com/PubCyBerry/Verbatim/blob/main/docs/benchmarks/2026-12-27-s25-speed-and-memory.md
- GGUF de origine: https://huggingface.co/handy-computer
