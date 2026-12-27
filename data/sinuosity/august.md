# sinuosity/August

## Resumen

August es un adaptador de embeddings de texto para Chatterbox Turbo, el modelo de síntesis de voz de Resemble AI, ejecutado sobre MLX para Apple Silicon. Lo desarrolla Sinuosity Physical Intelligence Lab y su objetivo es generar habla en inglés con reacciones vocales —risas, risillas y respiraciones— dentro de la misma línea de texto, sin insertar audio pregrabado. Se distribuye con tres perfiles de voz sintéticos fijos: June, Eli e Iris.

Técnicamente es un adaptador muy pequeño: 3.072 parámetros entrenados repartidos en tres filas de 1.024 dimensiones, que sustituyen el embedding de risa del modelo base y añaden embeddings de risilla y respiración. El resto del transformer y del decodificador de audio permanece congelado. La salida es audio mono a 24 kHz y el modelo está pensado para entornos con poca conectividad, como interfaces por voz en dispositivos Apple.

Su relevancia ahora es limitada pero específica: demuestra que se pueden añadir reacciones vocales expresivas a un TTS existente con un adaptador de apenas unos kilobytes y sin reentrenar el modelo completo. Es una versión research preview, con licencia propia restrictiva y sin métricas de calidad perceptual publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de embeddings de texto sobre Chatterbox Turbo (transformer + decodificador S3Gen) |
| Parametros totales | 3.072 parámetros entrenados en el adaptador; pesos del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el base se distribuye en fp16) |
| Idiomas soportados | Inglés (en) |
| Licencia | sinuosity-research-preview (licencia propia, con NOTICE.txt adicional para componentes) |
| Formato de pesos | SafeTensors (adapter.safetensors y tres ficheros SafeTensors de condicionamiento de hablante) |

## Arquitectura y entrenamiento

August no es un modelo completo sino un adaptador de embeddings de texto acoplado a Chatterbox Turbo, el TTS de Resemble AI, a través de la conversión a MLX de MLX Community (`mlx-community/chatterbox-turbo-fp16`). El adaptador contiene 3.072 parámetros en tres filas de 1.024 dimensiones: el runtime sustituye el embedding de risa del modelo base y añade dos embeddings nuevos, uno para risilla y otro para respiración. El transformer y el decodificador de audio S3Gen quedan congelados. Cada enunciado se genera con una única secuencia de tokens de habla y una única decodificación S3Gen, y los tres SafeTensors adicionales almacenan el condicionamiento de hablante de los perfiles June, Eli e Iris.

El entrenamiento de las filas de cues duró cinco épocas, 370 actualizaciones, sobre 74 enunciados sintéticos, con 17 enunciados adicionales de textos distintos para desarrollo. Las ventanas de evento identificadas a oído recibieron cinco veces el peso de pérdida habitual. Parte del material de desarrollo ya se había usado en exploración previa. La entropía cruzada de desarrollo pasó de 3,32628 a 3,30952 en ventanas de cue, de 3,20468 a 3,19990 en la línea completa y de 3,14453 a 3,14553 fuera de las ventanas de cue. Son métricas de predicción de tokens: la naturalidad percibida y las preferencias de oyentes requieren evaluación aparte.

## Capacidades

- Síntesis de voz en inglés (text-to-speech) con salida mono a 24 kHz.
- Generación de reacciones vocales dentro de la misma línea: risas, risillas y respiraciones, activadas mediante directivas entre corchetes (`[laugh]`, `[giggle]`, `[breath]`).
- Tres perfiles de voz fijos: June, Eli e Iris.
- Control de reproducibilidad mediante semilla y control de expresividad mediante temperatura.
- Ejecución local en Apple Silicon con MLX, con opción de funcionar sin conexión una vez descargados los pesos base.
- Inferencia por lotes secuenciales cargando el modelo una sola vez.
- No incluye: clonación de voz, otros idiomas, tool calling, razonamiento multimodal ni visión.

## Casos de uso

