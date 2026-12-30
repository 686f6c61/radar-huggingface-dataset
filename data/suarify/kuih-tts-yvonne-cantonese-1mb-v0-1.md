# Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1

## Resumen

kuih-tts-yvonne-cantonese-1mb-v0.1 es un modelo de síntesis de voz (text-to-speech) para cantonés desarrollado por Suarify, publicado bajo el identificador `Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1`. Se trata de una voz femenina ("Yvonne") destilada en un único fichero ONNX de 985 KB (992 KB en la variante Fast), con salida de audio mono a 24 kHz y capacidad de ejecutarse íntegramente en CPU. El modelo forma parte de la familia Kuih TTS, una línea de modelos TTS ultraligeros con arquitectura dividida en dos submódulos: una parte de texto (~0,52 M de pesos) y una parte de audio (~0,57 M de pesos).

La entrada es texto en caracteres chinos (tradicional o simplificado), que se convierte a IDs del vocabulario de Kokoro v1.1 mediante el frontend incluido, y la salida es una señal de audio controlada por parámetros de velocidad, tono (en semitonos) y rango (variabilidad melódica). La relevancia principal reside en su tamaño excepcionalmente reducido (menos de 1 MB) y su velocidad de inferencia en un solo hilo de CPU: hasta 69x tiempo real en la variante Fast y 32x en esta variante estándar, medidas sobre un Ryzen 7 7730U.

El modelo es una destilación de calidad orientada a entornos con recursos muy limitados: dispositivos embebidos, navegadores, aplicaciones móviles o sistemas con CPU sin GPU dedicada. Su licencia es CC-BY-4.0, heredada de los datos de entrenamiento (corpus de vida cotidiana en cantonés de `leeduckgo`), mientras que el código de ejecución es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en dos submódulos ONNX: codificador de texto (~0,52 M pesos, mayoritariamente 4 bits) y generador de audio (~0,57 M pesos, 8 bits); pesos desempaquetados una vez al cargar |
| Parametros totales | ~1,09 M de pesos (0,57 M audio + 0,52 M texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; sin ventana de contexto conversacional) |
| Tipos de cuantizacion | 8 bits (módulo de audio) y mayoritariamente 4 bits (módulo de texto), empaquetados en ONNX |
| Idiomas soportados | Cantonés (yue) únicamente; entrada en caracteres chinos tradicionales o simplificados |
| Licencia | CC-BY-4.0 (modelo); Apache-2.0 (código de ejecución) |
| Formato de pesos | ONNX (fichero único de 985 KB; 992 KB en la variante Fast) |
| Frecuencia de salida | 24 kHz, mono |
| Controles de inferencia | `speed` (float32), `pitch` (semitones, default 0), `range` (movimiento de tono, 1 normal) |
| Vocabulario de entrada | IDs Kokoro v1.1 generados por el `frontend/` del repo |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura dividida en dos partes ONNX: un módulo de texto y un módulo de audio que producen la señal a 24 kHz. La parte de audio (0,57 M de pesos) partió de la voz Yvonne Singlish 1 MB (`Suarify/kuih-tts-yvonne-singlish-1mb-v0.2`) y se adaptó a la voz cantonesa usando aproximadamente 600 líneas leídas previamente por el modelo de 9 MB (`Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1`). La parte de texto (0,52 M de pesos) aprendió después el ritmo, el tono y las características del modelo de 9 MB a partir de 6.000 líneas.

El entrenamiento utiliza el corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0) como texto de entrenamiento, con conversión de jyutping mediante ToJyutping y de grafía mediante OpenCC. El audio maestro ("teacher") procede de OmniVoice (`k2-fsa/OmniVoice`), y la evaluación de inteligibilidad se realiza con SenseVoiceSmall (FunAudioLLM). Los pesos se empaquetan a 8 bits en el módulo de audio y a 4 bits en el de texto, y se desempaquetan una sola vez al cargar el fichero, lo que explica la reducción a menos de 1 MB sin perder excesiva calidad. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz en cantonés (yue) a partir de texto en caracteres chinos, tanto tradicionales como simplificados.
- Voz femenina predefinida ("Yvonne"); no se documenta clonación ni selección de hablantes.
- Control de velocidad (`speed` >1 más rápido), tono (`pitch` en semitonos, default 0) y rango melódico (`range`: 1 normal, 0,5 más plano, 1,5 más expresivo).
- Ejecución íntegra en CPU mediante `onnxruntime`, sin GPU ni aceleradores.
- Frontend incluido para tokenización con vocabulario Kokoro v1.1 y conversión de texto a IDs.
- Inferencia en un solo hilo de CPU con velocidades estimadas de 32x tiempo real (variante estándar) a 69x (variante Fast) en Ryzen 7 7730U.
- No soporta tool calling, razonamiento multi-paso, visión, audio de entrada ni capacidades de agente: es exclusivamente un modelo TTS.
- Multilingüismo limitado al cantonés; no se documenta soporte de mandarín, inglés ni otros idiomas.

## Casos de uso

