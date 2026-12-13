# SomekawaHitomi/mneme-embedding-v1

## Resumen

Mneme Embedding v1 es un modelo de embeddings de texto desarrollado por SomekawaHitomi, un ajuste fino de google/embeddinggemma-2 orientado a una tarea muy concreta: la recuperación de memorias en asistentes conversacionales. Dado un turno de conversación (lo que el usuario acaba de decir), el modelo ordena las notas de memoria propias del acompañante para identificar cuáles son necesarias para responder. Es el componente de recall del proyecto Myriad, que puede ejecutarlo en local en lugar de depender de un servicio de embeddings por API.

El modelo parte de la arquitectura de embeddinggemma-2 (271 millones de parámetros), pero elimina los codificadores de imagen, audio y vídeo del modelo base y conserva únicamente la entrada de texto. Produce vectores de 768 dimensiones normalizados, comparables mediante producto escalar o similitud coseno, y está entrenado para chino, japonés e inglés. Su ventana de entrada efectiva es de 320 tokens.

Su relevancia radica en la especialización: frente al modelo base, mejora de forma notable la recuperación de notas de memoria (de 63,02 a 85,58 en el conjunto largo de evaluación) a costa de degradar ligeramente la similitud semántica general. Es una pieza de infraestructura para sistemas de agentes con memoria persistente, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embeddinggemma-2, solo codificador de texto) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens de entrada |
| Tipos de cuantizacion | float32 y bfloat16 recomendados; float16 desaconsejado |
| Idiomas soportados | chino, japones, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 1,08 GB) |
| Dimension de salida | 768, normalizada |
| Modelo base | google/embeddinggemma-2 (commit f9972ac22e69) |
| Libreria | sentence-transformers |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder de embeddinggemma-2, del que se han eliminado los codificadores de imagen, audio y vídeo; solo queda la ruta de texto. La salida es un embedding denso de 768 dimensiones normalizado, pensado para búsqueda por producto escalar. Aunque el modelo base soporta dimensiones Matryoshka reducidas, estas no se evaluaron en este ajuste.

El entrenamiento se orientó a ordenar notas de memoria de una persona frente a lo que esa persona dice. Tras el ajuste fino, los pesos se interpolaron con el modelo base según `0.9 × ajustado + 0.1 × base`, una decisión elegida mediante una comprobación de similitud de frases. Los datos de entrenamiento combinan personas ficticias generadas por Claude, PersonaMem-v2, RealPersonaChat, el corpus Multi-Relational Multi-Party Chat, CPsyCoun y MuSiQue. Todas las etiquetas salvo las de MuSiQue fueron producidas por Claude (Sonnet y Haiku), no por anotadores humanos. No se usaron conversaciones ni memorias de usuarios de Myriad.

El modelo emplea prefijos de tarea obligatorios: `task: search result | query: ` para la consulta y `title: none | text: ` para cada nota de memoria. Los prompts guardados `query` y `document` los incorporan.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones normalizados para recuperación semántica.
- Recuperación de notas de memoria: ordena las notas de un acompañante según su relevancia para el turno actual de conversación.
- Soporte multilingüe en chino, japonés e inglés, con datos de entrenamiento parcialmente traducidos entre estos idiomas.
- Extracción de características (feature-extraction) mediante sentence-transformers.
- Compatible con endpoints (tag endpoints_compatible).
- Solo texto: no procesa imagen, audio ni vídeo pese a que los ficheros de configuración del base aún los listen.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- Memoria persistente en asistentes conversacionales: dado el último mensaje del usuario, el modelo selecciona de entre cientos de notas personales cuáles son necesarias para responder, lo que permite mantener contexto a largo plazo sin reinyectar todo el historial.
- Sistemas de acompañamiento (companion): integrado en Myriad, recupera recuerdos relevantes de la persona para que el asistente responda de forma coherente con conversaciones previas.
- Recuperación en bibliotecas personales grandes: con alrededor de 325 notas por persona, el modelo alcanza un 85,58 de éxito en top-16, adecuado para búsquedas sobre el corpus propio de un usuario.
- Búsqueda en corpus multilingües: permite consultar en chino, japonés o inglés notas escritas en cualquiera de los tres idiomas, útil en comunidades con mezcla de idiomas.
- Filtrado previo en pipelines RAG: como primera etapa de recuperación sobre notas o fragmentos cortos antes de un reranker más costoso.
- Despliegue en local sin API: al ejecutarse en CPU con sentence-transformers y pesar 1,08 GB, encaja en aplicaciones de escritorio o dispositivos con recursos limitados que necesitan privacidad de datos.
- Deduplicación y agrupación de notas: los embeddings normalizados permiten detectar memorias redundantes o solapadas mediante similitud coseno.

