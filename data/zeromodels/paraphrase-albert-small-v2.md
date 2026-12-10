# zeromodels/paraphrase-albert-small-v2

## Resumen

`zeromodels/paraphrase-albert-small-v2` es una conversion a Keras 3 puro del checkpoint original `sentence-transformers/paraphrase-albert-small-v2`, publicada por el proyecto ZeroModels. No se trata de un modelo entrenado desde cero ni de un fine-tuning nuevo: es una reimplementacion de los pesos y del pipeline de embeddings del modelo original dentro del ecosistema Keras 3, pensada para ejecutarse con la libreria ZeroModels. El modelo codifica texto en vectores densos de 768 dimensiones mediante un backbone ALBERT y pooling de media.

Su proposito es ofrecer una via de inferencia alternativa para generar embeddings de frases y parrafos con sentence similarity, sin depender del stack de PyTorch/Hugging Face Transformers. La relevancia es practica: permite integrar un modelo de embeddings pequeno y bien conocido (ALBERT small, aproximadamente 11,7 millones de parametros) en entornos donde Keras 3 es el framework nativo, manteniendo una paridad numerica casi exacta con el original (diferencia absoluta maxima de embeddings de 2,74e-06).

La ventana de entrada es corta, de 100 tokens, y el modelo no aplica normalizacion L2 a los embeddings, por lo que la funcion de scoring prevista es la similitud coseno. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (transformer encoder), backbone `albert` |
| Parametros totales | aproximadamente 11,7 millones (ALBERT small; no confirmado de forma explicita en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 100 tokens (longitud de truncado del tokenizer) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (el checkpoint original esta orientado a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.weights.h5` (Keras 3), mas `zm_config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder ALBERT de tipo small que produce embeddings de frase. El pipeline es el clasico de Sentence Transformers: se pasa el texto por el encoder, se aplica pooling de media sobre las representaciones de los tokens y se obtiene un vector de 768 dimensiones sin proyeccion densa adicional ni normalizacion L2. La similitud se calcula con coseno.

No hay entrenamiento nuevo en esta publicacion. La model card indica explicitamente que la conversion "preserva la receta de embeddings del modelo fuente; no introduce un nuevo entrenamiento". Los pesos provienen del checkpoint `sentence-transformers/paraphrase-albert-small-v2` en la revision fijada `9d490b476eb5291c7885bb6d4961318740493cf2`. La verificacion de paridad se realizo contra Sentence Transformers en esa revision: diferencia absoluta maxima de embeddings de 2,74181e-06, coseno minimo entre embeddings de 0,99999994 y diferencia absoluta maxima de scores de similitud de 2,38419e-07. La paridad se comprobo en el backend Torch de Keras; no se reclama paridad completa en TensorFlow ni en JAX.

## Capacidades

- Generacion de embeddings de frases y parrafos de 768 dimensiones.
- Calculo de similitud semantica entre textos mediante similitud coseno.
- Tareas de sentence similarity y paraphrase detection.
- Recuperacion semantica y busqueda por similitud (retrieval) sobre corpus pequenos o medianos.
- Agrupamiento (clustering) y deduplicacion de textos por cercania en el espacio de embeddings.
- Ejecucion en Keras 3 con backend Torch, TensorFlow o JAX (paridad verificada solo en Torch).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 100 tokens y recuperar los mas cercanos a una consulta mediante similitud coseno, aprovechando el bajo coste computacional de un encoder de 11,7 millones de parametros.
- Deduplicacion de registros: comparar embeddings de titulos o descripciones de productos para detectar entradas repetidas o casi identicas en una base de datos.
- Clasificacion de tickets de soporte: agrupar por similitud mensajes de usuarios y asignar categorias a partir de ejemplos etiquetados previamente embebidos.
- Deteccion de parafrasis en control de calidad de contenidos: comparar pares de frases y marcar aquellas con alta similitud coseno como posibles duplicados editoriales.
- Filtrado de candidatos en sistemas de recomendacion: generar embeddings de descripciones y calcular afinidad con el perfil del usuario antes de un ranking mas costoso.
- Integracion en pipelines de Keras 3: usar el modelo dentro de un flujo nativo de Keras, por ejemplo para preprocesar texto antes de una capa de clasificacion entrenada sobre los embeddings.
- Evaluacion de similitud en tareas de traduccion o resumen: comparar la salida generada con una referencia mediante similitud coseno de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de verificacion de paridad con el checkpoint original (diferencia absoluta maxima de embeddings de 2,74181e-06, coseno minimo de 0,99999994 y diferencia absoluta maxima de scores de 2,38419e-07), no resultados de tareas como STS, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con aproximadamente 11,7 millones de parametros en precision FP32 el modelo ocupa del orden de decenas de megabytes, y menos aun en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutarlo.
- Cabe en GPU consumer: si, con amplio margen, y tambien en CPU para cargas moderadas.
- Opciones de despliegue: libreria ZeroModels sobre Keras 3 con backend Torch, TensorFlow o JAX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera un coste por lote bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Embedding | Normalizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| zeromodels/paraphrase-albert-small-v2 | aprox. 11,7 M | 100 tokens | 768 | no (coseno) | Apache 2.0 | Keras H5 |
| sentence-transformers/paraphrase-albert-small-v2 | aprox. 11,7 M | 100 tokens | 768 | no (coseno) | Apache 2.0 | safetensors / PyTorch |
| zeromodels/all-MiniLM-L6-v2 | no disponible | no disponible | no disponible | si (mean + normalize) | Apache 2.0 | Keras H5 |
| zeromodels/all-mpnet-base-v2 | no disponible | no disponible | no disponible | si (mean + normalize) | Apache 2.0 | Keras H5 |

La diferencia principal frente al checkpoint original es el formato de pesos y el runtime (Keras 3 en lugar de PyTorch), con paridad numerica verificada. Frente a otras variantes de ZeroModels, cambia el backbone (ALBERT frente a BERT, MPNet o XLM-R) y la receta de pooling y normalizacion.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 100 tokens, insuficiente para parrafos largos o documentos completos sin troceado previo.
- Los embeddings no estan normalizados; si se normalizan manualmente con `normalize=True` se altera la receta original y pueden cambiar los scores de recuperacion.
- La paridad con el checkpoint original solo se verifico en el backend Torch de Keras; no se garantiza en TensorFlow ni en JAX.
- No hay informacion sobre sesgos del modelo en la model card; al derivar de un checkpoint entrenado principalmente en ingles, el rendimiento en castellano u otros idiomas puede ser limitado.
- Riesgo de alucinacion no aplica en sentido estricto porque el modelo no genera texto, pero si puede producir similitudes poco fiables en dominios muy alejados de los datos de entrenamiento originales.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del checkpoint original para condiciones adicionales.
- El repositorio ocupa 0,0 GB segun Hugging Face, lo que sugiere pesos de pequeno tamano; conviene verificar la integridad de los archivos antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zeromodels/paraphrase-albert-small-v2
- Checkpoint original: https://huggingface.co/sentence-transformers/paraphrase-albert-small-v2
- Revision original fijada: https://huggingface.co/sentence-transformers/paraphrase-albert-small-v2/tree/9d490b476eb5291c7885bb6d4961318740493cf2
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
