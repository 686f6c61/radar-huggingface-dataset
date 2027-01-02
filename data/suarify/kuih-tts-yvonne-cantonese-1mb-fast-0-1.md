# Suarify/kuih-tts-yvonne-cantonese-1mb-fast-0.1

## Resumen

Kuih TTS Yvonne Cantonese 1 MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) para cantonés desarrollado por Suarify. Empaqueta una voz femenina completa en un único archivo ONNX de 992 KB y sintetiza audio mono a 24 kHz a partir de caracteres chinos, tanto tradicionales como simplificados. Su propuesta es el despliegue ultraligero: 1,09 millones de parámetros que permiten generar voz en CPU sin GPU.

La versión Fast mantiene los mismos pesos que la v0.1 y su objetivo es la velocidad de inferencia. Según la model card, procesa 69 veces el tiempo real en un solo hilo de CPU (Ryzen 7 7730U), frente a 32x de la v0.1 y 22x de la variante de 9 MB. La calidad subjetiva (UTMOS22) apenas cambia: 3.12 frente a 3.14.

Es relevante para aplicaciones de voz en dispositivos con recursos limitados (móviles, navegadores, Raspberry Pi) donde el idioma sea cantonés y no se requiera una voz multilingüe ni control prosódico avanzado. La inferencia se hace con ONNX Runtime y un frontend basado en el vocabulario de Kokoro v1.1 y en la conversión a jyutping con ToJyutping.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de texto a voz con parte de texto y parte de sonido separadas (detalles completos no disponibles; frontend basado en el vocabulario de Kokoro v1.1) |
| Parametros totales | 1,09 M (parte de sonido: 0,57 M; parte de texto: 0,52 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), despaquetados al cargar |
| Idiomas soportados | Cantonés (yue) |
| Licencia | CC-BY-4.0 (el código de runtime es Apache-2.0) |
| Formato de pesos | ONNX (archivo único de 992 KB) |

Otros datos: salida de audio mono a 24 kHz; entradas de control `speed`, `pitch` (semitonos) y `range` (movimiento de tono); el tamaño del repositorio en Hugging Face aparece como 0.0 GB en los metadatos.

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos partes. La parte de sonido (0,57 M de parámetros) partió de la voz Yvonne 1 MB de la variante Singlish y se trasladó a esta voz cantonesa con unas 600 líneas leídas por la variante de 9 MB. Después, la parte de texto (0,52 M de parámetros) aprendió el timing, el tono y las características del modelo de 9 MB a partir de 6.000 líneas. Los pesos se empaquetan a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la de texto, y se despaquean una sola vez al cargar el archivo.

