# qaatin/qaatin-english-minilm

## Resumen

qaatin-english-minilm es una conversión a ONNX Runtime del modelo de embeddings de frases sentence-transformers/all-MiniLM-L6-v2, publicada por el usuario qaatin como parte del proyecto Qaatin. No se trata de un modelo entrenado desde cero ni de una variante con pesos modificados: la model card indica explícitamente que son "the same weights" del modelo original, reorganizados para su uso con ONNX Runtime. La modificación principal consiste en separar la tabla de embeddings en un fichero aparte (`embeddings.npy`) que se lee de disco bajo demanda, mientras que `model.onnx` acepta `inputs_embeds` (filas de esa tabla) y `attention_mask`, y devuelve un vector por subpalabra que después se promedia para obtener el vector de frase.

El modelo hereda por tanto las características del MiniLM original: una arquitectura transformer encoder de pequeño tamaño (6 capas, 384 dimensiones ocultas, aproximadamente 22,7 millones de parámetros) diseñada para generar embeddings de frases y párrafos, con una ventana de contexto de 256 tokens. Es relevante en el contexto del proyecto Qaatin como pieza de infraestructura para búsqueda semántica o recuperación en local, no como modelo generativo.

La ficha se elabora a partir de la información disponible en Hugging Face y la model card. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,1 GB y licencia Apache 2.0. No se han publicado datos de benchmarks propios ni detalles adicionales sobre el pipeline de conversión más allá de la mención a `tools/build_models.py`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM), exportado a ONNX; el modelo base es sentence-transformers/all-MiniLM-L6-v2 |
| Parámetros totales | Aproximadamente 22,7 millones (heredados del modelo base; no confirmado en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (heredada del modelo base; no confirmado explícitamente en la model card) |
| Tipos de cuantización | No disponible (el repositorio contiene un `model.onnx`; no se especifica si está cuantizado) |
| Idiomas soportados | No disponible en la información proporcionada (el nombre del modelo sugiere inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) más tabla de embeddings en `embeddings.npy` |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX Runtime del encoder MiniLM de sentence-transformers. La arquitectura subyacente es un transformer encoder de 6 capas con 384 dimensiones ocultas, 12 cabezas de atención y aproximadamente 22,7 millones de parámetros, entrenado originalmente por Microsoft y adaptado por sentence-transformers para producir embeddings de frases mediante destilación y ajuste con pares de frases. No se ha realizado ningún entrenamiento adicional en esta versión: la model card afirma que se conservan los mismos pesos.

La innovación técnica de esta conversión es la separación de la tabla de embeddings del grafo ONNX. En lugar de incluir la matriz de vocabulario dentro del modelo, se almacena en `embeddings.npy` y se pasa al modelo como `inputs_embeds`, lo que permite leer filas de la tabla desde disco según se necesiten. El modelo devuelve un vector por subpalabra y el vector de frase se obtiene promediando esos vectores. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens utilizados ni si hubo RLHF o DPO, más allá de lo que corresponde al modelo base.

## Capacidades

- Generación de embeddings de frases y párrafos para búsqueda semántica, similitud textual y recuperación de información.
- Codificación de texto en vectores densos de 384 dimensiones (dimensión heredada del modelo base).
- Ejecución mediante ONNX Runtime, lo que permite inferencia en CPU y en entornos sin dependencias de PyTorch.
- Carga diferida de la tabla de embeddings desde disco (`embeddings.npy`), útil para reducir el uso de memoria en el grafo ONNX.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Búsqueda semántica en local: el modelo puede indexar documentos y consultas como vectores de 384 dimensiones y calcular similitud coseno, con la ventaja de ejecutarse vía ONNX Runtime sin GPU dedicada.
- Recuperación aumentada (RAG) en aplicaciones de escritorio: al estar exportado a ONNX y con la tabla de embeddings separada, encaja en pipelines que necesitan un codificador ligero que no cargue todo el vocabulario en memoria.
- Deduplicación y agrupación de textos: los embeddings permiten detectar documentos o mensajes duplicados o similares mediante clustering y umbrales de distancia.
- Clasificación de texto por similitud: comparar la representación de un texto con representaciones de etiquetas predefinidas para asignar categorías sin entrenar un clasificador adicional.
- Filtrado de contenido en aplicaciones Qaatin: el proyecto Qaatin puede usar este modelo para tareas de recuperación o comparación semántica dentro de su infraestructura, según indica la model card.
- Despliegue en entornos con recursos limitados: al ser un modelo de 22,7 millones de parámetros y formato ONNX, puede ejecutarse en CPU en servicios de baja latencia y en dispositivos sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de aproximadamente 22,7 millones de parámetros, la huella es muy reducida y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente, aunque el modelo está pensado para ONNX Runtime y puede funcionar sin GPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,1 GB) y el número de parámetros.
- Opciones de despliegue: ONNX Runtime es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de embeddings de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qaatin-english-minilm | ~22,7 M (heredados) | 256 tokens (heredado) | Encoder de embeddings en ONNX | Apache 2.0 | Hugging Face (0 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Encoder de embeddings en PyTorch | Apache 2.0 | Hugging Face (modelo base) |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Encoder de embeddings en PyTorch | Apache 2.0 | Hugging Face |

La comparación se limita al modelo base y a variantes MiniLM de la misma familia, ya que no se dispone de datos de rendimiento propios de esta conversión. La diferencia práctica frente al modelo base es el formato ONNX y la separación de la tabla de embeddings, no la calidad de los vectores.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, código ni razonamiento; solo genera embeddings.
- La model card no documenta sesgos específicos; al heredar los pesos del modelo base, arrastra los sesgos de su dataset de entrenamiento original, no detallado en la información disponible.
- Riesgo de alucinación no aplica en sentido estricto al no generar texto, pero los embeddings pueden producir similitudes engañosas en dominios alejados de los datos de entrenamiento.
- Longitud de contexto limitada a 256 tokens (heredada del modelo base), lo que restringe su uso en documentos largos sin fragmentación previa.
- Idiomas soportados no disponibles; el nombre "english" sugiere uso principal en inglés, pero no se confirma en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial con atribución; se debe conservar el aviso de licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y no se documenta mantenimiento ni pruebas de producción; conviene validar la conversión ONNX antes de usarla en un sistema crítico.
- La dependencia de `embeddings.npy` añade un paso de carga desde disco que debe gestionarse correctamente en el pipeline de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qaatin/qaatin-english-minilm
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Proyecto Qaatin: https://github.com/qaatin/qaatin
