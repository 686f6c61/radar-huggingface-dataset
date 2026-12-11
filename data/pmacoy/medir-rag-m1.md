# Pmacoy/medir-rag-m1

## Resumen

MedIR-RAG M1 es un artefacto de investigación publicado en Hugging Face por Paulo A. Julio (usuario Pmacoy) en el marco de la asignatura Recuperação de Informação em Bases de Texto del Máster en Engenharia Informática de la Universidade de Évora (curso 2026/2027). No se trata de un modelo de lenguaje en sentido estricto, sino de la primera milestone de un pipeline de recuperación de información biomédica denominado MedIR-RAG: una baseline léxica construida sobre PubMedQA con indexación BM25 mediante Pyserini/Lucene y evaluación con pytrec_eval.

El repositorio documenta la formulación del problema como tarea de recuperación: cada resumen del subconjunto `pqa_labeled` (1000 documentos, concatenación de los campos `CONTEXTS`, excluyendo `LONG_ANSWER`) actúa como documento, las 1000 preguntas del mismo subconjunto actúan como queries y los qrels son binarios con un único documento relevante por pregunta. Opcionalmente se incorporan resúmenes de `pqa_unlabeled` como distractores (hasta 20 000 en los experimentos reportados). La división es 20 % validación para ajuste de hiperparámetros (k1 y b) y 80 % test, con semilla 42.

La relevancia actual del artefacto es fundamentalmente académica y metodológica: sirve como referencia reproducible para pipelines de RAG biomédico y como base para la milestone 2, que añade recuperación densa con bi-encoders, adaptación LoRA, fusión RRF y re-ranking con cross-encoder. No contiene pesos de un modelo fundacional, sino código, configuraciones y resultados de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperación léxica BM25 sobre índice Lucene (Pyserini); no es un modelo neuronal |
| Parametros totales | no disponible (no aplica; el artefacto no contiene pesos de red neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la unidad es el documento indexado, no una ventana de atención) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (inglés; corpus PubMedQA) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio contiene scripts Python (`milestone1_bm25.py`, `milestone2_dense.py`), requirements y artefactos de salida (CSV, JSON, runs TREC) |

## Arquitectura y entrenamiento

La milestone 1 no entrena ningún modelo: implementa un recuperador léxico BM25 con los parámetros k1 y b ajustados mediante grid search sobre el 20 % de validación, usando Pyserini (requiere Java 21) sobre Lucene. El corpus se construye concatenando los `CONTEXTS` de cada resumen de `pqa_labeled`; el `LONG_ANSWER` se excluye deliberadamente por ser la conclusión del resumen y constituir fuga de información. Se evalúan variantes con y sin stemming y con distintos valores de k1 y b, y se genera un run TREC top-100 reutilizado en la milestone 2 para la fusión RRF.

La milestone 2, documentada en la misma model card, sí incorpora componentes neuronales: un bi-encoder zero-shot `BAAI/bge-small-en-v1.5` con pooling CLS y normalización L2 sobre índice FAISS `IndexFlatIP`; un bi-encoder afinado con LoRA (r=16, alpha=32, sobre query/value, MultipleNegativesRankingLoss con negativos in-batch y escala 20) entrenado con 20 000 pares de `pqa_artificial`; una fusión híbrida por Reciprocal Rank Fusion (k=60, top-100 por rama) entre BM25 y el bi-encoder LoRA; y un cross-encoder LoRA sobre PubMedBERT (`microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`, r=16, alpha=32, query/key/value más pooler y cabeza entrenables, pérdida listwise con 1 positivo y 3 negativos difíciles) que reordena el top-50 de la híbrida. Se compara contra el cross-encoder `cross-encoder/ms-marco-MiniLM-L-6-v2` sin entrenar sobre el mismo top-50. Los datos de entrenamiento excluyen cualquier resumen del corpus de evaluación.

## Capacidades

- Recuperación léxica de documentos biomédicos mediante BM25 con hiperparámetros ajustados por validación.
- Indexación de corpus PubMedQA con soporte para distractores adicionales de `pqa_unlabeled` (`--distractors N`).
- Evaluación reproducible con métricas NDCG@5, NDCG@10, MRR@10, MAP y Recall@100 mediante pytrec_eval.
- Generación de runs TREC (top-100) para reutilización en etapas posteriores de fusión.
- Búsqueda densa con bi-encoder BGE-small (zero-shot y con adaptador LoRA) sobre FAISS.
- Fusión híbrida léxico-densa mediante Reciprocal Rank Fusion.
- Re-ranking con cross-encoder basado en PubMedBERT con LoRA.
- Ejecución local sin acceso a Hugging Face Datasets mediante `--local-json ori_pqal.json`.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un componente de recuperación, no un generador.

## Casos de uso

