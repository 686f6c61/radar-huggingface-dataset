# samuli/naapuri-bge-m3-568M

## Resumen

naapuri-bge-m3-568M es un modelo de embeddings para recuperacion de informacion en finlandes, desarrollado por samuli y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo BAAI/bge-m3 sobre pares pregunta-pasaje en finlandes, con 567.754.752 parametros y capacidad para generar vectores densos de 1024 dimensiones. Su nombre proviene de la palabra finlandesa "naapuri" (vecino), ya que el modelo sirve para encontrar el vecino mas cercano en un espacio vectorial.

El modelo resuelve el problema de la busqueda semantica en finlandes, un idioma con menos recursos que el ingles. Al estar basado en bge-m3, hereda la arquitectura XLM-RoBERTa y la capacidad de procesar textos de hasta 8192 tokens, aunque fue ajustado con textos de hasta 384 tokens. Es relevante porque ofrece un rendimiento superior a alternativas multilenguaje como multilingual-e5-base o gte-multilingual-base en tareas de recuperacion en finlandes, segun los benchmarks declarados por el autor.

El modelo esta disponible bajo licencia MIT, con 101 descargas y 0 likes en el momento de la consulta, y se distribuye en formato safetensors con 2.3 GB de tamano en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 567.754.752 (568M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (entrenado con textos de hasta 384 tokens; resultados principales con 512 tokens) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repositorio) |
| Idiomas soportados | Finlandes (fi), ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en BAAI/bge-m3, que emplea una arquitectura XLM-RoBERTa con 568M de parametros. A diferencia de bge-m3 original, que produce vectores densos, dispersos (sparse) y multi-vector, naapuri-bge-m3-568M conserva unicamente la salida de vectores densos. El fine-tuning se realizo sobre pares pregunta-pasaje en finlandes, segun indica la model card, aunque no se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La longitud de contexto nominal es de 8192 tokens, heredada de bge-m3, pero el ajuste fino se hizo con textos de hasta 384 tokens. Los resultados principales se reportan con documentos leidos hasta 512 tokens. Para documentos largos, el autor indica que establecer `model.max_seq_length = 8192` mejora el nDCG@10 en FSLDR de 0.361 a 0.500, y que puntuar cada documento por su mejor ventana de 512 tokens alcanza 0.852, a costa de generar un vector por ventana.

No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El modelo no genera texto, solo produce embeddings.

## Capacidades

- Generacion de embeddings densos de 1024 dimensiones para textos en finlandes e ingles.
- Recuperacion de informacion (retrieval) mediante similitud coseno entre vectores de consulta y documento.
- Procesamiento de consultas y documentos sin prefijos especiales (se codifican de la misma forma).
- Soporte para textos de hasta 8192 tokens, aunque el rendimiento optimo se da con ventanas de 512 tokens.
- Capacidad multilingue limitada a finlandes e ingles, incluyendo recuperacion cruzada entre ambos idiomas (en→fi y fi→en).
- No soporta tool calling, generacion de texto, razonamiento, codigo ni vision.
- No produce salidas sparse ni multi-vector, solo vectores densos.

## Casos de uso

- Busqueda semantica en corpus finlandeses: el modelo puede indexar documentos en finlandes y recuperar los mas relevantes para una consulta, con un nDCG@10 de 0.943 en Belebele fi y 0.765 en MIRACL fi (corpus reducido). Es adecuado para motores de busqueda interna en organizaciones finlandesas.
- Recuperacion aumentada (RAG) para asistentes en finlandes: al generar embeddings de fragmentos de documentos y consultas, permite construir un pipeline de RAG con 512 tokens por fragmento. El modelo es compatible con text-embeddings-inference y endpoints de Hugging Face.
- Busqueda bilingue finlandes-ingles: con nDCG@10 de 0.932 en en→fi y 0.921 en fi→en, el modelo puede servir en sistemas donde las consultas estan en ingles pero los documentos en finlandes, o viceversa.
- Deduplicacion y agrupacion de textos: la similitud entre vectores permite detectar parafrasis o documentos duplicados. En el corpus de parafrasis de Turku obtiene un nDCG@10 de 0.913.
- Busqueda en preguntas frecuentes (FAQ): con un nDCG@10 de 0.800 en WebFAQ fi, el modelo es adecuado para sistemas de atencion al cliente que recuperan respuestas a partir de una base de FAQs en finlandes.
- Clasificacion y filtrado semantico: los embeddings pueden alimentar clasificadores lineales o sistemas de recomendacion basados en similitud, por ejemplo para sugerir articulos relacionados en un portal de noticias finlandes.
- Recuperacion en documentos legales o administrativos: el modelo obtiene un nDCG@10 de 0.708 en "Finlex lay" (legislacion finlandesa), lo que lo hace util para busqueda en textos normativos, aunque con margen de mejora.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en la model card (nDCG@10, mayor es mejor, busqueda densa, documentos leidos hasta 512 tokens). Todos los modelos fueron ejecutados por el autor con el mismo script, cada uno con sus propios prompts de consulta y documento.

