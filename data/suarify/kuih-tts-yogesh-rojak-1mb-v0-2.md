# Suarify/kuih-tts-yogesh-rojak-1mb-v0.2

## Resumen

kuih-tts-yogesh-rojak-1mb-v0.2 es un modelo de síntesis de voz (text-to-speech) en un único fichero ONNX de 985 KB, desarrollado por Suarify. Reproduce una voz masculina malasia "rojak" (mezcla de inglés local, malayo y mandarín, incluyendo frases que combinan los tres idiomas) a 24 kHz en mono y funciona en CPU, sin necesidad de GPU.

Su relevancia radica en el tamaño: consigue calidad de audio (UTMOS22 de 3,31 sobre 5) y tasa de error de reconocimiento (7,2 % de media en caracteres) prácticamente idénticas a la versión de 9 MB de la que deriva (9 MB Yogesh v0.1, con 3,33 y 6,9 % respectivamente), pero en un paquete unas nueve veces menor. Está pensado para entornos con recursos muy limitados o para despliegue embebido y en navegador, donde un modelo de varios megas resulta excesivo.

El modelo no es un transformer generativo de texto: es un sistema TTS pequeño compuesto por una parte de "sonido" (0,57 M de pesos) y una parte de "texto" (0,52 M de pesos), con el vocabulario de Kokoro v1.1 como espacio de entrada. Se publica bajo Apache-2.0, sin token ni login para descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos partes: módulo de sonido (0,57 M pesos) con pérdidas espectrales y etapa adversarial, más módulo de texto (0,52 M pesos); arquitectura de red concreta no disponible |
| Parametros totales | Aproximadamente 1,09 M (0,57 M + 0,52 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; sin ventana de contexto) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits en la parte de sonido y mayoritariamente 4 bits en la parte de texto; se desempaquetan una vez al cargar |
| Idiomas soportados | Inglés local (en), malayo (ms), mandarín (zh) y mezclas de los tres |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero único de 985 KB); código de ejecución en ONNX Runtime |

## Arquitectura y entrenamiento

La parte de sonido se entrenó con audio generado por el modelo 9 MB Yogesh v0.1, que leyó unas 12.400 líneas con velocidad y tono variados, lo que proporcionó audio con tiempos y tonos conocidos con exactitud. Sobre ese audio se entrenó primero un módulo de sonido pequeño con pérdidas espectrales y después una etapa adversarial. A continuación se entrenó el módulo de texto para reproducir los mismos tiempos, tonos y características que el modelo de 9 MB. Los pesos se empaquetan a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la de texto, y se desempaquetan una sola vez al cargar el fichero.

Se trata de un modelo nuevo, no de un reempaquetado de v0.1. La entrada de texto se pasa como `input_ids` (int64, forma [1,T]) usando el vocabulario de Kokoro v1.1 generado por el frontend incluido (`frontend/`). Además de los tokens, el modelo acepta parámetros de control de prosodia: `speed` (float32 [1], 1 normal, >1 más rápido), `pitch` (float32 [1], semitonos arriba o abajo, 0 por defecto) y `range` (float32 [1], movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo).

## Capacidades

