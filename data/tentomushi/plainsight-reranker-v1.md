# Tentomushi/plainsight-reranker-v1

## Resumen

Plainsight reranker v1 es un cross-encoder de reordenación (reranking) especializado en literatura científica sobre exoplanetas y ciencia planetaria. Lo desarrolla Tentomushi como segunda etapa del sistema de recuperación aumentada (RAG) Plainsight, y se construye mediante un ajuste fino supervisado de BAAI/bge-reranker-base, un modelo de la familia XLM-RoBERTa con 278 millones de parámetros. Su función es puntuar la relevancia de un pasaje de un artículo de arXiv (categoría astro-ph.EP, 2024 en adelante) respecto a una pregunta formulada por un estudiante.

El modelo resuelve un problema concreto: los sistemas de recuperación híbridos (BM25 más embeddings densos) devuelven los 50 pasajes más prometedores, pero el orden dentro de esa lista no siempre refleja la relevancia real. Este cross-encoder evalúa cada par (pregunta, pasaje) de forma conjunta y reordena esos 50 candidatos. Además, su logit superior se utiliza como mecanismo de abstención: por debajo de 4,957 el sistema responde "no cubierto", lo que permite filtrar preguntas fuera de dominio.

La relevancia actual del modelo radica en su especialización vertical: frente a rerankers genéricos, incorpora vocabulario y patrones de razonamiento propios de la astrofísica planetaria, y demuestra una mejora medible de nDCG@10 sobre el pipeline base. El contexto máximo de entrada es de 512 tokens, con truncado prioritario del pasaje, y la licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (bge-reranker-base), clasificación de secuencias |
| Parametros totales | 278.044.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado prioritario del pasaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe el par (pregunta, pasaje) concatenado y produce un único logit de relevancia, donde valores más altos indican mayor pertinencia. Parte de BAAI/bge-reranker-base, un transformer XLM-RoBERTa de 278 millones de parámetros preentrenado multilingüe y ajustado originalmente para reranking genérico. El ajuste fino se realiza con `AutoModelForSequenceClassification` y tokenización con `truncation="only_second"` y longitud máxima 512.

Los datos de entrenamiento consisten en 69.317 preguntas sintéticas con estilo de estudiante generadas por Claude Haiku 5.5 (tres "voces" de estudiante distintas) sobre 30.815 pasajes del split de entrenamiento. Cada grupo de entrenamiento contiene el pasaje fuente y hasta 7 negativos, extraídos en cada época de los negativos duros de esa pregunta (rangos híbridos 10 a 50, solo artículos de entrenamiento, con logit del reranker base igual o inferior a -6). El 7 % de las preguntas no aporta negativo y no contribuye al gradiente. La pérdida es entropía cruzada softmax sobre cada grupo, con el positivo en primera posición; se usa AdamW con tasa de aprendizaje 2e-5, weight decay 0,01, 5 % de warmup y decaimiento lineal, 8 grupos por paso, autocast fp16 y 3 épocas. La selección de la época se hizo por nDCG@10 máximo en un conjunto de desarrollo con preguntas sintéticas sobre artículos del split de validación, resultando ganadora la época 1 de 3. Las preguntas de evaluación nunca se usaron para selección ni ajuste.

## Capacidades

- Puntuación de relevancia pregunta-pasaje mediante un único logit (mayor es más relevante).
- Reordenación de los 50 mejores pasajes devueltos por un recuperador híbrido (BM25 más embeddings densos).
- Abstención fuera de dominio: el logit superior por debajo de 4,957 indica que la pregunta no está cubierta.
- Especialización en literatura de exoplanetas y ciencia planetaria (arXiv astro-ph.EP, 2024 en adelante).
- Manejo de preguntas con poco solapamiento léxico con el pasaje relevante, donde muestra su mayor ventaja frente al pipeline base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de pares, no un modelo generativo.
- Capacidad multilingüe limitada: solo se declara inglés, aunque el modelo base sea multilingüe.

## Casos de uso

