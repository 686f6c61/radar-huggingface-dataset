# qaatin/qaatin-multilingual-mpnet

## Resumen

qaatin-multilingual-mpnet es una conversión a formato ONNX del modelo sentence-transformers/paraphrase-multilingual-mpnet-base-v2, un encoder de frases basado en arquitectura Transformer de tipo MPNet. Lo desarrolla el usuario qaatin como artefacto auxiliar del proyecto Qaatin, una herramienta de código abierto alojada en GitHub. El modelo resuelve la tarea de generar embeddings de frases multilingües (representaciones vectoriales densas) para búsqueda semántica, similitud textual y clustering.

La particularidad de esta conversión es que la tabla de embeddings de palabras se almacena por separado en un fichero `embeddings.npy`, de modo que el grafo ONNX (`model.onnx`) recibe directamente `inputs_embeds` (filas de esa tabla) junto con `attention_mask`, y devuelve un vector por cada word piece. El vector de frase se obtiene calculando la media de esos vectores. Este diseño permite cargar la tabla de embeddings desde disco bajo demanda, lo que reduce el peso del grafo y facilita despliegues con memoria limitada.

El modelo hereda del original una ventana de contexto de 128 tokens y un tamaño de 278 millones de parámetros, pero no se han publicado resultados de benchmarks ni detalles de entrenamiento en la información disponible. El repositorio ocupa 1,1 GB y no registra descargas ni interacciones en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MPNet (base), convertido a ONNX |
| Parametros totales | 278 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX sin especificar cuantizacion) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base es multilingue, 50+ idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) + tabla de embeddings en NumPy (`embeddings.npy`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MPNet (Masked and Permuted Pre-training for Language Understanding), un encoder Transformer que combina el enmascaramiento de tokens de BERT con la permutación de secuencias de XLNet. El modelo base, paraphrase-multilingual-mpnet-base-v2, fue entrenado por sentence-transformers mediante destilación y fine-tuning sobre pares de frases parafraseadas en múltiples idiomas, con el objetivo de producir embeddings de frase comparables mediante similitud coseno.

Esta conversión concreta no entrena pesos nuevos: reproduce los pesos del modelo original en un grafo ONNX que expone `inputs_embeds` y `attention_mask` como entradas, y devuelve un vector por word piece. La tabla de embeddings de palabras se guarda aparte en `embeddings.npy` para poder leerla desde disco según necesidad. El script de construcción es `tools/build_models.py`, del repositorio Qaatin. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generación de embeddings de frases multilingües: produce un vector denso por frase mediante la media de los vectores de word piece.
- Similitud semántica entre textos: adecuado para comparar pares de frases con similitud coseno.
- Búsqueda semántica y recuperación de información: los embeddings sirven como índice vectorial para motores de búsqueda.
- Clustering y clasificación de textos: los vectores pueden alimentar algoritmos de agrupamiento o clasificadores lineales.
- Detección de paráfrasis: el modelo base fue entrenado específicamente para identificar reformulaciones equivalentes.
- Soporte multilingüe: heredado del modelo base, que cubre más de 50 idiomas.
- Ejecución con ONNX Runtime: el grafo puede desplegarse en CPU o GPU mediante el runtime de ONNX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de manuales y recuperar los más relevantes para una consulta en varios idiomas, usando los embeddings como base de un índice vectorial (FAISS, Qdrant). El contexto de 128 tokens obliga a trocear los documentos en fragmentos cortos.
- Deduplicación de tickets de soporte: calcular embeddings de cada ticket y agrupar los que superen un umbral de similitud coseno para detectar incidencias repetidas en un helpdesk multilingüe.
- Moderación de contenido por similitud: comparar mensajes de usuario contra una lista de frases de referencia problemáticas y marcar los que superen un umbral, aprovechando la capacidad multilingüe del modelo base.
- Clasificación de reseñas de producto: generar embeddings de reseñas y entrenar un clasificador ligero (regresión logística o SVM) encima para categorizar sentimiento o temática sin necesidad de un LLM generativo.
- Enrutamiento de consultas en un chatbot: convertir la pregunta del usuario en un vector y asignarla a la intención más cercana de un catálogo predefinido, con latencia baja al ejecutarse en ONNX Runtime.
- Detección de paráfrasis en control de calidad de traducciones: comparar la traducción generada con una referencia para verificar equivalencia semántica en pares de idiomas.
- Sistemas de recomendación basados en contenido: representar descripciones de artículos como vectores y recomendar los más próximos al perfil del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 278 millones de parámetros; en FP32 ocupa aproximadamente 1,1 GB de pesos, y en FP16 alrededor de 550 MB. La tabla de embeddings en `embeddings.npy` se suma a ese peso y puede cargarse desde disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para FP32; una RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas para este encoder.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con integración en Python mediante `onnxruntime`; también puede servirse detrás de FastAPI o similar. No se ha validado su uso con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 128 tokens, la latencia por frase en CPU debería ser de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Formato |
|---|---|---|---|---|---|
| qaatin/qaatin-multilingual-mpnet | 278 M | 128 tokens | Encoder de embeddings | Apache 2.0 | ONNX + NumPy |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | 278 M | 128 tokens | Encoder de embeddings | Apache 2.0 | safetensors / PyTorch |
| sentence-transformers/all-MiniLM-L6-v2 | 22 M | 256 tokens | Encoder de embeddings | Apache 2.0 | safetensors / PyTorch |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | Encoder de embeddings | MIT | safetensors / PyTorch |

La comparativa se limita a parámetros, contexto, licencia y formato porque no hay benchmarks publicados para esta conversión. Frente al modelo original, la diferencia es el formato (ONNX con tabla de embeddings separada) y no los pesos. Frente a all-MiniLM-L6-v2, este modelo es más grande pero cubre más idiomas. Frente a multilingual-e5-base, este último ofrece el doble de contexto (512 frente a 128 tokens).

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento del modelo base, que no se detalla en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en textos cortos o dominios muy especializados.
- Limitación de contexto: 128 tokens por frase; los textos más largos deben trocearse antes de generar el embedding.
- Limitación de idioma: la model card no especifica los idiomas cubiertos; aunque el modelo base es multilingüe, no se garantiza el rendimiento en idiomas de baja representación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribución al modelo base.
- Caveat para producción: el repositorio no registra descargas ni validación por parte de la comunidad, y la model card no incluye métricas de calidad; conviene evaluar el modelo en el dominio concreto antes de desplegarlo.
- El diseño con `inputs_embeds` exige que el pipeline gestione la tokenización y la lectura de `embeddings.npy` de forma explícita; no es un reemplazo directo de la API de sentence-transformers.
- No es un modelo generativo: no puede usarse para completar texto, responder preguntas ni seguir instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qaatin/qaatin-multilingual-mpnet
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Repositorio del proyecto Qaatin: https://github.com/qaatin/qaatin
- Paper de MPNet: https://arxiv.org/abs/2004.09297
- Documentación de ONNX Runtime: https://onnxruntime.ai/
