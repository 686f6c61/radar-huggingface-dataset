# Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2

## Resumen

Kuih TTS Yiklung Hokkien 1MB v0.2 es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje general, sino un sistema TTS compacto especializado exclusivamente en el idioma hokkien (minnan), con voz masculina, que toma texto en caracteres chinos —tradicionales o simplificados— y genera audio mono a 24 kHz. El modelo se distribuye como un único fichero ONNX de 985 KB que se ejecuta en CPU sin GPU, lo que lo convierte en una opción viable para entornos con recursos muy limitados.

Su relevancia radica en la combinación de tamaño extremadamente reducido (alrededor de 1 MB, ~1,09M de pesos combinados entre la parte de sonido y la de texto) y un rendimiento de 27 veces el tiempo real por hilo de CPU, sin necesidad de conexión a internet ni de hardware especializado. El repositorio ocupa 0.0 GB y el modelo no registra descargas al momento de la ficha (creado el 30 de diciembre de 2026), aunque cuenta con un "like". Está pensado para aplicaciones de síntesis de voz en hokkien en dispositivos modestos o en el navegador, con control explícito de velocidad y pitch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS ligero sobre vocabulario Kokoro v1.1 (parte de texto + parte de sonido empaquetadas a 8 y 4 bits) |
| Parámetros totales | Aproximadamente 1,09 M (0,57 M de pesos en la parte de sonido + 0,52 M en la parte de texto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS) |
| Tipos de cuantización | Empaquetado a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetado al cargar |
| Idiomas soportados | Hokkien (minnan, código `nan`), entrada en caracteres chinos tradicionales o simplificados |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único fichero de 985 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos partes empaquetadas en un solo fichero ONNX. La parte de sonido (0,57 M de pesos) parte de la voz Yiklun 1MB y se transfirió a esta voz usando aproximadamente 600 líneas leídas por el modelo de 9 MB; la parte de texto (0,52 M de pesos) aprendió del modelo de 9 MB el timing, el pitch y las características a partir de 6.000 líneas. Los pesos se empaquetan a 8 bits para la parte de sonido y mayoritariamente a 4 bits para la de texto, y se desempaquetan una sola vez al cargar el fichero.

El frontend de texto a fonemas emplea `paradee_hokkien/hokkien_g2p.py` (Apache-2.0, sivasub987/paradee-hokkien-tts) y un léxico derivado del Diccionario de Minnan taiwanés del Ministerio de Educación (CC BY-SA 4.0, vía g0v/moedict-data-twblg). La audio de profesorado procede de MERaLiON-OmniVoice-Hokkien-TTS y el verificador de calidad de MERaLiON-3-3B-ASR. La arquitectura concreta (transformer o similar) no está detallada en la model card; se indica únicamente el vocabulario Kokoro v1.1 y el formato de entrada de tokens.

## Capacidades

- Síntesis de voz masculina en hokkien a partir de texto en caracteres chinos tradicionales o simplificados.
- Salida de audio mono a 24 kHz.
- Control de velocidad (`speed`, float32), pitch en semitonos (`pitch`, por defecto 0) y rango de movimiento de pitch (`range`, 1 normal, 0.5 más plano, 1.5 más vivo).
- Ejecución en CPU, sin GPU.
- Entrada mediante `input_ids` int64 [1,T] con IDs del vocabulario Kokoro v1.1 generados por el `frontend/`.
- No es un modelo generativo de texto: no ofrece razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidad multilingüe fuera del hokkien.

## Casos de uso

- Aplicaciones en dispositivos de bajo recurso (Raspberry Pi, microcontroladores con ONNX Runtime): el fichero de 985 KB y la ejecución en CPU permiten integrar una voz en hokkien en dispositivos sin GPU.
- Locución de avisos y anuncios en comercios o transporte orientados a comunidades hablantes de hokkien: el control de velocidad y pitch permite adaptar el tono del anuncio.
- Contenido educativo para aprendizaje de hokkien: las muestras de frases cotidianas (saludos, comida, familia) sirven de referencia auditiva con una velocidad de 27x tiempo real, lo que facilita generar bancos de frases rápidamente.
- Accesibilidad para personas mayores o con discapacidad visual que usen hokkien como lengua principal en interfaces de voz.
- Prototipado en navegador mediante ONNX: aunque la velocidad en navegador no se ha medido, el tamaño de 1 MB permite cargar el modelo sin coste apreciable de descarga.
- Generación de voces para subtitulado o doblaje de contenido corto: con la salida a 24 kHz y las muestras de referencia, sirve para pruebas de doblaje de frases sueltas.
- Investigación en TTS de lenguas minoritarias: el modelo ofrece una línea base open source y reproducible para hokkien con licencia permisiva.