- Búsqueda científica asistida: integrar el modelo como segunda etapa de un RAG sobre arXiv astro-ph.EP para que las respuestas a preguntas de estudiantes se basen en los pasajes más relevantes entre los 50 recuperados, mejorando el nDCG@10 de 0,585 a 0,657.
- Filtrado de preguntas fuera de alcance: usar el logit superior con umbral 4,957 para que el sistema responda "no cubierto" cuando la consulta no trata de ciencia planetaria, evitando respuestas alucinadas sobre temas ajenos.
- Curaduría de corpus para revisión bibliográfica: reordenar pasajes candidatos de decenas de artículos para que un investigador revise primero los más pertinentes a su pregunta concreta.
- Evaluación de recuperadores: emplear el reranker como juez de relevancia en experimentos de ablation sobre componentes de recuperación (BM25, embeddings, híbrido).
- Sistemas de preguntas y respuestas educativas: en un tutor automático de astrofísica, priorizar el material de referencia que se muestra al estudiante junto a la respuesta.
- Deduplicación y priorización en pipelines de ingesta: puntuar pares pregunta-pasaje en lote para seleccionar qué fragmentos de un nuevo artículo entran en el índice de recuperación.
- Detección de cobertura temática: monitorizar la distribución de logits para identificar consultas recurrentes que caen fuera del dominio cubierto y ampliar el corpus en consecuencia.

## Benchmarks y rendimiento

Evaluación sobre un benchmark manual de 111 preguntas de estudiante con al menos un pasaje totalmente relevante, con etiquetas de un evaluador LLM verificadas por un revisor humano (kappa de Cohen 0,604). nDCG@10 con intervalos de confianza bootstrap al 95 %:

| Sistema | nDCG@10 |
|---|---|
| BM25 + embedder Plainsight, sin reranker | 0,585 (0,554 a 0,616) |
| + este reranker | 0,657 (0,626 a 0,687) |
| Pipeline base con bge-reranker-base | 0,607 (0,571 a 0,643) |

Añadir este reranker aporta +0,072 (IC +0,040 a +0,105). El pipeline completo ajustado supera al pipeline base en +0,050 (IC +0,014 a +0,085, p corregida por Holm 0,024), con la mayor ganancia en preguntas con poco solapamiento léxico con el pasaje relevante (+0,118 frente a +0,021 en preguntas de alto solapamiento).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp16 (278 millones de parámetros) más overhead de activaciones y lote; en fp32 rondaría 2,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 4-6 GB de VRAM.
- Opciones de despliegue: transformers (referencia en la model card), text-embeddings-inference (el modelo está marcado como compatible con endpoints), y servidores de inferencia estándar de Hugging Face. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (benchmark Plainsight) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plainsight reranker v1 | 278 M | 512 | 0,657 | MIT | Hugging Face |
| BAAI/bge-reranker-base | 278 M | 512 | 0,607 (en pipeline base) | MIT | Hugging Face |
| BAAI/bge-reranker-large | no disponible | no disponible | no disponible | MIT | Hugging Face |

La comparación directa disponible se limita al modelo base: el reranker ajustado supera al bge-reranker-base en +0,050 de nDCG@10 en el pipeline completo, con mayor ventaja en preguntas de bajo solapamiento léxico. No hay datos publicados que comparen con bge-reranker-large ni con otros rerankers especializados en dominio científico.

## Limitaciones y advertencias

- Los negativos duros se seleccionaron usando los propios logits bajos del reranker base, por lo que son más fáciles que negativos duros reales; el modelo puede estar infraentrenado en discriminaciones difíciles.
- Las preguntas de entrenamiento son sintéticas y provienen de un único generador; el conjunto de desarrollo comparte ese generador y sobreestima el ajuste.
- El benchmark tiene un único autor de preguntas y solo 111 preguntas puntuadas, lo que limita la potencia estadística.
- El logit satura cerca de 10,9: las preguntas de astronomía fuera de ciencia planetaria a menudo puntúan como si estuvieran en dominio, y el umbral de abstención solo detecta 4 de 30 de esas preguntas.
- El texto de los pasajes y las preguntas de evaluación no se distribuyen con el modelo, lo que dificulta la reproducción exacta del benchmark.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- Aunque la licencia es MIT y permite uso comercial, la especialización vertical hace desaconsejable su uso fuera de dominios científico-técnicos sin reevaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tentomushi/plainsight-reranker-v1
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Embedder del sistema Plainsight: https://huggingface.co/Tentomushi/plainsight-embedder-v1
- Repositorio del proyecto Plainsight: https://github.com/Roh-Patel/plainsight
