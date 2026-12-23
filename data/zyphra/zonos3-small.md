# Zyphra/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omni multimodal de audio y lenguaje desarrollado por Zyphra, publicado bajo licencia Apache 2.0. Se trata de un Mixture-of-Experts (MoE) con 61.000 millones de parámetros totales y 3.900 millones activos, diseñado para unificar en un solo modelo generación de voz (TTS), reconocimiento automático del habla (ASR), traducción de voz y comprensión general de audio (Omni). Su backbone combina 48 capas híbridas de Gated DeltaNet con atención global y una arquitectura latent-MoE, acoplada al códec de audio Zyphra Audio Codec 1 (ZAC 1), que opera a 44,1 kHz con 15 fps y 10 codebooks.

La relevancia de ZONOS3-Small radica en que sustituye la habitual cadena de modelos especializados (un TTS, un ASR, un traductor y un modelo de comprensión de audio) por una única red any-to-any que además acepta instrucciones en lenguaje natural para controlar la entrega, el formato de salida y el diseño de voz. Cubre más de 100 idiomas de habla y 195 idiomas de traducción, con clonación de voz zero-shot de hasta 240 segundos de referencia y diseño de voz a partir de una descripción escrita.

El modelo se distribuye en safetensors y GGUF, con un repositorio de 951,2 GB, y cuenta con motor de inferencia propio (`zonos3-serve`), librería Python, interfaz Studio y API alojada en Zyphra Inference Cloud. Para entornos de navegador, móvil o portátil, el autor recomienda ZONOS3-Mini y sus runtimes WebGPU y GGML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención global, con backbone latent-MoE de 48 capas y códec de audio ZAC 1 (15 fps, 10 codebooks, 44,1 kHz) |
| Parametros totales | 61.000 millones |
| Parametros activos | 3.900 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y GGUF; no se detallan los esquemas concretos) |
| Idiomas soportados | Más de 100 idiomas de habla y 195 idiomas de traducción; la model card lista 150 códigos ISO de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Pipeline | any-to-any |
| Librería | zonos3 (compatible con transformers) |
| Tamaño del repositorio | 951,2 GB |
| Datasets de entrenamiento | Zyphra/ZONOS3-dataset (audio de habla y etiquetas ASR), Zyphra/ZONOS3-Omni-Atlas (etiquetas de tareas de chat) |

## Arquitectura y entrenamiento

ZONOS3-Small emplea un backbone de 48 capas que combina capas de Gated DeltaNet (una familia de modelos de estado recurrente con actualización delta) con capas de atención global, organizado como un Mixture-of-Experts latente en el que solo se activan 3.900 millones de parámetros por token de los 61.000 millones totales. La parte de audio se modela mediante el códec Zyphra Audio Codec 1 (ZAC 1), que representa el audio a 44,1 kHz con 10 codebooks y una tasa de 15 fotogramas por segundo, lo que permite generar y consumir audio de banda completa dentro del mismo espacio de tokens que el texto.

El entrenamiento se apoya en dos conjuntos de datos publicados por el autor: Zyphra/ZONOS3-dataset, con audio de habla y etiquetas de ASR, y Zyphra/ZONOS3-Omni-Atlas, con etiquetas de tareas de chat. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Como innovación destacable, el modelo unifica TTS, ASR, traducción de voz, captioning de audio, QA sobre audio, generación de sonido y generación musical en una sola red any-to-any, y controla el comportamiento de salida mediante instrucciones en lenguaje natural en el prompt de sistema en lugar de mediante cabeceras o modos separados.

## Capacidades

- Generación de voz (TTS) controlable, con control de entrega y entorno de grabación mediante el prompt de sistema o el campo `instructions`.
- Clonación de voz zero-shot a partir de uno o varios clips de referencia de hasta 240 segundos en total, con o sin transcripción.
- Diseño de voz a partir de una descripción escrita en lenguaje natural (por ejemplo, un estilo susurrado cercano al micrófono).
- Etiquetas inline en lenguaje natural para efectos y eventos no verbales, como risas, ladridos, suspiros o aclarado de garganta, junto con 65 eventos sonoros no verbales canónicos y pausas temporizadas con la sintaxis `[pause:x]`.
- Generación de diálogos y escenas con múltiples hablantes mediante etiquetas `[speaker:1]`, `[speaker:2]`, cada uno con su propio clip de referencia o descripción inline.
- Reconocimiento automático del habla (ASR) con formato de salida controlable por prompt: transcripción limpia, turnos de hablante, etiquetado de cambio de idioma, tarjetas de enunciado estructuradas en YAML o JSON y ASR descriptivo enriquecido.
- Traducción de voz a 195 idiomas de destino.
- Comprensión de audio (Omni): respuesta a preguntas abiertas y descripciones libres detalladas de eventos, hablantes y entorno de grabación.
- Soporte de salidas estructuradas y uso de herramientas de audio en el formato de tool use de OpenAI.
- Generación de paisajes sonoros no verbales a partir de texto, continuación de clips de audio en bruto y finalización de texto.
- Cobertura multilingüe amplia: más de 100 idiomas de habla y 195 idiomas de traducción.

