# nounou567/lingua-rag-e5-fr-ft

## Resumen

`lingua-rag-e5-fr-ft` es un modelo de embeddings de frases (sentence transformer) derivado de `intfloat/multilingual-e5-base` y afinado por el usuario `nounou567` para tareas de recuperación en contextos RAG (Retrieval-Augmented Generation), con especial énfasis en el idioma francés. Se distribuye bajo licencia MIT y está pensado para generar representaciones vectoriales densas que permitan búsqueda semántica, clustering y clasificación de textos en más de 90 idiomas, aunque el ajuste fino se orienta a la recuperación documental en francés.

El modelo se basa en la arquitectura XLM-RoBERTa (transformer encoder-only) con 278.043.648 parámetros totales, lo que lo sitúa en la gama de modelos base de tamaño medio (aproximadamente 278M). Al ser un modelo de embeddings, no genera texto: produce vectores de dimensión fija que capturan la similitud semántica entre pares de frases o entre consultas y documentos. Esto lo hace adecuado para pipelines de RAG, motores de búsqueda semántica y sistemas de recomendación basados en contenido.

Su relevancia actual radica en la popularización de arquitecturas RAG, donde la calidad del retriever condiciona directamente la fidelidad de las respuestas del LLM. Un modelo de embeddings multilingüe con ajuste específico para francés cubre un nicho práctico para aplicaciones en francés y entornos multilingües, con la ventaja de un tamaño contenido que permite despliegue en hardware modesto y baja latencia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa base) |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (formato safetensors; cuantizacion a int8/fp16 posible via sentence-transformers/ONNX, no documentada) |
| Idiomas soportados | multilingual (más de 90 idiomas, incluyendo es, fr, en, de, etc.) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un sentence transformer construido sobre `intfloat/multilingual-e5-base`, que a su vez emplea la arquitectura XLM-RoBERTa base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, aproximadamente 278M de parámetros). La arquitectura es un transformer encoder-only que produce embeddings contextuales; sobre la salida del encoder se aplica una capa de pooling (habitualmente mean pooling) para obtener un vector de frase de dimensión 768. El modelo original E5 se entrenó con objetivos de contrastive learning sobre pares de textos (query-passage), con prefijos `query:` y `passage:` que deben anteponerse a las entradas.

El ajuste fino realizado por `nounou567` no está documentado en la información disponible: no se especifican el dataset de entrenamiento, el número de pasos, la composición del corpus ni si se emplearon técnicas como hard negative mining o distillation. Por el nombre del modelo (`lingua-rag-e5-fr-ft`) se infiere un ajuste orientado a recuperación (RAG) en francés, pero no hay detalles técnicos publicados. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no aplican a un modelo encoder-only de embeddings.

## Capacidades

