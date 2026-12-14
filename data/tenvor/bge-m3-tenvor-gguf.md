# Tenvor/BGE-M3-Tenvor-GGUF

## Resumen

Tenvor/BGE-M3-Tenvor-GGUF es una cuantizacion en formato GGUF (Q8_0) del modelo de embeddings BAAI/bge-m3, publicada por Tenvor Compute LLC. No se trata de un modelo generativo, sino de un encoder denso que produce representaciones vectoriales de 1.024 dimensiones para tareas de recuperacion semantica, busqueda y similitud textual. El modelo base, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), es uno de los referentes en recuperacion multilingue densa.

La conversion se realizo con llama.cpp sin fine-tuning ni adaptadores posteriores, y solo incluye la cabeza densa del modelo original: las cabezas sparse (lexica) y ColBERT multi-vector que caracterizan a bge-m3 completo no estan presentes en este fichero. Esto reduce el tamano y simplifica el despliegue, pero limita el modelo a recuperacion densa pura.

El repositorio pesa aproximadamente 0,6 GB y contiene 566.703.104 parametros segun los metadatos del Hub. Es relevante para quienes necesitan ejecutar embeddings en CPU o en entornos con llama.cpp sin depender de PyTorch, manteniendo la calidad de un encoder XLM-RoBERTa-based entrenado por BAAI. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base de bge-m3) |
| Parametros totales | 566.703.104 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (bge-m3 original soporta hasta 8.192 tokens; no confirmado en esta ficha) |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | no disponibles en la model card; el vocabulario XLM-RoBERTa del modelo base es multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente, BAAI/bge-m3, es un encoder basado en la familia XLM-RoBERTa que produce embeddings densos de 1.024 dimensiones. El modelo original de BAAI combina tres modos de recuperacion (denso, sparse y multi-vector ColBERT) entrenados conjuntamente; esta publicacion de Tenvor conserva unicamente la salida densa. El vocabulario empleado es el de XLM-RoBERTa-large, lo que confiere al encoder su caracter multilingue.

Segun la model card, la conversion y cuantizacion se realizaron con llama.cpp a partir de la revision 5617a9f61b028005a4858fdac845db406aefb181 del repositorio original, sin fine-tuning ni adaptadores. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un encoder de recuperacion). La innovacion principal respecto al modelo original (hibridacion denso/sparse/ColBERT) no se traslada a este fichero, que es denso puro.

## Capacidades

- Generacion de embeddings densos de 1.024 dimensiones para textos de entrada.
- Recuperacion semantica y busqueda por similitud coseno.
- Clasificacion y agrupamiento de textos mediante representaciones vectoriales.
- Soporte multilingue heredado del vocabulario XLM-RoBERTa (no verificado en esta publicacion).
- Ejecucion en CPU y en entornos con llama.cpp sin dependencias de PyTorch.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No incluye tool calling ni soporte de agentes.
- No incluye cabezas sparse ni ColBERT (excluidas explicitamente en este fichero).

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de documentacion y recuperar los mas relevantes ante una consulta en lenguaje natural usando similitud coseno sobre los vectores de 1.024 dimensiones.
- RAG (retrieval-augmented generation) en produccion: servir como recuperador denso en un pipeline RAG desplegado con llama.cpp o un servidor compatible con endpoints, evitando la dependencia de PyTorch en el nodo de embeddings.
- Deduplicacion y agrupamiento de textos: calcular embeddings de un corpus y agrupar por cercania coseno para detectar duplicados o temas recurrentes en tickets, articulos o correos.
- Moderacion y clasificacion de contenido: usar los vectores como caracteristicas de entrada para clasificadores ligeros (regresion logistica, SVM) en tareas de etiquetado.
- Busqueda multilingue en bases de conocimiento: aprovechar el vocabulario XLM-RoBERTa del modelo base para recuperar documentos en distintos idiomas con una sola consulta (sujeto a validacion propia, ya que la model card no detalla idiomas).
- Despliegue en entornos con recursos limitados: al pesar 0,6 GB en Q8_0 y ejecutarse en CPU, es adecuado para servicios edge o contenedores sin GPU donde no cabe un stack de embeddings basado en PyTorch.
- Sistemas de recomendacion basados en contenido: representar items y perfiles de usuario como vectores y calcular afinidad por similitud coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las verificaciones realizadas son comprobaciones funcionales limitadas (dimension de los vectores, orden por similitud coseno y coherencia del tokenizador), no una evaluacion de precision.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa aproximadamente 0,6 GB; en GPU la huella de inferencia ronda ese orden de magnitud mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Despliegue: llama.cpp (formato nativo), servidores compatibles con endpoints, y cualquier runtime que cargue GGUF con soporte de feature-extraction.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salidas | Licencia | Formato |
|---|---|---|---|---|---|
| Tenvor/BGE-M3-Tenvor-GGUF | 566,7 M | no disponible | Densa (1.024 dim) | MIT | GGUF |
| BAAI/bge-m3 (original) | ~568 M | hasta 8.192 tokens (segun documentacion del modelo base) | Densa + sparse + ColBERT | MIT | safetensors |
| BAAI/bge-large-en-v1.5 | ~335 M | 512 tokens | Densa (1.024 dim) | MIT | safetensors |
| intfloat/multilingual-e5-large | ~560 M | 512 tokens | Densa (1.024 dim) | MIT | safetensors |

La comparativa se limita a parametros, contexto, tipo de salida y licencia; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo incluye la cabeza densa: no reproduce las capacidades sparse ni ColBERT del bge-m3 original, por lo que el rendimiento en recuperacion hibrida no es equivalente.
- No es un modelo generativo: no produce texto, codigo ni respuestas; solo vectores.
- La model card no documenta los idiomas soportados ni el contexto maximo de esta cuantizacion; conviene validar ambos antes de usarla en produccion.
- Las verificaciones del autor son funcionales y limitadas, no una evaluacion de precision; no hay benchmarks publicados.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base (no documentado en esta ficha).
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero la recuperacion puede devolver resultados poco relevantes en dominios muy especializados.
- Licencia MIT: permite uso comercial, pero deben conservarse los avisos de terceros (THIRD_PARTY_NOTICES.txt) y la atribucion a BAAI y Tenvor Compute LLC en copias distribuidas.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Tenvor/BGE-M3-Tenvor-GGUF
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Revision del modelo base usada en la conversion: https://huggingface.co/BAAI/bge-m3/tree/5617a9f61b028005a4858fdac845db406aefb181
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Vocabulario XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large/tree/c23d21b0620b635a76227c604d44e43a9f0ee389