- Síntesis de voz a 24 kHz en mono a partir de texto.
- Voz masculina malasia con acento "rojak", con inglés local, malayo y mandarín.
- Pronunciación de frases que mezclan los tres idiomas en una misma línea (code-switching).
- Control de velocidad de habla, tono (en semitonos) y rango de movimiento de tono.
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Frontend de texto incluido (`frontend/`) que produce los `input_ids` del vocabulario Kokoro v1.1.
- Dependencias declaradas: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`.
- No se documentan capacidades de clonación de voz, tool calling, agentes ni razonamiento multi-paso (no aplican a un TTS).

## Casos de uso

- Atención al cliente en malasio: un bot de voz puede reproducir respuestas generadas por un LLM en malayo, inglés y mandarín con la misma voz y en un único fichero de 985 KB, adecuado para desplegar en servidores sin GPU. Ejemplo de la propia model card: "Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu?".
- Locución en aplicaciones de logística o reparto en Malasia: avisos cortos del tipo "Saya akan sampai dalam lima belas minit, tunggu sekejap ya" sintetizados en tiempo real en CPU, con velocidad ajustable para mensajes urgentes.
- Aplicaciones educativas multilingües: lectura en voz alta de textos en inglés local, malayo y mandarín, con control de tono y rango para marcar preguntas o énfasis.
- Accesibilidad en terminales y dispositivos embebidos: el tamaño de 985 KB y la ejecución en CPU permiten incorporar TTS en Raspberry Pi, routers o electrodomésticos con recursos mínimos.
- Audiolibros y avisos en transporte público: mezcla natural de inglés y malayo en una misma frase ("Tolong check email dulu, I need the report by petang ni"), útil en contextos bilingües de Malasia y Singapur.
- Prototipado rápido de interfaces de voz: instalación mediante `pip` y un `python synth.py` para generar WAV, con lo que se pueden validar guiones y prosodia antes de invertir en un modelo TTS mayor.
- Generación de avisos de tienda o restaurante: frases en mandarín como "请问你们几点开门？" o "这个周末我们一起去吃海南鸡饭吧" para cadenas de audio en comercios de barrios con población china y malaya.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se evaluaron sobre 90 líneas no usadas en entrenamiento (20 de inglés local, 20 de malayo, 20 de mandarín, 15 de inglés + malayo y 15 de mandarín + inglés):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 (este) | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,31 | 3,31 | 3,33 | 2,60 |
| Error de carácter por reconocimiento, media | 6,9 % | 7,2 % | 6,9 % | 9,1 % |
| Solo líneas en mandarín, error de carácter | 16,5 % | 17,5 % | 12,9 % | 15,6 % |
| Solo líneas mandarín + inglés, error de carácter | 7,3 % | 7,3 % | 12,1 % | 16,3 % |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 35x tiempo real | 15x | 12x | 16x |

En una comprobación adicional con 28 líneas no vistas, el error medio de carácter fue de 14,6 % para Fast 0.2 y 13,4 % para el 9 MB en 14 líneas de mandarín + malayo, y de 16,6 % para Fast 0.2 y 12,5 % para el 9 MB en 14 líneas con los tres idiomas en una misma frase.

Según la model card, UTMOS mide calidad de sonido, no acento; el 9 MB se midió sin su filtro de tono opcional; las puntuaciones dependen de las líneas de prueba y solo deben compararse dentro de esta tabla; y la velocidad en navegador no se ha medido. La velocidad se midió con otros programas en ejecución, por lo que se espera algo superior en un equipo en reposo.

## Requisitos de hardware

- Inferencia en CPU, sin necesidad de GPU; este es el modo de ejecución previsto por el autor.
- Tamaño en disco y en memoria: fichero de 985 KB, descomprimido en memoria a 8 y 4 bits de pesos (del orden de 2 a 3 MB aproximadamente, cifra no publicada).
- GPU recomendada: no aplica. Se puede ejecutar en cualquier GPU con ONNX Runtime, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo, en Raspberry Pi y en entornos de contenedor muy ligeros.
- Despliegue: ONNX Runtime (librería declarada `onnxruntime`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un TTS).
- Velocidad medida: 15x tiempo real en un hilo de un Ryzen 7 7730U; la variante 1 MB Fast 0.2 alcanza 35x en la misma máquina.
- Latencia en navegador: no medida.

## Comparativa con modelos similares

No se dispone de una comparativa externa dentro de la información proporcionada. La comparación relevante es con las variantes del mismo autor, todas con la misma voz masculina malasia:

| Modelo | Parametros | Contexto | Calidad / velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1 MB v0.2 (este) | ~1,09 M | No aplica | UTMOS 3,31; 15x TTR en 1 hilo; 985 KB | Apache-2.0 | Hugging Face, ONNX |
| 1 MB Fast 0.2 | No disponible (1 MB) | No aplica | UTMOS 3,31; 35x TTR en 1 hilo; 992 KB | No disponible en esta ficha | Hugging Face |
| 9 MB Yogesh v0.1 | 9 MB (pesos) | No aplica | UTMOS 3,33; 12x TTR en 1 hilo; 9,3 MB | No disponible en esta ficha | Hugging Face |
| 1 MB v0.1 | ~1 MB | No aplica | UTMOS 2,60; 16x TTR en 1 hilo; 986 KB | No disponible en esta ficha | Hugging Face |

Frente a otros TTS como Kokoro (mismo vocabulario de entrada) no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Las líneas solo en mandarín tienen más errores de reconocimiento que el modelo de 9 MB (17,5 % frente a 12,9 % de error de carácter).
- Una única palabra en malayo dentro de una frase en mandarín puede resultar poco clara.
- No soporta tamil.
- Alguna jerga puede pronunciarse de forma incorrecta.
- UTMOS mide calidad de sonido, no acento ni adecuación lingüística; las puntuaciones dependen de las líneas de prueba y no son comparables con tablas externas.
- La velocidad medida corresponde a un solo hilo de un Ryzen 7 7730U con carga de otros procesos; no se ha medido en navegador.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la model card remite a `LICENSE` y `NOTICE` del repositorio GitHub para los términos completos y créditos, y exceptúa los casos en que una licencia upstream esté declarada en el frontmatter.
- No se publican datos sobre sesgos de género o etnia de la voz, ni evaluaciones de robustez ante texto fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Variante 9 MB Yogesh v0.1: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1
- Variante 1 MB Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2/resolve/main/samples/01.wav (del 01 al 10 en la misma ruta)
