# Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2

## Resumen

Kuih TTS Yeeling Rojak 1 MB Fast 0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, distribuido como un único archivo ONNX de 992 KB con una voz femenina a 24 kHz en mono. Pertenece a la familia Kuih TTS, orientada a generar audio a partir de texto en el contexto lingüístico malasio denominado "rojak": inglés local, malayo y mandarín, tanto en frases puras como en mezclas entre idiomas.

Esta versión "Fast 0.2" comparte voz y pesos con la versión 1 MB v0.2, pero reduce aproximadamente a la mitad el coste de cómputo en inferencia: en una única hebra de CPU sobre un Ryzen 7 7730U alcanza unas 64 veces el tiempo real, frente a 31 veces de la v0.2. El modelo separa un componente de texto (0,52 M de pesos) y un componente de sonido (0,57 M de pesos), empaquetados a 4 y 8 bits respectivamente y descomprimidos una sola vez al cargar el archivo.

Su relevancia radica en que ofrece TTS multilingüe con mezcla de idiomas en menos de 1 MB de disco, licencia Apache-2.0 y ejecución en CPU sin GPU, lo que facilita su despliegue en dispositivos con recursos muy limitados. No obstante, la calidad objetiva es modesta (UTMOS22 de 1,48 sobre 5) y presenta un error de caracteres superior en mandarín que en inglés local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de dos componentes (texto 0,52 M de pesos, sonido 0,57 M de pesos), exportado a ONNX; vocabulario Kokoro v1.1 |
| Parametros totales | Aproximadamente 1,09 M (0,57 M en el componente de sonido y 0,52 M en el de texto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada `input_ids` int64 [1,T], sin longitud máxima declarada) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente a 4 bits (texto), descomprimidos al cargar el archivo |
| Idiomas soportados | Inglés (local malasio), malayo y mandarín, incluidas mezclas entre ellos; sin tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques de pesos muy reducidos. El componente de sonido (0,57 M de pesos) partió de Kuih TTS Yamini 1 MB y se adaptó a la voz actual con unas 600 líneas leídas por la versión 9 MB v0.3. El componente de texto (0,52 M de pesos) aprendió posteriormente el ritmo, el tono y las características de la versión de 9 MB a partir de 1.700 líneas. Los pesos se empaquetan a 8 bits en el bloque de sonido y mayoritariamente a 4 bits en el de texto, y se descomprimen una única vez durante la carga del archivo.

La aceleración de la variante "Fast" proviene de simplificar las operaciones matemáticas del componente de sonido: se sustituyen 64 ondas sinusoidales por una única fórmula cerrada y se emplea una transformada de Fourier en dos pasos. La entrada al modelo son identificadores de vocabulario Kokoro v1.1 generados por el módulo `frontend/`, junto con tres controles escalares: `speed` (1 normal, mayor que 1 más rápido), `pitch` (semitonos arriba o abajo, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo). La salida es audio mono a 24 kHz. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz a partir de texto en inglés local malasio, malayo y mandarín.
- Generación de habla con mezcla de idiomas dentro de una misma frase ("rojak"), como inglés con malayo o mandarín con inglés.
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de tono mediante `pitch` (en semitonos) y de rango tonal mediante `range`.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Salida de audio mono a 24 kHz en formato WAV (con `soundfile`).
- No se documentan capacidades de clonación de voz, control de emociones, tool calling, agentes ni visión.

## Casos de uso

