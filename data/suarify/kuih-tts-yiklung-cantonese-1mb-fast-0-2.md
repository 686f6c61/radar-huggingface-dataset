# Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.2

## Resumen

`kuih-tts-yiklung-cantonese-1mb-fast-0.2` es un modelo de síntesis de voz (text-to-speech) en cantonés desarrollado por Suarify, publicado en Hugging Face bajo licencia CC-BY-4.0. Concretamente, es una variante optimizada en velocidad del modelo `kuih-tts-yiklung-cantonese-1mb-v0.2`, que comparte exactamente los mismos pesos y la misma voz (una voz masculina), pero ejecuta las operaciones de la parte de audio con menos aritmética, resultando aproximadamente el doble de rápido en un solo hilo de CPU (67x tiempo real frente a 29x).

El modelo se distribuye como un único archivo ONNX de 992 KB con pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente a 4 bits (parte de texto), que se desempaquetan una sola vez al cargar el archivo. Genera audio mono a 24 kHz y acepta como entrada caracteres chinos, tanto tradicionales como simplificados. Su relevancia radica en que ofrece TTS en cantonés con una huella de almacenamiento inferior a 1 MB y una velocidad de inferencia elevada en CPU, lo que lo hace viable en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal con parte de texto y parte de sonido, exportado a ONNX) |
| Parametros totales | Aproximadamente 1,09 M (0,57 M en la parte de sonido y 0,52 M en la parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente a 4 bits (parte de texto) |
| Idiomas soportados | Cantonés (yue) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (archivo único de 992 KB) |

## Arquitectura y entrenamiento

La arquitectura no se describe en detalle en la información disponible, pero la model card indica que el modelo se compone de dos partes: una parte de sonido (0,57 M de parámetros) y una parte de texto (0,52 M). La parte de sonido partió del modelo `kuih-tts-yiklun-rojak-1mb-v0.2` y se adaptó a esta voz mediante unas 600 líneas leídas por el modelo de 9 MB (`kuih-tts-yiklung-cantonese-9mb-v0.1`). Después, la parte de texto (0,52 M) aprendió el timing, el tono y las características del modelo de 9 MB a partir de 6.000 líneas.

La variante "Fast" realiza las mismas operaciones matemáticas de sonido con menos aritmética: emplea una fórmula cerrada en lugar de 96 ondas sinusoidales y una transformada de Fourier en dos pasos. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente a 4 bits (texto), y se desempaquetan una sola vez al cargar el archivo. La model card no detalla el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. Como fuentes se citan el audio del profesor OmniVoice (`k2-fsa/OmniVoice`), el modelo de comprobación SenseVoiceSmall (FunAudioLLM), el corpus de texto Multi-purpose Cantonese life-scenarios corpus (CC-BY-4.0), ToJyutping para jyutping y OpenCC para la conversión de escritura.

## Capacidades

- Síntesis de voz en cantonés únicamente, a partir de caracteres chinos en tradicional o simplificado.
- Control de velocidad mediante el parámetro `speed` (1 normal, mayor que 1 más rápido).
- Control de tono mediante el parámetro `pitch` (en semitonos, por defecto 0).
- Control de rango tonal mediante el parámetro `range` (1 normal, 0,5 más plano, 1,5 más vivo).
- Generación de audio mono a 24 kHz en un único archivo ONNX.
- Inferencia ligera y rápida en CPU (67x tiempo real en un hilo en Ryzen 7 7730U).
- Soporte de entrada mediante `input_ids` (ids del vocabulario Kokoro v1.1 generados por el frontend incluido).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Atención al cliente automatizada en cantonés: el modelo puede convertir respuestas de texto en voz con una latencia muy baja (67x tiempo real en CPU), lo que permite gestionar conversaciones de IVR o sistemas telefónicos sin depender de GPU.
- Asistentes de voz en dispositivos embebidos: gracias a un único archivo ONNX de menos de 1 MB, puede integrarse en dispositivos con memoria y cómputo muy limitados que no pueden ejecutar modelos TTS más grandes.
- Aplicaciones móviles de accesibilidad: lectura en voz alta de texto en cantonés para usuarios con discapacidad visual, ejecutándose directamente en el dispositivo sin conexión a servidores externos.
- Generación de audiolibros o contenidos en cantonés: producción offline por lotes de audio en cantonés a partir de transcripciones, con control de velocidad y tono mediante `speed`, `pitch` y `range`.
- Sistemas de navegación o anuncios públicos: generación de avisos en cantonés en tiempo real con baja latencia y requisitos de hardware mínimos.
- Pruebas y prototipado de pipelines de TTS: la velocidad de inferencia en CPU permite iterar rápidamente en desarrollo, aunque para producción de mayor calidad podría considerarse el modelo de 9 MB del mismo autor.

## Benchmarks y rendimiento

Los datos publicados provienen de 125 líneas en cantonés no utilizadas en el entrenamiento. La comprobación de habla se ejecutó sobre la variante Fast; el archivo estándar contiene los mismos pesos.

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,53 | 1,52 | 1,66 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Líneas entendidas por SenseVoice (error de carácter 35% o menor) | 108 de 125 | no ejecutado | 104 de 125 |
| Error medio de carácter, mismas líneas | 16% | no ejecutado | 19% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 29x | 20x |
| Tamaño del archivo | 992 KB | 985 KB | 9,3 MB |

Las puntuaciones UTMOS dependen de las líneas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo está diseñado para CPU; el archivo ONNX ocupa 992 KB).
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Su reducido tamaño permite ejecutarlo en cualquier CPU moderna.
- Cabe en consumer GPU: sí, por su tamaño mínimo (992 KB) cabe en cualquier GPU, aunque la model card está orientada a CPU.
- Opciones de despliegue: `onnxruntime` (librería principal), con dependencias `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`. Se ejecuta con el script `synth.py` incluido.
- Latencia y throughput estimados: 67x tiempo real en un solo hilo de CPU (Ryzen 7 7730U); velocidad en navegador no medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (UTMOS) | Velocidad (1 hilo CPU) | Licencia | Tamaño |
|---|---|---|---|---|---|---|
| kuih-tts-yiklung-cantonese-1mb-fast-0.2 | ~1,09 M | no disponible | 1,53 | 67x tiempo real | CC-BY-4.0 | 992 KB |
| kuih-tts-yiklung-cantonese-1mb-v0.2 | ~1,09 M | no disponible | 1,52 | 29x tiempo real | CC-BY-4.0 | 985 KB |
| kuih-tts-yiklung-cantonese-9mb-v0.1 | ~9 M (estimado) | no disponible | 1,66 | 20x tiempo real | CC-BY-4.0 | 9,3 MB |

No se dispone de información sobre otros modelos TTS en cantonés comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo habla únicamente cantonés; no admite otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco inteligibles.
- Las puntuaciones (UTMOS, error de carácter) provienen de evaluaciones automáticas, no de pruebas de escucha humana.
- La naturalidad (UTMOS) es baja para esta voz incluso en el modelo de 9 MB.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero pueden aparecer artefactos de audio o pronunciación incorrecta en textos atípicos.
- Restricciones de licencia: CC-BY-4.0 exige mantener la atribución al autor al usar o compartir el modelo; el código de ejecución es Apache-2.0.
- El modelo se proporciona "AS IS", sin garantía de ningún tipo ni responsabilidad del autor por su uso.
- No se han medido la velocidad en navegador ni el comportamiento en otros entornos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.2
- Modelo de referencia 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2
- Modelo de referencia 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Profesor de audio OmniVoice: `k2-fsa/OmniVoice`
- Corpus de texto: `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0)
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.2/resolve/main/samples/01.wav (01-10 disponibles)