## Benchmarks y rendimiento

La evaluación mide si todas las notas estrictamente necesarias para responder una pregunta aparecen en el top-16.

| Conjunto | Preguntas | Base | Mneme Embedding v1 |
|---|---|---|---|
| Bibliotecas largas (143 personas, ~325 notas cada una) | 1.609 | 63,02 | 85,58 |
| Bibliotecas pequenas rellenadas a 300 con notas ajenas | 3.137 | 68,50 | 95,25 |
| Fuentes publicas retenidas, agrupadas | 536 | no medido | 65,49 |

Desglose del conjunto de fuentes publicas: CPsyCoun 42,91 (275 preguntas), Multi-Relational Multi-Party Chat 89,80 (98) y MuSiQue 88,96 (163).

Similitud de frases general (Spearman x 100, con prefijo de consulta):

| Conjunto | Base | Mneme Embedding v1 |
|---|---|---|
| STS-B test (ingles, 1.379 pares) | 86,30 | 82,28 |
| C-MTEB STSB test (chino, 1.361 pares) | 78,89 | 74,43 |
| JSTS validacion (japones, 1.457 pares) | 84,37 | 82,38 |

Advertencias del autor: el conjunto de evaluación guió las decisiones de diseño y es optimista; las etiquetas son de Claude, no humanas; 986 de las 2.595 notas distintas de MuSiQue también aparecen en entrenamiento; y no es un benchmark público.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB en float32 y unos 0,55 GB en bfloat16 para los pesos; el uso real añade memoria para el tokenizador y los tensores de salida.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- GPU recomendadas para volumen alto: A100, H100 o L4 para procesar lotes grandes; para uso individual basta una GPU de gama media.
- Despliegue: sentence-transformers (probado con 6.3.0 y transformers 5.24.1), compatible con endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Precisión: usar float32 o bfloat16; no usar float16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mneme Embedding v1 | 271 M | 320 tokens | Recuperacion de memorias, 3 idiomas | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (base) | 271 M | no disponible | Embeddings generales multimodales | no disponible | Hugging Face |
| Modelos de embeddings multilingues de proposito general | no disponible | no disponible | Similitud semantica general | no disponible | no disponible |

Frente a su modelo base, Mneme mejora la recuperación de memorias (85,58 frente a 63,02 en el conjunto largo) pero pierde entre 0,5 y 4,5 puntos de Spearman en similitud general según el idioma. La comparación con alternativas de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degrada la similitud semántica general respecto al base: no es adecuado como modelo de embeddings de propósito general.
- Ventana de entrada de 320 tokens; aumentar `max_seq_length` probablemente no amplía el corte.
- Solo tres idiomas: chino, japonés e inglés; el rendimiento fuera de ellos no está evaluado.
- Las etiquetas de entrenamiento y evaluación son generadas por Claude, no por humanos, lo que puede introducir sesgos del generador.
- El conjunto de evaluación es optimista y guió el diseño; los resultados no equivalen a un benchmark público.
- Solapamiento de datos entre entrenamiento y evaluación en MuSiQue (986 de 2.595 notas).
- Los ficheros de configuración aún listan codificadores de imagen, audio y vídeo que el modelo ya no tiene; pueden inducir a error.
- El widget alojado no aplica los prefijos, por lo que sus puntuaciones no son representativas.
- No usar float16.
- Riesgo de alucinación no aplica directamente (no es generativo), pero una mala recuperación puede llevar al sistema que lo use a respuestas incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (CC BY 4.0 y CC BY-SA 4.0) por posibles obligaciones de atribución o compartición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SomekawaHitomi/mneme-embedding-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Proyecto Myriad: https://github.com/Myriad-You/Myriad
- Dataset PersonaMem-v2: https://huggingface.co/datasets/bowen-upenn/PersonaMem-v2
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Multi-Relational Multi-Party Chat Corpus: https://github.com/nu-dialogue/multi-relational-multi-party-chat-corpus
- CPsyCoun: https://github.com/CAS-SIAT-XinHai/CPsyCoun
- MuSiQue: https://github.com/StonyBrookNLP/musique
