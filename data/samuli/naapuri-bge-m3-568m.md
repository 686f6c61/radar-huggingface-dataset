# samuli/naapuri-bge-m3-568M

## Resumen

naapuri-bge-m3-568M es un modelo de embeddings para busqueda semantica en finlandes, desarrollado por el autor samuli. Se trata de un ajuste fino (fine-tuning) de BAAI/bge-m3, un transformer de la familia XLM-RoBERTa con 567.754.752 parametros, entrenado sobre pares de pregunta-pasaje en finlandes. El modelo convierte consultas y documentos en vectores densos de 1024 dimensiones, de modo que textos con significado similar quedan proximos en el espacio vectorial. ("Naapuri" significa vecino en finlandes: el modelo ayuda a encontrar al vecino mas cercano.)

El modelo resuelve el problema de la recuperacion de informacion en finlandes, un idioma con menos recursos que el ingles en el ambito de los modelos de embeddings. Frente al bge-m3 original del que parte, mejora el rendimiento medio en nDCG@10 de 0,801 a 0,825 sobre un conjunto de 13 tareas de evaluacion en finlandes e ingles, con mejoras destacadas en consultas por palabras clave (0,903 frente a 0,835) y en parafrasis (0,795 frente a 0,726). Es relevante ahora porque ofrece busqueda densa de alta calidad en finlandes con una licencia MIT permisiva y compatibilidad con el ecosistema sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia XLM-RoBERTa, base BAAI/bge-m3) |
| Parametros totales | 567.754.752 (568M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con textos de hasta 384 tokens y evaluado hasta 512 tokens; el modelo base bge-m3 admite hasta 8192 tokens, pero este ajuste no se ha probado en textos mas largos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un transformer de la familia XLM-RoBERTa con 568M de parametros, y se ha ajustado fino sobre pares de pregunta-pasaje en finlandes. Solo se conservan los vectores densos de bge-m3: el modelo no produce salida dispersa (sparse) ni multi-vector, a diferencia del modelo base, que soporta las tres modalidades de recuperacion. La dimension del embedding es de 1024.

Las consultas y los documentos se codifican de la misma forma, sin prefijos. El ajuste se realizo con textos de como maximo 384 tokens y la evaluacion se hizo leyendo hasta 512 tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La model card se interrumpe en la seccion de entrenamiento, por lo que no hay mas informacion sobre el procedimiento.

## Capacidades

- Generacion de embeddings densos de 1024 dimensiones para consultas y documentos, con similitud coseno como metrica de recuperacion.
- Busqueda semantica y recuperacion de informacion en finlandes e ingles, incluyendo escenarios cruzados (pregunta en ingles sobre pasaje en finlandes y viceversa).
- Codificacion simetrica de consultas y documentos sin prefijos ni instrucciones especiales.
- Buen rendimiento en consultas por palabras clave y en parafrasis, segun los resultados de la model card.
- No soporta salida dispersa ni multi-vector (solo vectores densos).
- No es un modelo generativo: no hace tool calling, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades de vision ni audio.

## Casos de uso

- Busqueda en sitios web institucionales finlandeses: el modelo indexa pasajes de hasta 512 tokens y responde consultas en lenguaje natural con recuperacion densa; su nDCG@10 de 0,943 en Belebele (pregunta-pasaje en finlandes) lo hace adecuado para portales de administracion publica y bibliotecas.
- Sistemas de preguntas frecuentes (FAQ): con un nDCG@10 de 0,800 en el conjunto WebFAQ de 7.355 consultas, el modelo empareja preguntas de usuarios con respuestas existentes sin necesidad de reentrenar.
- Recuperacion de legislacion y textos legales: el modelo obtiene 0,708 en consultas de ciudadanos sobre textos de ley (Finlex lay) y 0,933 en preguntas naturales sobre pasajes legales o parlamentarios (SQ natural), lo que lo hace util para asistentes de consulta normativa.
- Busqueda en catalogos bibliotecarios y archivos: con 0,792 en emparejamiento de titulos con registros de biblioteca o archivo (Finna titles), sirve para buscadores de catalogos.
- Recuperacion bilingue finlandes-ingles: los resultados en Belebele en→fi (0,932) y fi→en (0,921) permiten construir buscadores que cruzan idiomas, por ejemplo para documentacion tecnica en ingles consultada en finlandes.
- Deteccion de duplicados y parafrasis: el nDCG@10 de 0,913 en el corpus de parafrasis de Turku lo hace adecuado para agrupar documentos similares o detectar contenido duplicado en corpus finlandeses.
- RAG sobre documentacion interna: al integrarse en sentence-transformers o text-embeddings-inference, puede usarse como recuperador en pipelines de generacion aumentada por recuperacion con corpus en finlandes.

## Benchmarks y rendimiento

nDCG@10 (mayor es mejor), busqueda densa, documentos leidos hasta 512 tokens. Todos los modelos se ejecutaron con el mismo script, cada uno con sus propios prompts de consulta y documento.

| Modelo | Parametros | Media | Belebele | Belebele en | Belebele en→fi | Belebele fi→en | MIRACL* | WebFAQ | FSLDR* | Paraphrase | Finlex lay | Finna titles | SQ natural | SQ keywords | SQ paraphrased |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **naapuri-bge-m3-568M** | 568M | **0.825** | **0.943** | **0.960** | **0.932** | **0.921** | **0.765** | **0.800** | **0.361** | **0.913** | **0.708** | **0.792** | **0.933** | **0.903** | **0.795** |
| bge-m3 | 568M | 0.801 | 0.933 | 0.956 | 0.915 | 0.905 | 0.774 | 0.799 | 0.338 | 0.901 | 0.690 | 0.749 | 0.888 | 0.835 | 0.726 |
| naapuri-hplt-127M | 127M | 0.764 | 0.908 | 0.831 | 0.764 | 0.829 | 0.592 | 0.770 | 0.393 | 0.855 | 0.722 | 0.796 | 0.868 | 0.870 | 0.739 |
| multilingual-e5-base | 278M | 0.741 | 0.917 | 0.958 | 0.878 | 0.795 | 0.734 | 0.761 | 0.310 | 0.833 | 0.495 | 0.679 | 0.848 | 0.789 | 0.631 |
| gte-multilingual-base | 305M | 0.738 | 0.897 | 0.946 | 0.892 | 0.854 | 0.736 | 0.702 | 0.293 | 0.812 | 0.626 | 0.685 | 0.814 | 0.741 | 0.596 |
| multilingual-e5-small | 118M | 0.694 | 0.883 | 0.949 | 0.777 | 0.691 | 0.730 | 0.713 | 0.284 | 0.754 | 0.460 | 0.656 | 0.842 | 0.758 | 0.519 |
| EmbeddingGemma 2 | 744M† | 0.680 | 0.884 | 0.946 | 0.893 | 0.841 | 0.704 | 0.693 | 0.271 | 0.672 | 0.412 | 0.651 | 0.721 | 0.705 | 0.446 |
| sukkela-33M (static) | 33M | 0.678 | 0.884 | 0.883 | 0.799 | 0.810 | 0.499 | 0.632 | 0.406 | 0.783 | 0.429 | 0.670 | 0.799 | 0.689 | 0.535 |
| Qwen3-Embedding-0.6B | 596M | 0.654 | 0.855 | 0.958 | 0.799 | 0.659 | 0.703 | 0.678 | 0.278 | 0.703 | 0.417 | 0.628 | 0.750 | 0.694 | 0.375 |
| snowflake-arctic-embed-m-v2.0 | 305M | 0.597 | 0.773 | 0.950 | 0.729 | 0.543 | 0.690 | 0.638 | 0.224 | 0.677 | 0.393 | 0.624 | 0.628 | 0.587 | 0.302 |
| granite-embedding-107m-multilingual | 107M | 0.541 | 0.726 | 0.922 | 0.752 | 0.627 | 0.657 | 0.582 | 0.185 | 0.639 | 0.209 | 0.517 | 0.522 | 0.471 | 0.224 |

Conjuntos de evaluacion: Belebele (900 consultas, pregunta a pasaje en finlandes), Belebele en (900, lo mismo en ingles), Belebele en→fi (900, pregunta en ingles a pasaje en finlandes), Belebele fi→en (900, pregunta en finlandes a pasaje en ingles), MIRACL* (1.000, pregunta humana a parrafo de Wikipedia), WebFAQ (7.355, pregunta FAQ a respuesta), FSLDR* (225, consulta a documento web largo), Paraphrase (6.651, frase a su parafrasis, corpus de parafrasis de Turku), Finlex lay (90, pregunta de ciudadano a texto de ley), Finna titles (1.500, titulo a registro de biblioteca o archivo), SQ natural (325, pregunta a pasaje legal o parlamentario), SQ keywords (323, las mismas con consultas por palabras clave), SQ paraphrased (318, las mismas con preguntas parafraseadas).

Notas: † EmbeddingGemma 2 cuenta sus partes de imagen y audio; la busqueda de texto usa menos parametros. * MIRACL usa un corpus reducido, no los 1,9M de pasajes oficiales. FSLDR usa consultas de desarrollo, sus documentos y 10.000 documentos aleatorios adicionales. Las consultas de sukkela-questions (SQ) estan escritas por un LLM en un estilo cercano a los datos de entrenamiento, lo que puede favorecer a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): alrededor de 2,3 GB solo de pesos (el repositorio ocupa 2,3 GB); en fp16/bf16, aproximadamente 1,1-1,2 GB de pesos mas activaciones y memoria de codificacion por lotes.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16 con lotes moderados; modelos como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. No se han publicado requisitos oficiales.
- Cabe en GPU de consumo: si, en tarjetas de gama media con 4-8 GB de VRAM en fp16.
- Opciones de despliegue: sentence-transformers (libreria nativa segun los tags), text-embeddings-inference (tag text-embeddings-inference), y despliegue en Hugging Face Inference Endpoints (tag endpoints_compatible). No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Rendimiento en CPU: 16 documentos por segundo con 16 hilos de un Intel i9-9920X, textos finlandeses cortos (33 palabras de media), lote de 32, segun la model card. No se han publicado cifras de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (13 conjuntos) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **naapuri-bge-m3-568M** | 568M | 512 tokens evaluados (entrenado a 384) | **0.825** | MIT | Hugging Face |
| bge-m3 | 568M | 8192 tokens | 0.801 | MIT (segun modelo base) | Hugging Face |
| naapuri-hplt-127M | 127M | no disponible | 0.764 | no disponible | Hugging Face |
| multilingual-e5-base | 278M | no disponible | 0.741 | MIT (segun modelo base) | Hugging Face |
| gte-multilingual-base | 305M | no disponible | 0.738 | no disponible | Hugging Face |
| EmbeddingGemma 2 | 744M (incluye imagen y audio) | no disponible | 0.680 | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | 596M | no disponible | 0.654 | no disponible | Hugging Face |