| Modelo | Parametros | Media | Belebele fi | Belebele en | Belebele en→fi | Belebele fi→en | MIRACL* | WebFAQ | FSLDR* | Paraphrase | Finlex lay | Finna titles | SQ natural | SQ keywords | SQ paraphrased |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **naapuri-bge-m3-568M** | 568M | **0.825** | **0.943** | **0.960** | **0.932** | **0.921** | **0.765** | **0.800** | **0.361** | **0.913** | **0.708** | **0.792** | **0.933** | **0.903** | **0.795** |
| bge-m3 | 568M | 0.801 | 0.933 | 0.956 | 0.915 | 0.905 | 0.774 | 0.799 | 0.338 | 0.901 | 0.690 | 0.749 | 0.888 | 0.835 | 0.726 |
| naapuri-hplt-127M | 127M | 0.764 | 0.908 | 0.831 | 0.764 | 0.829 | 0.592 | 0.770 | 0.393 | 0.855 | 0.722 | 0.796 | 0.868 | 0.870 | 0.739 |
| multilingual-e5-base | 278M | 0.741 | 0.917 | 0.958 | 0.878 | 0.795 | 0.734 | 0.761 | 0.310 | 0.833 | 0.495 | 0.679 | 0.848 | 0.789 | 0.631 |
| gte-multilingual-base | 305M | 0.738 | 0.897 | 0.946 | 0.892 | 0.854 | 0.736 | 0.702 | 0.293 | 0.812 | 0.626 | 0.685 | 0.814 | 0.741 | 0.596 |
| multilingual-e5-small | 118M | 0.694 | 0.883 | 0.949 | 0.777 | 0.691 | 0.730 | 0.713 | 0.284 | 0.754 | 0.460 | 0.656 | 0.842 | 0.758 | 0.519 |
| sukkela-33M (static) | 33M | 0.685 | 0.885 | 0.890 | 0.809 | 0.810 | 0.489 | 0.647 | — | — | — | — | — | — | — |

Notas: los asteriscos en MIRACL y FSLDR indican configuraciones especificas (MIRACL con corpus reducido, FSLDR con 10k distractores). Los datos de sukkela-33M estan incompletos en la informacion proporcionada. No se han publicado otros benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 568M de parametros en precision completa (fp32) ocuparia aproximadamente 2.3 GB; en fp16 aproximadamente 1.1 GB; en int8 aproximadamente 0.6 GB. No se dispone de datos oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el modelo en fp16. GPU de datacenter como A100, H100 o L4 son adecuadas para alto throughput; GPU consumer como RTX 4090, RTX 3090 o incluso RTX 3060 (12 GB) pueden ejecutarlo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (etiqueta endpoints_compatible), y potencialmente vLLM u Ollama si se convierte a GGUF (no se menciona soporte nativo). El modelo es compatible con la infraestructura de Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un encoder de 568M, se espera una latencia baja (decenas de milisegundos por lote en GPU), pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media nDCG@10 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| naapuri-bge-m3-568M | 568M | 8192 (optimo 512) | 0.825 | MIT | Hugging Face |
| bge-m3 | 568M | 8192 | 0.801 | MIT | Hugging Face |
| naapuri-hplt-127M | 127M | No disponible | 0.764 | No disponible | Hugging Face |
| multilingual-e5-base | 278M | 512 | 0.741 | MIT | Hugging Face |
| gte-multilingual-base | 305M | 8192 | 0.738 | MIT | Hugging Face |

La comparativa se limita a los modelos incluidos en la tabla de resultados del autor. naapuri-bge-m3-568M supera a bge-m3 en la media (0.825 frente a 0.801) y en la mayoria de tareas, aunque bge-m3 obtiene un valor ligeramente superior en MIRACL (0.774 frente a 0.765). Frente a multilingual-e5-base y gte-multilingual-base, la mejora es mas pronunciada (0.825 frente a 0.741 y 0.738). No se dispone de comparativas con otros modelos de embeddings especificos para finlandes fuera de los listados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Al estar entrenado con datos en finlandes e ingles, puede reflejar sesgos presentes en esos corpus.
- Riesgo de alucinacion: el modelo no genera texto, por lo que no alucina en el sentido generativo. Sin embargo, la recuperacion puede devolver documentos irrelevantes si la consulta es ambigua o si el corpus no contiene la respuesta.
- Limitaciones de contexto o idioma: el modelo solo soporta finlandes e ingles. Aunque la longitud nominal es de 8192 tokens, fue entrenado con textos de hasta 384 tokens y los resultados principales usan 512 tokens; para documentos largos, el rendimiento decae (FSLDR nDCG@10 de 0.361 con 512 tokens). No produce salidas sparse ni multi-vector, lo que limita su uso en recuperacion hibrida.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y distribucion sin restricciones significativas, siempre que se incluya el aviso de copyright.
- Caveats para produccion: el modelo tiene solo 101 descargas y 0 likes, lo que sugiere un uso limitado y poca validacion comunitaria. Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (el campo "verified" es false en el model-index). No se especifica el dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar la robustez. Para documentos largos, se recomienda usar ventanas de 512 tokens o aumentar max_seq_length a 8192, con el coste computacional asociado.

## Enlaces

- Hugging Face: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Modelo naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- Modelo multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Modelo multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset WebFAQ: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Dataset Turku paraphrase corpus: https://huggingface.co/datasets/TurkuNLP/turku_paraphrase_corpus
- Dataset sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
