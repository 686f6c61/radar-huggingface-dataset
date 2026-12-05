# NeuML/atto-2m-8192d-embeddings

## Resumen

Atto 2M 8192D Embeddings es un modelo de embeddings de frases desarrollado por NeuML, pensado para representar texto en vectores densos de 8192 dimensiones con un coste computacional minimo. Forma parte de la familia Atto, un conjunto de modelos contextuales compactos disenados para el aprendizaje de representaciones linguisticas con eficiencia de parametros. El modelo cuenta con 2.119.296 parametros totales y un vocabulario de 4K tokens, lo que lo situa en el extremo mas ligero de la familia.

El modelo se ha afinado con sentence-transformers a partir del modelo base NeuML/atto-2m-8192d y esta orientado a tareas de similitud semantica y extraccion de caracteristicas. Su proposito principal es servir como motor de embeddings para busqueda semantica y como fuente de recuperacion en pipelines de generacion aumentada por recuperacion (RAG), especialmente cuando el presupuesto de computo o el almacenamiento de vectores son restrictivos.

La relevancia de este modelo radica en su relacion entre dimension y coste: ofrece representaciones de 8192 dimensiones con solo 2M de parametros, lo que permite indexar grandes volumenes de documentos en entornos con recursos limitados. La licencia Apache 2.0 facilita su adopcion tanto en proyectos de investigacion como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AttoModel (transformer contextual compacto) con capa de pooling max |
| Parametros totales | 2.119.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensiones del embedding | 8192 |
| Vocabulario | 4K tokens |
| Pooling | max pooling, include_prompt=True |
| Modelo base | NeuML/atto-2m-8192d |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura SentenceTransformer compuesta por dos modulos: un transformer de extraccion de caracteristicas (AttoModel) que produce el last_hidden_state, y una capa de pooling de tipo max que proyecta la salida a un vector de 8192 dimensiones. La configuracion incluye prompts especificos para consulta (`query: `) y documento (`document: `), lo que indica un entrenamiento orientado a recuperacion asimetrica.

El afinado se realizo con sentence-transformers durante 25 epocas, con un batch size de 128 por dispositivo, learning rate de 0.003, warmup de 1000 pasos, weight decay de 0.01 y entrenamiento en fp16. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La familia Atto se describe como orientada a eficiencia de parametros, con vocabularios reducidos (4K frente a los 30K de variantes mayores) como estrategia para minimizar el tamano del modelo.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y busqueda.
- Extraccion de caracteristicas de texto (feature-extraction) para representaciones vectoriales.
- Recuperacion de documentos en pipelines de RAG.
- Busqueda semantica en bases de datos de embeddings (integracion con txtai).
- Soporte de prompts diferenciados para consulta y documento.
- Capacidades multilingues limitadas al ingles.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Busqueda semantica en grandes volumenes de documentos: con 8192 dimensiones y solo 2M de parametros, el modelo permite indexar corpus extensos en txtai manteniendo un coste de almacenamiento de vectores manejable, aunque superior al de embeddings de menor dimension.
- Recuperacion aumentada por generacion (RAG) en entornos con recursos limitados: el modelo puede actuar como recuperador en pipelines RAG donde no es viable desplegar un encoder de 100M+ parametros, manteniendo una calidad aceptable en BEIR.
- Clasificacion y agrupamiento de textos: los embeddings de 8192 dimensiones permiten separar topicos con mayor granularidad que representaciones de 384 o 768 dimensiones, util para clustering de tickets o documentos.
- Deduplicacion semantica de contenidos: la alta dimensionalidad ayuda a distinguir documentos similares pero no identicos en tareas de limpieza de corpus.
- Sistemas de recomendacion basados en contenido: representar articulos o productos como vectores de 8192 dimensiones para calcular similitud entre elementos.
- Prototipado rapido en entornos de CPU: el reducido numero de parametros permite ejecutar inferencia en CPU con latencia baja, adecuado para demos y pruebas de concepto.
- Filtrado previo en pipelines de recuperacion de dos etapas: usar el modelo como primera etapa barata antes de un re-ranker mas costoso.

