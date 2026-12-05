# tomaarsen/splade-distilbert-base-uncased-gooaq-matryoshka-baseline

## Resumen

splade-distilbert-base-uncased-gooaq-matryoshka-baseline es un modelo de recuperación de información dispersa (sparse retrieval) desarrollado por Tom Aarsen, construido sobre DistilBERT base uncased. Implementa la arquitectura SPLADE, que combina un encoder transformer con una capa de expansión de términos que produce representaciones dispersas de alta dimensionalidad, aptas para recuperación léxica-semántica eficiente mediante índices invertidos. El modelo se ha afinado sobre el dataset gooaq-hard-negatives (99.000 muestras) y está pensado como línea base dentro de una familia de variantes Matryoshka, que permite truncar la dimensionalidad de los embeddings para ajustar el coste computacional.

El modelo no es un generador de texto: su función es la extracción de características (feature-extraction) para producir embeddings dispersos de consultas y documentos. Con 66.985.530 parámetros y un tamaño de repositorio de 0,3 GB, está diseñado para despliegues de búsqueda donde el ahorro en almacenamiento y latencia es crítico. Su licencia Apache 2.0 y su compatibilidad con text-embeddings-inference y endpoints lo hacen adecuado para integrarse en sistemas de recuperación en producción.

La relevancia actual radica en la creciente demanda de soluciones de búsqueda que combinen la interpretabilidad y eficiencia de los índices invertidos tradicionales con la calidad semántica de los modelos neuronales. SPLADE ofrece ese equilibrio, y esta variante concreta añade la flexibilidad de Matryoshka para operar con dimensiones reducidas según las restricciones del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPLADE sobre DistilBERT (transformer encoder de 6 capas) |
| Parametros totales | 66.985.530 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert/distilbert-base-uncased y aplica la arquitectura SPLADE, que transforma las representaciones densas del encoder en vectores dispersos mediante una capa de expansión de términos con activación ReLU y regularización FLOPS. Esto produce embeddings donde solo una fracción de las dimensiones del vocabulario están activas, permitiendo usar índices invertidos para la recuperación. La variante Matryoshka implica que el modelo está entrenado para que las dimensiones puedan truncarse de forma anidada, de modo que se puede reducir el tamaño del vector manteniendo un rendimiento razonable.

El entrenamiento se realizó sobre el dataset tomaarsen/gooaq-hard-negatives (99.000 muestras) con una combinación de pérdidas: CachedSpladeLoss, SparseMultipleNegativesRankingLoss y FlopsLoss. Estas pérdidas combinan el aprendizaje contrastivo con negativos duros, la regularización de la dispersión y el control del coste computacional (FLOPS), lo que da como resultado una representación dispersa con una ratio de esparsidad muy alta (0,9965 en consultas y 0,9738 en corpus, según los datos declarados). El entrenamiento se generó con la librería sentence-transformers, como indica la etiqueta generated_from_trainer.

## Capacidades

