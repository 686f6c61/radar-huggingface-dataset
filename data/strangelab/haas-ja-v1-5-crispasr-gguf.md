# strangelab/Haas-ja-v1.5-CrispASR-GGUF

## Resumen

Haas-ja-v1.5-CrispASR-GGUF es una exportación en formato GGUF del modelo de reconocimiento automático del habla en japonés Haas-ja v1.5, desarrollado originalmente por third-intelligence y reempaquetado por strangelab para su uso con CrispASR, un motor de inferencia orientado a ejecución local y offline. El modelo resuelve la transcripción literal de audio en japonés sin depender de servicios en la nube, lo que permite procesar conversaciones y lecturas en equipos personales con Apple Silicon, CPU o GPU con recursos limitados.

El modelo base cuenta con 615.896.096 parámetros y esta ficha distribuye dos cuantizaciones: Q4_K (386 MB) y Q3 mixed (295 MB). La exportación omite los pesos de selección de hablante, modo alternativo, streaming, habla prevista y vocabulario personalizado presentes en el software original, por lo que se centra exclusivamente en transcripción literal de ficheros WAV mono a 16 kHz.

Su relevancia actual radica en que ofrece ASR japonés de código abierto (licencia Apache 2.0) ejecutable en local con un único fichero, con resultados medidos en CPU de Apple M4 y una comparativa directa frente a la versión v1.0 y frente a la aplicación oficial del publicador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de ASR, formato GGML/GGUF) |
| Parametros totales | 615.896.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo autorregresivo de texto; procesa audio mono 16 kHz) |
| Tipos de cuantizacion | Q4_K (386 MB) y Q3 mixed (295 MB, mezcla Q3/Q2_K en capas intermedias) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería ggml) |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna del modelo base third-intelligence/Haas-ja-v1.5 (tipo de encoder acústico, decoder, capas ni datos de entrenamiento). Lo que sí consta es que el modelo original y sus exportaciones GGUF han sido probados con el motor CrispASR 0.8.61 mediante el backend `haas`, sobre ficheros WAV mono a 16 kHz, en CPU de Apple M4 con cuatro hilos.

El proceso de cuantización realizado por strangelab genera dos variantes GGUF: una Q4_K de 386.398.304 bytes y una Q3 mixed de 295.117.920 bytes. Estas exportaciones están alineadas con el layout que acepta CrispASR y difieren del GGUF publicado por el autor original (360.813.344 bytes en Q4), que requiere el software oficial. Las cuantizaciones omiten los pesos correspondientes a selección de hablante, modo alternativo, streaming, habla prevista e vocabulario personalizado.

## Capacidades

- Transcripción literal de audio en japonés a partir de ficheros WAV mono a 16 kHz.
- Procesamiento completamente offline, sin llamadas a servicios externos.
- Ejecución en CPU (probado en Apple Silicon M4) y en los backends soportados por CrispASR.
- Salida a texto plano (opción `-otxt` del CLI de CrispASR).
- Soporte de ficheros cortos (clips de diálogo) y extractos largos (hasta aproximadamente un minuto).
- No soporta selección de hablante, streaming, habla prevista, vocabulario personalizado ni elección automática de modelo.
- No es un modelo multimodal de texto: no dispone de generación de texto, tool calling, razonamiento ni capacidades de agente.

## Casos de uso

- Transcripción offline de entrevistas y conversaciones en japonés: con clips cortos o extractos de un minuto y 295-386 MB de disco, el modelo permite obtener texto en un portátil sin conexión, útil en entornos con requisitos de privacidad.
- Subtitulado de audiolibros y lecturas de LibriVox: el modelo procesa lecturas de voz única con un error medido de 179-187 ediciones de carácter sobre 1.109 caracteres, adecuado para borradores que luego se revisan manualmente.
- Investigación lingüística sobre japonés hablado: permite transcribir corpus propios de diálogos (por ejemplo, extraídos del dataset IngCrowd/JAPANESE) y analizar el error a nivel de carácter sin depender de APIs de pago.
- Prototipado de aplicaciones de voz en local: la salida `-otxt` y la CLI de CrispASR facilitan integrar la transcripción en scripts de línea de comandos en macOS arm64.
- Archivado de contenido oral con equipo modesto: con 386 MB de modelo y sin GPU dedicada, se puede desplegar en máquinas de usuario final para procesar lotes de WAV.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts reproducibles con comandos concretos para comparar Q3 mixed frente a Q4_K según la restricción de tamaño o de precisión.
- Sistemas de accesibilidad para entornos sin red: transcripción local de notas de voz en japonés sin enviar audio a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de los declarados por el autor en el model-index, que se reproducen a continuación. Las métricas son ediciones de carácter (inserciones + borrados + sustituciones; menor es mejor) sobre ficheros WAV ejecutados en CPU de Apple M4 con cuatro hilos. Solo Q4_K fue verificado según el field `verified: false` del model-index; el resto son datos no verificados.

