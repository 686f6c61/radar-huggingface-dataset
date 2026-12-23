# Privoid-ai/Privoid-Potion-Indonesian-8M

## Resumen

Privoid-Potion-Indonesian-8M es un modelo de embeddings estaticos (sentence-similarity) desarrollado por Privoid-ai, destilado a partir de intfloat/multilingual-e5-small mediante la tecnica model2vec. Convierte texto en vectores de 256 dimensiones usando una tabla de 32.000 tokens, sin ejecutar ningun transformer en inferencia: es una simple operacion de lookup y pooling, lo que lo hace extremadamente rapido en CPU.

El modelo esta orientado a busqueda semantica y RAG bilingue indonesio-ingles. Con 8,19 millones de parametros y un peso de 7,81 MB en int8 ONNX (15,63 MB en fp16), su propuesta de valor es ofrecer recuperacion de calidad cercana a la del modelo profesor (multilingual-e5-small) con dos ordenes de magnitud mas de velocidad en CPU: 17.006 frases/s en int8 ONNX y 42.985 frases/s en fp16 frente a 251 frases/s del profesor.

Es relevante para despliegues en el borde (edge AI), navegador via transformers.js y entornos sin GPU donde se necesita indexar y buscar grandes volumenes de texto en indonesio e ingles con huella minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos model2vec (bag of tokens, sin transformer en inferencia) |
| Parametros totales | 8.192.000 (32.000 tokens x 256 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estatico sin ventana de atencion) |
| Tipos de cuantizacion | int8 ONNX (7,81 MB) y fp16 (15,63 MB) |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), model2vec |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura model2vec: una matriz de embeddings estatica de 32.000 tokens por 256 dimensiones. En inferencia no hay capas de atencion ni transformer: el texto se tokeniza, se recuperan los vectores de cada token y se combinan mediante pooling, produciendo un unico vector de frase. Esto implica que el orden de las palabras se ignora (modelo de bolsa de tokens).

El modelo se obtiene por destilacion del profesor intfloat/multilingual-e5-small, que se usa para generar los vectores objetivo con los que se entrena la tabla estatica. Los datos de entrenamiento provienen de pares de traduccion indonesio-ingles de fuentes como OPUS-100. Segun la model card, los conjuntos de test se separaron por hash antes del entrenamiento, OPUS-100 usa su split oficial de test y se eliminaron 2.173 pares de entrenamiento cuyo texto aparecia en cualquier test o en SIB-200. No se proporcionan el numero total de tokens de entrenamiento ni detalles de RLHF/DPO (no aplicables a este tipo de modelo).

Una innovacion destacable es la consistencia entre formatos: la similitud coseno media frente a fp16 es de 0,9987 para int8 y de 0,9991 para int8 ONNX, por lo que la cuantizacion apenas degrada la calidad.

## Capacidades

- Generacion de embeddings de frase para similitud semantica y recuperacion (pipeline sentence-similarity).
- Busqueda semantica y recuperacion bilingue indonesio-ingles: una consulta en ingles puede recuperar documentos en indonesio y viceversa.
- Generacion de caracteristicas (feature-extraction) para clasificacion, clustering y deduplicacion.
- Integracion con sentence-transformers como reemplazo directo en LangChain, LlamaIndex, Chroma y Qdrant.
- Ejecucion en navegador via transformers.js y en entornos sin PyTorch mediante onnxruntime.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un codificador de texto.

## Casos de uso