## Benchmarks y rendimiento

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1.51 | 1.51 | 1.61 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0.95 | 0.95 | 1 |
| Líneas entendidas por MERaLiON-3-3B-ASR (error de carácter ≤ 35%) | 25 de 42 | no ejecutado | 26 de 42 |
| Error medio de carácter en las mismas líneas | 54% | no ejecutado | 45% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 64x tiempo real | 27x tiempo real | 19x tiempo real |
| Tamaño de fichero | 992 KB | 985 KB | 9.3 MB |

Las métricas se obtuvieron sobre 125 líneas de hokkien no usadas en entrenamiento; la comprobación de reconocimiento se ejecutó sobre la variante Fast. La propia model card advierte de que el reconocedor confunde a menudo el hokkien con otro idioma y que la prueba es pequeña, por lo que las columnas de ASR deben tratarse como aproximadamente equivalentes. UTMOS mide calidad de sonido, no acento ni tonos, y las puntuaciones dependen de las líneas de prueba.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con ONNX Runtime; no requiere GPU.
- VRAM: no disponible (modelo de ~1 MB que reside en memoria del sistema).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo: el fichero de 985 KB permite ejecución en equipos de escritorio, portátiles, Raspberry Pi y dispositivos embebidos con CPU suficiente.
- Opciones de despliegue: ONNX Runtime (librería `onnxruntime`) con las dependencias `soundfile` y `numpy`, más `opencc-python-reimplemented` para la conversión de caracteres chinos.
- Latencia y throughput: 27x tiempo real por hilo de CPU en Ryzen 7 7730U para la versión estándar; 64x tiempo real para la variante Fast 0.2. Velocidad en navegador no medida.
- Voz equivalente más rápida: Kuih TTS Yiklung Hokkien 1 MB Fast 0.2 (mismos pesos, alrededor del doble de velocidad en un hilo).

## Comparativa con modelos similares

| Modelo | Tamaño | Velocidad (1 hilo CPU) | UTMOS22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Hokkien 1 MB v0.2 | 985 KB | 27x tiempo real | 1.51 | Apache-2.0 | Hugging Face (público) |
| Kuih TTS Yiklung Hokkien 1 MB Fast 0.2 | 992 KB | 64x tiempo real | 1.51 | Apache-2.0 | Hugging Face (público) |
| Kuih TTS Yiklung Hokkien 9 MB v0.1 | 9.3 MB | 19x tiempo real | 1.61 | Apache-2.0 (declarada en el modelo original) | Hugging Face (público) |
| MERaLiON-OmniVoice-Hokkien-TTS (profesorado) | No disponible | No disponible | No disponible | No disponible en esta ficha | No disponible |

Los datos de la comparativa proceden de la propia model card del 1 MB v0.2. MERaLiON-OmniVoice-Hokkien-TTS se usa como fuente de audio de profesorado y MERaLiON-3-3B-ASR como verificador; no se dispone de métricas comparativas adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo habla hokkien; no admite otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco claras.
- El modelo no ha sido revisado todavía por un hablante nativo de hokkien.
- UTMOS22 bajo (1.51) también en el modelo de 9 MB para esta voz; la calidad de sonido es limitada en términos absolutos.
- En la comprobación de reconocimiento de carácter, la variante estándar 1 MB v0.2 no fue evaluada; solo se ejecutó sobre la Fast.
- El verificador ASR confunde con frecuencia el hokkien con otro idioma, y la prueba es de 42 líneas, por lo que los resultados de ASR deben tomarse con cautela.
- La velocidad en navegador no está medida; no hay garantía de rendimiento en ese entorno.
- Licencia Apache-2.0, con excepciones declaradas por licencias upstream (por ejemplo, el léxico bajo CC BY-SA 4.0 procedente de Taiwan MoE y g0v/moedict-data-twblg); debe revisarse `NOTICE` en el repositorio GitHub de suarify/kuih-tts antes de un uso comercial.
- El modelo y sus salidas se proporcionan "tal cual", sin garantía de ningún tipo, y Suarify no ofrece cobertura de responsabilidad por su uso.
- Es un modelo TTS: no tiene capacidades de razonamiento, visión, código ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2
- Variante Fast: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2
- Versión 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- Modelo base de la voz: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- G2P y léxico upstream: sivasub987/paradee-hokkien-tts (Apache-2.0), g0v/moedict-data-twblg (CC BY-SA 4.0)
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2/resolve/main/samples/01.wav (a 10.wav)
- Comando de ejemplo: `python synth.py "汝今仔日欲去佗位食飯？" out.wav`
- Dependencias: `pip install onnxruntime soundfile numpy opencc-python-reimplemented`
