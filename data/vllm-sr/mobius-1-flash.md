# vllm-sr/mobius-1-flash

## Resumen
MOBIUS-1 Flash es un modelo multimodal de decisión y clasificación zero-shot desarrollado por vllm-sr, publicado bajo licencia Apache 2.0. A diferencia de un LLM generativo convencional, está diseñado para responder preguntas estructuradas sobre una entrada —texto, imagen, vídeo o PDF— devolviendo una respuesta con su probabilidad calibrada. Su arquitectura es un loop transformer: los doce bloques intermedios se ejecutan dos veces con los mismos pesos, de modo que un modelo base de 32 capas obtiene una profundidad efectiva de 44 capas.

Su propuesta diferencial es el "one read, many answers": una sola pasada de lectura sobre el contexto compartido puede responder hasta 256 preguntas (con un máximo de 4.096 por petición). El autor reporta 64 preguntas sobre un texto de 2.000 tokens resueltas en 222 ms en FP8 sobre una AMD Instinct MI325X, frente a 4,5 s si se preguntan una a una.

Es relevante porque cubre nueve tipos de tarea (elección, sí/no, puntuación, extracción, spans, verificación, relación, caja y seguimiento) junto con tareas de token-classification, relación y detección, y porque el autor afirma que la variante de 9B supera en su propia ejecución del Decision Bench a Claude Sonnet 5, GPT-5.6 Luna y GLM-5.3-Flash. El modelo está etiquetado como cero-shot-classification y es compatible con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop transformer sobre base Qwen3.5 con encoder de visión; 32 capas de base con doble paso en el tramo central (44 capas efectivas) |
| Parámetros totales | No verificado en la información disponible (la model card menciona una variante "9B" y otra de 30B en la misma familia) |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, FP8 e INT4 (según los resultados de benchmark reportados por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,7 GB); requiere `custom_code` |

## Arquitectura y entrenamiento
El modelo se organiza en un preludio de cuatro capas, tres bucles (A, B y C) de cuatro capas cada uno que se ejecutan dos veces con los mismos pesos, una coda de dieciséis capas y un módulo de lectura. Cada bucle recorre dos veces las mismas cuatro capas, sumando veinticuatro capas efectivas extra sobre las treinta y dos nominales. El encoder de visión y el embedding alimentan la entrada; tras la lectura, se abre una rama por pregunta. Se documentan seis extensiones sobre el núcleo congelado, orientadas a las tareas específicas de extracción, spans, verificación, relaciones y detección visual.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificación más allá del bucle de recirculación y el procesamiento por lotes de preguntas. El autor destaca la calibración como propiedad medida: un error de calibración de 0,02 en Decision Bench, con una confianza declarada del 92 % correcta el 93 % de las veces.

## Capacidades
- Nueve tipos de consulta estructurada: Choice (hasta 255 opciones con probabilidad), Yes/No, Score (hasta 10 niveles), Extract, Span, Verify, Relation (96 relaciones), Box y Track.
- Clasificación zero-shot de texto y multimodal, incluyendo vídeo y documentos PDF.
- Extracción de información y token-classification: entidades, campos estructurados, valores limpios con su posición.
- Detección de PII, detección de alucinación y seguridad de contenido.
- Detección de objetos (box) y seguimiento en vídeo (track).
- Procesamiento por lotes: una sola lectura compartida para hasta 256 preguntas por pasada y 4.096 por petición.
- Calibración explícita: cada respuesta incluye probabilidad, permitiendo fijar un umbral de confianza.
- No se documenta generación de texto libre, razonamiento abierto, tool calling ni capacidades de agente.

## Casos de uso
- Enrutado y triaje de tickets: el modelo responde Choice o Yes/No sobre equipo destinatario, presencia de urgencia o nivel de enfado en un mensaje. La calibración permite dejar pasar solo respuestas por encima del umbral y revisar manualmente el resto.
- Extracción de campos en documentos: sobre PDFs y facturas, la tarea Extract devuelve valores limpios (vendedor, precio, fecha de entrega) con su posición en el texto, ideal para pipelines de document processing.
- Detección de datos personales: con Span y PII-detection se localizan personas, teléfonos y correos en un texto para anonimización previa a almacenamiento.
- Verificación de fidelidad en RAG: la tarea Verify señala qué fragmentos de una respuesta generada no están respaldados por la fuente, sirviendo como filtro de alucinación en producción.
- Extracción de relaciones en análisis de noticias: Relation asigna una de 96 relaciones entre dos entidades (empresa y ciudad, por ejemplo) para construir grafos de conocimiento.
- Control de calidad y moderación: Score y content-safety para clasificar riesgo o urgencia en hasta 10 niveles, con probabilidad por nivel, en revisión masiva.
- Retorno de respuestas sobre un mismo contexto: "one read, many answers" permite evaluar 64 a 4.096 preguntas sobre un mismo documento sin repetir la lectura, útil para auditoría y evaluación por lotes.
- Visión y vídeo: Box localiza objetos descritos en una fotografía y Track sigue a un sujeto a lo largo de un clip, aplicable a vigilancia industrial o análisis de material deportivo.