- RAG bilingue en atencion al cliente: indexar articulos de ayuda o politicas en indonesio y permitir consultas en ingles o indonesio. La calidad de recuperacion (MRR@10 de 0,901 en opus-100) y la velocidad en CPU permiten reindexar y consultar sin GPU.
- Busqueda semantica en el borde: desplegar el modelo int8 ONNX (7,81 MB) en dispositivos con CPU limitada o en el navegador con transformers.js para busqueda local sin servidor.
- Deduplicacion y clustering de corpus indonesios: generar embeddings de miles de frases por segundo (42.985 frases/s en fp16) para agrupar noticias, tickets o comentarios por similitud.
- Clasificacion de topicos como caracteristica previa: usar los embeddings como entrada a un clasificador logistico; la model card reporta 0,770 de accuracy en SIB-200 con una sonda de regresion logistica sobre int8 ONNX.
- Generacion de candidatos en pipelines de recuperacion de dos etapas: usar el modelo como primera etapa rapida para filtrar candidatos y un reranker mas costoso en la segunda.
- Indexacion de documentacion tecnica mixta indonesio-ingles: un unico indice sirve para consultas en ambos idiomas, simplificando la arquitectura de busqueda.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Tarea | Potion-Indonesian fp16 | Potion-Indonesian int8 ONNX | intfloat/multilingual-e5-small | minishlab/potion-multilingual-128M |
|---|---:|---:|---:|---:|
| id-en retrieval (opus-100), MRR@10 (n=1585) | 0,901 | 0,901 | 0,860 | 0,594 |
| SIB-200 ind_Latn -> eng_Latn retrieval, MRR@10 (n=204) | 1,000 | 1,000 | 1,000 | 0,989 |
| SIB-200 topic classification, accuracy (n=204) | 0,775 | 0,770 | 0,789 | 0,784 |

Rendimiento en CPU (frases/s, batch de frases de Wikipedia, segun la model card):

| Modelo | Tamano | Frases/s en CPU |
|---|---:|---:|
| Potion-Indonesian int8 ONNX | 7,82 MB | 17.006 |
| Potion-Indonesian fp16 (model2vec) | 15,63 MB | 42.985 |
| intfloat/multilingual-e5-small (profesor) | No disponible | 251 |

Nota: el profesor y los baselines son zero-shot sobre estos datos, mientras que este modelo se entreno con otros pares de las mismas fuentes.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo cabe en RAM (7,81 MB en int8, 15,63 MB en fp16).
- GPU recomendadas: no aplica; disenado para CPU y edge.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (movil, navegador, Raspberry Pi).
- Opciones de despliegue: model2vec (StaticModel), sentence-transformers, onnxruntime (sin PyTorch), transformers.js.
- Latencia y throughput: 17.006 frases/s en int8 ONNX y 42.985 frases/s en fp16 en la CPU de referencia del autor; 251 frases/s para el profesor multilingual-e5-small.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR@10 opus-100 id-en | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Privoid-Potion-Indonesian-8M | 8,19 M | No disponible (estatico) | 0,901 | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-small (profesor) | No disponible | No disponible | 0,860 | No disponible | Hugging Face |
| minishlab/potion-multilingual-128M | 128 M (segun nombre) | No disponible (estatico) | 0,594 | No disponible | Hugging Face |

Frente al profesor, este modelo es mas rapido (17.006-42.985 frente a 251 frases/s) y obtiene mejor MRR@10 en opus-100, aunque ligeramente peor accuracy en clasificacion de topicos SIB-200 (0,770 frente a 0,789). Frente a potion-multilingual-128M, es 16 veces mas pequeno y obtiene mejor MRR@10 en opus-100 (0,901 frente a 0,594).

## Limitaciones y advertencias

- Modelo de bolsa de tokens: ignora el orden de las palabras, por lo que "dog bites man" y "man bites dog" producen el mismo vector. No apto para tareas sensibles al orden o a la sintaxis.
- Uso previsto: recuperacion rapida, generacion de candidatos, clustering y caracteristicas de clasificacion; no para generacion de texto ni razonamiento.
- Sesgos: no se documentan sesgos conocidos; al derivar de multilingual-e5-small puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: no aplica directamente (no genera texto), pero la recuperacion puede devolver documentos irrelevantes en dominios fuera de indonesio e ingles.
- Idiomas: solo indonesio e ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- Benchmarks declarados por el autor y no verificados; los resultados de clasificacion dependen de una sonda de regresion logistica concreta.
- El modelo se entreno con pares de las mismas fuentes que los test (aunque con separacion por hash), por lo que la comparacion con baselines zero-shot no es completamente equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Indonesian-8M
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo comparable: https://huggingface.co/minishlab/potion-multilingual-128M
- Dataset opus-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
