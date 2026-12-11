# ShaunDier/qaatin-multilingual-mpnet

## Resumen

qaatin-multilingual-mpnet es una conversión a ONNX del modelo sentence-transformers/paraphrase-multilingual-mpnet-base-v2, publicada por el usuario ShaunDier para el proyecto Qaatin. No se trata de un modelo entrenado desde cero, sino de una redistribución de los pesos originales de paraphrase-multilingual-mpnet-base-v2 con un cambio de empaquetado: la tabla de embeddings se almacena por separado en un fichero `embeddings.npy` y el grafo ONNX (`model.onnx`) acepta `inputs_embeds` (filas de esa tabla) junto con `attention_mask`, devolviendo un vector por subpalabra.

El modelo base es un encoder transformer de tipo MPNet, de la familia de sentence-transformers, diseñado para generar embeddings de frase y párrafo. La conversión mantiene la semántica del original: el vector de frase se obtiene promediando (mean pooling) los vectores por subpalabra que devuelve el grafo. El repositorio ocupa 1,1 GB y la licencia es Apache 2.0, heredada del modelo original.

La relevancia de esta ficha es limitada: el modelo no aporta mejoras de rendimiento ni de capacidades respecto al original, y su interés se reduce a quienes necesiten ejecutar el encoder con ONNX Runtime y una gestión externa de la tabla de embeddings. No hay pipeline declarado, ni idiomas declarados, ni descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo MPNet (modelo base: sentence-transformers/paraphrase-multilingual-mpnet-base-v2) |
| Parametros totales | no disponible (el modelo base es de tamano base; la cifra exacta no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) mas tabla de embeddings en NumPy (`embeddings.npy`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base paraphrase-multilingual-mpnet-base-v2: un encoder transformer de tipo MPNet entrenado con objetivos de similitud de frases en sentence-transformers. La conversión a ONNX no modifica los pesos ni el entrenamiento; únicamente cambia la interfaz de ejecución. El grafo `model.onnx` recibe `inputs_embeds`, que son filas de la tabla de embeddings almacenada aparte en `embeddings.npy`, y una `attention_mask`, y produce un vector por subpalabra. El vector de frase se calcula como la media de esos vectores (mean pooling).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los documenta y se remite al modelo original. La innovación técnica de esta publicación es puramente de empaquetado: separar la tabla de embeddings permite leerla desde disco bajo demanda, lo que puede reducir el consumo de memoria en despliegues con ONNX Runtime. El repositorio se generó con `tools/build_models.py`, según indica el autor.

## Capacidades

- Generación de embeddings de frase y párrafo mediante mean pooling de los vectores por subpalabra.
- Búsqueda semántica y similitud entre textos, al estilo de sentence-transformers.
- Ejecución con ONNX Runtime, con la tabla de embeddings leída desde disco.
- Capacidades multilingües heredadas del modelo base (la model card no declara una lista concreta de idiomas).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan modos especiales como thinking, visión o audio.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- Búsqueda semántica en producción con ONNX Runtime: el grafo acepta `inputs_embeds` y `attention_mask` y devuelve vectores por subpalabra, de modo que se puede indexar un corpus y recuperar documentos por similitud coseno sin depender de PyTorch.
- Deduplicación de textos multilingües: al heredar el comportamiento del modelo base, permite agrupar documentos o titulares con significado equivalente en distintos idiomas mediante umbrales de similitud.
- Clasificación de textos por vecino más cercano: los embeddings de frase sirven como entrada a clasificadores ligeros (k-NN, regresión logística) en pipelines donde el encoder se ejecuta en ONNX.
- Despliegue en entornos con memoria limitada: al almacenar la tabla de embeddings en `embeddings.npy` y leerla desde disco, se puede ajustar la huella de memoria del proceso frente a cargar todo el modelo en RAM.
- Sistemas de recomendación basados en contenido: comparar la representación vectorial de ítems y consultas de usuario para ordenar resultados por afinidad semántica.
- Moderación o filtrado por similitud: comparar mensajes entrantes con una lista de patrones de referencia mediante similitud de embeddings, con la ventaja de ejecutarse sobre ONNX Runtime en infraestructura sin GPU.
- Integración en aplicaciones de escritorio o edge: el formato ONNX y la separación de la tabla de embeddings facilitan empaquetar el encoder en aplicaciones que no incluyen PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,1 GB, pero no se documenta el reparto entre grafo ONNX y tabla de embeddings ni el consumo en inferencia.
- GPU recomendadas: no disponible. Al ser un encoder de tamaño base ejecutado con ONNX Runtime, es plausible su ejecución en CPU, pero no se aportan medidas.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: ONNX Runtime, que es el formato distribuido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qaatin-multilingual-mpnet | no disponible (base) | no disponible | Apache 2.0 | ONNX + NumPy | Conversión con tabla de embeddings externa |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | no disponible (base) | no disponible | Apache 2.0 | safetensors / PyTorch | Modelo original del que deriva |
| Otras conversiones ONNX de sentence-transformers | no disponible | no disponible | segun modelo | ONNX | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de resultados de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, código ni respuestas; solo embeddings.
- La model card no declara idiomas soportados ni longitud de contexto, por lo que estos datos deben verificarse contra el modelo base antes de usarlo en producción.
- Al derivar de paraphrase-multilingual-mpnet-base-v2, hereda los sesgos y las limitaciones del modelo original, que no se documentan en esta ficha.
- No hay información sobre calibración, alucinación o robustez frente a dominios específicos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos con los que se entrenó.
- La interfaz ONNX exige gestionar manualmente la tabla de embeddings y el mean pooling; un uso incorrecto de `inputs_embeds` o de la máscara produce vectores de frase erróneos.
- No se documentan versiones cuantizadas ni requisitos mínimos de ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShaunDier/qaatin-multilingual-mpnet
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Proyecto Qaatin: https://github.com/qaatin/qaatin
