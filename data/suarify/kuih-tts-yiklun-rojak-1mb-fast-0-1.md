# Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.1

## Resumen

Yiklun · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face con licencia Apache-2.0. Su rasgo más distintivo es el tamaño: el grafo ONNX de la voz ocupa exactamente 987.449 bytes (menos de 1 MB) y genera audio mono a 24 kHz. Está diseñado para leer texto en Singlish, Manglish, malayo, mandarín y mezclas de estos idiomas, lo que lo orienta a mercados del sudeste asiático.

El modelo deriva de `Suarify/kuih-tts-yiklun-rojak-1mb-v0.1` y su variante "Fast" se centra en optimizaciones de inferencia más que en reentrenamiento: conserva los pesos del hablante, sustituye un banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión de Fast es independiente de la versión de entrenamiento.

Es relevante porque demuestra que una voz TTS utilizable cabe en un megabyte y se puede ejecutar con un runtime ONNX ligero, lo que abre la puerta a despliegues en dispositivos con recursos muy limitados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de síntesis de voz (text-to-speech); detalle interno no disponible |
| Parametros totales | No disponible (el fichero de voz pesa 987.449 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); además Singlish, Manglish y texto mezclado |
| Licencia | Apache-2.0 (con excepciones por licencias upstream: CC BY-SA 4.0 en léxicos Wiktionary y hokkien, CC BY 4.0 en fuentes cantonés) |
| Formato de pesos | ONNX (`kuih-tts-yiklun-rojak-1mb-fast-0.1.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Biblioteca | onnx |
| Tamaño del repositorio | 0.0 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información pública disponible no detalla la arquitectura interna del modelo (si es una red neuronal acústica, un vocoder, un modelo híbrido o una combinación). Lo que sí se documenta es que se distribuye como un grafo ONNX de 987.449 bytes y que funciona a 24 kHz mono. La variante Fast 0.1 se obtiene a partir de `kuih-tts-yiklun-rojak-1mb-v0.1` mediante cambios en el grafo de inferencia: mantiene los pesos del hablante, sustituye un banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador.

No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens o horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El control de prosodia expuesto al usuario incluye tono en semitonos (`--pitch`), rango del movimiento de tono (`--range`) y velocidad (`--speed`), lo que indica módulos de manipulación de prosodia en tiempo de síntesis. Tampoco se documenta decodificación especulativa ni atención lineal.

## Capacidades

- Síntesis de voz a partir de texto en inglés, malayo y mandarín.
- Soporte específico de Singlish y Manglish, incluyendo texto mezclado de varios idiomas en una misma frase.
- Salida de audio mono a 24 kHz.
- Control de prosodia en tiempo de inferencia: tono en semitonos, rango de movimiento tonal y velocidad de lectura.
- Ejecución local mediante ONNX con dependencias Python (`requirements.txt` y `en_core_web_sm` de spaCy para el procesamiento de texto).
- Demo de navegador con manejo de streaming documentada en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones para el sudeste asiático: el modelo acepta frases en Singlish y malayo y devuelve audio a 24 kHz, adecuado para avisos cortos en apps móviles.
- Locución de contenido en manglish para vídeos y podcasts: permite generar narración con entonación ajustable (`--pitch`, `--range`, `--speed`) sin depender de servicios en la nube.
- Sistemas embebidos y dispositivos con memoria muy restringida: al ocupar menos de 1 MB el grafo de voz, cabe en microcontroladores o dispositivos IoT con un runtime ONNX mínimo, algo inviable para modelos TTS de cientos de megabytes.
- Prototipado rápido de interfaces conversacionales: el script `synth.py` sintetiza una frase desde línea de comandos, lo que facilita pruebas de UX antes de integrar un motor TTS mayor.
- Accesibilidad y lectura de textos multilingües en aplicaciones educativas: cubre inglés, malayo y mandarín con un único modelo, útil en contextos escolares de Singapur y Malasia donde se mezclan idiomas.
- Generación de audios de prueba para evaluación de ASR: al ser determinista y pequeño, sirve para crear datasets sintéticos de referencia en los tres idiomas soportados.
- Demos web con streaming: la model card menciona que la demo de navegador gestiona el streaming por separado, lo que permite integrarlo en interfaces web con reproducción progresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La validación documentada consiste en 60 comprobaciones de síntesis que produjeron salida finita, no silenciosa y por debajo de escala completa; la model card aclara explícitamente que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Requisitos de hardware

- VRAM estimada: no disponible. El grafo ONNX de voz pesa 987.449 bytes, pero la model card advierte de que el runtime y los recursos de pronunciación requieren almacenamiento adicional; no se cuantifica el pico de memoria.
- GPU recomendadas: no disponible. El formato ONNX permite ejecución en CPU y en GPU, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño del grafo, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: runtime ONNX (biblioteca `onnx`), script `synth.py` del repositorio y demo de navegador con streaming. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: no disponible. La model card indica que las comprobaciones no establecen velocidad específica por dispositivo.
- Dependencias de ejecución: `requirements.txt` del repositorio y `en_core_web_sm` de spaCy.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, los modelos TTS open source habituales (por ejemplo, familias como Piper o Coqui XTTS) se distribuyen con pesos de decenas a cientos de megabytes, mientras que este modelo declara un grafo de voz de 987.449 bytes; no obstante, no hay cifras públicas de calidad, latencia ni cobertura de idiomas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yiklun · Rojak · Kuih TTS 1MB Fast 0.1 | No disponible (grafo ONNX de 987.449 bytes) | No aplica | Apache-2.0 (con excepciones upstream) | Hugging Face, ONNX |
| Alternativas TTS open source | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- La validación publicada (60 comprobaciones de síntesis) no acredita precisión de pronunciación ni equivalencia perceptiva frente al modelo base.
- No hay mediciones de latencia ni de throughput por dispositivo; el rendimiento real dependerá del runtime ONNX y del hardware.
- La cobertura lingüística se limita a inglés, malayo, mandarín, Singlish y Manglish; no se documenta soporte de otros idiomas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 24 de diciembre de 2026, por lo que no existe evidencia comunitaria de uso en producción.
- La licencia Apache-2.0 se aplica con excepciones: algunos recursos upstream están bajo CC BY-SA 4.0 (léxicos Wiktionary y hokkien) y CC BY 4.0 (fuentes cantonés), lo que puede imponer obligaciones adicionales de atribución o compartir igual en usos comerciales.
- La model card declara que el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo y sin cobertura de responsabilidad por parte de Suarify.
- El número de versión de Fast (0.1) es independiente de la versión de entrenamiento, lo que puede complicar el trazado de cambios entre variantes.
- No se documentan sesgos conocidos ni tasas de alucinación o errores de pronunciación; al tratarse de un modelo TTS, el riesgo principal es la pronunciación incorrecta de texto no visto o de mezclas de idiomas poco frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1/tree/cf40dd2a78c5c85b251059ccbb4a60b1e1c8fadc
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Fichero de voz ONNX: `kuih-tts-yiklun-rojak-1mb-fast-0.1.onnx` (en el repositorio)
- Previsualización: `samples/preview.wav` (en el repositorio)
- Comparativa de cuatro pares: `samples/comparison.wav` (en el repositorio)
- Validación: `validation.json` (en el repositorio)
