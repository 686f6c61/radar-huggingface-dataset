# samuli/naapuri-bge-m3-568M

## Resumen

naapuri-bge-m3-568M es un modelo de embeddings de frases en finés desarrollado por el usuario samuli, obtenido mediante ajuste fino de BAAI/bge-m3 (568M parámetros, arquitectura XLM-RoBERTa) sobre pares pregunta-pasaje en finés. Convierte consultas y documentos en vectores densos de 1024 dimensiones, de modo que textos con significado similar quedan próximos en el espacio vectorial. El nombre "naapuri" significa "vecino" en finés, en alusión a la búsqueda del vecino más cercano.

El modelo está orientado a recuperación de información (retrieval) en finés y escenarios bilingües finés-inglés. Su relevancia radica en que mejora el rendimiento del modelo base bge-m3 en varios benchmarks finlandeses (nDCG@10 medio de 0,825 frente a 0,801 de bge-m3) manteniendo el mismo tamaño de 568M parámetros y sin necesidad de prefijos de consulta o documento.

Se publica bajo licencia MIT, con pesos en formato safetensors, y es compatible con sentence-transformers y text-embeddings-inference. El repositorio ocupa 2,3 GB. El modelo fue creado en diciembre de 2026 y cuenta con 65 descargas en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, base de bge-m3) |
| Parametros totales | 567.754.752 (568M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 tokens; ajustado con textos de hasta 384 tokens; evaluación por defecto a 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion aplicable segun herramienta) |
| Idiomas soportados | Finés (fi), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 |
| Modelo base | BAAI/bge-m3 |
| Libreria | sentence-transformers |
| Tamano del repositorio | 2.3 GB |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder XLM-RoBERTa de 568M parámetros que produce embeddings densos, dispersos (sparse) y multi-vector. En naapuri-bge-m3-568M solo se conservan los vectores densos: el modelo no genera salida sparse ni multi-vector. El ajuste fino se realizó sobre pares pregunta-pasaje en finés.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas como RLHF o DPO, ya que la model card no los detalla. El modelo se ajustó con textos de hasta 384 tokens, aunque conserva la capacidad de procesar hasta 8192 tokens heredada de bge-m3. En documentos largos (FSLDR), leer 8192 tokens eleva el nDCG@10 de 0,361 a 0,500, y puntuar cada documento por su mejor ventana de 512 tokens alcanza 0,852. Consultas y documentos se codifican de la misma forma, sin prefijos.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para búsqueda semántica y similitud de frases.
- Recuperación de información (retrieval) en finés e inglés, incluyendo consultas cruzadas en ambos sentidos (en→fi y fi→en).
- Similitud entre frases y detección de paráfrasis.
- Búsqueda sobre documentos largos: soporta hasta 8192 tokens, con estrategia de ventana deslizante de 512 tokens para mejor rendimiento.
- Codificación uniforme de consultas y documentos sin prefijos específicos.
- No soporta salida sparse ni multi-vector (solo vectores densos).
- Compatible con text-embeddings-inference y endpoints del Hub.
- Capacidades de generación de texto, tool calling o agentes: no aplica (es un modelo de embeddings).

## Casos de uso

- Búsqueda semántica en corpus finlandeses: indexar documentos en finés y recuperar los más relevantes para consultas naturales, aprovechando el ajuste fino sobre pares pregunta-pasaje (nDCG@10 de 0,943 en Belebele fi).
- RAG (retrieval-augmented generation) sobre documentación en finés: usar el modelo como retriever denso en un pipeline RAG que alimente a un LLM generador, con buena precisión en consultas en finés e inglés.
- Búsqueda bilingüe finés-inglés: permitir consultas en inglés sobre documentos finlandeses (0,932 en Belebele en→fi) y viceversa (0,921 en fi→en).
- Deduplicación y agrupación de textos: calcular similitud entre frases para detectar duplicados o paráfrasis (0,913 en el corpus de paráfrasis de Turku).
- Sistemas de preguntas frecuentes y atención al cliente: emparejar preguntas de usuarios con respuestas o artículos de ayuda existentes mediante similitud vectorial.
- Búsqueda legal y documental: aplicable a corpus como Finlex (0,708 en nDCG@10) para recuperar legislación o títulos de catálogo (Finna, 0,792).
- Búsqueda sobre páginas web largas: con `max_seq_length = 8192` o ventana deslizante de 512 tokens para documentos extensos (FSLDR).

## Benchmarks y rendimiento

Resultados declarados por el autor (nDCG@10, mayor es mejor, búsqueda densa con documentos leídos hasta 512 tokens). Todos los modelos se ejecutaron con el mismo script y con sus propios prompts de consulta y documento.

