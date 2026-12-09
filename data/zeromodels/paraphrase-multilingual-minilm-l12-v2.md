# zeromodels/paraphrase-multilingual-MiniLM-L12-v2

## Resumen

`zeromodels/paraphrase-multilingual-MiniLM-L12-v2` es una conversion pura a Keras 3 del checkpoint `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, publicada por el proyecto ZeroModels (IMvision12). No se trata de un modelo entrenado de nuevo, sino de una reimplementacion de los pesos originales en el ecosistema Keras 3 para poder ejecutar sentence embeddings sin depender de PyTorch ni de la libreria `sentence-transformers`. El modelo transforma texto en vectores densos de 384 dimensiones mediante un backbone BERT con pooling de media.

El modelo resuelve tareas de similitud semantica y recuperacion de informacion multilingue: dado un par de frases, produce embeddings comparables mediante similitud coseno. Es relevante para equipos que ya trabajan con Keras 3 (backend Torch, TensorFlow o JAX) y quieren integrar embeddings de frases en pipelines existentes sin anadir una dependencia adicional de PyTorch. La ventana de entrada esta limitada a 128 tokens, lo que lo hace adecuado para frases y parrafos cortos, no para documentos largos.

La verificacion de paridad reportada por el autor frente al checkpoint original es muy alta: diferencia absoluta maxima de embeddings de `2.38419e-07` y coseno minimo de `0.99999994`, lo que indica una conversion fiel de los pesos. El repositorio ocupa 0.5 GB e incluye `model.weights.h5`, `zm_config.json` y `tokenizer.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), backbone `bert` |
| Parametros totales | no disponible (el checkpoint base MiniLM-L12-v2 ronda los 118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en `model.weights.h5`, sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | multilingue (el checkpoint original cubre 50+ idiomas; la lista exacta no se detalla en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras HDF5 (`model.weights.h5`) + `zm_config.json` + `tokenizer.json` |
| Dimension del embedding | 384 |
| Pooling | media (mean) |
| Normalizacion L2 | no (los embeddings no vienen normalizados) |
| Funcion de scoring | similitud coseno |
| Proyeccion densa | ninguna |
| Libreria | `zeromodels` (Keras 3) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estandar con pooling de media sobre las representaciones de los tokens, sin capa densa de proyeccion adicional. El resultado es un vector de 384 dimensiones por texto. El modelo no introduce entrenamiento nuevo: es una conversion de pesos del checkpoint `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` en la revision `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`, preservando la receta de embedding original (pooling, ausencia de normalizacion y scoring por coseno).

La innovacion tecnica del repositorio no esta en el modelo en si, sino en la portabilidad: permite cargar los pesos en Keras 3 con backend Torch, TensorFlow o JAX mediante `ZMSentenceTransformer.from_weights`. La paridad de embeddings se verifico exclusivamente sobre el backend Torch; el autor no reclama paridad completa con TensorFlow ni JAX. Los detalles de entrenamiento del checkpoint original (composicion del dataset, uso de conocimiento destilado, tecnicas de contrastive learning) no se reproducen en la model card de esta conversion y deben consultarse en la tarjeta del modelo fuente.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos (hasta 128 tokens) en 384 dimensiones.
- Similitud semantica entre pares de textos mediante coseno.
- Recuperacion de informacion y busqueda semantica (dense retrieval) sobre corpus multilingues.
- Clustering y deduplicacion de textos por cercania en el espacio de embeddings.
- Deteccion de parafrasis y near-duplicates.
- Soporte multilingue heredado del checkpoint original (el modelo fuente se entrena para 50+ idiomas; la lista exacta no se detalla en la informacion disponible).
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking: es exclusivamente un encoder de embeddings.
- No genera texto: no es un modelo causal ni instruct.

## Casos de uso

- Busqueda semantica multilingue: indexar documentos en varios idiomas y recuperar los mas cercanos a una consulta mediante similitud coseno sobre los embeddings de 384 dimensiones. Adecuado por su naturaleza multilingue y su bajo coste de inferencia.
- Deduplicacion de registros: comparar embeddings de titulos o descripciones para detectar duplicados en bases de datos, con umbral de coseno ajustable. La ventana de 128 tokens encaja con campos cortos.
- Clasificacion zero-shot por prototipos: calcular el embedding de cada clase y asignar la etiqueta del prototipo mas cercano a cada texto. Util para taxonomias pequenas sin entrenamiento adicional.
- RAG ligero en produccion: usar el modelo como retriever en pipelines de generacion aumentada, combinado con un LLM generativo. La integracion en Keras 3 permite desplegarlo en el mismo runtime que el resto del stack.
- Moderacion y filtrado de contenido: comparar mensajes entrantes contra una lista de patrones problematicos y marcar los que superen un umbral de similitud.
- Matching de candidatos y ofertas: en plataformas de empleo, comparar descripciones de puestos con CVs cortos y ordenar por afinidad semantica.
- Agrupacion de tickets de soporte: agrupar incidencias por similitud para enrutarlas al equipo adecuado o detectar incidencias recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de paridad con el checkpoint original:

| Metrica de paridad | Valor |
|---|---|
| Diferencia absoluta maxima de embeddings | 2.38419e-07 |
| Coseno minimo entre embeddings | 0.99999994 |
| Diferencia absoluta maxima de score de similitud | 2.38419e-07 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo completo (repo de 0.5 GB); en fp16 aproximadamente 250-300 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU es viable para lotes pequenos.
- Cabe en cualquier GPU consumer y en CPU; el cuello de botella sera el throughput del tokenizador y del backend Keras elegido.
- Opciones de despliegue: `zeromodels` con Keras 3 (backend Torch, TensorFlow o JAX). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| zeromodels/paraphrase-multilingual-MiniLM-L12-v2 | no disponible | 128 tokens | 384 | Apache 2.0 | Conversion Keras 3; paridad verificada con el original |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | no disponible | 128 tokens | 384 | Apache 2.0 | Checkpoint original en PyTorch; referencia de calidad |
| zeromodels/paraphrase-multilingual-mpnet-base-v2 | no disponible | no disponible | no disponible | Apache 2.0 | Variante MPNet multilingue del mismo proyecto; mayor coste, mayor calidad esperada |
| zeromodels/all-MiniLM-L6-v2 | no disponible | no disponible | no disponible | Apache 2.0 | Version monolingue en ingles, mas ligera (6 capas) |

## Limitaciones y advertencias

- Ventana de 128 tokens: los textos mas largos se truncan, lo que degrada la calidad en documentos extensos.
- Embeddings no normalizados: si se usan productos escalares en lugar de coseno, los scores pueden no ser comparables; el autor recomienda `normalize=True` solo si se asume el cambio en la receta original.
- Paridad verificada solo en backend Torch; no se garantiza equivalencia numerica en TensorFlow ni JAX.
- Es un encoder de similitud, no un modelo generativo: no responde preguntas ni mantiene conversaciones.
- Riesgo de sesgos heredados del corpus de entrenamiento original (no documentado en esta conversion); conviene auditar en dominios sensibles.
- La lista exacta de idiomas soportados no se detalla en la informacion disponible; el modelo fuente declara cobertura multilingue amplia, pero la calidad varia por idioma.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del checkpoint original para condiciones adicionales.
- Repositorio con muy pocas descargas (28) y 0 likes en el momento de la consulta: no hay validacion comunitaria extensa de esta conversion concreta.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/zeromodels/paraphrase-multilingual-MiniLM-L12-v2
- Checkpoint original: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Revision fijada del checkpoint original: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/e8f8c211226b894fcb81acc59f3b34ba3efd5f42
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
