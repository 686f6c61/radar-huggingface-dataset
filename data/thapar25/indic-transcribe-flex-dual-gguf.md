# thapar25/indic-transcribe-flex-dual-gguf

## Resumen

Indic-Transcribe-Flex dual script (GGUF, Q8_0) es una conversión no oficial a formato GGUF del modelo de reconocimiento automático del habla bodhan-ai/indic-transcribe-flex, desarrollado por Bodhan AI junto con AI4Bharat y construido sobre nvidia/canary-1b-v2. El modelo original está orientado a transcribir habla india con mezcla de inglés (code-switching, hinglish) en diez idiomas: inglés, hindi, panyabí, guyaratí, maratí, bengalí, tamil, telugú, canarés y malabar.

La particularidad de esta copia es un parche de dos bytes en la cabecera GGUF que reasigna los identificadores de tokens especiales de puntuación y ausencia de puntuación para exponer el token `<|romanized|>` a través de la opción estándar `pnc` del runtime transcribe.cpp. Así, con un mismo archivo se puede elegir entre transcripción en escritura índica original con inglés en latino, o transcripción completamente romanizada en alfabeto latino.

Es relevante para desarrolladores que despliegan ASR multilingüe en entornos con recursos limitados, porque permite cuantización Q8_0 en un único archivo GGUF de 1,4 GB y soporta decodificación por token especial sin reentrenamiento. No obstante, es un workaround: la opción `pnc` deja de significar puntuación y la puntuación no puede desactivarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Canary (encoder-decoder tipo transformer con tokens especiales de control; según model card, basada en nvidia/canary-1b-v2) |
| Parametros totales | 1.229.877.232 (~1,23 B) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible (ventana de audio hasta 30 segundos por inferencia según la model card) |
| Tipos de cuantizacion | Q8_0 (única incluida en este repo) |
| Idiomas soportados | en, hi, pa, gu, mr, bn, ta, te, kn, ml |
| Licencia | Indic Open Model License v1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (compatible con transcribe.cpp / transcribe-cpp 0.6.0) |

## Arquitectura y entrenamiento

El modelo base bodhan-ai/indic-transcribe-flex se construye sobre nvidia/canary-1b-v2, un modelo ASR encoder-decoder tipo transformer. Según la model card, Flex se controla mediante tokens especiales enviados antes del audio: idioma, puntuación, estilo de números y escritura latina o no. El modelo ya conocía el token `<|romanized|>`, pero el programa estándar no tenía opción para enviarlo.

Esta copia no reentrena ni modifica los pesos: parte de la conversión Q8_0 de TheAnimatrix y cambia dos bytes en la cabecera GGUF, reasignando `stt.canary.special.noitn_id` (de 9 `<|noitn|>` a 8 `<|itn|>`) y `stt.canary.special.nopnc_id` (de 6 `<|nopnc|>` a 10 `<|romanized|>`). De este modo, la opción `pnc: 'off'` activa la salida romanizada. El script `make_dual.py` del repositorio regenera el archivo desde el original. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO del modelo base.

## Capacidades