La comparativa principal es con bge-m3, del que deriva: misma arquitectura y mismo tamano, pero naapuri-bge-m3-568M mejora la media de 0,801 a 0,825 en finlandes. La contrapartida es la longitud de contexto: bge-m3 admite 8192 tokens y naapuri solo se ha entrenado y evaluado hasta 384-512 tokens. Frente a modelos multilingues de tamano similar (multilingual-e5-base, gte-multilingual-base, Qwen3-Embedding-0.6B), naapuri-bge-m3-568M obtiene mejores resultados en todos los conjuntos finlandeses, aunque la evaluacion la realizo el propio autor del modelo.

## Limitaciones y advertencias

- Longitud de contexto reducida: entrenado con textos de hasta 384 tokens y evaluado hasta 512; no se ha probado en textos mas largos, pese a que el modelo base admite 8192 tokens.
- Solo salida densa: no produce vectores dispersos ni multi-vector, por lo que no se pueden usar las modalidades hibridas que ofrece bge-m3.
- Sesgo de evaluacion: los benchmarks fueron ejecutados por el autor del modelo, y las consultas de sukkela-questions estan escritas por un LLM en un estilo cercano a los datos de entrenamiento, lo que puede favorecer a este modelo.
- Cobertura idiomatica limitada a finlandes e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un modelo de embeddings), pero existe riesgo de recuperaciones erroneas en dominios muy alejados de los datos de entrenamiento; la model card no detalla la composicion del dataset.
- Restricciones de licencia: MIT, permisiva para uso comercial, sin restricciones conocidas adicionales.
- La model card esta incompleta en la seccion de entrenamiento, por lo que no hay informacion sobre el dataset, el numero de tokens ni el procedimiento de ajuste.
- No se han publicado datos de cuantizacion ni de despliegue en GPUs concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- snowflake-arctic-embed-m-v2.0: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- granite-embedding-107m-multilingual: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
