# victoria-lpt/pubmed-study-type-classifier

## Resumen

El modelo `pubmed-study-type-classifier` es un clasificador de texto biomédico desarrollado por victoria-lpt que predice el diseño de estudio de un artículo científico a partir de su título y resumen. Forma parte de la herramienta `pubmed-appraiser`, cuyo objetivo es evaluar si un estudio de PubMed tiene evidencia suficiente para respaldar sus propias conclusiones. El modelo distingue entre diez tipos de diseño: ensayo aleatorizado, cohorte, casos y controles, transversal, metaanálisis, revisión sistemática, revisión narrativa, ensayo no aleatorizado, informe de caso y estudio preclínico.

A diferencia de los modelos de lenguaje de gran escala, se trata de un pipeline clásico de scikit-learn de aproximadamente 11 MB que combina un vectorizador TF-IDF con regresión logística. Esta elección lo hace extremadamente ligero: se entrena en torno a un minuto en la CPU de un portátil y no requiere GPU para inferencia. El modelo se distribuye con licencia MIT y está pensado como una herramienta de triaje e investigación, no como sustituto de la indexación del NLM ni de la lectura crítica de un revisor.

Su relevancia actual reside en que automatiza un paso previo del flujo de evaluación de evidencia: el diseño de un estudio establece el techo de las afirmaciones que puede hacer, ya que un ensayo puede demostrar causalidad mientras que una encuesta solo puede mostrar asociación. El modelo fue entrenado con 3.960 resúmenes etiquetados a partir de la indexación del NLM y alcanza una precisión del 81,6% en un conjunto de validación retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer + LogisticRegression |
| Parametros totales | no disponible (modelo lineal, 104.038 características TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: título y resumen concatenados) |
| Tipos de cuantizacion | no aplica (modelo lineal, sin cuantización) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | joblib (pickle de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un `Pipeline` de scikit-learn compuesto por dos etapas. La primera es un `TfidfVectorizer` configurado con unigramas y bigramas de palabras, `min_df=2`, `max_df=0.9`, TF sublinear, eliminación de acentos y conversión a minúsculas, lo que produce 104.038 características. La segunda es una `LogisticRegression` con `C=8`, pesos de clase balanceados y 10 clases. El bundle se guardó con scikit-learn 1.9.1.

El entrenamiento no utilizó etiquetado manual. Los indexadores de PubMed del NLM etiquetan los artículos con su tipo de estudio mediante *publication types* y encabezados MeSH de diseño de estudio. Se realizó una búsqueda de PubMed por clase para recopilar artículos con esa indexación, con filtros para excluir categorías solapadas, limitando a artículos en inglés de 2012 a 2025 con resumen y descartando resúmenes de menos de 200 caracteres. El conjunto final contiene 3.960 resúmenes, unos 400 por clase, y el modelo distribuido se reajustó sobre los 3.960 tras la evaluación. El modelo ve únicamente título y resumen, nunca la indexación, de modo que aprende a reconocer el diseño a partir del texto, lo que permite aplicarlo a artículos aún no indexados.

## Capacidades

- Clasificación de diseño de estudio en 10 categorías: `rct`, `cohort`, `case_control`, `cross_sectional`, `meta_analysis`, `systematic_review`, `narrative_review`, `non_randomised_trial`, `case_report` y `preclinical`.
- Predicción de probabilidades por clase mediante `predict_proba`, útil para umbrales de confianza y triaje.
- Procesamiento de texto en inglés a partir de título y resumen concatenados con salto de línea.
- Inferencia en CPU con latencia muy baja y sin requisitos de GPU.
- Entrenamiento reproducible en aproximadamente un minuto en la CPU de un portátil.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; no se han probado otros idiomas.

## Casos de uso

- Triaje de resultados de PubMed: ordenar una lista de artículos por diseño de estudio para que los revisores prioricen ensayos y revisiones sistemáticas frente a informes de caso, usando las probabilidades por clase para segmentar.
- Pre-rellenado de tablas de evidencia: generar automáticamente la columna de diseño de estudio en revisiones sistemáticas y síntesis de evidencia, reduciendo el trabajo manual de extracción.
- Alimentación de la herramienta `pubmed-appraiser`: determinar qué comprobaciones de evidencia aplican a un artículo y qué fuerza puede tener su conclusión, ya que el diseño fija el techo de las afirmaciones.
- Filtrado de literatura en pipelines de vigilancia bibliográfica: descartar o marcar automáticamente resúmenes cuyo diseño no encaja con los criterios de inclusión de una revisión en curso.
- Baseline transparente para investigación en clasificación de texto biomédico: servir como referencia rápida y reproducible frente a modelos transformer de mayor coste en tareas de clasificación de diseño.
- Enrutamiento en herramientas de lectura asistida: enviar los ensayos y metaanálisis a un análisis detallado y los informes de caso a un tratamiento superficial, optimizando recursos de revisión.
- Docencia y formación en medicina basada en la evidencia: mostrar de forma automática el diseño de un artículo para discutir qué tipo de afirmaciones permite.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre una partición estratificada del 20% retenida (792 resúmenes no vistos, `random_state=13`):

| Clase | Precisión | Recall | F1 | n |
|---|---|---|---|---|
| case_control | 0,79 | 0,85 | 0,82 | 80 |
| case_report | 0,92 | 0,98 | 0,95 | 80 |
| cohort | 0,80 | 0,71 | 0,76 | 80 |
| cross_sectional | 0,88 | 0,99 | 0,93 | 80 |
| meta_analysis | 0,80 | 0,88 | 0,83 | 80 |
| narrative_review | 0,81 | 0,78 | 0,79 | 72 |
| non_randomised_trial | 0,75 | 0,58 | 0,65 | 80 |
| preclinical | 0,88 | 0,91 | 0,90 | 80 |
| rct | 0,72 | 0,79 | 0,75 | 80 |
| systematic_review | 0,78 | 0,70 | 0,74 | 80 |
| **Accuracy** | | | **0,816** | 792 |
| **Macro average** | 0,81 | 0,82 | 0,81 | 792 |

Las etiquetas de referencia son la indexación del NLM, que no es perfecta, por lo que parte del error es ruido de etiqueta. Las clases más débiles son los ensayos no aleatorizados (recall 0,58), las revisiones sistemáticas sin metaanálisis (0,70) y los estudios de cohorte (0,71).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta íntegramente en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y en cualquier portátil, dado su tamaño de aproximadamente 11 MB.
- Opciones de despliegue: carga directa con `joblib` en Python, integración en servicios FastAPI o Flask, o uso dentro de la CLI de `pubmed-appraiser`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos transformer.
- Latencia y throughput: no se han publicado cifras concretas; el entrenamiento completo tarda en torno a un minuto en la CPU de un portátil, lo que sugiere una inferencia por artículo del orden de milisegundos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo se sitúa frente a alternativas como PubMedBERT o clasificadores basados en transformers biomédicos, que ofrecen mayor capacidad de representación pero requieren GPU y tiempos de entrenamiento e inferencia muy superiores. La ventaja del modelo aquí descrito es su transparencia, su tamaño de 11 MB, su entrenamiento en un minuto y su licencia MIT, a costa de una menor precisión potencial en clases difíciles como los ensayos no aleatorizados.

| Criterio | Este modelo | PubMedBERT (referencia) | Clasificador TF-IDF genérico |
|---|---|---|---|
| Parámetros | Modelo lineal, 104.038 características | ~110 M | Variable |
| Contexto | Título y resumen | Hasta 512 tokens | Título y resumen |
| Licencia | MIT | MIT | Variable |
| Requisito de GPU | No | Recomendada | No |
| Precisión reportada | 0,816 (accuracy) | No disponible en esta ficha | No disponible en esta ficha |

## Limitaciones y advertencias

- Solo cubre resúmenes en inglés de 2012 a 2025; no se han probado artículos anteriores, en otros idiomas, preprints ni resúmenes de congresos.
- Solo distingue diez clases; la aleatorización mendeliana y los estudios de precisión diagnóstica se reconocen mediante reglas de redacción en `pubmed-appraiser`, no por este modelo, y cualquier otro tipo (editoriales, guías, estudios cualitativos) se fuerza a una de las diez categorías.
- Las etiquetas de referencia provienen de la indexación del NLM, que contiene ruido; parte del error reportado es atribuible a esta etiqueta imperfecta.
- Riesgo de clasificación errónea en clases con recall bajo: ensayos no aleatorizados (0,58), revisiones sistemáticas sin metaanálisis (0,70) y cohortes (0,71).
- No debe usarse para decisiones clínicas ni como sustituto de la indexación del NLM o de la lectura de los métodos por parte de un revisor.
- Los archivos joblib son pickles y pueden ejecutar código al cargarse; debe verificarse el SHA-256 (`24c5200cff4ca0e3b351911f6faf9507d2de2158bf4734b1ffcad6a5c433fab5`) antes de cargarlos.
- Requiere scikit-learn 1.9.1 para evitar advertencias de deserialización.
- La licencia MIT permite uso comercial, pero la ausencia de validación en dominios distintos al de los resúmenes de PubMed limita su generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/pubmed-study-type-classifier
- Repositorio GitHub de pubmed-appraiser: https://github.com/victoria-lpt/pubmed-appraiser
- Demo Space: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Release de modelos v1: https://github.com/victoria-lpt/pubmed-appraiser/releases/tag/models-v1
