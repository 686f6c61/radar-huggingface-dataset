# yoob-ai/Yoob-ASR-Lite-v1

## Resumen

Yoob ASR Lite v1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por yoob-ai, especializado en transcripción en dispositivo (on-device) y sin conexión. Está construido como un ajuste fino (fine-tune) del modelo `nvidia/parakeet-tdt_ctc-110m` y cuenta con 114.158.503 parámetros (~114 M). Su objetivo es ofrecer transcripción precisa con puntuación y mayúsculas directamente en la salida, en un formato lo bastante ligero para ejecutarse en dispositivos móviles y escritorio.

El interés principal del modelo está en su compresión y despliegue multiplataforma: los pesos están disponibles en FP16, 8-bit y 4-bit, con implementaciones para Transformers, ONNX Runtime (Linux, Windows, macOS y Android) y Core ML (iPhone, iPad y Mac). El autor declara un peso de 69 MB en 4-bit Core ML y 134 MB en 4-bit ONNX, además de un WER medio de 6,70% en los conjuntos de prueba en inglés del Open ASR Leaderboard (dato declarado por el autor en la model card y contrastado con los valores por dataset del model-index).

Con licencia CC BY 4.0, es relevante para desarrolladores que necesitan ASR privado, ejecutable offline y sin servidor, con un coste de cómputo bajo. La model card también menciona un modelo de mayor capacidad disponible únicamente a través de la API de Yoob para quienes necesiten más idiomas, streaming o etiquetas de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT/CTC (Token-and-Duration Transducer / Connectionist Temporal Classification), heredada de nvidia/parakeet-tdt_ctc-110m |
| Parametros totales | 114.158.503 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16, 8-bit, 4-bit (ONNX y Core ML) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX, Core ML |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/parakeet-tdt_ctc-110m`, una arquitectura de tipo transducer con mecanismo TDT (Token-and-Duration Transducer) y cabeza CTC, orientada a ASR de baja latencia y tamaño reducido. Yoob ASR Lite v1 es un ajuste fino sobre esa base; el detalle de las transcripciones, la composición del dataset de ajuste y si se emplearon RLHF, DPO u otras técnicas no está disponible en la información proporcionada.

La model card destaca que el modelo produce puntuación, mayúsculas y signos de interrogación directamente en la salida, sin un segundo modelo de limpieza o post-procesado, y que está diseñado para permanecer en blanco ante silencio y ruido de fondo. También se mencionan despliegues optimizados en ONNX Runtime y Core ML con cuantización FP16, 8-bit y 4-bit, y un motor Metal para GPU en Apple Silicon. No se detalla en la información disponible el número de tokens de audio de entrenamiento, la composición del dataset ni técnicas específicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en inglés para audio de distinta duración, desde segmentos cortos hasta audios de una hora.
- Salida con puntuación, mayúsculas y signos de interrogación integrados en el propio modelo.
- Comportamiento diseñado para mantenerse en blanco ante silencio y ruido de fondo.
- Ejecución on-device y offline, sin necesidad de red ni de servidor.
- Compatibilidad con Transformers (librería principal), ONNX Runtime y Core ML.
- Cuantización a 8-bit y 4-bit para despliegue en dispositivos con recursos limitados.
- No se mencionan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes: no disponibles.
- No se mencionan capacidades de visión ni de audio más allá de la transcripción: no disponibles.
- Soporte multilingüe: no disponible; solo inglés.

## Casos de uso

- Transcripción local en aplicaciones móviles iOS/iPadOS/macOS: con los pesos 4-bit en Core ML (69 MB, según el autor), el modelo puede integrarse en apps de notas de voz, grabación de reuniones o dictado sin enviar audio a la nube.
- Privacidad en entornos sanitarios o legales: la inferencia offline garantiza que el audio nunca sale del dispositivo, lo que encaja con requisitos de confidencialidad en la transcripción de consultas o declaraciones.
- Automatización de actas de reuniones: el modelo produce texto ya puntuado y con mayúsculas, lo que reduce el post-procesado necesario para generar actas a partir de grabaciones de audio.
- Subtitulado y transcripción de contenido audiovisual en inglés: puede procesar audios largos (el autor declaró aproximadamente una hora en 25 segundos en CPU con 4 hilos) para generar transcripciones en pipelines de edición o archivado.
- Transcripción de llamadas de resultados financieros (earnings calls): el WER declarado de 7,26% en Earnings-22 (cleaned) lo hace apto para resúmenes automáticos de este tipo de contenido.
- Integración en pipelines de análisis de voz en Android, Windows o Linux: mediante ONNX Runtime en 4-bit (134 MB, según el autor) es viable embeberlo en clientes de escritorio o móviles con recursos limitados.
- Procesamiento de audio en entornos sin conectividad: transcripción de entrevistas, fieldwork o grabaciones en zonas sin red, sin depender de servicios externos.

## Benchmarks y rendimiento

| Dataset | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| AMI (cleaned) | Speech recognition | WER | 8,36 | No |
| Earnings-22 (cleaned) | Speech recognition | WER | 7,26 | No |
| GigaSpeech (cleaned) | Speech recognition | WER | 7,71 | No |
| SPGISpeech | Speech recognition | WER | 2,40 | No |
| VoxPopuli (cleaned) | Speech recognition | WER | 2,01 | No |

El autor declara un WER medio de 6,70% en 4-bit ONNX sobre los conjuntos de prueba en inglés del Open ASR Leaderboard, frente a 7,84% de Whisper large-v3, según la model card. Ninguno de los resultados del model-index figura como verificado. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene ~114 M de parámetros y, según el autor, pesa 69 MB en 4-bit Core ML y 134 MB en 4-bit ONNX, lo que permite inferencia en CPU y memoria compartida.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona un motor Metal para GPU en Apple Silicon (audio de 10 minutos en aproximadamente 0,6 segundos en una M5 Max).
- Cabe en GPU de consumo: sí, por tamaño y cuantización; en concreto, el autor menciona ejecución en dispositivos Apple (iPhone, iPad, Mac) y en equipos con CPU de 4 hilos.
- Opciones de despliegue: Transformers, ONNX Runtime (Linux, Windows, macOS, Android), Core ML (iPhone, iPad, Mac) y un motor Metal propio del autor.
- Latencia y throughput: el autor declara una hora de audio en unos 25 segundos en CPU con 4 hilos y 10 minutos en unos 0,6 segundos en la GPU de una M5 Max con su motor Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yoob ASR Lite v1 | 114.158.503 | No disponible | WER medio 6,70% en 4-bit ONNX (declarado por el autor) | CC BY 4.0 | Hugging Face, ONNX, Core ML |
| Whisper large-v3 | No disponible en la informacion proporcionada | No disponible | WER 7,84% segun la model card de Yoob | No disponible | No disponible en la informacion |
| nvidia/parakeet-tdt_ctc-110m | Base de 110 M segun el nombre del modelo | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües en la información disponible.
- Los WER declarados no están verificados (`verified: false` en el model-index), por lo que deben tomarse como cifras del autor.
- La model card no detalla sesgos conocidos ni composición del dataset de ajuste, lo que limita la evaluación de posibles sesgos.
- Riesgo de alucinación en audio ruidoso o con dominios muy alejados de los conjuntos de entrenamiento; el autor afirma que el modelo tiende a quedarse en blanco en silencio, pero no se proporcionan datos independientes que lo confirmen.
- Licencia CC BY 4.0: permite uso comercial con atribución a Yoob; cualquier uso debe incluir credito.
- No se dispone de información sobre requisitos de memoria detallados, latencia en GPUs de consumo (NVIDIA) ni benchmarks en otros idiomas.
- La longitud de contexto y el tamaño máximo de segmento de audio no están disponibles.
- Para funciones avanzadas (streaming, etiquetas de hablante, más idiomas, mayor precisión) el autor remite a la API de pago de Yoob.

## Enlaces

- Hugging Face: https://huggingface.co/yoob-ai/Yoob-ASR-Lite-v1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Repositorio del proyecto (según la model card): https://github.com/Yoob-com/yoob-asr-lite
- Web del proveedor: https://yoob.com
