# Tuibingu03/sbert-mast-dyncluster-event

## Resumen

`Tuibingu03/sbert-mast-dyncluster-event` es un modelo de embeddings de frases en vietnamita obtenido al hacer fine-tuning del encoder `bkai-foundation-models/vietnamese-bi-encoder` (familia RoBERTa) con un mecanismo de aprendizaje contrastivo denominado MAST (CustomContrastiveLoss_S con dos ramas GCN, `tau=0.05`, `gamma=2.0`) y una etapa de agrupamiento selectivo dinámico con umbral de coseno `cos_thr=0.72`. El objetivo es la agrupación de eventos en noticias en vietnamita: dado un conjunto de titulares o fragmentos noticiosos, el modelo produce representaciones vectoriales que permiten decidir qué piezas cubren el mismo evento.

El modelo tiene 134.998.272 parámetros y un repositorio de 0,5 GB en formato safetensors, integrado con la librería `sentence-transformers` y con la pipeline `sentence-similarity`. Se publica bajo el identificador `Tuibingu03`, sin descargas ni likes registrados en el momento de la consulta, y la licencia no está declarada en la información disponible.

Su relevancia radica en que aborda una tarea concreta (event clustering en vietnamita) con métricas de recuperación, emparejamiento y clustering publicadas por el autor, lo que lo hace directamente evaluable para pipelines de agregación de noticias y deduplicación de contenidos en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (encoder bi-direccional) con fine-tuning contrastivo MAST y dos ramas GCN |
| Parametros totales | 134.998.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bkai-foundation-models/vietnamese-bi-encoder`, un encoder de la familia RoBERTa entrenado para vietnamita, y lo somete a un fine-tuning contrastivo con la variante MAST: una función de pérdida `CustomContrastiveLoss_S` con parámetros `tau=0.05` y `gamma=2.0`, combinada con dos ramas de red neuronal de grafos (GCN). El checkpoint final corresponde al paso 650 ("Best Checkpoint - Step 650").

Sobre las representaciones resultantes se aplica una fase de Dynamic Selective Clustering con umbral de similitud de coseno `cos_thr=0.72`, que decide dinámicamente qué pares de documentos se agrupan como el mismo evento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (en un modelo de embeddings contrastivo no serían el mecanismo habitual).

## Capacidades

- Generación de embeddings de frases y documentos en vietnamita para similitud semántica (`sentence-similarity`).
- Recuperación de documentos relevantes ante una consulta (retrieval), con métricas publicadas de MAP, MRR, P@1 y R@10.
- Emparejamiento por pares (pairwise) para decidir si dos piezas noticiosas describen el mismo evento.
- Agrupamiento (clustering) de eventos mediante Dynamic Selective Clustering con umbral de coseno configurable (`cos_thr=0.72`).
- Integración nativa con `sentence-transformers` y con la pipeline `sentence-similarity` de Hugging Face.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Agregación de noticias por evento: el modelo vectoriza titulares y cuerpos de noticias en vietnamita y agrupa los que cubren el mismo suceso aplicando el umbral de coseno `cos_thr=0.72`, lo que permite construir un feed de eventos deduplicado a partir de múltiples fuentes.
- Deduplicación de contenidos en un CMS o agregador: al comparar embeddings de artículos entrantes contra el índice existente, se detectan republicaciones y reescrituras del mismo evento antes de publicarlas.
- Búsqueda semántica en un archivo histórico de noticias: con las métricas de retrieval publicadas (MAP 0,9607; R@10 0,9710), el modelo sirve como motor de recuperación para consultas en vietnamita sobre una base documental.
- Seguimiento de temas y alertas: agrupar en tiempo real las noticias que llegan sobre un evento emergente y activar alertas cuando el tamaño del clúster supera un umbral, usando la similitud de coseno entre embeddings.
- Análisis de cobertura mediática: agrupar los artículos de un periodo por evento y medir cuántas piezas dedica cada medio a cada suceso, aprovechando las métricas de clustering (ARI 0,8930; NMI 0,9841; BCubed_F1 0,9409).
- Construcción de datasets de eventos para entrenamiento posterior: usar el clustering del modelo para etiquetar automáticamente conjuntos de noticias por evento y generar corpus etiquetados para otras tareas de NLP en vietnamita.
- Moderación y detección de campañas coordinadas: al agrupar contenidos casi idénticos por evento, se pueden identificar publicaciones repetidas de forma coordinada en un flujo de contenidos en vietnamita.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test (Best Checkpoint, paso 650):

| Grupo | Metrica | Valor |
|---|---|---|
| Retrieval | MAP | 0.9607 |
| Retrieval | MRR | 0.9889 |
| Retrieval | P@1 | 0.9825 |
| Retrieval | R@10 | 0.9710 |
| Pairwise | pair_AP | 0.9333 |
| Pairwise | pair_F1 | 0.8866 |
| Pairwise | cos(same / diff) | 0.769 / 0.046 |
| Clustering | ARI | 0.8930 |
| Clustering | NMI | 0.9841 |
| Clustering | BCubed_F1 | 0.9409 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 134.998.272 parámetros en safetensors (0,5 GB de repositorio), la inferencia en fp32 requiere aproximadamente 0,54 GB solo de pesos, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño de pesos (0,5 GB).
- Opciones de despliegue: `sentence-transformers` (librería declarada), pipeline `sentence-similarity` de Hugging Face y endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tuibingu03/sbert-mast-dyncluster-event` | 134.998.272 | No disponible | MAP 0,9607; ARI 0,8930; NMI 0,9841 (test propio) | No disponible | Hugging Face, 0 descargas |
| `bkai-foundation-models/vietnamese-bi-encoder` (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos de sentence-similarity en vietnamita | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base `bkai-foundation-models/vietnamese-bi-encoder`, del que este modelo deriva mediante fine-tuning, pero no se aportan métricas del base para comparar.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar el repositorio antes de desplegarlo en producción.
- Modelo especializado en vietnamita (`vi`): no hay evidencia de rendimiento en otros idiomas.
- Entrenado y evaluado para agrupación de eventos noticiosos: su uso fuera de ese dominio (otros géneros textuales, otros idiomas) no está validado.
- Las métricas publicadas provienen de un conjunto de test propio del autor y no de un benchmark estándar independiente, por lo que pueden no ser directamente comparables con otros modelos.
- No se documenta la longitud máxima de contexto del encoder, lo que limita saber qué tamaño de documento se puede vectorizar sin truncar.
- Riesgo de alucinación: no aplica en sentido generativo (es un encoder de embeddings), pero sí existe riesgo de falsos positivos en el agrupamiento si el umbral `cos_thr=0.72` no se ajusta al dominio.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que impide evaluar sesgos de dominio o de fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Tuibingu03/sbert-mast-dyncluster-event
- Modelo base: https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder
- Librería sentence-transformers: https://www.sbert.net/
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos asociados a este modelo.