| Modelo | Parametros | Media | Belebele fi | Belebele en | Belebele en→fi | Belebele fi→en | MIRACL* | WebFAQ | FSLDR* | Paraphrase | Finlex lay | Finna titles | SQ natural | SQ keywords | SQ paraphrased |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **naapuri-bge-m3-568M** | 568M | **0.825** | **0.943** | **0.960** | **0.932** | **0.921** | **0.765** | **0.800** | **0.361** | **0.913** | **0.708** | **0.792** | **0.933** | **0.903** | **0.795** |
| bge-m3 | 568M | 0.801 | 0.933 | 0.956 | 0.915 | 0.905 | 0.774 | 0.799 | 0.338 | 0.901 | 0.690 | 0.749 | 0.888 | 0.835 | 0.726 |
| naapuri-hplt-127M | 127M | 0.764 | 0.908 | 0.831 | 0.764 | 0.829 | 0.592 | 0.770 | 0.393 | 0.855 | 0.722 | 0.796 | 0.868 | 0.870 | 0.739 |
| multilingual-e5-base | 278M | 0.741 | 0.917 | 0.958 | 0.878 | 0.795 | 0.734 | 0.761 | 0.310 | 0.833 | 0.495 | 0.679 | 0.848 | 0.789 | 0.631 |
| gte-multilingual-base | 305M | 0.738 | 0.897 | 0.946 | 0.892 | 0.854 | 0.736 | 0.702 | 0.293 | 0.812 | 0.626 | 0.685 | 0.814 | 0.741 | 0.596 |
| multilingual-e5-small | 118M | 0.694 | 0.883 | 0.949 | 0.777 | 0.691 | 0.730 | 0.713 | 0.284 | 0.754 | 0.460 | 0.656 | 0.842 | 0.758 | 0.519 |
| EmbeddingGemma 2 | 744M† | 0.680 | 0.884 | 0.946 | 0.893 | 0.841 | 0.704 | 0.6... | ... | ... | ... | ... | ... | ... | ... |

Notas: los asteriscos (*) indican configuraciones especiales (MIRACL con corpus reducido, FSLDR con 10k distractores); la fila de EmbeddingGemma 2 aparece truncada en la información disponible. El modelo supera a bge-m3 en la media (0,825 frente a 0,801) y en la mayoría de benchmarks finlandeses, aunque bge-m3 obtiene mejor resultado en MIRACL fi (0,774 frente a 0,765).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en fp32 (568M parámetros × 4 bytes); alrededor de 1,1 GB en fp16/bf16; menos de 1 GB con cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para fp16; A100, H100, L4 o T4 para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference (compatible con endpoints del Hub), vLLM (soporte de embeddings en versiones recientes), y herramientas basadas en ONNX para CPU.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (benchmarks del autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| naapuri-bge-m3-568M | 568M | 8192 tokens | 0.825 | MIT | Hugging Face |
| BAAI/bge-m3 | 568M | 8192 tokens | 0.801 | MIT | Hugging Face |
| naapuri-hplt-127M | 127M | no disponible | 0.764 | no disponible | Hugging Face |
| multilingual-e5-base | 278M | 512 tokens | 0.741 | MIT | Hugging Face |
| gte-multilingual-base | 305M | 8192 tokens | 0.738 | Apache 2.0 | Hugging Face |

Frente a bge-m3, naapuri-bge-m3-568M mejora la media en 0,024 puntos y destaca en Belebele fi, Finna titles y las variantes de sukkela-questions, aunque pierde ligeramente en MIRACL fi. Frente a modelos multilingües más pequeños como multilingual-e5-base o gte-multilingual-base, la ventaja en finés es más amplia (0,084 y 0,087 puntos respectivamente). naapuri-hplt-127M es una alternativa mucho más ligera (127M) con rendimiento inferior en la media pero competitiva en FSLDR y Finlex lay.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como modelo ajustado sobre datos finlandeses, puede reflejar sesgos de las fuentes de entrenamiento.
- Riesgo de alucinación: no aplica directamente (es un modelo de embeddings, no generativo), pero los resultados de recuperación pueden ser incorrectos si los embeddings no capturan bien la semántica de dominios muy especializados.
- Limitaciones de contexto: aunque soporta hasta 8192 tokens, fue ajustado con textos de hasta 384 tokens; el rendimiento en documentos largos sin configurar `max_seq_length` es pobre (FSLDR 0,361). Se recomienda ventana deslizante de 512 tokens para documentos extensos.
- Limitaciones de idioma: solo finés e inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea inferior al de modelos multilingües generales.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con atribución y sin garantías.
- Caveats para producción: solo salida densa (no sparse ni multi-vector, a diferencia de bge-m3); los benchmarks son declarados por el autor y no verificados por terceros; el modelo tiene pocas descargas (65) y ningún like, por lo que la validación comunitaria es limitada; la dimensión de embedding es fija en 1024.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Dataset Turku paraphrase corpus: https://huggingface.co/datasets/TurkuNLP/turku_paraphrase_corpus
- Dataset sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
