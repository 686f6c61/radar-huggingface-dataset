# Privoid-ai/Privoid-Potion-Urdu-8M

## Resumen

Privoid-Potion-Urdu-8M es un modelo de embeddings estáticos desarrollado por Privoid-ai, destilado a partir del modelo maestro `intfloat/multilingual-e5-small` mediante la técnica model2vec. Convierte texto en vectores de 256 dimensiones usando una tabla de 32.000 tokens, sin ejecutar ninguna pasada de transformer en inferencia, lo que permite codificar frases en CPU a velocidades muy superiores a las de un modelo neuronal convencional.

El modelo está orientado a búsqueda semántica y recuperación de información (RAG) en entornos bilingües urdu-inglés, un par de idiomas poco cubierto por los modelos de embeddings habituales. Su tamaño reducido (7,81 MB en int8 y 15,63 MB en fp16) lo hace apto para despliegue en dispositivos con recursos limitados, navegador (transformers.js) o entornos edge.

Es relevante porque demuestra que es posible obtener calidad de recuperación cercana a la del modelo maestro (MRR@10 de 0,882 frente a 0,832 en opus-100 ur-en) con una fracción mínima del coste computacional, a cambio de renunciar al orden de las palabras y a la comprensión contextual profunda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, sin transformer en inferencia) |
| Parametros totales | 8.192.000 (vocabulario de 32.000 tokens x 256 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (bolsa de tokens sin atencion) |
| Tipos de cuantizacion | fp16 (model2vec), int8 (ONNX) |
| Idiomas soportados | Ingles y urdu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, tokenizer.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura model2vec: una tabla estatica de embeddings de 32.000 entradas por 256 dimensiones que se consulta token a token y se agrega (tipicamente mediante pooling) para producir el vector de la frase. No hay capas de atencion ni ningun calculo de transformer durante la inferencia, por lo que la codificacion es esencialmente una operacion de lookup y suma.

El entrenamiento parte del modelo maestro `intfloat/multilingual-e5-small`, del que se destila la representacion en una tabla estatica compacta. Los datos de entrenamiento proceden de pares de traduccion urdu-ingles de fuentes como OPUS-100 y SIB-200, con un protocolo de limpieza estricto: los pares de test se separaron por hash antes del entrenamiento y se eliminaron 5.041 pares cuyos textos aparecian en cualquier conjunto de test o en SIB-200. Los modelos base y de referencia se evaluaron en modo zero-shot, mientras que este modelo vio otros pares de las mismas fuentes.

La innovacion principal es la ausencia de coste de transformer en inferencia: el autor reporta 21.505 frases por segundo en fp16 y 11.483 en int8 ONNX sobre CPU, frente a 159 frases por segundo del maestro `multilingual-e5-small`. La consistencia entre formatos es alta: el coseno medio frente a fp16 es de 0,9994 para int8 y 0,9995 para int8 ONNX.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion.
- Busqueda semantica bilingue urdu-ingles: una consulta en ingles puede recuperar documentos en urdu y viceversa.
- Recuperacion de informacion (RAG): generacion de candidatos y recuperacion densa en pipelines de LangChain, LlamaIndex, Chroma o Qdrant.
- Clasificacion de texto mediante sondas lineales (regresion logistica sobre los embeddings).
- Agrupamiento (clustering) y deduplicacion de textos.
- Extraccion de caracteristicas para modelos downstream.
- Ejecucion en navegador mediante transformers.js y en entornos edge con ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente de representacion.

## Casos de uso

- Busqueda semantica en soporte al cliente bilingue: un usuario escribe en ingles o urdu y el modelo recupera la respuesta o articulo de ayuda mas relevante en el otro idioma, gracias a su capacidad de alinear consultas urdu-ingles con MRR@10 de 0,882 en opus-100.
- RAG sobre documentacion en urdu: indexar manuales, faqs o articulos legales en urdu y recuperar fragmentos relevantes para consultas en ingles o urdu, integrándose como retriever en LangChain o LlamaIndex.
- Clasificacion de tickets o mensajes: usar los embeddings como entrada de una regresion logistica para clasificar temas (el autor reporta 0,7255 de accuracy en SIB-200 topic classification).
- Deduplicacion de contenido en corpus bilingues: calcular similitud coseno entre documentos para detectar duplicados o casi-duplicados en procesos de limpieza de datos.
- Busqueda en dispositivos edge o navegador: desplegar el modelo int8 (7,81 MB) en un navegador con transformers.js para busqueda semantica local sin servidor, aprovechando la velocidad de 11.483 frases por segundo en CPU.
- Generacion de candidatos en pipelines de recuperacion de dos etapas: usar el modelo como primera fase rapida para filtrar miles de documentos y pasar solo los mejores a un reranker mas pesado.
- Agrupamiento de consultas o feedback de usuarios en urdu e ingles para analisis de producto o moderacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Tarea | Potion-Urdu fp16 | Potion-Urdu int8 ONNX | intfloat/multilingual-e5-small | minishlab/potion-multilingual-128M |
|---|---:|---:|---:|---:|
| ur-en retrieval (opus-100), MRR@10 (n=1488) | 0,883 | 0,882 | 0,832 | 0,271 |
| SIB-200 urd_Arab -> eng_Latn retrieval, MRR@10 (n=204) | 0,990 | 0,990 | 0,995 | 0,923 |
| SIB-200 topic classification, accuracy (n=204) | 0,730 | 0,725 | 0,819 | 0,721 |

Rendimiento en CPU (frases por segundo, batch de frases de Wikipedia):

| Modelo | Tamano | Frases/s en CPU |
|---|---:|---:|
| Potion-Urdu int8 ONNX | 7,82 MB | 11.483 |
| Potion-Urdu fp16 (model2vec) | 15,63 MB | 21.505 |
| intfloat/multilingual-e5-small (maestro) | no disponible | 159 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cabe en memoria RAM con menos de 20 MB (7,82 MB en int8, 15,63 MB en fp16).
- GPU recomendadas: ninguna en particular; se ejecuta en CPU. Cualquier GPU consumer (RTX 4090, etc.) puede acelerar el proceso pero no es necesaria.
- Cabe en cualquier GPU consumer y en dispositivos muy limitados (Raspberry Pi, moviles, navegador).
- Opciones de despliegue: model2vec (`StaticModel.from_pretrained`), sentence-transformers, ONNX Runtime (sin PyTorch), transformers.js.
- Latencia y throughput: 11.483 frases/s en int8 ONNX y 21.505 frases/s en fp16 sobre CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR@10 opus-100 ur-en | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Privoid-Potion-Urdu-8M | 8,19M | bolsa de tokens | 0,882 | Apache-2.0 | Hugging Face |
| intfloat/multilingual-e5-small | no disponible | no disponible | 0,832 | MIT (segun el modelo base) | Hugging Face |
| minishlab/potion-multilingual-128M | 128M | bolsa de tokens | 0,271 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de bolsa de tokens: ignora el orden de las palabras, por lo que "dog bites man" y "man bites dog" producen el mismo vector. Adecuado para recuperacion rapida, generacion de candidatos, clustering y clasificacion, no para tareas que dependan del orden o de la sintaxis.
- Disenado para urdu e ingles; otros idiomas caen a subpalabras y funcionan mal.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la recuperacion puede devolver documentos poco relevantes si el vocabulario o el dominio quedan fuera de la distribucion de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por terceros.
- El modelo fue entrenado con pares de las mismas fuentes que los conjuntos de test (aunque con separacion por hash y eliminacion de solapamientos), por lo que la comparacion con baselines zero-shot no es completamente equivalente.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base `intfloat/multilingual-e5-small`.
- No soporta generacion de texto, tool calling ni razonamiento; debe combinarse con un LLM para tareas de RAG completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Urdu-8M
- Perfil del autor: https://huggingface.co/Privoid-ai
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo comparable: https://huggingface.co/minishlab/potion-multilingual-128M
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Dataset OPUS-100: no disponible como enlace directo en la informacion proporcionada
