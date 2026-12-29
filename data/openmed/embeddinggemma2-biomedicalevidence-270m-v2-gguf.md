# OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2-GGUF

## Resumen

OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2-GGUF es la version cuantizada en formato GGUF de un modelo de embeddings densos de 271 millones de parametros, desarrollado por OpenMed y afinado a partir de google/embeddinggemma-2 (licencia Apache-2.0). Su tarea es la recuperacion de evidencias biomedicas: dado un nombre de afeccion o una pregunta clinica, devuelve el pasaje que la responde. El modelo se distribuye en dos unicos archivos, Q8_0 (322 MB) y BF16 (558 MB), pensados para ejecutarse en llama.cpp y aplicaciones compatibles sin GPU dedicada.

El ajuste fino se realizo sobre el conjunto MedQuAD y se evalua con 1.966 preguntas retenidas frente a 15.139 respuestas, obteniendo un NDCG@10 de 91,64 en la version Q8_0, dentro de 0,2 puntos del modelo completo en float32. La reduccion a un cuerpo de 271 millones de parametros con vectores de 768 dimensiones y un maximo de 512 tokens de entrada lo hace adecuado para busqueda semantica y RAG local en entornos sanitarios con requisitos de privacidad.

Es relevante ahora porque OpenMed mantiene mas de 2.300 modelos abiertos para texto clinico y ofrece un SDK en Python con Apache-2.0. La model card advierte ademas de una limitacion importante: el modelo no esta entrenado para buscar por sintomas sin nombrar la afeccion, tarea en la que obtiene un 2,6% de aciertos en primera posicion, por debajo de BAAI/bge-m3 (7,8%) y de modelos mas grandes como Qwen3-Embedding-4B (23,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings derivado de google/embeddinggemma-2) |
| Parametros totales | 271.002.648 |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | 512 tokens de entrada maxima (el corte de pasajes largos debe hacerse manualmente) |
| Tipos de cuantizacion | Q8_0 y BF16 (el autor descarto Q4_K_M por superar su limite del 5% de cambios en la primera respuesta) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, aunque indica que el modelo base es google/embeddinggemma-2 (licencia Apache-2.0) y que el presente modelo es un ajuste fino de OpenMed orientado a la recuperacion de evidencias biomedicas mediante embeddings densos. La salida es un vector unitario de 768 componentes, de modo que el producto escalar de dos vectores equivale a su similitud coseno.

El entrenamiento se apoya en el conjunto MedQuAD y el autor documenta evaluacion sobre 1.966 preguntas retenidas con 15.139 respuestas. El modelo exige prefijos especificos de instruccion que reproducen el formato usado durante el entrenamiento: `task: search result | query: ` para las preguntas y `title: none | text: ` para los pasajes. La version GGUF cuantizada a Q8_0 retiene el 98,8% de las primeras respuestas del modelo completo y la BF16 el 99,0%. No se han publicado en la informacion disponible detalles sobre el volumen de tokens entrenados, la composicion exacta del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones con norma unitaria para similitud coseno y sentence-similarity.
- Recuperacion semantica de pasajes biomedicos orientada a preguntas por nombre de afeccion o concepto clinico.
- Busqueda por prefijos especificos: `task: search result | query:` para consultas y `title: none | text:` para documentos.
- Compatibilidad con llama.cpp, llama-server y aplicaciones construidas sobre llama.cpp (endpoints compatibles con la API de embeddings de OpenAI).
- Evaluacion en recuperacion tipo question-to-answer basada en MedQuAD.
- Operacion local en CPU; no requiere GPU.
- No dispone de capacidades de generacion de texto, codigo, matematica, vision, audio ni tool calling, al ser un modelo exclusivo de embeddings.
- No esta entrenado para busqueda por sintomas sin mencionar el nombre de la afeccion.

## Casos de uso

- Busqueda de evidencias clinicas en un servidor local: desplegado con `llama-server --embedding`, un cuadro de mando interno puede lanzar preguntas en ingles sobre afecciones nombradas y recuperar el pasaje que mejor responde.
- RAG sobre documentacion biomedica privada: el modelo indexa fragmentos de articulos, guias clinicas o manuales propios generando embeddings de 768 dimensiones; por su tamano de 322 MB en Q8_0 se ejecuta en CPU junto a la base vectorial.
- Indexado de preguntas y respuestas de salud de consumo: por su ajuste en MedQuAD, resulta adecuado para un asistente que muestra respuestas verificadas de la biblioteca de contenidos, filtradas por similitud coseno.
- Recuperacion en repositorios de notas clincas o protocolos: el modelo localiza fragmentos relevantes para conceptos ya nombrados, sin necesidad de nube, lo que reduce la exposicion de datos sanitarios.
- Evaluacion de calidad de corpus: se puede usar para medir el NDCG@10 de un conjunto propio de preguntas y respuestas biomedicas y compararlo con la base de referencia del autor.
- Instrumentacion de atasos locales: miniaplicaciones tipo "buscador de enfermedades" en scripting o escritorio que requieren un unico archivo GGUF y funcionan sin conexion de red.
- Prototipado en escenarios de baja latencia en CPU: su tamano de 271 millones de parametros permite montarlo en contenedores de 1 GB de RAM y validar arquitecturas de recuperacion antes de mover ficheros a GPUs con modelos mas grandes.