## Casos de uso

- Atención al cliente con voz sintética: el modelo puede generar respuestas habladas en más de 100 idiomas con control de tono y entorno mediante el prompt de sistema, y mantener coherencia de voz entre turnos clonando un clip de referencia del agente.
- Doblaje y localización de contenidos: combinando ASR con etiquetado de cambios de idioma y traducción de voz a 195 idiomas, es posible transcribir, traducir y resintetizar audio preservando el timbre original mediante clonación zero-shot.
- Audiolibros y narración multi-personaje: las etiquetas `[speaker:1]`, `[speaker:2]` y las descripciones inline de personaje permiten producir escenas con varios hablantes y efectos sonoros sin un pipeline de voces separado.
- Accesibilidad y subtitulado enriquecido: el ASR descriptivo puede generar tarjetas YAML o JSON con hablante, emoción, respiraciones y sonidos de fondo, útiles para subtítulos accesibles y para indexación semántica de archivos de audio.
- Análisis forense o de calidad de grabaciones: las capacidades Omni permiten describir el entorno de grabación, identificar hablantes y resumir eventos de un clip, lo que resulta adecuado para triaje automático de material audiovisual.
- Agentes de voz con uso de herramientas: el soporte de tool use en formato OpenAI y de salidas estructuradas permite integrar el modelo en asistentes que consultan APIs y devuelven respuestas habladas.
- Generación de paisajes sonoros y música para producción audiovisual: la generación de audio no verbal a partir de texto y la continuación de clips permiten crear ambientes y fondos sonoros sin modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica cifras de VRAM; el repositorio ocupa 951,2 GB, pero ese tamaño corresponde al conjunto de artefactos publicados y no permite inferir el consumo de memoria en inferencia.
- GPU recomendadas: no disponible. El autor no indica GPU concretas para ZONOS3-Small; sí recomienda ZONOS3-Mini y sus runtimes WebGPU y GGML para navegadores, móviles y portátiles, lo que sugiere que ZONOS3-Small está orientado a hardware de servidor.
- Cabe en GPU de consumo: no disponible. Con 61.000 millones de parámetros totales y 3.900 millones activos, el modelo no está pensado para GPU de consumo según la propia recomendación del autor de usar ZONOS3-Mini en esos entornos.
- Opciones de despliegue: motor nativo `zonos3-serve`, librería Python y Studio UI del repositorio github.com/Zyphra/ZONOS3-Small; pesos en GGUF para runtimes GGML; API alojada en Zyphra Inference Cloud; compatible con la librería `transformers` y con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural, el propio autor sitúa ZONOS3-Mini como alternativa para entornos ligeros (navegador, móvil y portátil) frente a ZONOS3-Small, orientado a servidor; no se detallan parámetros, contexto ni licencia de ZONOS3-Mini en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZONOS3-Small | 61.000 M totales / 3.900 M activos | no disponible | Apache 2.0 | Hugging Face, GitHub, Zyphra Inference Cloud |
| ZONOS3-Mini | no disponible | no disponible | no disponible | Runtimes WebGPU y GGML según el autor |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo entrenado sobre datos de habla multilingües, es esperable variación de calidad entre idiomas y acentos, aunque no se cuantifica.
- Riesgo de alucinación: no se publican tasas de error para ASR ni para las tareas Omni; en transcripción y descripción de audio conviene validar las salidas en aplicaciones críticas.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible. La cobertura se declara para más de 100 idiomas de habla y 195 de traducción, pero no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no se indican restricciones adicionales en la model card.
- Caveats para producción: el tamaño del repositorio (951,2 GB) y la ausencia de cifras de VRAM, latencia y throughput obligan a medir el despliegue en el hardware objetivo antes de dimensionar infraestructura. El autor recomienda explícitamente ZONOS3-Mini para navegadores, móviles y portátiles, por lo que ZONOS3-Small debe tratarse como modelo de servidor. La clonación de voz zero-shot plantea riesgos de suplantación y requiere controles de consentimiento y trazabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Zyphra/ZONOS3-Small
- Blog de lanzamiento: https://www.zyphra.com/our-work/zonos3-small
- Repositorio GitHub (motor de inferencia, librería Python y Studio UI): https://github.com/Zyphra/ZONOS3-Small
- API alojada (Zyphra Inference Cloud): https://platform.zyphra.com/
- Dataset de habla y ASR: https://huggingface.co/datasets/Zyphra/ZONOS3-dataset
- Dataset de etiquetas de tareas de chat: https://huggingface.co/datasets/Zyphra/ZONOS3-Omni-Atlas
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
