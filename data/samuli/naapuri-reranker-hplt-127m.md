# samuli/naapuri-reranker-hplt-127M

## Resumen

naapuri-reranker-hplt-127M es un modelo reranker de tipo cross-encoder desarrollado por el usuario samuli, disenado especificamente para reordenar resultados de busqueda en finlandes (con soporte secundario de ingles). Se construye sobre el modelo base HPLT BERT 2.0 Finnish (12 capas, 128 millones de parametros) y recibe pares de consulta-documento para asignar una puntuacion de relevancia.

Su proposito es actuar como segunda etapa en pipelines de recuperacion de informacion: un modelo de embeddings recupera los 50 candidatos mas relevantes y este reranker los reordena con mayor precision. Segun los datos del autor, sobre 13 conjuntos de evaluacion en finlandes, reordenar el top 50 de naapuri-hplt-127M eleva el nDCG@10 medio de 0,764 a 0,847, un resultado cercano al de bge-reranker-v2-m3 (0,858), que tiene cuatro veces mas parametros.

Es relevante porque ofrece un reranker competitivo para finlandes con un coste computacional muy reducido (128M de parametros, licencia Apache 2.0), lo que facilita su despliegue en entornos con recursos limitados o en aplicaciones de busqueda y RAG en lengua finesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas (cross-encoder) |
| Parametros totales | 128.098.561 (~128M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (consulta y documento juntos; documentos mas largos se truncan al final) |
| Tipos de cuantizacion | float16 y bfloat16 verificados en GPU; no se especifican otras cuantizaciones |
| Idiomas soportados | Finlandes (fi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en HPLT BERT 2.0 Finnish (HPLT/hplt_bert_base_2_0_fin-Latn), una arquitectura transformer BERT de 12 capas y 128M de parametros. Procesa conjuntamente la consulta y el documento como una unica secuencia de hasta 512 tokens y produce una puntuacion escalar de relevancia para cada par.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. El modelo requiere `trust_remote_code=True` porque la arquitectura HPLT BERT incluye su propio codigo, y es compatible con transformers 4 y 5. Se integra en la libreria sentence-transformers mediante la clase CrossEncoder.

## Capacidades

- Reranking de documentos: asigna una puntuacion de relevancia a pares consulta-documento para reordenar resultados de busqueda.
- Cross-encoding: lee consulta y documento conjuntamente, capturando interacciones mas finas que un bi-encoder.
- Soporte bilingue finlandes-ingles: evaluado en tareas monolingues (fi, en) y cross-lingues (en→fi, fi→en).
- Integracion con sentence-transformers: se usa con `CrossEncoder` y el metodo `rank`.
- Compatibilidad con pipelines de recuperacion en dos etapas: pensado para reordenar el top 50 de un modelo de embeddings como naapuri-hplt-127M.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales; es exclusivamente un modelo de ranking.

## Casos de uso

- Busqueda web en finlandes: reordenar los 50 primeros resultados de un motor de busqueda o recuperador semantico para mejorar la precision en la primera pagina, aprovechando su nDCG@10 de 0,972 en Belebele fi.
- RAG (generacion aumentada por recuperacion) en finlandes: como etapa de reranking tras la recuperacion vectorial, mejora la calidad de los pasajes que se pasan al LLM generador, con un coste de solo 128M de parametros.
- Busqueda de preguntas frecuentes (FAQ): el modelo obtiene 0,989 de nDCG@10 en sukkela-questions (natural), lo que lo hace adecuado para emparejar preguntas de usuarios con respuestas en bases de conocimiento finlandesas.
- Recuperacion de documentos legales o administrativos: con 0,751 de nDCG@10 en Finlex lay, puede reordenar resultados en dominios especializados en finlandes.
- Busqueda cross-lingue en→fi: con 0,856 de nDCG@10 en Belebele en→fi, permite que consultas en ingles recuperen pasajes relevantes en finlandes.
- Deteccion de parafrasis y similitud textual: con 0,879 de nDCG@10 en el corpus de parafrasis de Turku, sirve para tareas de deduplicacion o agrupacion de textos.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo y requerir solo 0,5 GB de repo, es viable en servidores modestos o incluso en CPU para volumenes bajos.

## Benchmarks y rendimiento

Resultados declarados por el autor (nDCG@10, mayor es mejor). Todos los rerankers reordenan las mismas listas de candidatos: el top 50 de naapuri-hplt-127M por consulta.

| Reranker | Parametros | Media | Belebele fi | Belebele en | Belebele en→fi | Belebele fi→en | MIRACL* | WebFAQ | FSLDR* | Paraphrase | Finlex lay | Finna titles | SQ natural | SQ keywords | SQ paraphrased |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bge-reranker-v2-m3 | 568M | 0,858 | 0,969 | 0,971 | 0,923 | 0,932 | 0,811 | 0,824 | 0,451 | 0,871 | 0,751 | 0,825 | 0,989 | 0,947 | 0,884 |
| naapuri-reranker-hplt-127M | 128M | 0,847 | 0,972 | 0,957 | 0,856 | 0,872 | 0,788 | 0,824 | 0,456 | 0,879 | no disponible | no disponible | 0,989 | 0,962 | 0,904 |

Nota: los datos de Finlex lay y Finna titles para naapuri-reranker-hplt-127M no aparecen en la informacion proporcionada. Los valores de MIRACL* y FSLDR* corresponden a corpus reducidos o con distractores segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float16/bfloat16 (128M de parametros), mas el overhead de activaciones segun el tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers con CrossEncoder (metodo recomendado por el autor); compatible con transformers 4 y 5; requiere `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras concretas. El autor advierte que sentence-transformers 6 ordena los pares por longitud antes de agrupar en lotes; con versiones anteriores, hay que ordenarlos manualmente, ya que rellenar cada lote hasta el par mas largo hacia el modelo unas 4 veces mas lento en sus pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (13 sets fi) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| bge-reranker-v2-m3 | 568M | no disponible | 0,858 | no disponible en la info | Hugging Face (BAAI) |
| naapuri-reranker-hplt-127M | 128M | 512 tokens | 0,847 | Apache 2.0 | Hugging Face (samuli) |

naapuri-reranker-hplt-127M ofrece un rendimiento medio muy cercano a bge-reranker-v2-m3 (0,847 frente a 0,858) con menos de una cuarta parte de los parametros, lo que lo hace mas adecuado para entornos con restricciones de memoria o latencia. En conjuntos concretos como Belebele fi (0,972 frente a 0,969), FSLDR (0,456 frente a 0,451) y SQ keywords (0,962 frente a 0,947) supera al modelo mayor, mientras que en tareas cross-lingues (en→fi, fi→en) y en MIRACL queda por debajo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de ranking, pero las puntuaciones no son probabilidades calibradas; solo sirven para ordenar documentos de una misma consulta.
- Limitaciones de contexto: la secuencia consulta+documento se trunca a 512 tokens; documentos mas largos pierden informacion al final.
- Limitaciones de idioma: optimizado para finlandes; el soporte de ingles es secundario y el rendimiento cross-lingue es inferior al monolingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True` por el codigo propio de HPLT BERT, lo que implica ejecutar codigo remoto.
- Caveats para produccion: usar sentence-transformers 6 o ordenar manualmente los pares por longitud para evitar penalizaciones de velocidad de hasta 4x; verificar compatibilidad de transformers 4 y 5; no usar las puntuaciones como umbrales absolutos de relevancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/naapuri-reranker-hplt-127M
- Modelo base HPLT BERT 2.0 Finnish: https://huggingface.co/HPLT/hplt_bert_base_2_0_fin-Latn
- Modelo de embeddings complementario naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- Reranker de referencia bge-reranker-v2-m3: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Dataset Turku paraphrase corpus: https://huggingface.co/datasets/TurkuNLP/turku_paraphrase_corpus
- Dataset sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