| Variante | Corto (27 clips, 1.741 car.) | Largo (6 extractos, 2.568 car.) | Audiolibros (2 lecturas, 1.109 car.) | Disco |
|---|---:|---:|---:|---:|
| Haas-ja v1.5 Q4_K (este repo) | 503 | 833 | 179 | 386 MB |
| Haas-ja v1.5 Q3 mixed (este repo) | 515 | 871 | 187 | 295 MB |
| Haas-ja v1.5 Q4_K en app del publicador | 517 | 860 | 185 | 361 MB |
| Haas-ja v1.0 Q4_K (cstr) | 539 | 890 | 187 | 386 MB |
| Haas-ja v1.0 Q3 mixed (strangelab) | 551 | 887 | 188 | 295 MB |

Notas del autor: la muestra es pequeña y no establece un ranking general; en discurso largo el Q4_K del publicador obtiene menos errores que este Q4_K. El Q3 mixed tiene más errores en discurso largo que el Q4_K del publicador.

## Requisitos de hardware

- VRAM/disco: no requiere GPU; el modelo ocupa 295 MB (Q3 mixed) o 386 MB (Q4_K) en disco y en memoria.
- CPU: probado en Apple M4 con cuatro hilos mediante CrispASR 0.8.61 (CLI macOS arm64).
- GPU recomendadas: no constan requisitos de GPU; el repositorio está etiquetado como `apple-silicon` y `offline`. No se proporcionan datos de rendimiento en CUDA.
- Cabe en cualquier equipo, incluidos portátiles y mini-PC con cientos de MB de RAM libres.
- Opciones de despliegue: CrispASR 0.8.61 (backend `haas`, CLI). También el software oficial de third-intelligence para el GGUF del publicador, aunque su layout es distinto.
- Latencia y throughput: no disponibles; no se publican tiempos por segundo de audio, solo recuentos de edición.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idioma | Licencia | Formato | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Haas-ja-v1.5-CrispASR-GGUF Q4_K (este repo) | 615,9 M | 386 MB | ja | Apache 2.0 | GGUF | Hugging Face, CrispASR |
| Haas-ja-v1.5-CrispASR-GGUF Q3 mixed | 615,9 M | 295 MB | ja | Apache 2.0 | GGUF | Hugging Face, CrispASR |
| third-intelligence/Haas-ja-v1.5-GGUF (publicador) | 615,9 M | 361 MB (Q4) | ja | Apache 2.0 (según repo) | GGUF (layout distinto) | Hugging Face, app oficial |
| cstr/Haas-ja-v1.0-GGUF | no disponible | 386 MB (Q4_K) | ja | Apache 2.0 (según repo) | GGUF | Hugging Face, CrispASR |
| strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed | no disponible | 295 MB | ja | Apache 2.0 (según repo) | GGUF | Hugging Face, CrispASR |

No se dispone de comparación con otros motores ASR (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La exportación no incluye selección de hablante, streaming, habla prevista ni vocabulario personalizado; para esas funciones hay que usar el software oficial de third-intelligence.
- CrispASR 0.8.61 puede reutilizar un fichero homónimo copiado manualmente en la caché sin fichero `.src`, incluso si se solicita otro repositorio; hay que guardar el GGUF en una ruta propia y usar `-m`.
- El GGUF Q4 de 360.813.344 bytes del publicador tiene un layout distinto y provoca "failed to load" en CrispASR; debe usarse con su software.
- Riesgo de repetición con pesos de baja precisión en japonés: CrispASR advierte de ello y ambos ficheros repitieron una palabra extra en un extracto largo.
- Errores frecuentes en voces superpuestas, muletillas, nombres propios y diferencias ortográficas; ningún clip corto de prueba salió perfecto, por lo que se recomienda revisar siempre la transcripción.
- Cinco segundos de silencio produjeron texto vacío (comportamiento observado, no necesariamente un fallo).
- La muestra de evaluación es pequeña (27 clips cortos, 6 extractos largos y 2 lecturas) y no permite extrapolar un ranking general.
- El modelo solo trabaja con japonés y no es un modelo de propósito general, pese a la licencia Apache 2.0 que permite uso comercial si se respetan las condiciones de la licencia.
- No se han documentado sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.5-CrispASR-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- GGUF del publicador: https://huggingface.co/third-intelligence/Haas-ja-v1.5-GGUF
- Software oficial: https://github.com/third-intelligence/Haas-ASR
- CrispASR 0.8.61: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.61
- Dataset IngCrowd: https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
- Lectura LibriVox (ごん狐): https://archive.org/details/gongitsune_um_librivox
- Versión v1.0 Q4_K: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Versión v1.0 Q3 mixed: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
