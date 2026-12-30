# Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1

## Resumen

Kuih TTS Yazir Rojak 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX publicado por Suarify, con un peso de 987.449 bytes (menos de 1 MB) y salida a 24 kHz mono. Está diseñado para convertir texto mixto en inglés, malayo, mandarín, singlish y manglish en audio hablado, cubriendo el registro del inglés de Singapur y Malasia junto con el malayo y el chino.

El modelo deriva de Suarify/kuih-tts-yazir-rojak-1mb-v0.1 y la variante Fast 0.1 conserva los pesos del hablante pero sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. La numeración de la versión Fast es independiente de la versión de entrenamiento.

Su relevancia radica en el tamaño extremadamente reducido del grafo ONNX, que permite integrar síntesis con pronunciación adaptada a mezclas de malayo, inglés y chino en dispositivos con recursos muy limitados, aunque el repositorio aún no tiene descargas ni valoraciones y la validación publicada no acredita precisión de pronunciación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de síntesis de voz, con pesos de hablante y banco armónico sustituido por suma en forma cerrada) |
| Parametros totales | no disponible (peso ONNX de 987.449 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), malayo (ms), mandarín (zh), más singlish y manglish |
| Licencia | Apache-2.0 (con excepciones de licencias upstream declaradas para recursos léxicos, por ejemplo CC BY-SA 4.0 y CC BY 4.0) |
| Formato de pesos | ONNX (fichero `kuih-tts-yazir-rojak-1mb-fast-0.1.onnx`); el runtime y los recursos de pronunciación requieren almacenamiento adicional |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna, el número de parámetros ni el procedimiento de entrenamiento. Se sabe que el modelo es una variante optimizada de Suarify/kuih-tts-yazir-rojak-1mb-v0.1 (revisión `d6cafbcc7c89b63be2c52f13b7c69ce20daa4008`), sobre la que se aplican tres cambios: sustitución del banco armónico explícito por una suma en forma cerrada, precomputación de la normalización de solapamiento y simplificación de la interpolación del limitador. El resultado es un grafo ONNX de 987.449 bytes que conserva los pesos del hablante.

La síntesis se ejecuta localmente desde el repositorio mediante `synth.py`, con dependencias instaladas desde `requirements.txt` y el modelo lingüístico `en_core_web_sm` de spaCy para el procesado previo del texto. El control prosódico expone tres parámetros: tono en semitonos (`--pitch`), rango de variación de tono (`--range`) y velocidad (`--speed`). No hay datos publicados sobre tamaño del conjunto de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en inglés, malayo y mandarín, con soporte declarado para texto mixto y variedades singlish y manglish.
- Control prosódico mediante tono (semitonos), rango tonal y velocidad de lectura.
- Salida de audio a 24 kHz en mono.
- Ejecución local en formato ONNX sin necesidad de token, inicio de sesión ni acceso privado en Hugging Face.
- Validación publicada de 60 comprobaciones de síntesis con salida finita, no silenciosa y por debajo de escala completa.
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Aplicaciones de lectura en voz alta para contenidos en inglés de Singapur o Malasia: el modelo admite texto singlish y manglish junto con malayo y mandarín, lo que permite narrar artículos o avisos con la mezcla lingüística habitual en la región.
- Interfaces de voz embebidas en dispositivos con poco almacenamiento: el grafo ONNX ocupa 987.449 bytes, de modo que puede incluirse en firmwares o aplicaciones móviles donde un TTS convencional no cabe, siempre sumando el espacio del runtime y los recursos de pronunciación.
- Avisos y anuncios en transporte o comercio local: se pueden generar mensajes en malayo, mandarín e inglés con un único modelo y ajustar la velocidad y el tono según el contexto de reproducción.
- Prototipado de asistentes conversacionales multilingües: la API local (`synth.py`) permite integrar la síntesis en un pipeline de pruebas sin depender de servicios en la nube.
- Generación de audiolibros o material educativo en registros mixtos: el control de tono, rango y velocidad facilita adaptar la locución a distintos tipos de contenido.
- Pruebas de accesibilidad en aplicaciones web: el modelo puede servir como capa de lectura para usuarios con dificultades visuales en entornos donde se requiere soporte simultáneo de inglés, malayo y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única validación reportada consiste en 60 comprobaciones de síntesis que produjeron salida finita, no silenciosa y por debajo de escala completa, con longitudes de demostración coincidentes con la fuente compacta. El autor indica expresamente que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el peso del modelo es de 987.449 bytes, pero el runtime y los recursos de pronunciación requieren almacenamiento adicional no cuantificado.
- GPU recomendadas: no disponible; el formato ONNX permite ejecución en CPU o GPU, pero no se publican requisitos ni referencias de hardware.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del grafo es plausible en equipos de consumo, aunque no hay datos que lo confirmen.
- Opciones de despliegue: ejecución local con Python mediante `synth.py` y ONNX Runtime; el repositorio incluye una demo de navegador con gestión de streaming separada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que la validación no establece velocidad específica por dispositivo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yazir Rojak 1MB Fast 0.1 | no disponible (peso ONNX de 987.449 bytes) | no disponible | sin benchmarks publicados | Apache-2.0 con excepciones upstream | Hugging Face, descarga abierta |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La validación publicada no acredita precisión de pronunciación ni equivalencia perceptiva frente a la versión compacta de origen.
- No hay benchmarks ni evaluaciones de sesgo, por lo que se desconoce el comportamiento en acentos, dialectos o registros fuera de los declarados.
- El modelo cubre inglés, malayo, mandarín, singlish y manglish; no se declara soporte para otras lenguas.
- La licencia Apache-2.0 se aplica a pesos y código de runtime, pero existen excepciones por licencias upstream de recursos léxicos (por ejemplo CC BY-SA 4.0 para Wiktionary o léxicos hokkien, y CC BY 4.0 para fuentes cantonés); es necesario revisar `LICENSE` y `NOTICE` del repositorio de GitHub antes de un uso comercial.
- El modelo se distribuye tal cual, sin garantía de ningún tipo ni cobertura de responsabilidad por parte de Suarify.
- El repositorio registra 0 descargas y 0 valoraciones, por lo que no existe evidencia comunitaria de uso en producción.
- El runtime y los recursos de pronunciación ocupan almacenamiento adicional más allá del fichero ONNX de 987.449 bytes.
- La demo de navegador gestiona el streaming de forma separada, por lo que su comportamiento no queda cubierto por las comprobaciones de validación publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.1/tree/d6cafbcc7c89b63be2c52f13b7c69ce20daa4008
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Fichero ONNX: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1/blob/main/kuih-tts-yazir-rojak-1mb-fast-0.1.onnx
- Vista previa de audio: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1/blob/main/samples/preview.wav
- Comparativa de audio: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1/blob/main/samples/comparison.wav
- Validación: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1/blob/main/validation.json
