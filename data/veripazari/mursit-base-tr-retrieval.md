# veripazari/Mursit-Base-TR-Retrieval

## Resumen

Mursit-Base-TR-Retrieval es un modelo de embeddings (sentence-transformers) orientado a recuperación de información densa, desarrollado originalmente por newmindai y archivado con documentación en turco por VeriPazarı. Se basa en ModernBERT-base (155,6 M de parámetros) y ha sido preentrenado desde cero sobre un corpus mayoritariamente turco de unos 112,7 mil millones de tokens, con un componente legal significativo (Yargıtay, Danıştay y tesis doctorales del repositorio YÖKTEZ). Resuelve el problema de la búsqueda semántica en turco, un idioma con escasa representación en modelos de embeddings de alta calidad, y lo hace con especial énfasis en el dominio jurídico turco.

El modelo produce vectores de 768 dimensiones con una longitud máxima de secuencia de 1024 tokens. La fase de post-entrenamiento se realizó sobre MS MARCO-TR (920.106 tripletas) mediante aprendizaje contrastivo con la pérdida CachedGISTEmbedLoss guiada por BGE-M3. Su relevancia actual radica en que demuestra que un modelo MLM entrenable con arquitectura ModernBERT puede servir de base eficaz para tareas de recuperación, con un MTEB-Türkçe de 55,86 y una puntuación específica en el dominio legal de 47,52.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (encoder bidireccional, atención local/global alternante, RMSNorm, GeGLU, RoPE) |
| Parametros totales | 155.649.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | ONNX y safetensors disponibles; no se detallan cuantizaciones específicas (INT8/FP16) en la información proporcionada |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

Datos adicionales de arquitectura: 22 capas transformer, dimensión oculta 768, tamaño FFN 1152, 12 cabezas de atención de 64 dimensiones, ventana deslizante de 128 tokens en capas locales, vocabulario de 59.008 tokens con tokenizador BPE optimizado para turco.

## Arquitectura y entrenamiento

El modelo emplea ModernBERT, un encoder bidireccional con atención local y global alternante para procesar contexto largo de forma eficiente, normalización RMSNorm pre-capa, activación GeGLU en las capas MLP y embeddings posicionales rotatorios (RoPE) con θ=10.000. El tokenizador es un BPE con pre-tokenización estilo Llama, entrenado específicamente sobre datos web y documentos legales turcos para capturar la morfología aglutinante del idioma.

El preentrenamiento se llevó a cabo desde cero con MLM (probabilidad de enmascaramiento del 15%, estrategia 80-10-10) sobre 112,7 mil millones de tokens: 3,43 B tokens de Yargıtay (10,3 M de secuencias), 0,11 B de Danıştay (151 K secuencias), 9,61 B de tesis de YÖKTEZ tras OCR (21,1 M de secuencias) y 96,17 B de turco general procedente de FineWeb2 y CulturaX (212 M de secuencias). Se aplicó deduplicación semántica con SemHash, filtrado de calidad FineWeb y empaquetado de páginas para YÖKTEZ. El entrenamiento se ejecutó en el supercomputador MareNostrum 5 ACC (BSC) con 64 GPU NVIDIA H100 de 64 GB distribuidas en 16 nodos, interconexión InfiniBand de 800 Gb/s y NVLink intra-nodo, usando MosaicML Composer, optimizador Decoupled StableAdamW, tasa de aprendizaje 5×10⁻⁴ con warmup_stable_decay y precisión mixta BF16.

El post-entrenamiento para embeddings se realizó con Sentence Transformers sobre MS MARCO-TR (920.106 tripletas), con CachedGISTEmbedLoss guiado por BGE-M3 (568 M de parámetros, embeddings de 1024 dimensiones), optimizador AdamW (lr 2×10⁻⁵, weight decay 0,01) y 4 GPU H100 en un único nodo con NVLink.

## Capacidades

- Generación de embeddings de 768 dimensiones para similitud semántica y recuperación densa.
- Recuperación de información (dense retrieval) en turco e inglés.
- Búsqueda semántica especializada en documentos legales turcos (jurisprudencia, doctrina, tesis).
- Extracción de características (feature-extraction) para pipelines de NLP.
- Soporte de similitud entre frases y ranking de pasajes.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Exportación a ONNX para despliegue en entornos sin GPU o con aceleración específica.
- No dispone de tool calling, modo de razonamiento, capacidades de agente, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda jurídica en jurisprudencia turca: indexar sentencias de Yargıtay y Danıştay como vectores de 768 dimensiones y recuperar los precedentes más relevantes para una consulta en lenguaje natural, aprovechando que el preentrenamiento incluyó 3,54 B de tokens de estas fuentes.
- Sistemas RAG sobre legislación y doctrina: usar el modelo como retriever en un pipeline de generación aumentada para responder preguntas sobre normativa turca, con 1024 tokens de contexto por pasaje.
- Búsqueda semántica en repositorios de tesis: indexar las 21,1 M de secuencias de YÖKTEZ procesadas durante el entrenamiento para localizar trabajos académicos por similitud temática.
- Deduplicación y clustering documental: agrupar documentos legales o web turcos por similitud coseno de sus embeddings para detectar duplicados o construir taxonomías.
- Clasificación y enrutamiento de consultas: calcular la similitud entre una consulta de usuario y un conjunto de categorías predefinidas para dirigirla al departamento o base de conocimiento adecuada.
- Recomendación de contenido en turco: generar embeddings de artículos, noticias o productos y recomendar ítems similares mediante búsqueda vectorial en bases como FAISS o Qdrant.
- Filtrado de calidad y moderación semántica: comparar textos contra un conjunto de referencia de contenido permitido o prohibido usando la similitud de embeddings.
- Evaluación de similitud entre pares de frases en inglés y turco, gracias al soporte bilingüe declarado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MTEB-Türkçe (score global) | 55,86 |
| Puntuación en dominio legal (Hukuk Skoru) | 47,52 |

