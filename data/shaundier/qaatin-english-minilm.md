# ShaunDier/qaatin-english-minilm

## Resumen

qaatin-english-minilm es una conversión a ONNX del modelo de embeddings de frases sentence-transformers/all-MiniLM-L6-v2, publicada por el usuario ShaunDier para su uso dentro del proyecto Qaatin. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de los mismos pesos del MiniLM original con un cambio de empaquetado: la tabla de embeddings queda almacenada por separado en un fichero `embeddings.npy` y el grafo `model.onnx` recibe directamente `inputs_embeds` junto con `attention_mask`, devolviendo un vector por cada word piece cuya media constituye el vector de la frase.

El modelo hereda por tanto las características del MiniLM-L6-v2 original: un transformer encoder de 6 capas y aproximadamente 22,7 millones de parámetros, con una longitud máxima de secuencia de 256 tokens y una dimensión de embedding de 384. Está pensado para generar representaciones densas de frases en inglés, útil en tareas de búsqueda semántica, similitud y clustering de textos.

Su relevancia es limitada y muy específica: el repositorio tiene 0 descargas y 0 likes, un tamaño de 0,1 GB, y no aporta mejoras de rendimiento ni de calidad respecto al modelo base. Resulta interesante únicamente para quienes necesiten la variante con tabla de embeddings externa que exige el proyecto Qaatin, o para estudiar una conversión ONNX con separación de pesos. La licencia es Apache 2.0, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, 6 capas), exportado a ONNX |
| Parametros totales | aproximadamente 22,7 millones (heredados de all-MiniLM-L6-v2; no confirmado en la model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (límite del modelo base; no indicado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (según el nombre del repositorio y el modelo base; no declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) más tabla de embeddings en `embeddings.npy` |

## Arquitectura y entrenamiento

La arquitectura es la del MiniLM-L6-v2 de sentence-transformers: un transformer encoder de 6 capas con atención multi-cabeza, dimensión oculta de 384 y alrededor de 22,7 millones de parámetros, entrenado originalmente con destilación de conocimiento a partir de modelos mayores y afinado para producir embeddings de frases mediante objetivos de similitud. La model card no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos pertenecen al modelo base y no se reproducen aquí.

La innovación de esta publicación es puramente de empaquetado. El grafo ONNX no incluye la capa de embedding como operación interna: recibe `inputs_embeds`, es decir, las filas de la tabla de embeddings correspondientes a los tokens de entrada, junto con `attention_mask`. La tabla completa se guarda aparte en `embeddings.npy` y puede leerse de disco bajo demanda, lo que reduce la memoria residente del grafo y permite gestionar el vocabulario de forma independiente. La salida es un vector por word piece y el vector de frase se obtiene calculando su media. El artefacto se genera con el script `tools/build_models.py` del proyecto Qaatin.

## Capacidades

- Generación de embeddings de frases en inglés, con vectores de dimensión 384.
- Similitud semántica entre pares de textos mediante producto escalar o coseno de los vectores medios.
- Búsqueda semántica y recuperación densa sobre colecciones de documentos.
- Clustering y agrupación de textos por proximidad en el espacio de embeddings.
- Deduplicación y detección de near-duplicates en corpus textuales.
- Inferencia con ONNX Runtime, lo que facilita el despliegue en CPU y en entornos sin PyTorch.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es exclusivamente un modelo de representación.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar los fragmentos con este modelo y recuperar los más próximos a la consulta del usuario mediante similitud coseno; el límite de 256 tokens obliga a trocear los documentos en pasajes cortos.
- Deduplicación de un corpus de tickets o incidencias: calcular el embedding de cada texto y agrupar los que superen un umbral de similitud para fusionar registros repetidos.
- Clasificación de textos por proximidad a prototipos: construir un vector medio por categoría y asignar cada nuevo texto a la clase más cercana, sin necesidad de entrenar un clasificador adicional.
- Filtrado previo en un pipeline RAG: usar el modelo como recuperador ligero en CPU antes de pasar los candidatos a un reranker o a un modelo generativo de mayor tamaño.
- Moderación y agrupación de comentarios: agrupar mensajes similares para revisión manual y detectar campañas de spam con texto casi idéntico.
- Despliegue en entornos con recursos limitados: al ejecutarse con ONNX Runtime y mantener la tabla de embeddings fuera del grafo, encaja en servicios en contenedor sin GPU y con presupuesto de memoria ajustado.
- Evaluación de similitud entre pares de frases en inglés en tareas internas de control de calidad de traducciones o resúmenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas propias ni comparaciones con el modelo base, y al tratarse de una conversión de pesos sin reentrenamiento los resultados deberían coincidir con los de sentence-transformers/all-MiniLM-L6-v2, pero no se aportan cifras que lo confirmen.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,1 GB; la inferencia cabe holgadamente en menos de 1 GB de memoria, incluso en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU para lotes pequeños.
- Cabe en cualquier GPU consumer y en Raspberry Pi o instancias cloud de gama baja, siempre que se disponga de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, C# o Java), con integración en el proyecto Qaatin mediante `tools/build_models.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qaatin-english-minilm | ~22,7 M | 256 tokens | ONNX + embeddings.npy | Apache 2.0 | Hugging Face (0 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | safetensors, PyTorch | Apache 2.0 | Hugging Face, ampliamente usado |
| sentence-transformers/all-MiniLM-L12-v2 | ~33 M | 256 tokens | safetensors, PyTorch | Apache 2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 tokens | safetensors, PyTorch, ONNX | MIT | Hugging Face |

La comparación se limita a parámetros, contexto, formato y licencia porque no hay datos de rendimiento publicados para esta conversión. Frente al MiniLM-L6-v2 original, la única diferencia es el empaquetado ONNX con tabla de embeddings externa; frente a bge-small-en-v1.5, este último ofrece el doble de contexto y una licencia MIT más permisiva, a costa de un tamaño algo mayor.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: no corrige ni mejora los sesgos del MiniLM-L6-v2 original, que pueden reflejar sesgos de género, raza o nacionalidad presentes en los datos de entrenamiento del modelo base.
- Los embeddings no generan texto, por lo que no hay riesgo de alucinación en el sentido habitual, pero sí de recuperar pasajes irrelevantes si los umbrales de similitud no se calibran.
- Límite de 256 tokens: los textos más largos deben trocearse, y el vector medio pierde información sobre la estructura interna de la frase.
- El modelo está orientado al inglés; no se declara soporte multilingüe y su uso con textos en castellano degradará la calidad de los embeddings.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribución al modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado en noviembre de 2026; no hay evidencia de mantenimiento ni de validación por terceros, por lo que no es recomendable para producción sin verificar la equivalencia numérica con el modelo base.
- La API de inferencia es no estándar: exige pasar `inputs_embeds` y `attention_mask` en lugar de `input_ids`, lo que rompe la compatibilidad con pipelines de sentence-transformers y requiere adaptar el código cliente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShaunDier/qaatin-english-minilm
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Proyecto Qaatin: https://github.com/qaatin/qaatin