## Benchmarks y rendimiento

El autor publica dos evaluciones propias. La primera mide recuperacion de respuestas (MedQuAD, 1.966 preguntas retenidas, 15.139 respuestas):

| Modelo | NDCG@10 | Misma primera respuesta que el modelo completo |
|---|---:|---:|
| Q8_0 GGUF (322 MB) | 91,64 | 98,8% |
| BF16 GGUF (558 MB) | 91,60 | 99,0% |
| Modelo completo, float32 (1.084 MB) | 91,76 | - |

La segunda evalucion (28 de diciembre de 2026) mide busqueda por descripciones de sintomas sin nombrar la afeccion (953 descripciones, 21 afecciones, mismas 15.139 respuestas):

| Modelo | Acierto en posicion 1 | Top 3 | Top 10 | Preguntado por nombre |
|---|---:|---:|---:|---:|
| Este modelo | 2,6% | 6,1% | 17,3% | 21 de 21 |
| google/embeddinggemma-2 | 12,0% | 19,7% | 31,8% | 21 de 21 |
| BAAI/bge-m3 | 7,8% | 13,0% | 26,0% | 19 de 21 |
| Qwen/Qwen3-Embedding-4B | 23,3% | 33,7% | 47,7% | 21 de 21 |

La model card esta truncada en ese ultimo apartado. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q8_0 ocupa 322 MB en disco y el BF16 558 MB; la version float32 completa (1.084 MB) no se distribuye en este repositorio.
- GPU: no se requieren; la model card afirma que el archivo pequeno corre en CPU. El ejemplo de arranque usa `llama-server --embedding -ub 2048` sin GPU.
- En GPU consumer (RTX 4090, RTX 3080, etc.): cabe con amplio margen por memoria, aunque no hay datos publicados que taquen throughput.
- Despliegue: llama.cpp y llama-server (con endpoints `/v1/embeddings`), aplicaciones basadas en llama.cpp y cualquiera que consuma el formato GGUF. No se mencionan vLLM, TGI, Ollama ni latitudes concretas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion con nombre (21 preguntas) | Busqueda por sintomas (top 10) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este modelo (Q8_0 GGUF) | 271.002.648 | 512 tokens | 21 de 21 | 17,3% | Apache-2.0 | Hugging Face, GGUF |
| google/embeddinggemma-2 | no disponible | no disponible | 21 de 21 | 31,8% | Apache-2.0 | Hugging Face (modelo base) |
| BAAI/bge-m3 | no disponible | no disponible | 19 de 21 | 26,0% | no disponible | Hugging Face |
| Qwen/Qwen3-Embedding-4B | no disponible | no disponible | 21 de 21 | 47,7% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Busqueda por sintomas sin nombrar la afeccion: solo un 2,6% de aciertos en primera posicion, frente al 12,0% del modelo base sin ajustar. Para este uso conviene otro modelo.
- Idioma: soporta solo ingles; las consultas y pasajes deben estar en ese idioma.
- Contexto de entrada: maximo 512 tokens y sin truncado automatico en llama-server; pasajes mas largos hay que recortarlos manualmente.
- Prefijos obligatorios: omitir `task: search result | query: ` o `title: none | text: ` degrada los resultados, ya que el modelo se entreno con ellos.
- Cuantizacion: la Q4_K_M se descarto por el autor por superar el limite del 5% de cambios en la primera respuesta; no se distribuye.
- Licencia: Apache-2.0 permite uso comercial, pero la documentacion de la model card esta incompleta en el apartado de fallos (texto truncado), por lo que se recomienda revisar la tarjeta original del autor antes de produccion.
- Riesgo de alucinacion: el modelo es generador de embeddings, no genera texto; los errores se manifiestan como recuperacion de pasajes incorrectos y deben contencerse con filtros y umbrales de similitud.
- Uso medico: queda bajo responsabilidad del desarrollador validar las recomendaciones; no sustituye la revision profesional.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2
- Modelo original de Google: https://huggingface.co/google/embeddinggemma-2
- Perfil de OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK de OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- SDK de OpenMed en PyPI: https://pypi.org/project/openmed/
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
- Alternativa BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Alternativa Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
