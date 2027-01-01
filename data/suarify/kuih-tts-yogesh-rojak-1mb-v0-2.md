# Suarify/kuih-tts-yogesh-rojak-1mb-v0.2

## Resumen

Kuih TTS Yogesh Rojak 1 MB v0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Produce una voz masculina de estilo "rojak" malayo, capaz de hablar inglés local, malayo y mandarín, así como mezclas de los tres idiomas dentro de una misma frase. Todo el modelo cabe en un único archivo ONNX de 985 KB (el repositorio ocupa 0,0 GB) y se ejecuta íntegramente en CPU.

Es relevante porque demuestra que es posible comprimir un sistema TTS multilingüe a menos de 1 MB sin degradar apreciablemente la calidad subjetiva: según la model card, obtiene 3,31 en UTMOS22 frente a 3,33 del modelo original de 9,3 MB, y una tasa de error de caracteres por reconocimiento automático del 7,2 % frente al 6,9 % del modelo grande. El modelo genera audio mono a 24 kHz y se publica bajo licencia Apache-2.0.

Es un modelo nuevo entrenado desde cero, no un reempaquetado de la versión v0.1, y está pensado para despliegues ligeros, sin GPU y con latencia baja en un único hilo de CPU (15x tiempo real medido en un Ryzen 7 7730U).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas sobre runtime ONNX: parte de sonido (0,57 M pesos) y parte de texto (0,52 M pesos) |
| Parámetros totales | 1,09 M aproximadamente (0,57 M + 0,52 M) |
| Parámetros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible (modelo TTS por frase, no autoregresivo de contexto largo) |
| Tipos de cuantización | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Inglés (local malayo), malayo y mandarín, incluyendo mezclas "rojak" entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 985 KB) |
| Frecuencia de salida | 24 kHz, mono |
| Entradas | `input_ids` (int64, `[1,T]`, vocabulario Kokoro v1.1), `speed` (float32), `pitch` (float32, semitonos), `range` (float32) |

## Arquitectura y entrenamiento

El modelo consta de dos componentes entrenados por separado. Primero se generó audio sintético a partir de un modelo de referencia de 9 MB ("Yogesh 9 MB"), que leyó unas 12.400 líneas con velocidad y tono variados, produciendo audio con duración y tono conocidos con exactitud. Sobre ese audio se entrenó un componente de sonido de 0,57 M de pesos, primero con pérdidas espectrales y después con una etapa adversaria.

A continuación se entrenó un componente de texto de 0,52 M de pesos para reproducir la misma temporización, tono y características del modelo de 9 MB. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente a 4 bits (texto), y se desempaquetan una sola vez al cargar el archivo. Este enfoque sustituye al utilizado en la v0.1: es un modelo nuevo, no un reempaquetado del anterior.

## Capacidades

- Síntesis de voz masculina en inglés local malayo, malayo y mandarín.
- Soporte de mezcla de idiomas dentro de una misma frase (rojak), por ejemplo malayo con inglés o inglés con mandarín.
- Control de velocidad mediante el parámetro `speed` (1 = normal, mayor que 1 = más rápido).
- Control de tono mediante `pitch` (en semitonos, por defecto 0) y de rango tonal mediante `range` (1 = normal, 0,5 = más plano, 1,5 = más animado).
- Ejecución completa en CPU mediante ONNX Runtime, sin GPU.
- Integración con un frontend de tokenización que produce los `input_ids` del vocabulario Kokoro v1.1; la model card menciona dependencias `misaki==0.9.4`, `jieba`, `pypinyin`, `soundfile` y `numpy`.
- No dispone de tool calling, agentes ni visión: es un modelo puramente de texto a voz.

## Casos de uso

