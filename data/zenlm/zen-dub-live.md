# zenlm/zen-dub-live

## Resumen
Zen Dub Live (`zenlm/zen-dub-live`) es un modelo de pesos abiertos para traduccion y doblaje de voz en tiempo real, distribuido bajo la marca Zen LM y co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (501(c)(3)). Su pipeline declarado es `audio-to-audio`, lo que significa que recibe audio de entrada y produce audio de salida, orientado especificamente a tareas de dubbing y traduccion de habla.

El modelo se publica en la libreria `transformers` con pesos en formato `safetensors` y una licencia permisiva Apache-2.0. Segun los metadatos del Hub, cuenta con aproximadamente 1.929 millones de parametros (1,93 B) y el repositorio ocupa 4,5 GB. La arquitectura subyacente se etiqueta como `qwen3_tts`, lo que sugiere una base derivada de la familia Qwen3 orientada a sintesis de voz, adaptada aqui para el caso de uso de doblaje en vivo.

Su relevancia actual radica en que combina dos factores poco frecuentes en el ecosistema abierto: por un lado, una tarea de audio-a-audio especializada en doblaje y traduccion simultanea; por otro, una licencia Apache-2.0 que permite uso comercial sin restricciones significativas. El modelo esta etiquetado unicamente para ingles (`en`), por lo que la traduccion se plantea presumiblemente desde o hacia el ingles como idioma principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en `qwen3_tts` (familia Qwen3 con modulo de sintesis de voz), segun tags del Hub; detalles internos no disponibles |
| Parametros totales | 1.928.677.440 (aprox. 1,93 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`), segun metadatos y model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |
| Pipeline | `audio-to-audio` |
| Tamano del repositorio | 4,5 GB |
| Descargas / likes | 66 descargas, 1 like (en la fecha de consulta) |
| Fecha de creacion | 2025-12-01 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo emplea una arquitectura etiquetada como `qwen3_tts`, lo que apunta a una base de la familia Qwen3 modificada o adaptada para tareas de texto-a-voz y, en este caso, de audio-a-audio (doblaje y traduccion de habla). El pipeline declarado es `audio-to-audio`, coherente con un sistema que toma una locucion en un idioma y devuelve una locucion traducida y sintetizada en otro.

No se han publicado en la model card detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF o DPO, o innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La unica referencia tecnica explicita es la etiqueta `qwen3_tts` y el uso de la libreria `transformers` con pesos en `safetensors`. El modelo se distribuye bajo Apache-2.0, con ficheros `LICENSE` y `NOTICE` incluidos en el repositorio.

## Capacidades
- Traduccion de habla y doblaje de audio en tiempo real: el pipeline `audio-to-audio` permite recibir una locucion y devolver audio traducido y sintetizado.
- Generacion de voz (sintesis de habla) a partir de la salida del modulo de traduccion, gracias a la base `qwen3_tts`.
- Procesamiento de audio orientado a dubbing, segun los tags `dubbing`, `speech`, `audio` y `real-time`.
- Compatibilidad con `transformers` y con endpoints compatibles (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Idioma soportado: ingles (`en`) como idioma declarado en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio-a-texto como salida principal.
- No se documenta un modo de razonamiento explicito (etiquetas think) en la model card.

## Casos de uso
- Doblaje de videos en tiempo real: el modelo recibe la pista de voz original (en ingles) y emite una pista doblada, lo que permite integrarlo en estudios de doblaje o plataformas de streaming que necesiten previsualizar doblajes en directo.
- Traduccion simultanea en eventos y webinars: al tratarse de un modelo `audio-to-audio` etiquetado como `real-time`, puede emplearse en cabinas virtuales para ofrecer interpretacion de habla en ingles con salida en audio sintetizado.
- Localizacion de materiales formativos: integrado en un pipeline que procese grabaciones de cursos y genere versiones dobladas sin pasar por un locutor humano, gracias a la base TTS de la familia Qwen3.
- Atencion al cliente con voz sintetizada: para agentes de voz que necesiten respuestas habladas en ingles generadas en tiempo real a partir de una transcripcion previa.
- Generacion de audiodescripciones y locuciones: como modulo TTS dentro de una cadena de produccion que traduzca guiones y sintetice la locucion final.
- Prototipado rapido de aplicaciones de voz: gracias a que los pesos estan en safetensors y la libreria es `transformers`, puede cargarse en entornos estandar de inferencia para pruebas de concepto sin necesidad de infraestructura propietaria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de ~1,93 B de parametros en `safetensors`, en precision bf16/fp16 se requeririan aproximadamente 4 GB solo para los pesos; en fp32, alrededor de 8 GB. Honestamente, dado el tamano del repositorio (4,5 GB), la inferencia en fp16/bf16 cabria previsiblemente en GPUs de 8-12 GB, aunque no se publican cifras confirmadas.
- GPU recomendadas: no se especifican oficialmente. Por tamano, seria razonable esperar buen funcionamiento en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de centro de datos (A10, L4, A100, H100) para despliegues concurrentes.
- Compatibilidad con GPU consumer: no confirmada por el autor, pero el tamano de parametros sugiere que si cabria en GPUs de 8-12 GB en cuantizacion o bf16.
- Opciones de despliegue: la model card indica la libreria `transformers` y el tag `endpoints_compatible`, lo que apunta a despliegue mediante Hugging Face Inference Endpoints o servidores compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; dado que el pipeline es audio-a-audio y no hay variantes GGUF publicadas, estas herramientas no estan confirmadas.
- Latencia y throughput: no disponibles. El tag `real-time` sugiere que el modelo esta optimizado para latencias bajas, pero no se aportan mediciones concretas.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas oficiales contra otros modelos de doblaje o traduccion de habla en la informacion proporcionada. Los modelos comparables potenciales pertenecerian a la categoria de doblaje de voz en tiempo real y TTS traductor (por ejemplo, sistemas de la familia Seamless o similares), pero no se aportan cifras objetivas en la model card. Por tanto, la comparativa cuantitativa se considera no disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| zenlm/zen-dub-live | ~1,93 B | no disponible | en | Apache-2.0 | audio-to-audio, doblaje en tiempo real |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | sin datos en la informacion suministrada |

## Limitaciones y advertencias
- Idioma: el modelo esta etiquetado unicamente como `en`, por lo que su uso en otros idiomas no esta respaldado por la documentacion.
- Sesgos conocidos: no se documentan analisis de sesgo ni de calidad por tipo de voz (genero, acento, edad, ruido de fondo).
- Riesgo de alucinacion y errores de traduccion: al ser un modelo de traduccion y sintesis en tiempo real, puede introducir errores de contenido, omisiones o tonalidades incorrectas; no se documentan evaluaciones de fidelidad.
- Sin benchmarks publicados: no hay mediciones de MMLU, BLEU/COMET, MOS ni metricas de inteligibilidad que permitan evaluar el rendimiento objetivo.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; el repositorio incluye `LICENSE` y `NOTICE`, que conviene revisar antes de distribuir derivados.
- Reputacion y adopcion: con 66 descargas y 1 like en la fecha de consulta, la comunidad es todavia muy reducida, lo que implica poca validacion externa.
- Falta de documentacion tecnica: no se detallan requisitos de hardware, cuantizaciones soportadas, contexto, ni el proceso de entrenamiento, lo que complica la planificacion de despliegues en produccion.
- Caveat de produccion: al tratarse de un modelo de audio-a-audio, la latencia extremo a extremo dependera del pipeline completo (transcripcion, traduccion, sintesis); el tag `real-time` no garantiza por si solo latencias de milisegundos en todas las configuraciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-dub-live
- Archivos del repositorio: https://huggingface.co/zenlm/zen-dub-live/tree/main
- Coleccion Zen Dub Live: https://huggingface.co/collections/zenlm/zen-dub-live-speech-dubbing
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- CEO: https://www.linkedin.com/in/antje-worring/
- Founding CTO: https://www.linkedin.com/in/zeekay/
