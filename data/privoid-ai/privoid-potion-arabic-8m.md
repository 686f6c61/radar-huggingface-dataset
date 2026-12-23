# Privoid-ai/Privoid-Potion-Arabic-8M

## Resumen

Privoid-Potion-Arabic-8M es un modelo de embeddings estaticos (model2vec) para arabe e ingles desarrollado por Privoid-ai. Se construye destilando el modelo denso `intfloat/multilingual-e5-small` en una tabla de embeddings de 32.000 tokens por 256 dimensiones, con un total de 8,19 millones de parametros. En inferencia no se ejecuta ningun transformer: cada texto se convierte en la media de los vectores de sus tokens, lo que reduce el coste computacional a una simple operacion de lookup y pooling.

El modelo ocupa 7,81 MB en formato int8 ONNX y 15,63 MB en fp16, y esta pensado para busqueda semantica, RAG y clasificacion en entornos con CPU o edge. Su relevancia actual radica en la combinacion de tamano minimo (apto para navegador via transformers.js y para despliegue en dispositivos) con un rendimiento en recuperacion arabe-ingles superior al de su propio profesor en el conjunto opus-100 segun los datos declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec); sin transformer en inferencia |
| Parametros totales | 8.192.000 (32.000 tokens x 256 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo bag-of-tokens, sin ventana de atencion) |
| Tipos de cuantizacion | int8 (ONNX) y fp16 |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), model2vec |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura model2vec: una matriz de embeddings de 32.000 filas por 256 columnas que se consulta token a token y se agrega mediante pooling (media). No hay capas de atencion ni calculo autoregresivo en tiempo de inferencia, por lo que la latencia es practicamente la de un lookup de memoria. El modelo base del que se destila es `intfloat/multilingual-e5-small`.

El autor indica que los conjuntos de prueba se separaron por hash antes del entrenamiento, que OPUS-100 usa su split oficial de test y que se eliminaron 1.398 pares de entrenamiento cuyo texto aparecia en cualquier conjunto de test o en SIB-200. Los modelos de referencia (el profesor y los baselines) se evaluan en modo zero-shot. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las fuentes citadas (opus-100 y Davlan/sib200).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Recuperacion bilingue arabe-ingles: una consulta en ingles puede recuperar documentos en arabe y viceversa.
- Clasificacion de texto mediante sondas (por ejemplo, regresion logistica sobre los embeddings).
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de ML.
- Integracion con sentence-transformers, LangChain, LlamaIndex, Chroma y Qdrant como modelo drop-in.
- Ejecucion en navegador via transformers.js y en entornos sin PyTorch via onnxruntime.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder de embeddings.

## Casos de uso

- Busqueda semantica bilingue en atencion al cliente: indexar FAQ en arabe y permitir consultas en ingles o arabe; el modelo alinea ambos idiomas en el mismo espacio vectorial con 256 dimensiones y un coste de 7,81 MB en int8.
- RAG en dispositivos edge: usar el modelo como recuperador en aplicaciones moviles o de escritorio sin GPU, ya que la inferencia es un lookup de embeddings y no requiere transformer.
- Generacion de candidatos en pipelines de recuperacion: por su velocidad (miles de frases por segundo en CPU), es adecuado como primera etapa de filtrado antes de un re-ranker mas costoso.
- Clasificacion de temas en corpus arabes: los embeddings sirven como caracteristicas para un clasificador ligero; el autor reporta 0,8137 de accuracy en SIB-200 con una sonda de regresion logistica.
- Deduplicacion y clustering de documentos multilingues: agrupar noticias o tickets en arabe e ingles por similitud coseno.
- Busqueda en navegador con transformers.js: integrar el modelo en una aplicacion web para busqueda local sin enviar datos a un servidor.
- Moderacion o enrutado de consultas: comparar la consulta del usuario con un conjunto de intenciones predefinidas en arabe e ingles para dirigirla al flujo adecuado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index y en la model card:

