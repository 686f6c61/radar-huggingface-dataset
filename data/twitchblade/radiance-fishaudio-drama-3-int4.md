# TwitchBlade/radiance-fishaudio-drama-3-int4

## Resumen

Radiance FishAudio Drama-3 INT4 es una conversión cuantizada del modelo de síntesis de voz Fish Audio Drama 3, empaquetada en el formato nativo `.rad` del motor de inferencia Radiance 2.12.1 bajo su arquitectura `fishomni`. El modelo original lo desarrolla Fish Audio y está orientado a text-to-speech de alta fidelidad; esta variante, publicada por TwitchBlade, reduce el peso del checkpoint a 22,13 GiB aplicando cuantización INT4 únicamente a los expertos enrutados de un transformer de mezcla de expertos (MoE).

La relevancia de esta ficha radica en que permite ejecutar un TTS de gran tamaño en GPUs de 24-32 GiB de VRAM con decodificación en streaming, manteniendo velocidades superiores a tiempo real (3,64× en TP2, 2,79× en TP1) y latencias de primer bloque de 248-263 ms. El modelo base Drama 3 no expone en esta ficha el número exacto de parámetros totales ni la longitud de contexto, aunque el tamaño del checkpoint (22,13 GiB en INT4, 37,13 GiB en IQ8R) sugiere un modelo de decenas de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `fishomni` de Radiance); incluye códec de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (solo se indica que los expertos enrutados usan INT4) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 en expertos enrutados (round-to-nearest, una escala BF16 por grupo de 128 pesos); códec segun receta `drama3-i8.recipe` |
| Idiomas soportados | no disponible (la evaluación A/B se realizó solo con prompts en inglés) |
| Licencia | fish-audio-community-license-1.0 (uso comercial sujeto a umbral de ingresos y condiciones de la Sección III) |
| Formato de pesos | `.rad` (formato nativo de Radiance 2.12.1); fichero `fishaudio-drama-3-iq4.rad` de 23.765.229.568 bytes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `fishomni` de Radiance, un transformer de mezcla de expertos (MoE) con proyecciones gate/up y down cuantizadas en INT4 mediante round-to-nearest con una escala BF16 por cada grupo de 128 pesos. No se aplica rotación Hadamard ni pase de calibración. El códec de audio se incluye en el paquete y sigue las reglas de casteo de la receta estándar `drama3-i8.recipe` de Radiance. El checkpoint se construye a partir de la revisión `78e5ab79e49aa9a25abe8799eff2c4d73a1c3216` del repositorio `fishaudio/drama-3`, convirtiendo el fichero resultante con `rad-convert` de Radiance 2.12.1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. Tampoco se documenta en esta ficha si Drama 3 incorpora innovaciones como decodificación especulativa o atención lineal. La única optimización técnica destacable documentada es la cuantización selectiva de expertos enrutados, que reduce el peso de 37,13 GiB (IQ8R) a 22,13 GiB (INT4) con una pérdida de calidad percibida nula en una prueba A/B limitada con un único oyente.

## Capacidades

- Síntesis de voz (text-to-speech) de alta fidelidad con streaming de PCM por SSE.
- Soporte de voces de referencia personalizadas mediante `voice-dir` (no se incluyen voces en el paquete; el usuario debe aportar grabaciones y transcripciones con consentimiento).
- Ejecución multi-stream concurrente: hasta 4 peticiones simultáneas por instancia.
- Despliegue en paralelismo de tensor (TP1 y TP2) con sincronización `tp-wire: exact`.
- Servidor HTTP compatible con el endpoint `POST /v1/audio/speech` al estilo de las APIs de audio de OpenAI.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Capacidades multilingües: no disponibles; la única evaluación mencionada usa prompts en inglés.

## Casos de uso

- Atención al cliente con voz sintética en tiempo real: el servidor Radiance expone `/v1/audio/speech` con latencias de primer bloque de 248-320 ms y velocidad superior a tiempo real, adecuado para respuestas habladas en IVR o asistentes telefónicos.
- Audiolibros y narración long-form: el streaming por SSE permite reproducir mientras se genera, evitando esperar a la síntesis completa; con TP2 se obtiene 3,68× tiempo real para un único stream.
- Doblaje y locución con voces personalizadas: configurando `voice-dir` con grabaciones y transcripciones propias autorizadas se pueden generar locuciones consistentes con una voz de referencia concreta.
- Generación de contenido para vídeo y podcast: la velocidad de 2,33-2,95× tiempo real con cuatro streams concurrentes permite producir varios clips en paralelo en una sola máquina.
- Prototipado de asistentes conversacionales: la API HTTP compatible con `/v1/audio/speech` facilita integrar el modelo en pipelines existentes sin reescribir el cliente.
- Evaluación de cuantización en producción: al coexistir con la versión IQ8R (37,13 GiB), permite comparar calidad y consumo de VRAM en el mismo motor Radiance antes de fijar una configuración definitiva.
- Servicios de accesibilidad (lectura de texto a voz): el modelo puede convertir documentos o notificaciones en audio bajo demanda con baja latencia inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan mediciones de inferencia del propio autor:

