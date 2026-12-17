# SujalBajra/colbert-mbert-newari

## Resumen

`SujalBajra/colbert-mbert-newari` es un modelo de recuperación de información densa basado en ColBERT (late interaction) y ajustado por el autor SujalBajra a partir de `google-bert/bert-base-multilingual-cased`. No es un modelo generativo: transforma consultas y documentos en secuencias de vectores densos de 128 dimensiones y calcula la similitud mediante el operador MaxSim, siguiendo el paradigma ColBERT original (arXiv:1908.10084) y su versión eficiente PLAID (arXiv:2101.06983). El nombre sugiere un ajuste orientado al idioma newari (newar), aunque la model card no lo confirma explícitamente.

El modelo se distribuye con la librería PyLate (LightOn) y está pensado para indexación y recuperación de documentos con FastPLAID, o para reordenar (reranking) resultados de una primera etapa de búsqueda. Su tamaño es contenido: unos 177,8 millones de parámetros totales y 0,7 GB en el repositorio, lo que permite desplegarlo en hardware modesto.

Su relevancia es limitada pero concreta: cubre un nicho poco atendido (recuperación multilingüe con posible foco en newari) y sirve como ejemplo de ajuste de ColBERT con la pérdida CachedContrastive sobre un conjunto de datos muy pequeño (1.500 muestras). No hay descargas ni "likes" registrados en el Hub, por lo que debe tratarse como un modelo experimental sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (BertModel) + capa densa 768→128, esquema ColBERT (late interaction) |
| Parámetros totales | 177.854.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 255 tokens de secuencia máxima; 256 tokens para documentos y 32 tokens para consultas |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo base multilingüe: `bert-base-multilingual-cased`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimensionalidad de salida | 128 por token |
| Función de similitud | MaxSim |
| Librería | PyLate |
| Tamaño del repositorio | 0,7 GB |
| Modelo base | google-bert/bert-base-multilingual-cased (revisión 3f076fdb1ab68d5b2880cb87a0886f315b8146f8) |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La arquitectura es un `ColBERT` compuesto por un `BertModel` con `max_seq_length` de 255 y `do_lower_case=False`, seguido de una capa `Dense` con 768 entradas, 128 salidas, sin sesgo, activación identidad y sin conexión residual. Cada token de la entrada produce un vector de 128 dimensiones; la puntuación entre consulta y documento se obtiene con MaxSim (suma, para cada token de consulta, del máximo producto escalar con los tokens del documento). Esta formulación permite representaciones multi-vector y recuperación con índice PLAID/FastPLAID.

El ajuste se realizó con `generated_from_trainer` sobre un conjunto de datos de 1.500 muestras con columnas `query` y `positive` (el resto de columnas no está documentado en la información disponible) y la pérdida `CachedContrastive`. No se indica el número de épocas, la tasa de aprendizaje, el hardware de entrenamiento ni si hubo aumento de datos. Tampoco se documenta el proceso de selección del corpus ni la composición lingüística del mismo, pese al nombre del modelo.

## Capacidades

- Generación de embeddings multi-vector por token para consultas y documentos (128 dimensiones por token).
- Recuperación densa de documentos mediante índice PLAID (FastPLAID) con búsqueda eficiente por MaxSim.
- Reranking de resultados de una primera etapa de recuperación sin necesidad de construir índice.
- Procesamiento de consultas cortas (hasta 32 tokens) y documentos de hasta 256 tokens.
- Capacidad multilingüe heredada del modelo base `bert-base-multilingual-cased` (no se detalla la cobertura efectiva tras el ajuste).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus multilingües: indexar documentos con PLAID y recuperar los k más relevantes para consultas cortas; adecuado por su representación multi-vector y su bajo coste de inferencia.
- Reranking en pipelines de búsqueda híbrida: usar `rank.rerank` sobre los candidatos de un retriever léxico (BM25) o denso de primera etapa para mejorar la precisión en el top-k.
- Recuperación en idiomas de bajos recursos: el nombre del modelo apunta a newari; puede emplearse para explorar búsqueda documental en ese idioma, aunque la cobertura real no está documentada.
- Sistemas de preguntas y respuestas extractivas: recuperar pasajes candidatos antes de pasarlos a un modelo lector o generador.
- Búsqueda en bases de conocimiento internas: indexación de documentación técnica, normativa o registros con consultas de 32 tokens o menos.
- Filtrado y deduplicación de documentos: comparar pares de textos mediante MaxSim para detectar duplicados o near-duplicates en conjuntos multilingües.
- Prototipado de motores de búsqueda en entornos con recursos limitados: el modelo cabe en una GPU de consumo y se integra con PyLate en pocas líneas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,7 GB de pesos más activaciones; en FP16/BF16 alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia por lotes pequeños; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: PyLate (indexación y recuperación con FastPLAID), sentence-transformers para extracción de características, y text-embeddings-inference (el repositorio está marcado como `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; dependen del tamaño del índice PLAID y del lote de consultas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SujalBajra/colbert-mbert-newari | 177,9 M | 256 tokens (doc) / 32 (query) | ColBERT multi-vector, 128 dim | no disponible | Hugging Face (0 descargas) |
| google-bert/bert-base-multilingual-cased | 178 M | 512 tokens | Encoder BERT multilingüe (base) | Apache 2.0 | Hugging Face |
| ColBERTv2 (lightonai) | ~110 M (BERT base) | 512 tokens | ColBERT multi-vector | MIT (según repositorio) | Hugging Face / GitHub |
| Modelos sentence-transformers multilingües (p. ej. paraphrase-multilingual-MiniLM) | 118 M | 128-512 tokens | Embedding único por texto | Apache 2.0 | Hugging Face |

La comparación con ColBERTv2 y con sentence-transformers es aproximada: no hay datos de rendimiento publicados para este modelo que permitan establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sin resultados de benchmarks ni evaluación publicada: no hay evidencia de calidad de recuperación frente a alternativas.
- Entrenamiento con solo 1.500 muestras y pérdida CachedContrastive: riesgo alto de sobreajuste y de generalización pobre fuera del dominio de ajuste.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados: aunque el modelo base es multilingüe, no se especifica qué idiomas cubre el ajuste ni si el newari está realmente representado.
- Límites de longitud estrictos: consultas de 32 tokens y documentos de 256 tokens; textos más largos requieren troceado.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o diálogo.
- Riesgo de sesgos heredados de `bert-base-multilingual-cased` (corpus web multilingüe) y del conjunto de entrenamiento, no analizado.
- Repositorio sin descargas ni validación comunitaria: tratar como experimental y verificar en un conjunto de evaluación propio antes de producción.
- La model card contiene secciones comentadas (uso fuera de alcance, sesgos, recomendaciones) sin contenido, lo que dificulta evaluar los caveats declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SujalBajra/colbert-mbert-newari
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Documentación de PyLate: https://lightonai.github.io/pylate/
- Repositorio PyLate: https://github.com/lightonai/pylate
- FastPLAID: https://github.com/lightonai/fast-plaid
- Modelos PyLate en Hugging Face: https://huggingface.co/models?library=PyLate
- Paper ColBERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper PLAID (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