- Reconocimiento automático del habla multilingüe en diez idiomas índicos e inglés.
- Transcripción con code-switching indio-inglés (hinglish y otras combinaciones).
- Salida en dos escrituras seleccionables: escritura original del idioma índico con inglés en latino, o romanización completa en alfabeto latino.
- Control de puntuación y estilo de números mediante tokens especiales (en esta copia, `pnc` se reasigna a romanización y la puntuación no puede desactivarse).
- Soporte de timestamps a nivel de sesión (`timestamps: 'none'` o activado).
- Procesamiento de audio PCM mono a 16 kHz en fragmentos de hasta 30 segundos.
- Sin soporte documentado de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones bilingües hindi-inglés en escritura índica para subtítulos internos: se usaría `language: 'hi'` y `pnc: 'on'` para obtener texto con palabras índicas en su escritura y términos ingleses en latino, aprovechando que el modelo maneja code-switching de forma nativa.
- Generación de transcripciones romanizadas para modelos de lenguaje que rinden mejor en alfabeto latino: con `pnc: 'off'` se obtiene una salida tipo "Main kal meeting mein bataunga" directamente consumible por pipelines NLP en inglés.
- Subtitulado de vídeo educativo con hablantes de panyabí o inglés: el modelo cubre ambos idiomas y permite elegir la escritura según el público objetivo.
- Análisis de llamadas de atención al cliente en hindi con segmentación en ventanas de hasta 30 segundos: útil para resúmenes y clasificación posterior sin infraestructura GPU grande.
- Sistemas de búsqueda y archivo de audio en bengalí, tamil o telugú: transcripción offline con GGUF Q8_0 en CPU o GPU consumer para indexación de contenido.
- Prototipado de aplicaciones web con transcribe-cpp en JavaScript/Node: el paquete `transcribe-cpp` 0.6.0 ejecuta el modelo en procesos Node con la sesión configurada por idioma y opciones de salida.
- Generación de conjuntos de datos paralelos script índico / romano desde el mismo audio: ejecutando dos veces la sesión (`pnc: 'on'` y `pnc: 'off'`) se obtienen pares de transcripciones alineadas para entrenar modelos de transliteración o ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se midieron cifras para este archivo y remite a la model card del modelo original bodhan-ai/indic-transcribe-flex para métricas de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para Q8_0 (tamaño del repo), más overhead del runtime; viable en CPU.
- GPU recomendadas: insuficiente información del autor; por tamaño (~1,23 B parámetros) debería caber en GPUs consumer como RTX 3060/4060 o superiores.
- Cabe en GPU consumer: sí, según el tamaño del archivo Q8_0; no hay pruebas publicadas en este repo.
- Opciones de despliegue: transcribe-cpp 0.6.0 (Node/JavaScript); también es esperable con forks de transcribe.cpp que soporten Flex directamente, aunque la model card recomienda usar la conversión sin parchear en esos casos.
- Latencia y throughput estimados: no disponibles. La model card menciona que el programa estándar envía nueve de los diez tokens que Flex fue entrenado a recibir y que una disposición más cercana cambió ~3 % de palabras en salida romanizada en una prueba pequeña.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thapar25/indic-transcribe-flex-dual-gguf (este) | ~1,23 B | 30 s por inferencia | 10 (índicos + en) | Indic Open Model License v1.0 | GGUF Q8_0, transcribe-cpp |
| bodhan-ai/indic-transcribe-flex (original) | ~1,23 B | no disponible | 10 (índicos + en) | Indic Open Model License v1.0 | Pesos originales; sin parche |
| TheAnimatrix/indic-transcribe-flex-gguf | ~1,23 B | no disponible | 10 (índicos + en) | Indic Open Model License v1.0 | GGUF Q8_0, sin token `<|romanized|>` expuesto |
| nvidia/canary-1b-v2 | no disponible | no disponible | no disponible | CC BY 4.0 | Pesos originales |

No se dispone de comparativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un workaround: la opción `pnc` ya no significa puntuación, sino romanización, y la puntuación no puede desactivarse.
- El runtime estándar envía solo nueve de los diez tokens especiales con los que se entrenó Flex; la salida romanizada puede diferir en torno al 3 % de las palabras frente a una configuración más fiel.
- Si se indica un idioma incorrecto (por ejemplo, hindi al escuchar panyabí), la salida en escritura original deriva hacia el hindi; la salida latina conserva mejor las palabras pronunciadas.
- Ruido o silencio pueden transcribirse como la palabra `REDACTED`.
- Pruebas limitadas: una sola persona, centrada en hindi, panyabí e inglés; Flex cubre más idiomas de los listados aquí.
- Es una copia no oficial, no avalada por Bodhan AI, AI4Bharat ni NVIDIA.
- Restringida por la Indic Open Model License v1.0: ofrecer el modelo como API o servicio alojado requiere aprobación por escrito de Bodhan AI (sección 3), y la sección 10 enumera usos prohibidos.
- Riesgo de alucinación en segmentos con audio ambiguo o mal etiquetado por idioma.
- No se han medido métricas de precisión para este archivo en concreto.

## Enlaces

- [Hugging Face: thapar25/indic-transcribe-flex-dual-gguf](https://huggingface.co/thapar25/indic-transcribe-flex-dual-gguf)
- [Modelo base: bodhan-ai/indic-transcribe-flex](https://huggingface.co/bodhan-ai/indic-transcribe-flex)
- [Conversión GGUF de referencia: TheAnimatrix/indic-transcribe-flex-gguf](https://huggingface.co/TheAnimatrix/indic-transcribe-flex-gguf)
- [Modelo origen: nvidia/canary-1b-v2](https://huggingface.co/nvidia/canary-1b-v2)
- [Licencia: LICENSE.md del repositorio](https://huggingface.co/thapar25/indic-transcribe-flex-dual-gguf/blob/main/LICENSE.md)
- [Resumen de la licencia: indic-open-license.md](https://huggingface.co/thapar25/indic-transcribe-flex-dual-gguf/blob/main/indic-open-license.md)