| Tarea | Potion-Arabic fp16 | Potion-Arabic int8 ONNX | intfloat/multilingual-e5-small | minishlab/potion-multilingual-128M |
|---|---:|---:|---:|---:|
| ar-en retrieval (opus-100), MRR@10 (n=1585) | 0,860 | 0,861 | 0,803 | 0,449 |
| SIB-200 arb_Arab -> eng_Latn retrieval, MRR@10 (n=204) | 1,000 | 1,000 | 1,000 | 0,909 |
| SIB-200 topic classification, accuracy (n=204) | 0,814 | 0,814 | 0,838 | 0,789 |

Rendimiento en CPU (frases por segundo, batch de frases de Wikipedia, segun el autor):

| Modelo | Tamano | Frases/s en CPU |
|---|---:|---:|
| Potion-Arabic int8 ONNX | 7,82 MB | 17.939 |
| Potion-Arabic fp16 (model2vec) | 15,63 MB | 46.388 |
| intfloat/multilingual-e5-small (profesor) | No disponible | 196 |

El autor indica que la similitud coseno media entre formatos es de 0,9995 (int8 frente a fp16 e int8 ONNX frente a fp16).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 7,81 MB (int8) o 15,63 MB (fp16) en memoria.
- GPU recomendadas: no aplica; disenado para CPU. Puede ejecutarse en cualquier GPU, pero no aporta ventaja frente a CPU.
- Cabe en cualquier dispositivo consumer, incluidos moviles y navegadores.
- Opciones de despliegue: model2vec (`StaticModel`), sentence-transformers, onnxruntime, transformers.js, y como backend de embeddings en LangChain, LlamaIndex, Chroma y Qdrant.
- Throughput declarado por el autor: 17.939 frases/s en int8 ONNX y 46.388 frases/s en fp16 sobre CPU (batch de frases de Wikipedia); el profesor multilingual-e5-small alcanza 196 frases/s en la misma maquina.
- Latencia: no se reporta latencia por peticion; el throughput anterior da una referencia del orden de decenas de microsegundos por frase en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR@10 opus-100 (ar-en) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Privoid-Potion-Arabic-8M | 8,19 M | No aplica (bag of tokens) | 0,861 (int8 ONNX) | Apache-2.0 | safetensors, ONNX |
| intfloat/multilingual-e5-small | No disponible en la informacion | No disponible | 0,803 | No disponible en la informacion | No disponible en la informacion |
| minishlab/potion-multilingual-128M | 128 M (segun nombre) | No aplica (bag of tokens) | 0,449 | No disponible en la informacion | No disponible en la informacion |

El modelo supera al profesor en recuperacion ar-en (0,861 frente a 0,803) y al potion multilingue de 128M (0,449), pero queda por debajo del profesor en clasificacion de temas SIB-200 (0,814 frente a 0,838). Frente a multilingual-e5-small, la ventaja principal es el tamano (7,81 MB frente a un transformer completo) y la velocidad en CPU (dos ordenes de magnitud segun los datos del autor).

## Limitaciones y advertencias

- Bag of tokens: se ignora el orden de las palabras, por lo que "dog bites man" y "man bites dog" producen el mismo vector. No es adecuado para tareas sensibles al orden o a la sintaxis.
- Solo arabe e ingles: otros idiomas caen a piezas de subpalabra y funcionan mal.
- No es un modelo generativo: no puede responder preguntas ni generar texto; solo produce embeddings.
- Riesgo de alucinacion no aplica a la generacion, pero la recuperacion puede devolver resultados incorrectos si los documentos no estan bien representados en el espacio de 256 dimensiones.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El modelo se entrena con pares de las mismas fuentes que los conjuntos de test (aunque con los pares solapados eliminados), por lo que la comparacion con baselines zero-shot no es estrictamente equivalente.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base `intfloat/multilingual-e5-small` si se redistribuye.
- El modelo fue publicado el 23 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Arabic-8M
- Perfil del autor: https://huggingface.co/Privoid-ai
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset opus-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Libreria model2vec: https://github.com/MinishLab/model2vec
- Modelo comparable potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
