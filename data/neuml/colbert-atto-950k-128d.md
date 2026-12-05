# NeuML/colbert-atto-950k-128d

## Resumen

ColBERT Atto 950k 128d es un modelo de recuperación de información basado en interacción tardía (late interaction) de estilo ColBERT, desarrollado por NeuML. Se construye mediante fine-tuning del modelo base NeuML/atto-950k-128d con la librería PyLate de Lighton AI, y está diseñado para generar representaciones multi-vector por token que permiten un scoring MaxSim entre consulta y documento. Con apenas 947.008 parámetros totales, es una de las variantes más compactas de la familia Atto, una línea de modelos contextuales pensados para representación lingüística con eficiencia paramétrica extrema.

El modelo resuelve el problema de construir sistemas de búsqueda semántica y reranking con un coste computacional mínimo. Frente a los embeddings densos tradicionales de una sola vector por texto, el enfoque ColBERT preserva una representación por token (128 dimensiones por token en este caso), lo que mejora la precisión en la coincidencia fina entre términos de la consulta y del documento a cambio de un mayor coste de almacenamiento por documento. Su vocabulario es de 4K tokens y su longitud máxima de secuencia es de 399 tokens.

Es relevante ahora porque demuestra que es posible obtener resultados competitivos en BEIR con menos de un millón de parámetros. En la evaluación publicada, colbert-atto-950k-128d alcanza un promedio de 0,4816 en nDCG@10, prácticamente idéntico al de colbert-atto-4m-384d (0,4818) con un cuarto de los parámetros, y se acerca al modelo LateOn de 110M de parámetros (0,5463). Esto lo hace atractivo para despliegues en entornos con recursos muy limitados, dispositivos edge o pipelines de reranking de alto volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (AttoModel) con cabeza ColBERT de interacción tardía |
| Parametros totales | 947.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 399 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensiones de embedding | 128 por token |
| Vocabulario | 4K tokens |
| Librería | sentence-transformers (MultiVectorEncoder), PyLate, txtai 9.0+ |
| Modelo base | NeuML/atto-950k-128d |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder compacto (AttoModel) con una cabeza de proyección que produce un vector de 128 dimensiones por cada token de entrada. A diferencia de los bi-encoders densos, no se aplica pooling: se conservan todos los vectores de token de la consulta y del documento, y el scoring se realiza mediante MaxSim (suma sobre tokens de consulta del máximo producto escalar con los tokens del documento). La longitud máxima de secuencia es de 399 tokens y el vocabulario se limita a 4K tokens, lo que reduce drásticamente el tamaño de la matriz de embedding.

El fine-tuning se realizó con PyLate, la librería de Lighton AI para entrenamiento de modelos ColBERT. Los parámetros de entrenamiento publicados son: batch size de 32 por dispositivo, 1 época, learning rate de 0,003, warmup del 5% de los pasos, precisión fp16, evaluación por pasos y 20 workers de carga de datos. No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de destilación, minería de negativos duros o RLHF. El modelo base NeuML/atto-950k-128d pertenece a la familia Atto, descrita en el artículo "Introducing Atto" de NeuML, orientada a modelos contextuales de muy bajo número de parámetros.

## Capacidades

- Generación de embeddings multi-vector de estilo ColBERT para búsqueda semántica y recuperación de información.
- Scoring de similitud mediante interacción tardía (MaxSim) entre consulta y documento.
- Reranking de resultados de recuperación: la model card indica que los modelos de interacción tardía destacan como rerankers en pipelines.
- Extracción de características (feature-extraction) y similitud de frases (sentence-similarity).
- Integración nativa con txtai 9.0+ para construir bases de datos de embeddings y fuentes de conocimiento para RAG.
- Integración con Sentence Transformers v6.0.0+ mediante la clase MultiVectorEncoder.
- Soporte de despliegue en endpoints compatibles (tag endpoints_compatible).
- Capacidad multilingüe: no disponible; solo se declara inglés.
- Tool calling, agentes, visión o audio: no disponibles; el modelo es exclusivamente un encoder de recuperación.

## Casos de uso

- Búsqueda semántica en corpus pequeños o medianos: indexar documentos con embeddings multi-vector de 128 dimensiones por token y consultar mediante MaxSim; el reducido tamaño del modelo (947K parámetros) permite ejecutarlo en CPU con latencia muy baja.
- Reranking de pipelines de recuperación en dos etapas: usar un retriever denso o BM25 para la primera fase y aplicar colbert-atto-950k-128d como reranker de interacción tardía sobre el top-k, aprovechando su bajo coste para reordenar cientos de candidatos.
- RAG en entornos con recursos limitados: como fuente de conocimiento para generación aumentada, integrándolo con txtai para indexar la base documental y recuperar pasajes relevantes antes de la generación.
- Despliegue en dispositivos edge o contenedores ligeros: con menos de un millón de parámetros y pesos en safetensors de tamaño ínfimo, cabe en cualquier entorno sin GPU dedicada, lo que facilita la búsqueda semántica embebida en aplicaciones locales.
- Filtrado y deduplicación de documentos a gran escala: calcular similitud entre pares de textos para detectar duplicados o near-duplicates en pipelines de limpieza de datos, donde el throughput importa más que la precisión absoluta.
- Prototipado rápido de sistemas de búsqueda: al cargarse directamente con Sentence Transformers y txtai, permite validar arquitecturas de recuperación en minutos sin infraestructura de GPU.
- Evaluación comparativa de técnicas de recuperación: servir como baseline de bajo coste en experimentos de investigación sobre interacción tardía y eficiencia paramétrica.