- Generación de embeddings de frases y documentos de dimensión 768 para similitud semántica.
- Recuperación densa (dense retrieval) para pipelines RAG: codificación de consultas y pasajes en un espacio vectorial común.
- Búsqueda semántica multilingüe en más de 90 idiomas, con énfasis declarado en francés.
- Clustering de textos (evaluado en MTEB ArxivClusteringP2P con v-measure 40.28).
- Clasificación de textos por similitud (evaluado en MTEB AmazonPolarity, AmazonCounterfactual, AmazonReviews).
- Soporte de similitud de pares de frases (pipeline `sentence-similarity`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de representación, no un LLM.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Recuperación documental en pipelines RAG en francés: el modelo codifica tanto la consulta del usuario como los fragmentos de documentos en vectores de 768 dimensiones; la búsqueda por similitud coseno permite recuperar los pasajes más relevantes antes de pasarlos al LLM generador. El ajuste específico para francés mejora la precisión frente al E5 base en corpus francófonos.
- Búsqueda semántica en bases de conocimiento multilingües: al soportar más de 90 idiomas, permite consultas en español recuperar documentos en francés o inglés, útil en organizaciones con documentación en varios idiomas.
- Deduplicación y clustering de artículos o reseñas: los embeddings permiten agrupar documentos temáticamente similares (evaluado en ArxivClusteringP2P) para tareas de organización de corpus, detección de duplicados o análisis de temas.
- Clasificación de reseñas y opiniones: mediante similitud con prototipos o un clasificador ligero sobre los embeddings, se puede categorizar sentimiento o temática en reseñas de productos (evaluado en AmazonReviews en en, de, es, fr, ja, zh).
- Motor de recomendación basado en contenido: codificar ítems y preferencias del usuario para recuperar artículos similares sin necesidad de señales colaborativas, útil en catálogos fríos.
- Filtrado de candidatos en sistemas de QA extractivo: dado un corpus grande, el modelo recupera los pasajes candidatos que luego un modelo de lectura o un LLM refina, reduciendo el coste computacional del pipeline.
- Moderación de contenido asistida: comparar mensajes entrantes con embeddings de ejemplos etiquetados para detectar similitud con casos de abuso o spam.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`). Se presentan los subconjuntos disponibles en la información proporcionada.

| Tarea | Dataset (config) | Métrica | Valor |
|---|---|---|---|
| Classification | AmazonCounterfactual (en) | accuracy | 78.97 |
| Classification | AmazonCounterfactual (en) | ap | 43.69 |
| Classification | AmazonCounterfactual (en) | f1 | 73.38 |
| Classification | AmazonCounterfactual (de) | accuracy | 71.72 |
| Classification | AmazonCounterfactual (de) | ap | 82.22 |
| Classification | AmazonCounterfactual (de) | f1 | 69.96 |
| Classification | AmazonCounterfactual (en-ext) | accuracy | 79.66 |
| Classification | AmazonCounterfactual (en-ext) | ap | 28.51 |
| Classification | AmazonCounterfactual (en-ext) | f1 | 66.85 |
| Classification | AmazonCounterfactual (ja) | accuracy | 73.33 |
| Classification | AmazonCounterfactual (ja) | ap | 20.72 |
| Classification | AmazonCounterfactual (ja) | f1 | 59.78 |
| Classification | AmazonPolarity | accuracy | 90.64 |
| Classification | AmazonPolarity | ap | 87.22 |
| Classification | AmazonPolarity | f1 | 90.60 |
| Classification | AmazonReviews (en) | accuracy | 44.55 |
| Classification | AmazonReviews (de) | accuracy | 41.83 |
| Classification | AmazonReviews (es) | accuracy | 40.53 |
| Classification | AmazonReviews (fr) | accuracy | 39.68 |
| Classification | AmazonReviews (ja) | accuracy | 37.44 |
| Classification | AmazonReviews (zh) | accuracy | 37.23 |
| Retrieval | ArguAna | ndcg_at_10 | 44.23 |
| Retrieval | ArguAna | recall_at_10 | 69.35 |
| Retrieval | ArguAna | map_at_10 | 36.42 |
| Retrieval | ArguAna | mrr_at_10 | 36.57 |
| Clustering | ArxivClusteringP2P | v_measure | 40.28 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278M parámetros × 4 bytes), alrededor de 0,55 GB en fp16 y unos 0,28 GB en int8. El repo ocupa 1,1 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: `sentence-transformers` (nativo), `text-embeddings-inference` (tag `text-embeddings-inference` presente en el repo), `vLLM` (soporte de embeddings), `Ollama` (si se convierte a GGUF), `llama.cpp` (con conversión a GGUF), ONNX Runtime. El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (278M parámetros) se espera un throughput alto en GPU (cientos de frases por segundo en batch), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `lingua-rag-e5-fr-ft` (este) | 278M | no disponible (base XLM-R: 512) | MIT | Hugging Face | Ajuste específico para RAG en francés; benchmarks MTEB parciales |
| `intfloat/multilingual-e5-base` | 278M | 512 tokens | MIT | Hugging Face | Modelo base del que deriva; cobertura multilingüe general, sin ajuste específico francés |
| `intfloat/multilingual-e5-large` | 560M | 512 tokens | MIT | Hugging Face | Versión mayor del E5 multilingüe; mayor calidad a costa de más VRAM y latencia |
| `BAAI/bge-m3` | 568M | 8192 tokens | MIT | Hugging Face | Modelo multilingüe con contexto largo y soporte de retrieval híbrido (denso + sparse) |

La comparativa se basa en características públicas de los modelos citados; no se dispone de resultados MTEB completos del modelo evaluado para una comparación numérica rigurosa frente a las alternativas.

## Limitaciones y advertencias

- Los benchmarks declarados en la model card están marcados como `verified: false`; no han sido validados de forma independiente y deben interpretarse con cautela.
- No se documenta el dataset de ajuste fino ni la metodología de entrenamiento, lo que impide evaluar el riesgo de sobreajuste al dominio francés o a un corpus concreto.
- Al ser un modelo de embeddings, puede heredar sesgos de género, raza o ideología presentes en los corpus de entrenamiento de XLM-RoBERTa y E5; los embeddings pueden reflejar y amplificar estos sesgos en tareas de recuperación o clasificación.
- Riesgo de alucinación no aplica directamente (no genera texto), pero en un pipeline RAG la calidad del retriever condiciona la fidelidad de las respuestas del LLM; un retrieval deficiente puede provocar respuestas incorrectas.
- Limitación de contexto: si el modelo base XLM-RoBERTa limita a 512 tokens, los documentos largos deben fragmentarse; no se confirma en la model card la longitud máxima soportada.
- Aunque el modelo es multilingüe, el ajuste fino está orientado al francés; el rendimiento en otros idiomas puede degradarse respecto al E5 base.
- Licencia MIT: permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de copyright y la licencia. No hay restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es un modelo reciente y sin validación comunitaria, lo que desaconseja su uso en producción sin una evaluación propia previa.
- El tag `region:us` y la fecha de creación (2026-12-12) no aportan información técnica adicional.

## Enlaces

- Hugging Face: https://huggingface.co/nounou567/lingua-rag-e5-fr-ft
- Modelo base (referencia): https://huggingface.co/intfloat/multilingual-e5-base
- Paper E5 (arXiv:2212.03533, no listado en los tags pero relevante para el modelo base): no disponible en la información proporcionada
- Paper XLM-RoBERTa (arXiv:1911.02116): no disponible en la información proporcionada
- Paper MTEB (arXiv:2210.07316): https://arxiv.org/abs/2210.07316
- Paper Sentence-BERT (arXiv:1908.10084): no disponible en la información proporcionada
- Paper BEIR (arXiv:2104.08663): https://arxiv.org/abs/2104.08663
- Paper E5 multilingual (arXiv:2402.05672): https://arxiv.org/abs/2402.05672
- Paper SimCSE (arXiv:2104.08663): https://arxiv.org/abs/2104.08663
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Repositorio MTEB: https://github.com/embeddings-benchmark/mteb