- Generación de embeddings dispersos para recuperación de información (sparse retrieval).
- Expansión de términos: la capa SPLADE activa términos relacionados semánticamente, mejorando el recall frente a coincidencia léxica exacta.
- Representaciones Matryoshka: permite truncar la dimensionalidad de los embeddings para adaptarse a restricciones de almacenamiento o latencia.
- Alta esparsidad: las consultas activan de media ~106 dimensiones y los documentos ~801, lo que facilita el uso de índices invertidos.
- Soporte para text-embeddings-inference y endpoints compatibles.
- Capacidad de búsqueda semántica en inglés.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda documental en inglés: el modelo genera representaciones dispersas de consultas y documentos que se indexan en un motor de búsqueda invertido (por ejemplo, Lucene, Elasticsearch o PISA), permitiendo recuperación semántica con latencia baja y almacenamiento reducido.
- Recuperación en pipelines RAG: se puede usar como recuperador inicial (retriever) en sistemas de generación aumentada por recuperación, donde los documentos se indexan una vez y las consultas se codifican en tiempo real; su alta esparsidad reduce el coste de comparación.
- Búsqueda en catálogos de productos: para consultas cortas y descriptivas en comercio electrónico, la expansión de términos ayuda a capturar sinónimos y variantes léxicas que un motor BM25 no detectaría.
- Filtrado y deduplicación de grandes corpus: los embeddings dispersos permiten calcular similitudes de forma eficiente y agrupar documentos similares en tareas de curación de datos.
- Recuperación de preguntas frecuentes (FAQ): dado un conjunto de preguntas y respuestas, el modelo puede emparejar consultas de usuarios con entradas del FAQ, incluso cuando la formulación difiere.
- Búsqueda académica o técnica: para localizar artículos o fragmentos relevantes en repositorios en inglés, aprovechando la capacidad de expansión semántica sobre terminología especializada.
- Indexación de bajo coste en entornos con recursos limitados: gracias a la esparsidad y a la posibilidad de truncar dimensiones (Matryoshka), se puede desplegar en infraestructura modesta sin renunciar a calidad de recuperación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| NanoMSMARCO | Dot Accuracy@1 | 0,32 |
| NanoMSMARCO | Dot Accuracy@3 | 0,56 |
| NanoMSMARCO | Dot Accuracy@5 | 0,70 |
| NanoMSMARCO | Dot Accuracy@10 | 0,74 |
| NanoMSMARCO | Dot NDCG@10 | 0,5281 |
| NanoMSMARCO | Dot MRR@10 | 0,4597 |
| NanoMSMARCO | Dot MAP@100 | 0,4744 |
| NanoMSMARCO | Query active dims | 106,36 |
| NanoMSMARCO | Query sparsity ratio | 0,9965 |
| NanoMSMARCO | Corpus active dims | 800,66 |
| NanoMSMARCO | Corpus sparsity ratio | 0,9738 |
| NanoMSMARCO | Avg FLOPS | 40,36 |
| NanoNFCorpus | Dot Accuracy@1 | 0,38 |
| NanoNFCorpus | Dot Accuracy@3 | 0,44 |
| NanoNFCorpus | Dot Accuracy@5 | 0,52 |
| NanoNFCorpus | Dot Accuracy@10 | 0,62 |
| NanoNFCorpus | Dot NDCG@10 | 0,20 |

No se han publicado en la información disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~67 M de parámetros y pesa ~0,3 GB en safetensors; en FP32 requiere aproximadamente 0,27 GB de pesos, y en FP16 ~0,13 GB. Con overhead de activaciones, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput se recomiendan A100, H100 o L4. Para desarrollo y pruebas, una RTX 3060, RTX 4090 o incluso CPU son viables.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: sentence-transformers (nativo), text-embeddings-inference (soportado según tags), ONNX Runtime, y motores de búsqueda dispersa como PISA o Lucene para la indexación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño reducido del modelo y la alta esparsidad, se espera una latencia de milisegundos por consulta en GPU y decenas de milisegundos en CPU, pero no se han publicado cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| splade-distilbert-base-uncased-gooaq-matryoshka-baseline | 67 M | no disponible (512 tokens base) | Sparse (SPLADE) | Apache 2.0 | Hugging Face |
| splade-v3 (naver) | no disponible | 512 tokens | Sparse (SPLADE) | Apache 2.0 | Hugging Face |
| BGE-M3 (BAAI) | ~568 M | 8192 tokens | Denso + sparse + multi-vector | MIT | Hugging Face |
| ELSER (Elastic) | no disponible | 512 tokens | Sparse | Propietaria | Elasticsearch |

La comparativa se limita a alternativas de la misma categoría (recuperación dispersa o híbrida). No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer diferencias cuantitativas con estos modelos.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- No es un modelo generativo: no puede producir texto, razonar ni mantener conversaciones.
- Riesgo de alucinación no aplica en el sentido generativo, pero la expansión de términos puede introducir falsos positivos en la recuperación si los términos expandidos no son relevantes.
- La esparsidad extrema (ratio > 0,97 en corpus) puede degradar el recall en consultas muy específicas o con vocabulario fuera del dominio de entrenamiento.
- El entrenamiento se realizó sobre gooaq-hard-negatives, un dataset de preguntas y respuestas; el rendimiento en otros dominios (legal, médico, técnico) puede ser inferior.
- Aunque la licencia es Apache 2.0, se recomienda verificar las licencias de los datasets subyacentes si se usa en producción comercial.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false); deben tomarse con cautela.
- El modelo está etiquetado como "baseline", lo que sugiere que existen variantes Matryoshka más optimizadas dentro de la misma familia.

## Enlaces

- Hugging Face: https://huggingface.co/tomaarsen/splade-distilbert-base-uncased-gooaq-matryoshka-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/tomaarsen/gooaq-hard-negatives
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper SPLADE (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper Matryoshka Representation Learning (arXiv:2205.04733): https://arxiv.org/abs/2205.04733
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper SimCSE (arXiv:2004.05665): https://arxiv.org/abs/2004.05665
- Paper DistilBERT (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