- Síntesis de voz en el navegador o en aplicaciones web ligeras: al ocupar menos de 1 MB y ejecutarse con ONNX Runtime, el modelo puede cargarse en entornos cliente para leer avisos o notificaciones en contextos multilingües malasios.
- Atención al cliente telefónica o por voz: el modelo puede generar respuestas habladas en malayo, inglés local y mandarín, apropiado para servicios de soporte dirigidos a una población multilingüe que mezcla idiomas en la misma conversación.
- Sistemas embebidos y dispositivos IoT: con un único archivo ONNX de 992 KB y ejecución en una hebra de CPU a 64 veces el tiempo real, encaja en dispositivos con memoria muy limitada que necesitan anuncios de voz locales.
- Lectura de notificaciones y mensajes en aplicaciones de mensajería: permite convertir en audio mensajes mixtos malayo-inglés o mandarín-inglés, un patrón habitual en la comunicación diaria en Malasia.
- Accesibilidad para personas con discapacidad visual: puede leer en voz alta contenidos de aplicaciones o documentos en los tres idiomas soportados con una latencia baja en CPU.
- Generación de avisos de transporte público o comercio: anuncios de llegadas, aperturas o cambios de estado en estaciones y tiendas con frases cortas y repetitivas, donde el coste de cómputo es irrelevante.
- Prototipado rápido de interfaces de voz: útil para pruebas de concepto de asistentes o IVR en fase de desarrollo, gracias a la pequeña huella y a la ausencia de requisitos de GPU.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a 90 líneas no usadas en entrenamiento (20 de inglés local, 20 de malayo, 20 de mandarín, 15 de inglés con malayo y 15 de mandarín con inglés).

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.3 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,48 | 1,48 | 1,51 | 1,37 |
| Error de caracteres en reconocimiento de voz, media | 9,7 % | 9,0 % | 8,9 % | 12,6 % |
| Error de caracteres en líneas solo en mandarín | 18,6 % | 15,0 % | 12,4 % | 23,2 % |
| Error de caracteres en líneas solo en inglés local | 9,5 % | 9,2 % | 8,4 % | 11,5 % |
| Velocidad en 1 hebra de CPU (Ryzen 7 7730U) | 64x tiempo real | 31x | 21x | no ejecutado |
| Tamaño del archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

Advertencia del autor: UTMOS mide calidad del sonido, no acento ni tonos, y las puntuaciones dependen de las líneas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada: no aplica en ejecución estándar, ya que el modelo se ejecuta en CPU con ONNX Runtime; el archivo pesa 992 KB y los pesos se descomprimen al cargar.
- GPU recomendadas: ninguna específica; el autor solo reporta pruebas en CPU (Ryzen 7 7730U, 1 hebra).
- Compatibilidad con GPU de consumo: irrelevante para el uso previsto; puede ejecutarse en cualquier equipo, incluidos Raspberry Pi y dispositivos similares, siempre que dispongan de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (librería declarada), con dependencias Python `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: 64 veces el tiempo real en una hebra de CPU Ryzen 7 7730U; el rendimiento en navegador no está medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeeling Rojak 1 MB Fast 0.2 | ~1,09 M | No disponible | UTMOS22 1,48; CER medio 9,7 % | Apache-2.0 | ONNX, 992 KB |
| Kuih TTS Yeeling Rojak 1 MB v0.2 | ~1,09 M | No disponible | UTMOS22 1,48; CER medio 9,0 % | Apache-2.0 (según card de la familia) | ONNX, 985 KB |
| Kuih TTS Yeeling Rojak 9 MB v0.3 | No disponible | No disponible | UTMOS22 1,51; CER medio 8,9 % | Apache-2.0 (según card de la familia) | ONNX, 9,3 MB |
| Kuih TTS Yeeling Rojak 1 MB v0.1 | ~1 M | No disponible | UTMOS22 1,37; CER medio 12,6 % | Apache-2.0 (según card de la familia) | ONNX, 986 KB |

No se dispone de datos de modelos TTS de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- Las líneas en mandarín y en inglés local son algo menos claras que en la versión de 9 MB (CER de mandarín del 18,6 % frente al 12,4 %).
- El UTMOS de esta voz es bajo incluso en la versión de 9 MB (1,51), lo que indica una naturalidad limitada.
- No soporta tamil.
- Algunas expresiones coloquiales o argot pueden pronunciarse incorrectamente.
- La métrica UTMOS no mide acento ni tonos; los resultados solo son comparables dentro de la tabla del autor.
- No se ha medido el rendimiento en navegador.
- Los sesgos específicos de la voz no están documentados en la información disponible.
- Licencia Apache-2.0 para pesos y código de ejecución, salvo donde se declare una licencia upstream en el frontmatter de la card; los términos y créditos completos están en el repositorio de GitHub del proyecto.
- Aunque la licencia permite uso comercial, la calidad objetiva (UTMOS22 de 1,48 y CER medio del 9,7 %) debe evaluarse antes de emplearla en producción con requisitos altos de inteligibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2
- Kuih TTS Yeeling Rojak 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Kuih TTS Yeeling Rojak 9 MB v0.3: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3
- Kuih TTS Yamini Rojak 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y del 02 al 10 en la misma carpeta)
