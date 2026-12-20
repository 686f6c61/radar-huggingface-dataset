# samuli/naapuri-hplt-127M

## Resumen

naapuri-hplt-127M es un modelo de embeddings orientado a busqueda semantica en finlandes, desarrollado por el usuario samuli y construido sobre el modelo base HPLT/hplt_bert_base_2_0_fin-Latn. Se trata de un BERT de 12 capas con 127 millones de parametros que transforma consultas y documentos en vectores densos de 768 dimensiones, de modo que textos con significado similar quedan proximos en el espacio vectorial. El nombre proviene del finlandes "naapuri" (vecino), en referencia a la tarea de encontrar el vecino mas cercano.

El modelo resuelve el problema de recuperacion de informacion (retrieval) en finlandes, un idioma con menos recursos que el ingles y donde los modelos multilingues genericos rinden peor. Es relevante porque ofrece un equilibrio entre tamano reducido (127M de parametros, apto para CPU y GPU consumer) y un rendimiento competitivo frente a modelos multilingues mas grandes como multilingual-e5-base (278M) o gte-multilingual-base (305M), superandolos en la media de nDCG@10 sobre una bateria de benchmarks finlandeses.

La ficha se apoya en los datos publicados por el autor en la model card y en el model-index del Hub. El modelo se distribuye con licencia Apache 2.0, soporta finlandes e ingles, y esta disponible en formatos safetensors y ONNX dentro de la libreria sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas (transformer encoder), modelo base HPLT/hplt_bert_base_2_0_fin-Latn |
| Parametros totales | 127.507.200 (127M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (unos 280 palabras en finlandes) |
| Tipos de cuantizacion | no disponible (el Hub incluye variante cuantizada del modelo base; no se detalla el esquema) |
| Idiomas soportados | finlandes (fi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension de embedding | 768 |
| Libreria | sentence-transformers (requiere trust_remote_code=True) |
| Tamano del repo | 1.1 GB |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un BERT de 12 capas con 127M de parametros, derivado del modelo base HPLT/hplt_bert_base_2_0_fin-Latn. La arquitectura HPLT BERT incluye codigo de modelo propio, por lo que la carga requiere `trust_remote_code=True` en sentence-transformers. El modelo produce embeddings de 768 dimensiones y se utiliza para similitud de frases y recuperacion densa. Consultas y documentos se codifican de la misma forma, sin prefijos especiales.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste contrastivo especifico. La model card solo indica que el modelo esta construido sobre el BERT finlandes de HPLT y que se evaluo con un script propio sobre una bateria de benchmarks de retrieval en finlandes e ingles. Para documentos mas largos que 512 tokens, el autor recomienda dividir en ventanas solapadas de hasta 512 tokens, codificar cada ventana y puntuar el documento por su mejor ventana; en FSLDR (paginas web largas) esto eleva el nDCG@10 de 0,393 (primeros 512 tokens) a 0,776.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para consultas y documentos, orientados a busqueda semantica y similitud de frases.
- Recuperacion de informacion (retrieval) en finlandes e ingles, incluyendo recuperacion cruzada en->fi y fi->en.
- Similitud de frases y deteccion de parafrasis (evaluado en el corpus de parafrasis de Turku).
- Busqueda sobre documentos largos mediante la estrategia de ventanas solapadas descrita por el autor.
- Soporte de busqueda por palabras clave y consultas parafraseadas (evaluado en sukkela-questions).
- No dispone de capacidades generativas, de tool calling, de agentes ni multimodales: es exclusivamente un modelo de embeddings.
- Salida en formatos safetensors y ONNX, compatible con sentence-transformers y con endpoints del Hub.

## Casos de uso

- Busqueda semantica en sitios web finlandeses: indexar documentos con el modelo y recuperar los fragmentos mas relevantes para una consulta en finlandes, aprovechando el buen rendimiento en Belebele fi (nDCG@10 de 0,908) y WebFAQ fi (0,770).
- RAG (retrieval-augmented generation) sobre corpus en finlandes: usar el modelo como recuperador denso en un pipeline RAG, codificando chunks de hasta 512 tokens y recuperando los mas cercanos a la pregunta del usuario antes de pasarlos a un LLM generador.
- Busqueda bilingue en->fi y fi->en: recuperar pasajes en finlandes a partir de consultas en ingles (nDCG@10 de 0,764 en Belebele en->fi) o viceversa (0,829 en fi->en), util en organizaciones con documentacion mixta.
- Deduplicacion y agrupacion de documentos: codificar grandes colecciones y agrupar por similitud coseno para detectar duplicados o contenidos casi identicos, gracias a los embeddings de 768 dimensiones y al bajo coste de inferencia de un modelo de 127M.
- Busqueda en documentacion legal y administrativa finlandesa: el modelo obtiene 0,722 en Finlex lay y 0,796 en titulos de Finna, por lo que es adecuado para recuperar normativa o registros bibliograficos finlandeses.
- Deteccion de parafrasis y similitud de preguntas: con 0,855 en el corpus de parafrasis de Turku y 0,868-0,870 en sukkela-questions (natural y keywords), sirve para emparejar preguntas de usuarios con respuestas frecuentes o FAQ.
- Despliegue en entornos con recursos limitados: al ser un modelo de 127M, puede ejecutarse en CPU o en GPU consumer para servicios de busqueda de baja latencia, sin necesidad de hardware de datacenter.

## Benchmarks y rendimiento

Resultados declarados por el autor (nDCG@10, mayor es mejor, recuperacion densa con documentos leidos hasta 512 tokens; todos los modelos ejecutados con el mismo script y sus propios prompts de consulta y documento). Los valores no estan verificados de forma independiente (verified: false en el model-index).

| Modelo | Parametros | Media | Belebele fi | Belebele en | Belebele en→fi | Belebele fi→en | MIRACL fi* | WebFAQ fi | FSLDR fi* | Paraphrase | Finlex lay | Finna titles | SQ natural | SQ keywords | SQ paraphrased |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| naapuri-bge-m3-568M | 568M | 0,825 | 0,943 | 0,960 | 0,932 | 0,921 | 0,765 | 0,800 | 0,361 | 0,913 | 0,708 | 0,792 | 0,933 | 0,903 | 0,795 |
| bge-m3 | 568M | 0,801 | 0,933 | 0,956 | 0,915 | 0,905 | 0,774 | 0,799 | 0,338 | 0,901 | 0,690 | 0,749 | 0,888 | 0,835 | 0,726 |
| **naapuri-hplt-127M** | 127M | **0,764** | **0,908** | **0,831** | **0,764** | **0,829** | **0,592** | **0,770** | **0,393** | **0,855** | **0,722** | **0,796** | **0,868** | **0,870** | **0,739** |
| multilingual-e5-base | 278M | 0,741 | 0,917 | 0,958 | 0,878 | 0,795 | 0,734 | 0,761 | 0,310 | 0,833 | 0,495 | 0,679 | 0,848 | 0,789 | 0,631 |
| gte-multilingual-base | 305M | 0,738 | 0,897 | 0,946 | 0,892 | 0,854 | 0,736 | 0,702 | 0,293 | 0,812 | 0,626 | 0,685 | 0,814 | 0,741 | 0,596 |
| multilingual-e5-small | 118M | 0,694 | 0,883 | 0,949 | 0,777 | 0,691 | 0,730 | 0,713 | 0,284 | 0,754 | 0,460 | 0,656 | 0,842 | 0,758 | 0,519 |
| EmbeddingGemma 2 | 744M† | 0,680 | 0,884 | 0,946 | 0,893 | 0,841 | 0,704 | 0,693 | 0,271 | 0,672 | 0,412 | 0,651 | 0,721 | 0,705 | no disponible |

Notas del autor: * MIRACL con corpus reducido y FSLDR con consultas de dev y 10.000 distractores. † El tamano de EmbeddingGemma 2 aparece marcado con daga en la tabla original; la fila de SQ paraphrased no esta en el extracto disponible. En FSLDR, la estrategia de ventanas solapadas eleva el nDCG@10 de naapuri-hplt-127M de 0,393 a 0,776.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 127M de parametros en precision completa (fp32) ocupa aproximadamente 0,5 GB de pesos; en fp16/bf16 unos 0,25 GB; en cuantizacion de 8 bits unos 0,13 GB. A esto hay que sumar el coste de activaciones y del tokenizador, por lo que la inferencia cabe comodamente en menos de 1 GB de VRAM en fp32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien es viable en CPU para cargas moderadas. En datacenter, A100 o H100 no son necesarias para inferencia individual, aunque pueden usarse para indexar corpus grandes en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: sentence-transformers (libreria nativa, requiere trust_remote_code=True), ONNX Runtime (el repo incluye pesos ONNX), y endpoints del Hub (el modelo esta marcado como endpoints_compatible). No se indica soporte explicito para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Por el tamano (127M, 12 capas, contexto de 512 tokens), se espera una latencia baja en GPU consumer y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media nDCG@10 (bateria del autor) | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| naapuri-hplt-127M | 127M | 512 tokens | 0,764 | Apache 2.0 | fi, en | Hugging Face (safetensors, ONNX) |
| multilingual-e5-small | 118M | no disponible | 0,694 | no disponible en la informacion | multilingue | Hugging Face |
| multilingual-e5-base | 278M | no disponible | 0,741 | no disponible en la informacion | multilingue | Hugging Face |
| gte-multilingual-base | 305M | no disponible | 0,738 | no disponible en la informacion | multilingue | Hugging Face |
| bge-m3 | 568M | no disponible | 0,801 | no disponible en la informacion | multilingue | Hugging Face |
| naapuri-bge-m3-568M | 568M | no disponible | 0,825 | no disponible en la informacion | fi, en (segun nombre) | Hugging Face |

La comparativa muestra que naapuri-hplt-127M, con 127M de parametros, supera en media a multilingual-e5-small (118M, 0,694), multilingual-e5-base (278M, 0,741) y gte-multilingual-base (305M, 0,738), y queda por debajo de bge-m3 (568M, 0,801) y de naapuri-bge-m3-568M (568M, 0,825). Destaca especialmente en Finlex lay (0,722 frente a 0,690 de bge-m3 y 0,495 de e5-base) y en Finna titles (0,796 frente a 0,749 de bge-m3). En MIRACL fi queda por debajo de los modelos multilingues grandes (0,592 frente a 0,734-0,774). Los datos de contexto y licencia de los modelos comparados no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- Cobertura linguistica limitada: solo finlandes e ingles; no esta pensado para otros idiomas y su rendimiento fuera de esos dos no esta evaluado.
- Ventana de contexto de 512 tokens (unos 280 palabras en finlandes): los documentos mas largos requieren la estrategia de ventanas solapadas; sin ella, el rendimiento en paginas largas cae notablemente (0,393 frente a 0,776 en FSLDR).
- Resultados no verificados de forma independiente: el model-index marca los valores como `verified: false`; todos los benchmarks fueron ejecutados por el autor con su propio script.
- Rendimiento inferior en recuperacion sobre corpus grandes y ruidosos: en MIRACL fi (corpus reducido) obtiene 0,592, por debajo de modelos multilingues mas grandes como e5-base (0,734) o bge-m3 (0,774).
- Requiere `trust_remote_code=True` por el codigo de arquitectura propio de HPLT BERT, lo que implica ejecutar codigo remoto al cargar el modelo; conviene revisar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada. Al ser un modelo de embeddings entrenado sobre datos finlandeses, puede heredar sesgos de las fuentes de entrenamiento del BERT base de HPLT.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings sin generacion de texto; el riesgo se traslada al sistema que consuma los resultados de recuperacion.
- Numero de descargas muy bajo (100) y 0 likes en el momento de la consulta: modelo poco adoptado, con menor comunidad y soporte que alternativas establecidas.
- No se detallan tipos de cuantizacion ni requisitos de hardware oficiales; las estimaciones de VRAM son calculos basados en el numero de parametros, no datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/naapuri-hplt-127M
- Modelo base: https://huggingface.co/HPLT/hplt_bert_base_2_0_fin-Latn
- Modelo comparado naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Modelo comparado bge-m3: https://huggingface.co/BAAI/bge-m3
- Modelo comparado multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo comparado multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo comparado gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Modelo comparado EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Dataset Turku paraphrase corpus: https://huggingface.co/datasets/TurkuNLP/turku_paraphrase_corpus
- Dataset sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