- Construcción de una baseline reproducible de RAG biomédico: sirve como punto de partida para medir la mejora de etapas densas y de re-ranking frente a BM25 puro sobre PubMedQA, con división y semilla documentadas.
- Evaluación comparativa de retrievers en dominio clínico: el pipeline permite contrastar BM25, bi-encoder zero-shot, bi-encoder con LoRA e híbrido RRF bajo las mismas queries y qrels, aislando el efecto de cada componente.
- Docencia y reproducción de experimentos de RI: el repositorio incluye instrucciones exactas (Java 21, requirements, comandos) para replicar grid search, métricas y tests de Wilcoxon en un entorno de asignatura.
- Prototipado de asistentes de literatura científica: el recuperador puede alimentar un generador posterior con pasajes relevantes de PubMedQA, usando el top-100 del run TREC como contexto candidato.
- Ajuste de cross-encoders de dominio biomédico: los adaptadores publicados (`medir-rag-bge-small-lora`, `medir-rag-pubmedbert-ce-lora`) pueden reutilizarse como inicialización para re-ranking en corpus biomédicos similares.
- Análisis de sensibilidad a distractores: la opción `--distractors` permite estudiar cómo degrada el recall al aumentar el corpus de 1000 a 21 000 documentos, un escenario realista de búsqueda en bases bibliográficas.
- Integración en pipelines de CI/CD de investigación: los artefactos de salida (CSV, JSON, runs TREC) facilitan la comparación automática entre versiones del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe las métricas calculadas (NDCG@5, NDCG@10, MRR@10, MAP, Recall@100) y los ficheros donde se almacenan (`results_test_*.csv`, `summary_*.json`, `outputs/m2_*`), pero no incluye los valores obtenidos ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- La milestone 1 (BM25 con Pyserini) es esencialmente CPU-bound: requiere Java 21 headless y memoria suficiente para el índice Lucene de 1000 a 21 000 documentos, sin necesidad de GPU.
- La milestone 2 requiere GPU para el entrenamiento de los adaptadores LoRA (bi-encoder y cross-encoder). La model card indica que los tiempos y la VRAM se registran en `m2_summary_*.json`, pero no publica cifras concretas.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de los modelos base (BGE-small-en-v1.5 y PubMedBERT-base) es previsible que quepan en GPUs de consumo, aunque no se confirma con datos.
- GPUs recomendadas: no disponible.
- Opciones de despliegue: ejecución directa de los scripts Python (`milestone1_bm25.py`, `milestone2_dense.py`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un recuperador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Sistema | Tipo | Corpus | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedIR-RAG M1 (este artefacto) | BM25 + pipeline híbrido con LoRA | PubMedQA (1000 + hasta 20 000 distractores) | no aplica | no disponible | Hugging Face (Pmacoy/medir-rag-m1) |
| Pyserini BM25 estándar | Recuperador léxico | Configurable | no aplica | Apache 2.0 (Pyserini) | Código abierto |
| BGE-small-en-v1.5 | Bi-encoder denso | Genérico (inglés) | 512 tokens | MIT | Hugging Face (BAAI) |
| PubMedBERT | Encoder de dominio biomédico | PubMed | 512 tokens | MIT | Hugging Face (microsoft) |

La comparación directa con otros pipelines RAG biomédicos publicados no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo: no produce respuestas, solo rankings de documentos; cualquier uso como "modelo" de chat o razonamiento es un error de categoría.
- Corpus de evaluación reducido: 1000 documentos y un único documento relevante por query, lo que limita la generalización de las métricas a bases bibliográficas reales.
- Idioma restringido al inglés y dominio restringido a resúmenes biomédicos de PubMedQA.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento.
- Dependencia de Java 21 y Pyserini/Lucene, lo que complica el despliegue en entornos sin JVM.
- Los datos de entrenamiento de la milestone 2 provienen de `pqa_artificial`, un subconjunto generado sintéticamente; puede introducir sesgos de estilo respecto a preguntas reales.
- Riesgo de fuga de información si se modifica la construcción del corpus para incluir `LONG_ANSWER`, que la model card excluye explícitamente.
- No se publican cifras de rendimiento ni comparaciones con baselines externas, lo que impide validar las afirmaciones de mejora del pipeline híbrido.
- Fechas de creación y actualización (noviembre de 2026) posteriores a la fecha actual de referencia habitual, lo que sugiere un repositorio de carácter prospectivo o académico sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Pmacoy/medir-rag-m1
- PubMedQA (Jin et al., 2019): https://pubmedqa.github.io/
- Pyserini (Lin et al., 2021): https://github.com/castorini/pyserini
- pytrec_eval (Van Gysel y de Rijke, 2018): https://github.com/cvangysel/pytrec_eval
- LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- C-Pack / BGE (Xiao et al., 2023): https://arxiv.org/abs/2309.07597
- PubMedBERT (Gu et al., 2021): https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- BGE-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5
- Cross-encoder de referencia: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- DPR (Karpukhin et al., 2020): https://arxiv.org/abs/2004.04906
- RRF (Cormack et al., 2009): https://dl.acm.org/doi/10.1145/1571941.1572114