- Locución en aplicaciones móviles sin GPU: el modelo cabe en 985 KB y corre en CPU, por lo que puede embeberse en apps Android o iOS para leer mensajes en cantonés sin cargar un motor TTS de decenas o cientos de MB.
- Sistemas embebidos y dispositivos IoT: asistentes de voz locales en Raspberry Pi, routers o electrodomésticos con CPU limitada que necesiten leer avisos en cantonés en tiempo real (32x tiempo real en un hilo).
- Accesibilidad en navegador: locución de contenido web en cantonés mediante ONNX Runtime Web, con la advertencia de que la velocidad en navegador no ha sido medida.
- Atención al cliente automatizada en cantonés: integración en IVR o chatbots para responder consultas frecuentes con frases cortas, aprovechando el control de velocidad y tono para ajustar la prosodia.
- Generación de audio para contenido educativo y aprendizaje de cantonés: creación de material de listening con vocabulario cotidiano (saludos, restaurantes, transporte) a partir de texto; los ejemplos publicados cubren estos escenarios.
- Prototipado de interfaces de voz en entornos de desarrollo con hardware modesto: uso del modelo como TTS de referencia para pruebas de UX antes de decidir si se necesita una voz de mayor calidad (familia de 9 MB o superior).
- Narración de notificaciones o alertas en sistemas de transporte o comercio con público cantonesohablante, donde la latencia y el consumo de recursos son críticos y el vocabulario es acotado.

## Benchmarks y rendimiento

Los resultados publicados por el autor se han evaluado sobre 125 líneas de cantonés no usadas en entrenamiento. La comprobación de inteligibilidad (SenseVoice) se ejecutó sobre la variante Fast; la variante estándar comparte los mismos pesos.

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 (este modelo) | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,12 | 3,14 | 3,19 |
| Similitud de voz con el 9 MB (1 = idéntica) | 0,93 | 0,93 | 1 |
| Líneas entendidas por SenseVoice (CER ≤35%) | 118 de 125 | No ejecutado | 110 de 125 |
| Error medio de caracteres (CER) | 13% | No ejecutado | 19% |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 69x tiempo real | 32x tiempo real | 22x tiempo real |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB |

Nota del autor: UTMOS mide calidad de sonido, no acento ni tonos; las puntuaciones dependen de las líneas de test y solo son comparables dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- VRAM estimada: 0 MB; el modelo está diseñado para inferencia en CPU con `onnxruntime` y el fichero pesa 985 KB.
- GPU recomendadas: no se requiere GPU; cualquier CPU x86-64 o ARM moderna es suficiente. No se documentan requisitos específicos de GPU (A100, H100, RTX 4090, etc.) porque el modelo no está pensado para ellas.
- Cabe en cualquier dispositivo con CPU: sí, incluso en Raspberry Pi o navegadores. No se documentan pruebas en consumer GPU porque son innecesarias.
- Opciones de despliegue: `onnxruntime` (Python, C++, Web, móvil) y el script `synth.py` del repositorio; dependencias `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`.
- Latencia y throughput: 32x tiempo real en un hilo de Ryzen 7 7730U para la variante estándar (69x en la variante Fast). No se documentan mediciones en otros procesadores ni en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yvonne-cantonese-1mb-v0.1 (este) | ~1,09 M | TTS, 24 kHz mono | UTMOS 3,14; 32x RT CPU | CC-BY-4.0 | Hugging Face, ONNX |
| kuih-tts-yvonne-cantonese-1mb-fast-0.1 | ~1,09 M | TTS, 24 kHz mono | UTMOS 3,12; 69x RT CPU | CC-BY-4.0 | Hugging Face, ONNX |
| kuih-tts-yvonne-cantonese-9mb-v0.1 | No disponible | TTS, 24 kHz mono | UTMOS 3,19; 22x RT CPU | CC-BY-4.0 (no confirmado en esta ficha) | Hugging Face, ONNX |
| kuih-tts-yvonne-singlish-1mb-v0.2 | ~1,09 M (origen del módulo de audio) | TTS | No disponible | CC-BY-4.0 (no confirmado en esta ficha) | Hugging Face |

## Limitaciones y advertencias

- Solo habla cantonés; no soporta mandarín, inglés ni otros idiomas, aunque la entrada sea en caracteres chinos simplificados o tradicionales.
- Frases cortas y palabras poco frecuentes pueden salir poco inteligibles.
- Las puntuaciones de calidad provienen de una evaluación automática (UTMOS22 y SenseVoice), no de una prueba de escucha humana.
- La evaluación de inteligibilidad (CER) no se ejecutó sobre esta variante estándar; solo sobre la Fast.
- La velocidad en navegador no ha sido medida.
- La licencia CC-BY-4.0 obliga a mantener la atribución del corpus de entrenamiento (`leeduckgo/cantonese-life-scenarios-corpus`) y del resto de fuentes al usar o redistribuir el modelo; el código de ejecución es Apache-2.0 (ver `LICENSE` y `NOTICE` en el repositorio GitHub).
- Al ser un modelo TTS destilado en <1 MB, la fidelidad prosódica y de acento/tomos está limitada; no se documentan evaluaciones específicas de precisión tonal.
- No dispone de capacidad de clonación de voz, selección de hablantes, tool calling ni otras funciones más allá de la síntesis de texto a voz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado (creado el 2026-12-30) sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1
- Variante Fast 0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-fast-0.1
- Variante 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1
- Voz Singlish 1 MB (origen del módulo de audio): https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub (código Apache-2.0, LICENSE y NOTICE): https://github.com/suarify/kuih-tts
- Corpus de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (referenciado en la model card)
- Modelo maestro (teacher) OmniVoice: `k2-fsa/OmniVoice` (referenciado en la model card)
- Modelo de comprobación SenseVoiceSmall: FunAudioLLM (referenciado en la model card)