La model card indica que el modelo supera a modelos MLM en la comparativa de Hukuk Skoru frente a MTEB Skoru, pero no se proporcionan resultados desglosados por tarea (ndcg@10, mrr@10, map@100) ni comparaciones numéricas con modelos concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,31 GB para los pesos (155,6 M de parámetros × 2 bytes), más overhead de activaciones y batch; en la práctica, entre 1 y 2 GB para batches pequeños.
- En cuantización INT8: alrededor de 0,16 GB de pesos; en ONNX Runtime puede ejecutarse en CPU con latencias moderadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha entrenado en H100 de 64 GB, pero para inferencia bastan RTX 3060, RTX 4090, A10, L4 o T4.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (TGI), ONNX Runtime, Hugging Face Inference Endpoints; también es compatible con bases vectoriales como FAISS, Qdrant, Milvus o pgvector.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el tamaño (155 M) y la longitud máxima de 1024 tokens, se espera un throughput alto en GPU consumer y aceptable en CPU con ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| Mursit-Base-TR-Retrieval | 155,6 M | 1024 | 768 | Apache 2.0 | ModernBERT, foco legal turco, MTEB-TR 55,86 |
| BGE-M3 | 568 M | 8192 | 1024 | MIT | Multilingüe, usado como guía en el entrenamiento |
| Multilingual-E5-large | 560 M | 512 | 1024 | MIT | Multilingüe, referencia común en retrieval |
| Turkish embedding models (p. ej. emrecan/bert-base-turkish-cased-mean-nli-stsb-tr) | ~110 M | 512 | 768 | Apache 2.0 / MIT | BERT base turco, sin especialización legal |

No se dispone de comparativas numéricas publicadas frente a estos modelos en la información proporcionada; la model card solo muestra una visualización gráfica sin valores tabulados.

## Limitaciones y advertencias

- Sesgos: el corpus de preentrenamiento está dominado por fuentes legales turcas (Yargıtay, Danıştay, YÖKTEZ) y web general; puede infrarrepresentar registros coloquiales, dialectos o dominios técnicos no legales.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero los sistemas RAG que lo usen pueden recuperar pasajes irrelevantes si la consulta cae fuera del dominio entrenado.
- Limitación de contexto: 1024 tokens; documentos más largos deben dividirse en fragmentos, lo que puede perder contexto entre pasajes.
- Idioma: soporte declarado para turco e inglés, pero el entrenamiento es mayoritariamente turco; el rendimiento en inglés no está cuantificado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft; no obstante, el modelo es un archivo de documentación en turco de VeriPazarı sobre el original de newmindai, por lo que conviene verificar la procedencia de los pesos.
- Caveat de producción: el modelo está pensado para retrieval; no debe usarse para generación, clasificación zero-shot sin ajuste ni tareas que requieran razonamiento.
- La información de benchmarks es escasa (solo dos métricas agregadas); no hay desglose por tarea ni evaluación en inglés, lo que dificulta validar su comportamiento fuera del dominio legal turco.

## Enlaces

- Hugging Face (archivo VeriPazarı): https://huggingface.co/veripazari/Mursit-Base-TR-Retrieval
- Hugging Face (original newmindai): https://huggingface.co/newmindai/Mursit-Base-TR-Retrieval
- Modelo base: https://huggingface.co/newmindai/Mursit-Base
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Demo en Hugging Face Space (Mizan): https://huggingface.co/spaces/newmindai/Mizan
- Plataforma VeriPazarı: https://veripazari.com.tr
- Dataset MS MARCO-TR: https://huggingface.co/datasets/newmindai/ms-marco-turkish-triplets
- Dataset EuroHPC-Legal: https://huggingface.co/datasets/newmindai/EuroHPC-Legal
- Paper ModernBERT (arXiv:2402.03216): https://arxiv.org/abs/2402.03216
- Paper referenciado (arXiv:2601.16018): https://arxiv.org/abs/2601.16018