## Benchmarks y rendimiento

Resultados de ndcg@10 en un subconjunto de BEIR, segun la model card:

| Modelo | Parametros | Dimensiones | Vocab | ArguAna | NFCorpus | SciFact | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| atto-36k-384d | 36K | 384 | 1K | 0.3249 | 0.2286 | 0.4920 | 0.3485 |
| atto-90k-2048d | 90K | 2048 | 1K | 0.4021 | 0.2676 | 0.6074 | 0.4257 |
| atto-1m-4096d | 1M | 4096 | 4K | 0.4223 | 0.3044 | 0.6417 | 0.4561 |
| **atto-2m-8192d** | **2M** | **8192** | **4K** | **0.4343** | **0.3125** | **0.6653** | **0.4707** |
| atto-14m-384d | 14M | 384 | 30K | 0.4874 | 0.3329 | 0.6472 | 0.4892 |
| all-MiniLM-L6-v2 | 23M | 384 | 30K | 0.4789 | 0.3089 | 0.6527 | 0.4802 |
| atto-28m-8192d | 28M | 8192 | 30K | 0.5111 | 0.3461 | 0.6843 | 0.5138 |
| DenseOn | 110M | 768 | 50K | 0.5408 | 0.3915 | 0.7591 | 0.5638 |

El modelo supera a all-MiniLM-L6-v2 en media (0.4707 frente a 0.4802, ligeramente por debajo) y queda por detras de variantes mayores de la familia Atto y de DenseOn. Destaca su eficiencia: con 2M de parametros alcanza resultados cercanos a modelos de 14M-23M.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (2M de parametros), y unos pocos cientos de MB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo funciona bien en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, txtai, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera latencia muy baja en CPU y alta en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Media BEIR (ndcg@10) | Licencia |
|---|---:|---:|---|---:|---|
| atto-2m-8192d | 2M | 8192 | no disponible | 0.4707 | Apache 2.0 |
| atto-14m-384d | 14M | 384 | no disponible | 0.4892 | Apache 2.0 |
| all-MiniLM-L6-v2 | 23M | 384 | 256 tokens (tipico) | 0.4802 | Apache 2.0 |
| DenseOn | 110M | 768 | no disponible | 0.5638 | no disponible |

El modelo ofrece un compromiso distinto: menor numero de parametros con mayor dimensionalidad, lo que reduce el coste de computo pero aumenta el coste de almacenamiento de vectores. Frente a all-MiniLM-L6-v2, es mas ligero pero ligeramente inferior en media BEIR; frente a DenseOn, es mucho mas pequeno y con peor rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso con documentos largos.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la recuperacion puede devolver documentos irrelevantes en dominios alejados del entrenamiento.
- La alta dimensionalidad (8192) incrementa el coste de almacenamiento y el tiempo de busqueda en indices vectoriales frente a embeddings de 384 o 768 dimensiones.
- Rendimiento inferior a modelos mas grandes de la misma familia y a encoders estandar como all-MiniLM-L6-v2 en la media BEIR reportada.
- No se documentan sesgos especificos, pero al entrenarse en ingles puede heredar sesgos de los corpus utilizados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (no detallada).
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo personalizado del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuML/atto-2m-8192d-embeddings
- Modelo base: https://huggingface.co/NeuML/atto-2m-8192d
- Articulo "Introducing Atto": https://hf.co/blog/neuml/introducing-atto
- Repositorio txtai: https://github.com/neuml/txtai
- Script de benchmarks de txtai: https://github.com/neuml/txtai/blob/master/examples/benchmarks.py
- sentence-transformers: https://www.SBERT.net
- Modelo comparable all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo comparable DenseOn: https://huggingface.co/lightonai/denseon