- Interfaces por voz en dispositivos sin conectividad: el modelo está diseñado para situaciones como un agricultor con las manos ocupadas que prefiere hablar antes que escribir, y funciona en local con MLX sobre Apple Silicon.
- Lectura de textos con carga emocional: el adaptador permite marcar risas y respiraciones en guiones y narraciones, de modo que el audio suena más natural sin edición posterior.
- Audiolibros y contenido narrado de bajo coste: tres voces fijas permiten diferenciar personajes o secciones sin contratar locutores, generando audio a 24 kHz mono.
- Prototipado de asistentes conversacionales: la API de Python (`August().speak(text, voice, seed, temperature)`) facilita integrar la síntesis en un pipeline de diálogo antes de escalar a infraestructura mayor.
- Generación de audio para videojuegos y prototipos: las directivas de risa y respiración permiten reacciones expresivas en personajes no jugadores con guiones cortos.
- Pruebas de accesibilidad y lectura asistida: el modelo puede leer en voz alta anotaciones e informes locales en una Mac, dado que la ejecución puede ser completamente offline.
- Evaluación de investigación en TTS expresivo: al ser un adaptador de 3.072 parámetros con métricas de desarrollo publicadas, sirve como referencia reproducible para estudiar cómo añadir prosodia expresiva a modelos existentes.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Entropía cruzada en ventanas de cue (inicio → época 5) | 3,32628 → 3,30952 |
| Entropía cruzada en línea completa (inicio → época 5) | 3,20468 → 3,19990 |
| Entropía cruzada fuera de ventanas de cue (inicio → época 5) | 3,14453 → 3,14553 |
| Velocidad en Apple M4 Max (una ejecución en caliente) | 69,3 s de audio en 12,6 s (5,5× tiempo real) |

La medición de velocidad se hizo sobre 15 líneas en inglés sin caché, cinco por voz, e incluía planificación de cues, generación, masterización y comprobaciones locales de transcripción; excluía carga del modelo, calentamiento y exportación de ficheros. No se han publicado resultados de benchmarks comparativos con otros TTS en la información disponible.

## Requisitos de hardware

- Espacio en disco: aproximadamente 3 GB para el modelo base MLX fijado (`chatterbox-turbo-fp16`), más el entorno de Python.
- Hardware objetivo: Apple Silicon probado con Python 3.12 y MLX; no hay datos de ejecución en GPU NVIDIA.
- VRAM/unified memory estimada: no disponible de forma explícita; el modelo base ocupa del orden de 3 GB en disco en fp16.
- GPU recomendadas: Apple M4 Max (donde se midió 5,5× tiempo real); otros chips Apple Silicon no están medidos en la información disponible.
- No cabe ni está soportado en GPU de consumo con CUDA según la documentación proporcionada; el despliegue es específico de MLX.
- Opciones de despliegue: script CLI `august.py` y API de Python (`from august import August`); requiere `huggingface_hub==2.8.0` y las dependencias de `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,5× tiempo real en una ejecución en caliente en M4 Max para líneas completas; la latencia de streaming no está medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| August (sinuosity) | 3.072 (adaptador); base fp16 no disponible | No disponible | Inglés | sinuosity-research-preview | Hugging Face, MLX |
| Chatterbox Turbo (Resemble AI) | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Kyutai Pocket TTS | No disponible | No disponible | No disponible | No disponible | Hugging Face (fuente de los perfiles) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- Es un research preview: Sinuosity retiene derechos sobre su trabajo original y los términos de componentes están en NOTICE.txt; conviene revisar la licencia antes de cualquier uso comercial.
- Solo tres perfiles de voz fijos y sin clonación; no se pueden crear voces nuevas.
- Solo inglés; no hay soporte multilingüe.
- Los prompts deben ser cortos; pueden aparecer sonidos omitidos, palabras cambiadas y cambios no deseados de tono, y una respiración puede sonar como un suspiro.
- La posición exacta y la expresividad espontánea de los cues varían; conviene cambiar la semilla para obtener otra lectura.
- Riesgo de alucinación en el sentido de prosodia y pronunciación no verificado: no hay evaluación perceptual publicada, solo métricas de entropía cruzada de tokens.
- El entrenamiento se hizo con 74 enunciados sintéticos y 17 de desarrollo, con posible solapamiento de material de exploración previa, lo que limita la generalización.
- La salida debe etiquetarse como sintética; no debe usarse para suplantar personas ni implicar respaldos.
- Dependencia estricta de MLX y Apple Silicon: no hay soporte documentado para CUDA ni para despliegues en servidor estándar.
- MLX usa una semilla aleatoria global por proceso, lo que afecta a la reproducibilidad en ejecuciones concurrentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinuosity/August
- Licencia y avisos: https://huggingface.co/sinuosity/August/blob/main/NOTICE.txt
- Modelo base MLX: https://huggingface.co/mlx-community/chatterbox-turbo-fp16/tree/b2d0a13aa7cfff0a06d9acb247ae91c8f19a6d75
- Modelo upstream: https://huggingface.co/ResembleAI/chatterbox-turbo
- Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Sinuosity Physical Intelligence Lab: https://www.sinuosity.ai/
- Muestras de audio: https://huggingface.co/sinuosity/August/resolve/main/june-giggle.wav, https://huggingface.co/sinuosity/August/resolve/main/eli-breath.wav, https://huggingface.co/sinuosity/August/resolve/main/iris-field.wav
