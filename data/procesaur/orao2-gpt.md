# procesaur/Orao2-GPT

## Resumen

Orao2-GPT es un modelo de lenguaje generativo de tipo base (no instruido mediante RLHF) desarrollado por el usuario procesaur, orientado específicamente al serbio (sr). Cuenta con 9.409.813.744 parámetros totales y se distribuye en formato safetensors bajo licencia CC BY-SA 4.0. Su rasgo diferencial es un tokenizador ampliado para serbio (50.000 tokens nuevos) que, según el autor, acelera un 30% el entrenamiento y la inferencia y mejora el alineamiento con el idioma. Está construido sobre la arquitectura Qwen3.5 y se ha entrenado con un corpus mixto serbio-inglés.

El modelo se presenta como base preentrenado, es decir, genera texto nuevo o continúa una entrada existente, y la model card incluye ejemplos de uso conversacional con plantilla de chat, respuesta a preguntas, generación de código, generación de SVG y OCR. La etiqueta de pipeline es text-generation, aunque el repositorio incluye también la etiqueta image-text-to-text, coherente con los ejemplos de OCR y de generación de imágenes vectoriales.

Es relevante ahora porque cubre un hueco poco atendido: modelos generativos de tamaño medio-grande (9B) con vocabulario y corpus nativos en serbio, incluyendo soporte para transliteración automática entre cirílico y latino, lo que unifica ambos alfabetos en el mismo espacio vectorial. La ficha se basa únicamente en la información publicada en Hugging Face; los datos no documentados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (según model card) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | serbio (sr), con corpus mixto serbio-inglés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en la arquitectura Qwen3.5, un transformer decoder-only para generación de texto. No se detallan en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de la lista de fuentes.

El entrenamiento se realizó sobre un corpus mixto serbio-inglés que combina datasets propios (procesaur/znanje, procesaur/Wiki.korpus, procesaur/kisobran), corpus generales (HuggingFaceFW/fineweb), corpus literarios serbios (jerteh/SrpELTeC), artículos vitales de Wikipedia (AMead10/lvl_5_vital_wikipedia_articles) y datasets de calidad para código y lecciones (vikp/textbook_quality_programming, nampdn-ai/tiny-lessons). La innovación técnica destacada es el tokenizador SRNA, con 50.000 tokens nuevos para serbio y soporte de transliteración automática entre cirílico y latino, que según el autor permite un 30% más de velocidad en entrenamiento e inferencia y un tratamiento unificado de ambos alfabetos. No se documenta el uso de RLHF, DPO ni fases de alineamiento; el modelo se presenta explícitamente como base.

## Capacidades

- Generación de texto libre y continuación de texto a partir de una entrada.
- Conversación multi-turno mediante plantilla de chat, con soporte de modo de razonamiento (etiquetas think) activable mediante el parámetro `enable_thinking`.
- Generación de código en Python y otros lenguajes, con ejemplos de procesamiento de documentos y transliteración.
- Generación de imágenes vectoriales SVG a partir de descripciones en serbio.
- OCR y transcripción de texto en imágenes, con salida en cirílico y latino.
- Manejo unificado de cirílico y latino gracias al tokenizador SRNA y a la transliteración automática.
- Capacidades multilingües limitadas al serbio y al inglés según el corpus declarado.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en serbio: el modelo puede mantener conversaciones multi-turno con la plantilla de chat y responder en cirílico o latino según la entrada, lo que encaja con la variabilidad ortográfica real de los usuarios serbios.
- Normalización y transliteración de documentos: uso del tokenizador SRNA y de las capacidades de generación para convertir textos entre cirílico y latino en pipelines de digitalización.
- Digitalización de archivos escaneados: el ejemplo de OCR de la model card muestra la transcripción de texto impreso, útil para procesar documentos históricos o administrativos en serbio.
- Generación de código en producción: a partir de descripciones en serbio puede producir funciones Python, como el ejemplo de extracción de texto de DOCX y transliteración, para integrarse en herramientas internas.
- Generación de gráficos vectoriales: creación de SVG a partir de descripciones textuales, útil para prototipado rápido de iconos, banderas o diagramas simples.
- Asistencia educativa y cultural: respuesta a preguntas sobre tradiciones, festividades y cultura serbia, como el ejemplo de Nikoljdan, con un system prompt que fija el registro cultural.
- Preentrenamiento base para ajuste fino: al ser un modelo base, sirve como punto de partida para fine-tuning supervisado en tareas específicas del serbio (clasificación, extracción, resumen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp16/bf16): aproximadamente 19 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: alrededor de 10-11 GB de pesos, viable en GPUs de 16-24 GB.
- Cuantización a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en cuantización de 4-8 bits en tarjetas con 12 GB o más.
- Opciones de despliegue: transformers (según la model card, con `trust_remote_code=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no se ofrecen pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles. El autor afirma una mejora del 30% en velocidad de entrenamiento e inferencia atribuida al tokenizador ampliado, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orao2-GPT | 9,4B | no disponible | sr, en | CC BY-SA 4.0 | Hugging Face, safetensors |
| Qwen3.5 (base) | no disponible en la información | no disponible | multilingüe | según versión de Qwen | Hugging Face |
| Modelos serbios de tamaño similar | no disponible | no disponible | sr | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa con alternativas. La comparación con Qwen3.5 se limita a la relación arquitectónica declarada por el autor.

## Limitaciones y advertencias

- Es un modelo base, no alineado: no se documenta RLHF ni DPO, por lo que puede producir contenido sesgado, tóxico o incoherente sin un system prompt adecuado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar datos, fechas o referencias; los ejemplos de la model card no constituyen una garantía de veracidad.
- Cobertura lingüística limitada: el corpus declarado es serbio-inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no especificada: no se puede planificar el uso en tareas de contexto largo sin verificación empírica.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- El código de ejemplo de la model card contiene erratas (por ejemplo, `chat(messagese)` y la función de transliteración que elimina diacríticos en lugar de mapear caracteres), por lo que no debe copiarse sin revisión.
- El tokenizador requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se ofrecen pesos cuantizados ni formatos GGUF en el repositorio, lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/procesaur/Orao2-GPT
- Tokenizador SRNA: https://huggingface.co/procesaur/Srna_tokenizer
- Dataset procesaur/znanje: https://huggingface.co/datasets/procesaur/znanje
- Dataset procesaur/Wiki.korpus: https://huggingface.co/datasets/procesaur/Wiki.korpus
- Dataset procesaur/kisobran: https://huggingface.co/datasets/procesaur/kisobran
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset jerteh/SrpELTeC: https://huggingface.co/datasets/jerteh/SrpELTeC
- Dataset AMead10/lvl_5_vital_wikipedia_articles: https://huggingface.co/datasets/AMead10/lvl_5_vital_wikipedia_articles
- Dataset vikp/textbook_quality_programming: https://huggingface.co/datasets/vikp/textbook_quality_programming
- Dataset nampdn-ai/tiny-lessons: https://huggingface.co/datasets/nampdn-ai/tiny-lessons
