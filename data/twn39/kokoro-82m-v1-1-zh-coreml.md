# twn39/Kokoro-82M-v1.1-zh-CoreML

## Resumen

Kokoro-82M-v1.1-zh-CoreML es una conversión a CoreML, optimizada para la Apple Neural Engine (ANE), del modelo de síntesis de voz `hexgrad/Kokoro-82M-v1.1-zh`. Lo publica el usuario `twn39` y está pensado para ejecución local en dispositivos Apple (iOS 18+ y macOS 15+), con un paquete de pesos de 142,96 MiB y un total de 168,63 MiB incluyendo los 103 paquetes de voces oficiales en `float16_le`.

El modelo base, de 81,81 millones de parámetros, genera audio TTS a 24 kHz en mandarín y en inglés, incluyendo frases con cambio de idioma a mitad de enunciado. La conversión mantiene la arquitectura ISTFTNet del original (codificador ALBERT, predictor de duración y prosodia con BiLSTM, decodificador ResBlk con AdaIN y vocoder ISTFTNet) y la divide en cuatro bloques `.mlmodelc` con estrategias de precisión mixtas: FP16 puro para los bloques pesados en ANE y W8A32 (pesos INT8, cómputo FP32) en CPU para los bloques recurrentes.

Es relevante porque demuestra inferencia TTS completamente en dispositivo con latencia muy baja en iPhone 17 Pro (A19 Pro): 51,2 ms en enunciados cortos, 28-34 veces tiempo real en ANE y hasta 58 veces tiempo real con ráfaga de GPU opcional, con 204 MB de RAM en un único bucket y una SNR de forma de onda de 38,0-42,0 dB frente a PyTorch FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en ISTFTNet (ALBERT + TextEncoder + BiLSTM de duracion y prosodia + decoder ResBlk con AdaIN + vocoder ISTFTNet), convertida a CoreML MLProgram MultiFunction |
| Parametros totales | 81,81 M (modelo base Kokoro-82M v1.1-zh) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; el bloque de duracion admite entrada dinamica 1..512 y el de prosodia 1..1024; los buckets de inferencia son `t144`, `t256`, `t504` (texto) y `f80`, `f160`, `f240`, `f400`, `f720` (frames) |
| Tipos de cuantizacion | FP16 puro en bloques ALBERT, decoder pre y generador; W8A32 (INT8 en pesos, FP32 en computo) en bloques DurationRNN y Prosody; voces en `float16_le` |
| Idiomas soportados | Mandarín (zh) e inglés (en-us, en-gb), con capacidad de cambio de idioma dentro de un mismo enunciado |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML `.mlmodelc` precompilado (MLProgram), mas `config.json` y `source_module.json` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Kokoro-82M v1.1-zh reformateada para CoreML en cuatro módulos independientes con compartición de pesos MultiFunction. Los bloques `KokoroAlbert` (19,79 MiB), `KokoroDecoderPre` (64,56 MiB) y `KokoroGeneratorFold` (41,31 MiB) se ejecutan en `.cpuAndNeuralEngine` con residencia ANE reportada del 98,19 %, 100 % y 100 % respectivamente. Los bloques `KokoroDurationRNN` (9,08 MiB) y `KokoroProsody` (8,22 MiB) se ejecutan en `.cpuOnly` con cuantización W8A32 para evitar las limitaciones de la ANE con capas BiLSTM dinámicas.

La cadena de inferencia reproduce el pipeline del original: el codificador ALBERT y el TextEncoder generan representaciones de fonemas a partir del vocabulario de 178 símbolos incluido en `config.json`; los predictores de duración, tono (F0) y energía (N) calculan la prosodia; el decodificador ResBlk con AdaIN produce el espectrograma mel; y el vocoder ISTFTNet con plegado temporal 2D (`W0=16 → W1=160 → W2=960`) genera la forma de onda a 24 kHz. El generador incluye una implementación de seno de grado 5 sin componente continua (`ane_sin2`) para permanecer en ANE.