## Benchmarks y rendimiento

Resultados de nDCG@10 en un subconjunto de BEIR, según la model card:

| Modelo | Parámetros | Dimensiones | Vocab | ArguAna | NFCorpus | SciFact | Promedio |
|---|---:|---:|---:|---:|---:|---:|---:|
| colbert-atto-840-8d | 840 | 8 | 250 | 0,2143 | 0,2585 | 0,4688 | 0,3139 |
| colbert-atto-9k-16d | 9K | 16 | 1K | 0,2459 | 0,2902 | 0,5604 | 0,3655 |
| colbert-atto-90k-32d | 90K | 32 | 4K | 0,3435 | 0,3263 | 0,6663 | 0,4454 |
| **colbert-atto-950k-128d** | **950K** | **128** | **4K** | **0,4149** | **0,3352** | **0,6946** | **0,4816** |
| colbert-atto-4m-384d | 4M | 384 | 30K | 0,4157 | 0,3349 | 0,6949 | 0,4818 |
| colbert-atto-14m-384d | 14M | 384 | 30K | 0,4248 | 0,3483 | 0,7057 | 0,4929 |
| colbert-atto-25m-384d | 25M | 384 | 30K | 0,4395 | 0,3461 | 0,7130 | 0,4995 |
| LateOn | 110M | 768 | 50K | 0,4979 | 0,3802 | 0,7609 | 0,5463 |

El modelo iguala prácticamente a colbert-atto-4m-384d (0,4816 frente a 0,4818) con una cuarta parte de los parámetros y un tercio de las dimensiones, y queda a 0,065 del modelo LateOn, 116 veces más grande.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; con 947K parámetros en fp16 el modelo ocupa del orden de 2 MB en memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problemas. Cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja o entornos sin acelerador.
- Opciones de despliegue: sentence-transformers (MultiVectorEncoder), PyLate, txtai 9.0+, y endpoints compatibles con Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput muy alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensiones | Contexto | Promedio BEIR (nDCG@10) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| colbert-atto-950k-128d | 947K | 128 | 399 | 0,4816 | Apache 2.0 | Hugging Face |
| colbert-atto-4m-384d | 4M | 384 | no disponible | 0,4818 | no disponible | Hugging Face |
| colbert-atto-25m-384d | 25M | 384 | no disponible | 0,4995 | no disponible | Hugging Face |
| LateOn | 110M | 768 | no disponible | 0,5463 | no disponible | Hugging Face |

La comparativa muestra que colbert-atto-950k-128d ofrece el mejor cociente rendimiento/parámetros de la familia: iguala a modelos 4 veces mayores y se queda a 0,018 del de 25M, con una huella de almacenamiento por token mucho menor (128 dimensiones frente a 384).

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Longitud de contexto limitada a 399 tokens, insuficiente para documentos largos sin fragmentación previa.
- Vocabulario reducido de 4K tokens, lo que puede penalizar vocabulario técnico, nombres propios o dominios especializados.
- Al ser un modelo de recuperación, no genera texto: no debe usarse para generación, razonamiento ni tareas de QA directa.
- Los embeddings multi-vector por token incrementan el coste de almacenamiento del índice respecto a embeddings densos de un solo vector, especialmente en corpus grandes.
- Riesgo de sesgos derivado de los datos de entrenamiento no documentados en la información disponible.
- No se han publicado detalles sobre la composición del dataset de entrenamiento, lo que dificulta evaluar la cobertura de dominios.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base NeuML/atto-950k-128d y de los datos de entrenamiento.
- El modelo tiene muy pocas descargas y likes, por lo que carece de validación comunitaria amplia; los resultados de benchmarks son los publicados por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuML/colbert-atto-950k-128d
- Modelo base: https://huggingface.co/NeuML/atto-950k-128d
- Artículo "Introducing Atto": https://huggingface.co/blog/neuml/introducing-atto
- Repositorio PyLate: https://github.com/lightonai/pylate
- Repositorio txtai: https://github.com/neuml/txtai
- Script de benchmarks de txtai: https://github.com/neuml/txtai/blob/master/examples/benchmarks.py
- Documentación de Sentence Transformers: https://www.sbert.net/
- Variante colbert-atto-4m-384d: https://huggingface.co/neuml/colbert-atto-4m-384d
- Variante colbert-atto-25m-384d: https://huggingface.co/neuml/colbert-atto-25m-384d
- Modelo LateOn: https://huggingface.co/lightonai/lateon