- Atención al cliente automatizada en Malasia: el modelo genera respuestas habladas en malayo, inglés o mandarín, incluyendo mezclas del tipo "Tolong check email dulu, I need the report by petang ni", lo que permite atender usuarios multilingües con una única voz y sin GPU.
- Avisos e interacciones de reparto y logística: frases como "Eh boss, the parcel already reach or not ah?" muestran que el modelo está ajustado al registro coloquial local, adecuado para notificaciones de entrega o confirmaciones por voz en banca móvil y comercio electrónico.
- Sistemas de megafonía y avisos de transporte público: al ejecutarse en CPU a 15x tiempo real en un solo hilo, puede generar anuncios en tiempo real en dispositivos embebidos de bajo coste.
- Asistentes de voz en aplicaciones móviles o navegador: el archivo de 985 KB permite incluirlo en paquetes de aplicaciones sin añadir peso significativo; el runtime ONNX es multiplataforma.
- Accesibilidad y lectura de texto en voz alta: con 24 kHz mono y control de velocidad y tono, sirve para leer artículos o mensajes en mezcla de inglés y malayo.
- Generación de audio para vídeos y contenidos sociales: al ser un modelo de 1 MB y ejecutable en CPU, se puede integrar en pipelines de edición automática en servidores sin GPU, con una velocidad de 15x tiempo real en un Ryzen 7 7730U.
- Evaluación e investigación en TTS ultracomprimido: sirve como referencia reproducible para estudiar cuantización a 4 y 8 bits en modelos de voz, dado que la model card publica métricas detalladas y comparativas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 90 líneas no vistas en entrenamiento (20 inglés local, 20 malayo, 20 mandarín, 15 inglés + malayo, 15 mandarín + inglés):

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,31 | 3,31 | 3,33 | 2,60 |
| Error de caracteres ASR, media | 6,9 % | 7,2 % | 6,9 % | 9,1 % |
| Solo mandarín, error de caracteres | 16,5 % | 17,5 % | 12,9 % | 15,6 % |
| Mandarín + inglés, error de caracteres | 7,3 % | 7,3 % | 12,1 % | 16,3 % |
| Tamaño de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 35x tiempo real | 15x | 12x | 16x |

Prueba adicional sobre 28 líneas no vistas (error de caracteres medio): mandarín + malayo (14 líneas) 14,6 % para Fast 0.2 y 13,4 % para el 9 MB; tres idiomas en una línea (14 líneas) 16,6 % para Fast 0.2 y 12,5 % para el 9 MB.

Nota: UTMOS mide calidad de sonido, no acento. El 9 MB se midió sin su filtro de tono opcional. Las puntuaciones dependen de las líneas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 985 KB en disco y su grafo ONNX se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; cualquier CPU sirve. No se han reportado requisitos de GPU.
- Consumer GPU: no es necesario, y no se han publicado datos de rendimiento en GPU.
- Despliegue: ONNX Runtime (Python), con dependencias `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se mencionan integraciones con vLLM, llama.cpp o Ollama (no son aplicables a un modelo TTS).
- Latencia y throughput: 15x tiempo real en 1 hilo de CPU (Ryzen 7 7730U) para v0.2; 35x para la variante Fast 0.2; 12x para el 9 MB v0.1. Medido con otros programas en ejecución, por lo que se espera mejor rendimiento en un equipo en reposo.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | UTMOS22 | Error de caracteres medio | Velocidad (1 hilo CPU) | Licencia |
|---|---|---|---|---|---|---|
| 1 MB v0.2 (este) | 985 KB | en, ms, zh | 3,31 | 7,2 % | 15x | Apache-2.0 |
| 1 MB Fast 0.2 | 992 KB | en, ms, zh | 3,31 | 6,9 % | 35x | Apache-2.0 (mismo repositorio de autor) |
| 9 MB v0.1 | 9,3 MB | en, ms, zh | 3,33 | 6,9 % | 12x | Apache-2.0 (mismo autor) |
| 1 MB v0.1 | 986 KB | en, ms, zh | 2,60 | 9,1 % | 16x | Apache-2.0 (mismo autor) |

No se dispone de comparativas con modelos TTS de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las líneas solo en mandarín tienen más errores de reconocimiento que el modelo de 9 MB (17,5 % frente a 12,9 %).
- Una palabra suelta en malayo dentro de una frase en mandarín puede resultar poco clara.
- No soporta tamil.
- Algunas expresiones coloquiales pueden pronunciarse de forma incorrecta.
- UTMOS mide calidad de sonido, no acento; las puntuaciones solo son comparables dentro de la tabla publicada.
- No se ha medido el rendimiento en navegador.
- No hay contexto de texto largo ni gestión de conversaciones: es un modelo TTS por frase.
- Licencia Apache-2.0 (uso comercial y no comercial permitido), con la salvedad de las licencias de componentes upstream declaradas en la model card; los términos completos están en el repositorio de GitHub del proyecto (`LICENSE` y `NOTICE`).
- El modelo se entrega "AS IS", sin garantía de ningún tipo ni responsabilidad por parte de Suarify.
- El repositorio tiene 0 descargas y 1 like en el momento de redactar la ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Modelo de referencia 9 MB Yogesh: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1
- Variante 1 MB Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2/resolve/main/samples/01.wav (y `02.wav` a `10.wav` en la misma ruta)