## Benchmarks y rendimiento
El autor publica resultados en dos tableros (Jev Decision Index y Decision Bench) de ejecución propia con las herramientas oficiales de cada tablero, en BF16. En Decision Bench se reportan 93,1 % en BF16, 92,8 % en FP8 y 92,3 % en INT4. La tabla siguiente recoge las cifras explícitas de la información disponible; el resto de posiciones se mencionan en las figuras sin valores numéricos extraíbles.

| Modelo | Decision Bench (%) | Notas |
|---|---|---|
| MOBIUS-1 Flash | 93,1 (BF16) / 92,8 (FP8) / 92,3 (INT4) | Ejecución propia del autor |
| Claude Sonnet 5 | No disponible numéricamente | Citado por debajo de MOBIUS-1 Flash según el autor |
| GPT-5.6 Luna | No disponible numéricamente | Citado por debajo |
| GLM-5.3 Flash (320B) | No disponible numéricamente | Citado por debajo |

El autor enumera 37 benchmarks en `EVALUATION.md`, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: 6,4 GiB en INT4 según el autor; encaja con todo activado en una tarjeta de 12 GB.
- El repositorio ocupa 17,7 GB en safetensors, principalemente por los pesos en precisión completa; la variante reportada como "9B" es la asociada a esas cifras de VRAM.
- GPU recomendadas: el autor mide en AMD Instinct MI325X; no se documentan estimaciones para A100, H100 ni RTX 4090.
- Latencia: 222 ms para 64 preguntas sobre un texto de 2.000 tokens en FP8 sobre MI325X; 4.096 preguntas en 8,3 s.
- Opciones de despliegue: transformers con `custom_code` y endpoints de Hugging Face; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput por petición: hasta 256 preguntas comparten una lectura; una petición admite hasta 4.096 preguntas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notebook |
|---|---|---|---|---|
| MOBIUS-1 Flash | 9B (reportado) | No disponible | Apache 2.0 | vllm-sr |
| MOBIUS-1 | 30B (mismo repositorio de autor) | No disponible | Apache 2.0 (familia) | vllm-sr |
| Claude Sonnet 5 | No disponible | No disponible | Propietaria | Anthropic (comparada en Decision Bench) |
| GPT-5.6 Luna | No disponible | No disponible | Propietaria | Comparada en Decision Bench |
| GLM-5.3 Flash | 320B | No disponible | No disponible en la información | Comparada en Decision Bench |

El autor coloca a MOBIUS-1 Flash por encima de los tres modelos propietarios citados en su propia ejecución de Decision Bench; los valores numéricos de esos competidores no están disponibles. En el Jev Decision Index aparecen también Bespoke Nimble 27B, GLiDE 27B, Strands Decider 31B, H2O Lightning 27B, Nemotron 8B, Meteor 9B, z3-flash 9B, Jina Decision 26B, Perplexity Decider 27B, Piccolo 27B, Jev 1.16 y NTele-Hybrid 27B, sin cifras numéricas en la información disponible.

## Limitaciones y advertencias
- Modelo especializado en clasificación y extracción: no es un generador de texto libre ni un asistente conversacional. Usarlo fuera de esos patrones de consulta no está respaldado por documentación.
- Benchmarks y cifras de VRAM y latencia son ejecuciones propias del autor, no verificadas de forma independiente; el recuento de parámetros figura como no verificado en la propia ficha.
- Licencia Apache 2.0: permisiva para uso comercial, con la obligación estándar de conservar el aviso de licencia y atribución. Requiere `custom_code`, por lo que conviene auditar el código remoto antes de ejecutarlo en producción.
- Idiomas soportados no documentados: no hay garantía de cobertura multilingüe fuera del inglés, idioma usado en toda la documentación.
- El número exacto de parámetros (mencionado como "9B" en el texto y sin confirmar en metadatos) y la longitud de contexto no están publicados, lo que dificulta dimensionar despliegues.
- Sesgos, riesgos de alucinación y calidad de la calibración fuera de Decision Bench no están documentados; los UMBRALES de confianza deben validarse con datos propios.
- El repositorio tiene pocas métricas de adopción (0 descargas, 1 like en el momento de la consulta) y fue publicado el mismo día de la ficha, por lo que el soporte comunitario y la estabilidad de la API son inciertos.

## Enlaces
- Hugging Face: https://huggingface.co/vllm-sr/mobius-1-flash
- Demo en Spaces: https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Colección MOBIUS: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Evaluación (37 benchmarks): https://huggingface.co/vllm-sr/mobius-1-flash/blob/main/EVALUATION.md
