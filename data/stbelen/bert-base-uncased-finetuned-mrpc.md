# stbelen/bert-base-uncased-finetuned-mrpc

## Resumen

`stbelen/bert-base-uncased-finetuned-mrpc` es un ajuste fino de BERT-base (version uncased) sobre la tarea de clasificacion de pares de frases MRPC (Microsoft Research Paraphrase Corpus), dentro del benchmark GLUE. Lo publica el usuario `stbelen` en Hugging Face y, por los metadatos disponibles, se trata de un experimento de ajuste fino estandar sobre el checkpoint `bert-base-uncased` original de Google.

El modelo resuelve una tarea concreta: determinar si dos frases son parafrasis entre si (clasificacion binaria). Su arquitectura es un transformer encoder de 12 capas con 109.483.778 parametros totales, lo que corresponde exactamente a la configuracion estandar de BERT-base (110M). El repositorio ocupa 0,4 GB y los pesos estan en formato safetensors.

La relevancia es limitada y de caracter practico: sirve como ejemplo reproducible de ajuste fino de BERT para clasificacion de pares de frases y como punto de partida para tareas de similitud semantica. La model card es la plantilla autogenerada de Hugging Face y no aporta informacion sobre datos de entrenamiento, hiperparametros ni resultados, por lo que la mayoria de especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo estandar de BERT-base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (el checkpoint base es principalmente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y 110M de parametros, con tokenizador WordPiece en minusculas. Sobre este checkpoint se anade una cabeza de clasificacion para la tarea MRPC, que recibe el par de frases concatenado con el token `[SEP]` y produce una prediccion binaria de parafrasis.

No hay informacion publicada sobre el procedimiento de ajuste fino: ni el numero de epocas, ni la tasa de aprendizaje, ni el tamano de batch, ni la composicion exacta del split de MRPC utilizado. La model card es la plantilla autogenerada de Hugging Face sin rellenar. Tampoco se documenta si se aplicaron tecnicas de regularizacion, early stopping o busqueda de hiperparametros.

## Capacidades

- Clasificacion binaria de pares de frases: determina si dos oraciones son parafrasis (etiqueta 1) o no (etiqueta 0).
- Codificacion contextual de texto en ingles con representaciones de 768 dimensiones por token.
- Extraccion de embeddings de frase (via pooling sobre la salida del encoder) para tareas de similitud semantica.
- Ajuste fino adicional sobre otras tareas de clasificacion de pares (NLI, STS, QA extractiva) partiendo de este checkpoint.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue: no disponible (el checkpoint base es principalmente ingles).

## Casos de uso

- Deteccion de duplicados en bases de datos documentales: el modelo compara pares de frases y marca aquellas con alta probabilidad de parafrasis, util para deduplicar tickets, articulos o registros en ingles.
- Clasificacion de similitud en motores de busqueda interna: reordenar resultados comparando la consulta del usuario con los titulos de documentos mediante la cabeza de clasificacion.
- Filtrado de pares de preguntas frecuentes: agrupar preguntas equivalentes en un FAQ en ingles antes de consolidar respuestas.
- Generacion de pares de entrenamiento para modelos de retrieval: usar el clasificador como juez debil para etiquetar pares positivos y negativos en la construccion de datasets de similitud.
- Baseline en experimentos academicos de NLP: referencia rapida para comparar contra otros ajustes finos de BERT en MRPC antes de invertir en modelos mayores.
- Verificacion de consistencia en pipelines de traduccion o parafraseo: comprobar que una reformulacion generada conserva el significado de la frase original en ingles.
- Preprocesado en sistemas de moderacion o deduplicacion de resenas: identificar resenas repetidas o casi identicas en plataformas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye la seccion de resultados y no hay metricas de exactitud, F1 ni perdida reportadas para el split de validacion de MRPC.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB (109M parametros x 4 bytes), mas overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,22 GB de pesos.
- VRAM estimada en int8: aproximadamente 0,11 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, T4, L4). Tambien funciona en CPU para cargas de baja concurrencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con pipeline `text-classification`, Text Embeddings Inference (el tag `text-embeddings-inference` esta presente), ONNX Runtime, y servidores compatibles con la API de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stbelen/bert-base-uncased-finetuned-mrpc | 109,5M | 512 | Clasificacion de pares (MRPC) | no disponible | Hugging Face |
| textattack/bert-base-uncased-MRPC | 109,5M | 512 | Clasificacion de pares (MRPC) | Apache 2.0 (heredada de BERT) | Hugging Face |
| google-bert/bert-base-uncased | 109,5M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | 22,7M | 512 | Re-ranking de pares | Apache 2.0 | Hugging Face |

La comparacion con `textattack/bert-base-uncased-MRPC` es la mas directa: mismo checkpoint base, mismo tamano y misma tarea, pero con licencia declarada y resultados de evaluacion publicados. `cross-encoder/ms-marco-MiniLM-L-6-v2` es una alternativa mas ligera y orientada a re-ranking en produccion.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no documenta datos de entrenamiento, hiperparametros ni evaluacion; no es posible verificar la calidad del ajuste fino.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial. Aunque BERT-base original es Apache 2.0, el ajuste fino publicado no especifica terminos.
- El checkpoint base es principalmente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de clasificaciones erroneas en pares ambiguos o con negaciones.
- La ventana de contexto esta limitada a 512 tokens; pares de frases mas largos se truncan.
- Sesgos heredados del corpus de preentrenamiento de BERT (principalmente texto web en ingles), incluyendo sesgos de genero, raza y dominio.
- Sin resultados de benchmark publicados, no se recomienda su uso en produccion sin una evaluacion previa sobre el dominio objetivo.
- El numero de descargas y likes es cero, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stbelen/bert-base-uncased-finetuned-mrpc
- Paper de BERT (referenciado en los tags, arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Checkpoint base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset MRPC (GLUE): https://huggingface.co/datasets/glue
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