No se dispone de información sobre el entrenamiento del modelo base (volumen de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. La conversión CoreML ha sido verificada en iPhone 17 Pro (A19 Pro, iOS 27.2.1) sin valores NaN ni Inf, con una SNR de 38,0-42,0 dB en mandarín frente a la referencia PyTorch FP32.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz, mono, con salida PCM de 16 bits.
- Soporte de mandarín y de inglés (variantes en-US y en-GB).
- Frases con cambio de idioma zh-en dentro de un mismo enunciado.
- 103 voces oficiales del modelo base v1.1-zh, empaquetadas en `float16_le`.
- Ejecución completamente en dispositivo mediante ANE en iPhone y Mac con Apple Silicon, sin conexión a red.
- Compartición de pesos MultiFunction para reducir el espacio en disco y el uso de memoria.
- Gestión de enunciados largos mediante troceado en chunks (los demos muestran narraciones de 43,91 s en inglés en cuatro chunks y de 47,29 s en mandarín).

## Casos de uso

- Narración de artículos y libros en iOS/macOS: el modelo genera voz natural en mandarín e inglés con latencia de 51,2 ms en enunciados cortos y 28-34 veces tiempo real en ANE, lo que permite narrar textos extensos fragmentados en chunks sin degradación perceptible.
- Lectores de pantalla y accesibilidad en apps nativas: la ejecución íntegra en ANE con 204 MB de RAM deja recursos libres para la interfaz y permite respuestas de voz instantáneas a eventos de interacción.
- Asistentes de voz bilingües zh-en: la capacidad de cambiar de idioma dentro del mismo enunciado sirve para usuarios de mandarín que citan términos técnicos o nombres propios en inglés sin cambiar de voz ni de motor.
- Publicidad y avisos en apps offline: con un paquete de modelo de 142,96 MiB y voces de pocos MiB, la TTS puede incluirse en la app para funcionar sin red y sin coste de API.
- Pruebas de audición o lectura en tiempo real en dispositivos Apple: el throughput de 58 veces tiempo real en ráfaga de GPU permite pregenerar audio de reserva para interacciones de baja latencia en cola.
- Sistemas de aviso industrial o vehículo a bordo en macOS: la inferencia local sin dependencias de red es adecuada para entornos sin conectividad que requieren cumplir requisitos de privacidad de datos.
- Prototipado de investigación en TTS: los demos y el paquete CoreML permiten comparar la salida de ANE frente a la referencia PyTorch FP32 con SNR medible (38,0-42,0 dB) sin requerir una GPU de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (como MOS, MMLU, HumanEval) en la información disponible. Los datos de rendimiento publicados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Latencia corta en iPhone 17 Pro (A19 Pro, bucket f80) | 51,2 ms |
| Velocidad en ANE | 28-34 veces tiempo real |
| Velocidad con ráfaga de GPU opcional | 58 veces tiempo real |
| RAM en un único bucket | 204 MB |
| SN R de forma de onda en mandarín frente a PyTorch FP32 | 38,0-42,0 dB |
| Valores NaN/Inf | 0 |
| Residencia ANE en KokoroAlbert | 98,19 % (488/497 operaciones) |
| Residencia ANE en KokoroDecoderPre | 100 % (297/297) |
| Residencia ANE en KokoroGeneratorFold | 100 % (2368-2429 operaciones) |
| Tiempo de bloque DurationRNN en CPU | 1,6-15,2 ms |
| Tiempo de bloque Prosody en CPU | 2,1-18,4 ms |

## Requisitos de hardware

- Ejecución en ANE: requiere Apple Silicon (iPhone con A-series compatible con ANE e iOS 18+, o Mac con Apple Silicon y macOS 15+). En iPhone 17 Pro (A19 Pro) la latencia es de 51,2 ms en enunciados cortos.
- Memoria: 204 MB de RAM en un único bucket; paquete en disco de 142,96 MiB para el modelo y 168,63 MiB incluyendo las 103 voces.
- CPU: los bloques BiLSTM de duración y prosodia se ejecutan en CPU con W8A32 (1,6-18,4 ms y 2,1-18,4 ms respectivamente).
- GPU: la ejecución en ANE es la ruta principal; existe una ráfaga de GPU opcional que eleva la velocidad a 58 veces tiempo real.
- Despliegue: framework CoreML (`MLProgram`) con paquetes `.mlmodelc` precompilados; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo TTS de Apple, no un LLM.
- No se dispone de datos de requisitos en otros aceleradores o en GPU de escritorio convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / plataforma | Licencia | Latencia o velocidad declarada |
|---|---:|---|---|---|---|
| Kokoro-82M-v1.1-zh-CoreML | 81,81 M | zh, en | CoreML / Apple Silicon (ANE) | Apache-2.0 | 51,2 ms; 28-34 veces tiempo real en ANE; 58 veces tiempo real en GPU |
| hexgrad/Kokoro-82M-v1.1-zh (base) | 81,81 M | zh, en | PyTorch, safetensors | Apache-2.0 | No disponible en la información proporcionada |
| Otros modelos TTS de tamano similar (p. ej. Piper) | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos de comparación con modelos TTS alternativos de tamaño o tarea equivalentes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de un modelo base: cualquier sesgo, limitación de pronunciación o artefacto del Kokoro-82M v1.1-zh original se hereda y no se documenta en la información disponible.
- La salida es una aproximación numérica a la referencia FP32 (SNR 38,0-42,0 dB); en aplicaciones que requieran precisión de audio muy alta conviene validar audios con medidas objetivas propias.
- El rango de entrada está limitado por buckets concretos (`t144`, `t256`, `t504` para texto y `f80` a `f720` para frames), por lo que enunciados y duraciones largas deben trocearse y unirse, con posible efecto en la prosodia en las fronteras.
- Requiere iOS 18+ o macOS 15+ y un dispositivo con Apple Silicon y ANE; no funciona en Android, Windows ni en GPUs convencionales sin reconversión.
- Solo cubre mandarín e inglés: no hay soporte documentado de español ni de otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni se documenta auditoría de seguridad de la conversión; el identificador del repositorio de demos de la model card (`bitsbyteslab`) es distinto del identificador del repositorio (`twn39`), conviene verificar procedencia antes de integrar en producción.
- Los demos y cifras de rendimiento provienen del autor y solo han sido verificados en un iPhone 17 Pro; no se dispone de validaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twn39/Kokoro-82M-v1.1-zh-CoreML
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Demos de audio en el repositorio de la model card: https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/resolve/main/demos/