| Medición (standalone) | Drama-3 INT4 | Drama-3 IQ8R |
|---|---:|---:|
| Tamaño del fichero | 22,13 GiB | 37,13 GiB |
| VRAM pico por GPU | 12,43 GiB | 19,93 GiB |
| Memoria fijada en host (pesos, ambas GPUs) | 0,96 GiB | 0,96 GiB |
| Velocidad de generación | 3,64× tiempo real | 3,45× tiempo real |
| Tiempo hasta los primeros 4 KiB de PCM en streaming | 248-263 ms | 267-296 ms |

| GPUs | Streams concurrentes | Velocidad media por stream | Tiempo medio hasta 4 KiB SSE | VRAM por GPU |
|---|---:|---:|---:|---:|
| 1 (TP1) | 1 | 2,79× | 320 ms | 23,26 GiB |
| 1 (TP1) | 4 | 2,33× | 513 ms | 23,26 GiB |
| 2 (TP2) | 1 | 3,68× | 248 ms | 12,86 GiB |
| 2 (TP2) | 4 | 2,95× | 412 ms | 12,86 GiB |

Las mediciones se realizaron con Radiance 2.12.1 sobre dos AMD Radeon AI PRO R9700 de 32 GiB, con un slot de voz y todos los expertos enrutados en VRAM. Cada caso se ejecutó tres veces con cuatro slots configurados, el mismo prompt en inglés, voz de referencia y semilla. La velocidad por stream se estimó dividiendo la duración del WAV correspondiente (15,14 s en TP1, 14,21 s en TP2) por el tiempo transcurrido hasta completar el stream.

## Requisitos de hardware

- Disco: 22,13 GiB para el fichero `.rad`.
- VRAM pico medida: 12,43 GiB por GPU en TP2 (dos GPUs) y 23,26 GiB en TP1 (una GPU) durante la generación con 4 streams.
- Memoria fijada en host: 0,96 GiB para pesos en ambas GPUs combinadas (no incluye el resto del uso de RAM del sistema).
- GPUs validadas: AMD Radeon AI PRO R9700 de 32 GiB en configuraciones TP1 y TP2. No hay datos publicados para GPUs NVIDIA (A100, H100, RTX 4090) en esta ficha.
- Cabe en GPU de consumo de 24 GiB solo en TP1 con margen ajustado (23,26 GiB medidos); en 32 GiB hay holgura. En TP2 se reduce a ~13 GiB por GPU.
- Despliegue: servidor Radiance 2.12.1 (`radiance --config radiance.yaml`), con `rad-convert` para la conversión desde el checkpoint original. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 248-412 ms hasta los primeros 4 KiB de SSE y 2,33-3,68× tiempo real según configuración y número de streams concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3 INT4 (este) | no disponible | no disponible | 3,64× tiempo real en TP2; 12,43 GiB VRAM pico/GPU | fish-audio-community-license-1.0 | Hugging Face (repo TwitchBlade) |
| Drama-3 IQ8R | no disponible | no disponible | 3,45× tiempo real en TP2; 19,93 GiB VRAM pico/GPU | fish-audio-community-license-1.0 | Hugging Face (repo nuvoid) |
| Fish Audio Drama 3 (base) | no disponible | no disponible | no disponible | fish-audio-community-license-1.0 | Hugging Face (fishaudio/drama-3) |

No se dispone de datos de benchmarks de calidad objetiva (MOS, WER, etc.) para comparar con otros modelos TTS de la misma categoría.

## Limitaciones y advertencias

- La evaluación A/B de calidad se realizó con un único oyente, tres voces de referencia, prompts en inglés y clips cortos; no cubre discurso long-form ni otros idiomas.
- No se han publicado métricas objetivas de calidad (MOS, WER, similitud de voz) ni resultados en idiomas distintos del inglés.
- La cuantización INT4 solo afecta a los expertos enrutados; el resto del modelo y el códec conservan la precisión de la receta original, pero no hay análisis de degradación en dominios fuera de los clips evaluados.
- La licencia fish-audio-community-license-1.0 permite investigación y redistribución no comercial; el uso comercial está sujeto a un umbral de ingresos y condiciones de la Sección III, y los servicios alojados requieren licencia escrita adicional.
- Las restricciones de consentimiento de voz de la Sección IV obligan a disponer de grabaciones y transcripciones autorizadas para cualquier voz de referencia; el paquete no incluye voces.
- El modelo se distribuye en formato `.rad` propietario de Radiance, lo que limita su portabilidad a otros motores de inferencia.
- Las mediciones de VRAM y latencia corresponden a AMD Radeon AI PRO R9700; el comportamiento en GPUs NVIDIA no está documentado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TwitchBlade/radiance-fishaudio-drama-3-int4
- Modelo base Fish Audio Drama 3: https://huggingface.co/fishaudio/drama-3
- Revisión de origen usada en la conversión: https://huggingface.co/fishaudio/drama-3/tree/78e5ab79e49aa9a25abe8799eff2c4d73a1c3216
- Versión IQ8R de referencia: https://huggingface.co/nuvoid/radiance-fishaudio-drama-3-iq8r
- Imagen Docker de Radiance 2.12.1: `stilldeadcode/radiance:2.12.1`