La versión Fast no introduce un modelo distinto: realiza la misma síntesis con menos aritmética, sustituyendo 64 ondas sinusoidales por una fórmula cerrada y empleando una transformada de Fourier en dos pasos. Como datos de entrenamiento se cita el corpus de escenarios cotidianos en cantonés `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0), con audio de tipo teacher de OmniVoice (`k2-fsa/OmniVoice`). El idioma se convierte a jyutping con ToJyutping y la conversión de escritura se hace con OpenCC. No se documenta uso de RLHF ni de DPO.

## Capacidades

- Síntesis de voz femenina en cantonés a partir de texto en caracteres chinos, tradicionales o simplificados.
- Salida de audio mono a 24 kHz.
- Control de velocidad de habla mediante el parámetro `speed` (1 = normal, >1 más rápida).
- Control de tono mediante `pitch`, en semitonos arriba o abajo (por defecto 0).
- Control del movimiento de tono mediante `range` (1 = normal, 0,5 = más plano, 1,5 = más vivo).
- Dependencia de un frontend externo para convertir texto a jyutping y a identificadores del vocabulario de Kokoro v1.1 (`frontend/`).
- No soporta otros idiomas, y la model card no menciona clonación de voz, emoción explícita, streaming ni SSML.

## Casos de uso

- **Avisos y anuncios en transporte o comercio local**: con 69x de tiempo real en un solo hilo de CPU, se puede generar un audio para cada mensaje en un dispositivo embebido (altavoz de parada, mostrador de tienda) sin depender de un servidor en la nube. El archivo de 992 KB cabe en cualquier memoria flash.
- **Lectura de notificaciones en cantonés en aplicaciones móviles**: la voz única permite usar el modelo como voz del sistema o de accesibilidad para usuarios que leen en cantonés, generando la frase en el propio dispositivo a partir de texto que la aplicación ya muestra.
- **Audiolibros o microrrelatos de frases cortas**: para contenidos donde cada fragmento dura pocos segundos, el throughput alto compensa la calidad limitada (UTMOS22 de 3,12); las frases breves son, eso sí, el punto débil declarado por el autor.
- **Prototipado de interfaces de voz**: un desarrollador puede integrar el ONNX en un navegador o en un proceso Python y obtener una voz de referencia en minutos, dada la instalación mínima (onnxruntime, soundfile, numpy, opencc y ToJyutping).
- **Pruebas de calidad de ASR**: el propio autor usa el modelo como fuente sintética para medir una comprobación ASR (SenseVoice); sirve para generar corpus de evaluación en cantonés de forma reproducible.
- **Locución automática de pruebas y demos internas**: en equipos que desarrollan un asistente conversacional en cantonés, esta voz ocupa poco y permite escuchar el flujo completo de diálogo antes de contratar una voz de mayor calidad.
- **Sistemas sin conexión en Raspberry Pi y similares**: la inferencia solo en CPU con un pico de memoria mínimo lo hace apto para equipos sin GPU, con marcas de tiempo pregeneradas o generación on the fly.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos sobre 125 líneas en cantonés no usadas en entrenamiento. La comprobación de inteligibilidad se ejecutó sobre la versión Fast; la v0.1 comparte los mismos pesos.

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,12 | 3,14 | 3,19 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0,93 | 0,93 | 1 |
| Líneas comprendidas por SenseVoice (error de carácter ≤ 35 %) | 118 de 125 | no ejecutado | 110 de 125 |
| Error de carácter medio, mismas líneas | 13 % | no ejecutado | 19 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 69x tiempo real | 32x | 22x |
| Tamano del archivo | 992 KB | 985 KB | 9,3 MB |

El autor advierte de que UTMOS mide calidad de sonido, no acento ni tonos, y que las puntuaciones dependen de las líneas de test, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM: no se necesita GPU; la inferencia es en CPU con ONNX Runtime y el tamaño del modelo es de 992 KB, con una huella de memoria del orden de megabytes, no gigabytes.
- GPU recomendadas: grafía no disponible; el diseño está orientado a CPU.
- ¿Cabe en GPU de consumo? Sí, en cualquier GPU, aunque no es el caso de uso previsto.
- Despliegue: ONNX Runtime (Python), con `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`; no se documentan empaquetados para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Throughput medido: 69x tiempo real con 1 hilo de CPU en Ryzen 7 7730U. No hay datos de latencia de primera muestra ni de rendimiento en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Calidad | Velocidad (1 hilo CPU) | Licencia |
|---|---|---|---|---|---|
| Kuih TTS Yvonne Cantonese 1 MB Fast 0.1 | 1,09 M | Cantonés | UTMOS22 3,12 | 69x tiempo real | CC-BY-4.0 |
| Kuih TTS Yvonne Cantonese 1 MB v0.1 | 1,09 M | Cantonés | UTMOS22 3,14 | 32x tiempo real | CC-BY-4.0 |
| Kuih TTS Yvonne Cantonese 9 MB v0.1 | no disponible | Cantonés | UTMOS22 3,19 | 22x tiempo real | CC-BY-4.0 |

No se dispone de datos en la información proporcionada para comparar con otros modelos TTS en cantonés de terceros; no se inventan cifras. Frente a sus dos hermanos, la versión Fast sacrifica 0,02 y 0,07 puntos de UTMOS22 a cambio de duplicar la velocidad respecto a la v0.1.

## Limitaciones y advertencias

- Solo habla cantonés; no admite otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden salir confusas.
- Las puntuaciones de calidad proceden de una métrica automática (UTMOS22 y SenseVoice), no de una prueba de escucha humana.
- La inteligibilidad medida es del 13 % de error de carácter medio y 118 de 125 líneas comprendidas; el riesgo de pronunciación incorrecta es real y debe validarse en el dominio de uso.
- Licencia CC-BY-4.0 por el texto de entrenamiento: es obligatorio mantener la atribución al usar o compartir el modelo. El código de runtime es Apache-2.0.
- El modelo se entrega tal cual ("AS IS"), sin garantía ni responsabilidad por parte de Suarify.
- Requiere un frontend externo (`frontend/`) para la conversión de texto a identificadores; no es un modelo autocontenido en cuanto a preprocesado lingüístico.
- El repositorio aparece con 0 descargas y 1 like, creado el 30 de diciembre de 2026: conviene verificar la replicabilidad de las cifras antes de usarlo en producción.
- No hay medidas de rendimiento en navegador ni datos de latencia en dispositivos de gama baja distintos del Ryzen 7 7730U.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-fast-0.1
- Variante 1 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1
- Variante de 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1
- Voz base Singlish 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio de runtime y términos: https://github.com/suarify/kuih-tts
- Corpus de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0)
- Audio teacher: `k2-fsa/OmniVoice`; comprobación ASR: SenseVoiceSmall (FunAudioLLM)
