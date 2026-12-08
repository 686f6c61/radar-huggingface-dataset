# noideas960/whisper-large-v3-yogacara

## Resumen

whisper-large-v3-yogacara es un ajuste fino completo (full fine-tuning, no LoRA) del modelo openai/whisper-large-v3, desarrollado por el usuario noideas960. Su propósito es transcribir con precisión los ciclos de conferencias sobre el *Yogācārabhūmi* (瑜伽師地論) impartidos por el venerable Miao Jing (玅境長老), un corpus especializado de budismo chino en la tradición Yogācāra. El modelo resuelve el problema de la baja precisión de Whisper en terminología budista técnica (阿賴耶識, 奢摩他, 毘缽舍那) y en el registro oral de un único conferenciante.

Se trata de un transformer encoder-decoder de tipo Whisper con 1.543.490.560 parámetros (aproximadamente 1,55B), entrenado en fp32 sobre una Mac Studio con M5 Ultra y 96 GB de memoria unificada. El modelo parte del checkpoint original de OpenAI y se reentrena al 100% de sus parámetros, sustituyendo una versión anterior basada en LoRA (adaptador de 121 MB) por un modelo completo de 6,2 GB que se carga de forma autónoma.

La relevancia actual radica en que demuestra un caso de especialización extrema: un modelo de propósito general convertido en transcriber de dominio cerrado, con una reducción del 21% en CER respecto a su predecesor LoRA y una tasa de acierto de terminología del 97,7%. Su licencia, sin embargo, prohíbe explícitamente el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 1.543.490.560 (≈1,55B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (característica nativa de Whisper) |
| Tipos de cuantización | No disponible (el autor solo documenta fp32; el formato safetensors admite cuantización posterior, no verificada) |
| Idiomas soportados | Chino (zh), con sesgo hacia chino tradicional y registro budista |
| Licencia | yogacara-asr-model-license-1.2 (uso libre no comercial, prohibida la venta, atribución obligatoria) |
| Formato de pesos | safetensors (repo de 6,2 GB) |
| Modelo base | openai/whisper-large-v3 |
| Librería | transformers (≥4.40) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con atención estándar, diseñado para recibir espectrogramas mel de 30 segundos y generar tokens de texto. No se introducen modificaciones estructurales; el cambio es exclusivamente de pesos mediante ajuste fino completo. El entrenamiento se realizó en fp32 (sin fp16 ni bf16) con batch de 4 y acumulación de gradientes de 8 (equivalente a 32), learning rate de 5e-6 con warmup de 500 pasos y scheduler cosine, durante 3 épocas y 6.789 pasos totales, con gradient checkpointing activado. El mejor checkpoint se fijó en el paso 5.000, ya que la tercera época mostraba sobreajuste.

El corpus de entrenamiento proviene de las conferencias de Miao Jing sobre el *Yogācārabhūmi*: 50 volúmenes, 471 sesiones y 481,9 horas de audio. Se segmentó en clips de 16 kHz FLAC de 30 segundos o menos (media en torno a 12 segundos). El conjunto de entrenamiento empleó las 235 sesiones de numeración impar (72.417 segmentos, 239,1 horas) y el de validación las pares (73.297 segmentos, 242,3 horas), sin solapamiento. Las etiquetas no son la transcripción original de Fayun, sino una versión corregida: transcripción del modelo LoRA previo, corrección ortográfica asistida por LLM con referencia al texto de Fayun, 138 reglas de sustitución confirmadas manualmente y revisión humana por muestreo. No se documenta uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático de voz en chino, con salida en chino tradicional y puntuación de estilo escrito.
- Transcripción especializada en terminología budista Yogācāra: reconoce correctamente términos como 阿賴耶識, 奢摩他 o 毘缽舍那.
- Generación de texto con puntuación y estilo de prosa escrita, no de transcripción oral literal.
- Procesamiento de audio de hasta 30 segundos por segmento (entrada de 16 kHz mono).
- Decodificación con beam search (el autor recomienda num_beams=5).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio multimodal ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al chino; el resto de idiomas de Whisper large-v3 no se ha evaluado tras el ajuste.

## Casos de uso

- Archivado y digitalización de ciclos de conferencias budistas: el modelo transcribe las 471 sesiones del corpus con una CER media de 0,0795, lo que permite generar índices de texto buscables sobre 481,9 horas de audio.
- Búsqueda semántica en corpus doctrinales: al producir transcripciones con terminología correcta, los textos resultantes se pueden indexar y consultar por conceptos como 阿賴耶識 o 三性 sin errores de reconocimiento que rompan la búsqueda.
- Generación de subtítulos para publicaciones de dharma: la salida con puntuación y estilo escrito reduce el trabajo de edición posterior para vídeos de conferencias.
- Investigación filológica y doctrinal: permite comparar el registro oral del conferenciante con las ediciones escritas de Fayun, detectando diferencias de expresión.
- Transcripción de material de audio de un único orador en registro formal: adecuado para charlas, clases o sermones de similar cadencia y vocabulario, siempre que se validen muestras antes de producción.
- Prototipado de pipelines ASR especializados: sirve como referencia de ajuste fino completo sobre Whisper large-v3 con presupuesto de hardware de una sola estación de trabajo (Mac Studio, 96 GB), útil para equipos que evalúan estrategias de especialización.
- Preprocesado para modelos de lenguaje: las transcripciones corregidas pueden alimentar resúmenes o extracción de entidades sobre textos budistas con menor tasa de errores en términos clave.

## Benchmarks y rendimiento

Evaluación sobre 300 segmentos fijos del conjunto de validación (sesiones pares, seed 42, beam=5, fp32):

| Modelo | CER medio | CER mediano | Ratio de longitud | Segmentos corruptos | Acierto de terminología |
|---|---|---|---|---|---|
| whisper-large-v3 (zero-shot) | 0,1714* | — | — | — | — |
| whisper-large-v3-yogacara-lora (ckpt-250) | 0,1007 | 0,0797 | 1,00 | 0 | 76,7% (135/176) |
| whisper-large-v3-yogacara (full FT, step-5000) | 0,0795 | 0,0524 | 1,00 | 0 | 97,7% (172/176) |

\* Dato histórico de una evaluación sobre 200 segmentos, ofrecido solo como referencia por el autor.

Metodología: CER calculado con distancia de Levenshtein estándar dividida por la longitud de referencia (no difflib); normalización tradicional/simplificado con zhconv solo para evaluación; la tasa de acierto de terminología se mide sobre 39 términos Yogācāra de alta frecuencia presentes en la referencia.

## Requisitos de hardware

- VRAM estimada en fp32: en torno a 6,2 GB solo para pesos, más memoria de activaciones y decodificación; se recomienda al menos 12-16 GB de VRAM para inferencia cómoda con beam search.
- GPU recomendadas: cualquier GPU con 16 GB o más (RTX 4090, A100, H100). El autor entrenó en una Mac Studio con M5 Ultra y 96 GB de memoria unificada vía MPS, lo que confirma viabilidad en hardware Apple Silicon de gama alta.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 4080/4070 Ti con cuantización, aunque el autor no documenta cuantizaciones probadas.
- Opciones de despliegue: transformers (documentado por el autor); vLLM, llama.cpp, Ollama y TGI no están verificados en la información disponible.
- Latencia y throughput: no disponibles. El autor solo reporta el coste de entrenamiento (aproximadamente 38 horas en M5 Ultra).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | CER en este dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-yogacara | 1,55B | 30 s | 0,0795 | No comercial (yogacara-asr-model-license-1.2) | Hugging Face |
| openai/whisper-large-v3 | 1,55B | 30 s | 0,1714 (referencia) | Apache 2.0 (según modelo base) | Hugging Face |
| whisper-large-v3-yogacara-lora | 1,55B + adaptador 121 MB | 30 s | 0,1007 | No comercial | Hugging Face |

No se dispone de comparación con otros modelos ASR especializados en chino budista en la información proporcionada.

## Limitaciones y advertencias

- La referencia de evaluación no es una transcripción literal: el texto de Fayun es una edición que elimina muletillas, cambia a lenguaje escrito y añade divisiones doctrinales. Por tanto, el CER mide distancia a la edición, no exactitud de transcripción real.
- Dominio y hablante únicos: todo el entrenamiento proviene de un solo conferenciante y un solo texto. Cambiar de orador o de dominio (conversación general, noticias) degrada el rendimiento de forma notable, según advierte el propio autor.
- Etiquetas con corrección por LLM: parte de las etiquetas se corrigieron con un LLM bajo restricciones estrictas, por lo que puede haber errores residuales de corrección que el modelo aprenda.
- Longitud de entrada: se recomienda segmentar el audio en fragmentos de 30 segundos o menos; los archivos largos deben dividirse previamente.
- Licencia restrictiva: prohíbe la compraventa comercial, exige atribución pública del origen y obliga a conservar la licencia en redistribuciones; no ofrece garantías. No es apta para productos comerciales sin autorización expresa.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinaciones en audio silencioso o ruidoso; el autor reporta cero segmentos corruptos en la muestra evaluada, pero no cubre todos los escenarios.
- Sesgos: no se documentan análisis de sesgo lingüístico ni de variedades del chino más allá del registro formal del conferenciante.
- Sin soporte documentado de tool calling, agentes o multimodalidad; no debe asumirse que conserva todas las capacidades del Whisper original tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noideas960/whisper-large-v3-yogacara
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Versión LoRA previa (referenciada en la model card): https://huggingface.co/noideas960/whisper-large-v3-yogacara-lora
- Fuente de audio y transcripciones: https://fayun.org
- Licencia del modelo: disponible en el archivo LICENSE del repositorio de Hugging Face
