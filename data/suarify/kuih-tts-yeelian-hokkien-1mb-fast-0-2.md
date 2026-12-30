# Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.2

## Resumen

Kuih TTS Yeelian Hokkien 1 MB Fast 0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en el idioma hokkien (min nan). El modelo genera audio monofónico a 24 kHz con una voz femenina y acepta como entrada caracteres chinos, tanto en escritura tradicional como simplificada. Su peso total es de 992 KB en un único fichero ONNX, lo que lo convierte en una opción extremadamente ligera para despliegues en entornos con recursos muy limitados.

La variante "Fast" comparte la misma voz y los mismos pesos que la versión 1 MB v0.2, pero duplica la velocidad de inferencia en un solo hilo de CPU (56x tiempo real frente a 32x en un Ryzen 7 7730U). Esto se consigue simplificando el cálculo de la parte de sonido: una fórmula cerrada en lugar de 64 ondas sinusoidales y una transformada de Fourier en dos pasos.

Es relevante ahora por su combinación de tamano mínimo, licencia Apache-2.0 (uso comercial permitido) y una velocidad de inferencia muy alta en CPU, lo que facilita la integración en aplicaciones ligeras y entornos sin GPU para una lengua con pocos recursos y escasa representación en el ecosistema TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS en ONNX; componentes de sonido y texto separados con pesos empaquetados a 8 y 4 bits) |
| Parametros totales | 0,57 M (parte de sonido) + 0,52 M (parte de texto) = aprox. 1,09 M |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (entrada basada en secuencia de caracteres; sin ventana de contexto declarada) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados al cargar el fichero |
| Idiomas soportados | Hokkien (min nan) únicamente |
| Licencia | Apache-2.0 (con licencias upstream declaradas en la model card) |
| Formato de pesos | ONNX (fichero único de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos partes: una parte de sonido (0,57 M de pesos) y una parte de texto (0,52 M de pesos). La parte de sonido partió de Yeeling 1 MB y se transfirió a esta voz utilizando unas 600 líneas leídas por el modelo de 9 MB (kuih-tts-yeelian-hokkien-9mb-v0.1). La parte de texto aprendió el timing, el pitch y las características del modelo de 9 MB a partir de 6.000 líneas. Los pesos se empaquetan a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la parte de texto, y se desempaquetan una sola vez al cargar el fichero.

La variante "Fast" reduce la carga aritmética del cálculo de sonido: emplea una fórmula cerrada en lugar de 64 ondas sinusoidales y una transformada de Fourier en dos pasos. La entrada se construye con identificadores del vocabulario Kokoro v1.1 generados por `frontend/`, y el modelo acepta parámetros de control de velocidad, tono (en semitonos) y rango de movimiento de tono. No se especifican en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en hokkien a 24 kHz, mono, con voz femenina.
- Entrada de texto en caracteres chinos, tradicionales o simplificados.
- Conversión de grafía a fonética (G2P) mediante el módulo `frontend/vendor/paradee_hokkien/hokkien_g2p.py`.
- Control paramétrico de velocidad (`speed`), tono (`pitch`, en semitonos) y rango de movimiento de tono (`range`).
- Inferencia en CPU con una sola hebra a 56x tiempo real (Ryzen 7 7730U).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües fuera del hokkien.
- No incluye visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Aplicaciones de lectura de texto en hokkien: el modelo convierte caracteres chinos tradicionales o simplificados en audio comprensible, adecuado para herramientas de accesibilidad o lectura de contenidos en esta lengua.
- Integración en dispositivos con CPU y memoria muy limitados: con 992 KB de peso y 56x tiempo real en una sola hebra, puede ejecutarse en Raspberry Pi o navegadores sin GPU.
- Generación de avisos y locuciones predefinidas: permite sintetizar frases frecuentes en aplicaciones de atención al público o señalización con pronunciación controlada mediante los parámetros `speed`, `pitch` y `range`.
- Prototipado de conversores texto-voz para lenguas minoritarias: sirve como base ligera para experimentos de TTS en hokkien con coste de cómputo mínimo.
- Pruebas de integración en pipelines de audio: su formato ONNX y dependencias mínimas (`onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented`) simplifican la incorporación en flujos automatizados de generación de audio.
- Docencia e investigación en procesamiento de voz: el tamaño reducido y el código abierto permiten estudiar técnicas de empaquetado de pesos y optimización aritmética en modelos TTS.
- Generación de muestras de voz para evaluación lingüística: las frases de ejemplo de la model card (10 muestras) muestran su uso para validar inteligibilidad y naturalidad con hablantes nativos.

## Benchmarks y rendimiento

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,79 | 1,79 | 1,71 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Líneas entendidas por MERaLiON-3-3B-ASR (error de carácter ≤ 35%) | 22 de 42 | no ejecutado | 18 de 42 |
| Error medio de carácter, mismas líneas | 67% | no ejecutado | 77% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 56x tiempo real | 32x | 22x |
| Tamano del fichero | 992 KB | 985 KB | 9,3 MB |

Las métricas se obtuvieron sobre 125 líneas de hokkien no usadas en el entrenamiento. El autor advierte que el reconocedor confunde a menudo el hokkien con otra lengua y que la muestra es pequeña, por lo que las columnas deben considerarse aproximadamente equivalentes. UTMOS mide calidad de sonido, no acento ni tonos. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; al ser un modelo de 992 KB no requiere GPU.
- Cabe en cualquier dispositivo, incluidos equipos de consumo y sistemas embebidos, con memoria RAM mínima (el fichero de pesos ocupa 992 KB).
- Opciones de despliegue: ONNX Runtime con `pip install onnxruntime soundfile numpy opencc-python-reimplemented`; el repositorio incluye `synth.py` para síntesis por línea de comandos.
- Latencia y throughput: 56x tiempo real en una sola hebra de CPU sobre Ryzen 7 7730U; el rendimiento en navegador no está medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeelian Hokkien 1 MB Fast 0.2 | aprox. 1,09 M (992 KB ONNX) | no disponible | UTMOS 1,79; 56x tiempo real en CPU | Apache-2.0 | Hugging Face, abierto |
| Kuih TTS Yeelian Hokkien 1 MB v0.2 | aprox. 1,09 M (985 KB) | no disponible | UTMOS 1,79; 32x tiempo real en CPU | Apache-2.0 | Hugging Face, abierto |
| Kuih TTS Yeelian Hokkien 9 MB v0.1 | no disponible (9,3 MB) | no disponible | UTMOS 1,71; 22x tiempo real en CPU; 18/42 líneas entendidas | Apache-2.0 (según repositorio) | Hugging Face, abierto |
| MERaLiON-OmniVoice-Hokkien-TTS | no disponible | no disponible | no disponible | no disponible | usado como audio de profesor |

## Limitaciones y advertencias

- Solo habla hokkien; no admite otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco claras.
- No ha sido validado todavía por un hablante nativo de hokkien.
- UTMOS es bajo para esta voz también en el modelo de 9 MB (1,71), lo que indica una naturalidad limitada.
- El reconocedor MERaLiON-3-3B-ASR confunde a menudo el hokkien con otra lengua y la muestra de evaluación es pequeña (42 líneas), por lo que las métricas de inteligibilidad son aproximadas.
- UTMOS no mide acento ni tonos.
- La velocidad en navegador no se ha medido.
- La licencia Apache-2.0 permite uso comercial, pero existen licencias upstream declaradas (audio de profesor MERaLiON-OmniVoice-Hokkien-TTS, G2P Apache-2.0, lexicón CC BY-SA 4.0 de Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan vía g0v/moedict-data-twblg) que deben respetarse; los términos completos están en `LICENSE` y `NOTICE` del repositorio GitHub.
- El modelo no dispone de datos publicados sobre sesgos, alucinación (en el sentido de contenido incorrecto) ni comportamiento fuera de las frases de ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.2
- Versión 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2
- Versión 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- Yeeling 1 MB (origen de la parte de sonido): https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Audio de profesor: MERaLiON-OmniVoice-Hokkien-TTS (sin enlace directo en la información disponible)
- Verificador: MERaLiON-3-3B-ASR (sin enlace directo en la información disponible)
- G2P de hokkien: `frontend/vendor/paradee_hokkien/hokkien_g2p.py` (Apache-2.0, sivasub987/paradee-hokkien-tts)
- Lexicón: Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan vía g0v/moedict-data-twblg (CC BY-SA 4.0)
