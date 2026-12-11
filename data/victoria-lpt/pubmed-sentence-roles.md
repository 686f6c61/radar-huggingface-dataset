# victoria-lpt/pubmed-sentence-roles

## Resumen

`victoria-lpt/pubmed-sentence-roles` es un clasificador de frases para resúmenes (abstracts) biomédicos de PubMed. Su tarea consiste en etiquetar cada frase de un abstract como **background**, **methods**, **results** o **conclusions**, de modo que sea posible localizar los resultados y la conclusión incluso en abstracts sin encabezados estructurados, que son la mayoría de los que devuelve una búsqueda en PubMed. Es el segundo paso de la herramienta [pubmed-appraiser](https://github.com/victoria-lpt/pubmed-appraiser), que comprueba si un estudio dispone de evidencia suficiente para respaldar su propia conclusión.

No se trata de un modelo neuronal ni de un LLM: es un `Pipeline` de scikit-learn de aproximadamente 5,6 MB que combina un `TfidfVectorizer` (unigramas y bigramas, 75.121 características) con una `LogisticRegression` de cuatro clases, más un paso de decodificación ordenada tipo Viterbi. El modelo se entrenó sobre 4.240 abstracts estructurados en inglés (2012-2025) y reporta una accuracy de 0,935 sobre 848 abstracts no vistos (10.899 frases).

Su relevancia práctica es doble: resuelve una tarea de extracción de información muy concreta en el dominio biomédico con un coste computacional mínimo (inferencia en CPU, sin GPU), y lo hace con una licencia MIT que permite uso comercial. Está pensado como componente dentro de un pipeline mayor de evaluación de evidencia científica, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer + LogisticRegression + decodificacion ordenada (Viterbi) |
| Parametros totales | no disponible (modelo clasico; coeficientes de regresion logistica sobre 75.121 caracteristicas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion frase a frase; la decodificacion opera sobre el abstract completo) |
| Tipos de cuantizacion | no aplica (no es un modelo neuronal; no hay pesos en coma flotante de bajo bit) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (pickle de scikit-learn); guardado con scikit-learn 1.9.1 |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal clásico sobre representación TF-IDF. Cada frase se transforma sustituyendo todos los números por el token `__num__` y añadiendo tokens de posición: la décima parte del abstract en la que cae y si es la primera o la última frase. El `TfidfVectorizer` extrae unigramas y bigramas con `min_df=3`, `max_df=0.5` y TF sublinear, generando 75.121 características. La `LogisticRegression` (C=4, cuatro clases) produce probabilidades por frase, y una decodificación de Viterbi selecciona la secuencia de etiquetas más probable que nunca retrocede en el orden background → methods → results → conclusions. Esto evita que una frase anómala salte hacia atrás a "methods" en mitad de los resultados.

El entrenamiento no usó etiquetado manual. Se aprovecharon los abstracts estructurados de PubMed, donde cada encabezado tiene una categoría estándar registrada (`NlmCategory`): BACKGROUND y OBJECTIVE se mapean a background, METHODS a methods, RESULTS a results y CONCLUSIONS a conclusions. Las secciones sin categoría estándar se mapean por el texto del encabezado y las extras como "Trial registration" se descartan. Los encabezados se eliminan antes del entrenamiento, de modo que el modelo aprende cómo suena cada rol y no dónde está el encabezado. Se conservaron únicamente abstracts con al menos tres secciones etiquetadas y tres roles distintos, resultando en 4.240 abstracts. El modelo distribuido se reentrenó sobre todos los abstracts tras la evaluación.

## Capacidades

- Clasificación de frases de abstracts biomédicos en cuatro roles: background, methods, results y conclusions.
- Funciona sobre abstracts sin encabezados estructurados, infiriendo el rol por el contenido lingüístico.
- Decodificación ordenada que impone la secuencia canónica de un abstract, mejorando la coherencia global.
- Manejo explícito de cifras mediante el token `__num__`, lo que evita sobreajuste a valores numéricos concretos.
- Uso de señales posicionales (posición relativa en el abstract, primera y última frase).
- Inferencia en CPU con un modelo de ~5,6 MB, sin requisitos de GPU.
- Integración como componente dentro del pipeline `pubmed-appraiser` (función `label_sentences`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador supervisado de dominio específico.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- **Extracción de conclusiones en revisiones sistemáticas**: dado un conjunto de abstracts de PubMed, el modelo identifica qué frase contiene la conclusión de cada estudio, lo que permite agregar afirmaciones de forma automatizada sin leer manualmente cada abstract.
- **Evaluación de respaldo de evidencia**: integrado en `pubmed-appraiser`, separa la afirmación (conclusión) de la evidencia (resultados) para comprobar si el estudio respalda su propia conclusión. Es su caso de uso principal y para el que fue diseñado.
- **Indexación y búsqueda semántica de literatura biomédica**: al etiquetar las frases por rol, se pueden construir índices que permitan buscar solo en secciones de resultados o solo en conclusiones, mejorando la precisión de las búsquedas sobre grandes corpus.
- **Generación de resúmenes estructurados**: a partir de abstracts no estructurados, el modelo reconstruye la estructura implícita, lo que facilita la producción de resúmenes con secciones para revisiones o informes.
- **Filtrado y priorización de resultados de búsqueda**: en una herramienta de descubrimiento de literatura, se puede priorizar artículos cuya conclusión contenga términos de interés, descartando los que no la mencionan, con coste computacional despreciable.
- **Análisis a gran escala de la estructura de la literatura**: permite estudiar cómo varía la proporción de frases de resultados frente a conclusiones según el tipo de estudio, la revista o el año, sobre corpus de miles de abstracts procesables en CPU.
- **Preprocesamiento para pipelines de NLP biomédico**: como paso previo a modelos mayores (extracción de relaciones, NER, resumen generativo), segmenta el abstract por rol para que el modelo posterior reciba solo las frases relevantes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 848 abstracts no vistos (10.899 frases), con partición por artículo (`GroupShuffleSplit`, `random_state=7`):

| Rol | Precision | Recall | F1 | Frases |
|---|---|---|---|---|
| background | 0,98 | 0,94 | 0,96 | 2.064 |
| methods | 0,93 | 0,95 | 0,94 | 3.085 |
| results | 0,93 | 0,93 | 0,93 | 3.839 |
| conclusions | 0,91 | 0,92 | 0,91 | 1.911 |
| **Accuracy con decodificacion ordenada** | | | **0,935** | 10.899 |
| Accuracy frase a frase (sin decodificacion) | | | 0,928 | 10.899 |

La decodificación ordenada aporta una mejora de 0,7 puntos porcentuales de accuracy frente a clasificar cada frase de forma independiente. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU ni VRAM dedicada.
- Tamaño del artefacto: ~5,6 MB (joblib), lo que permite cargarlo en cualquier máquina, contenedor o función serverless.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y dispositivos de borde.
- Dependencias: scikit-learn 1.9.1 (versión con la que se guardó el modelo), joblib y huggingface_hub para la descarga.
- Despliegue mediante scripts de Python, servicios REST propios o integración en el repositorio `pubmed-appraiser` (`uv run pubmed-appraiser download-models`).
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (TF-IDF + regresión logística sobre decenas de frases por abstract) el coste por abstract es del orden de milisegundos en CPU.
- No aplican opciones como vLLM, llama.cpp, Ollama o TGI, al no ser un modelo neuronal de lenguaje.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tarea de clasificación de roles de frases en abstracts biomédicos se ha abordado con modelos neuronales (por ejemplo, variantes de BERT biomédico), pero no se han encontrado en la información disponible datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- **Dominio restringido**: entrenado solo con abstracts estructurados de PubMed en inglés (2012-2025); el rendimiento puede degradarse en abstracts no estructurados, en otros idiomas o en textos de dominio no biomédico.
- **Riesgo de alucinación**: al ser un clasificador, no genera texto, pero puede asignar roles incorrectos a frases ambiguas; la accuracy de 0,935 implica que aproximadamente 1 de cada 15 frases se etiqueta mal en la práctica.
- **Sesgo de los datos de entrenamiento**: las etiquetas provienen de encabezados estructurados de PubMed, lo que puede introducir sesgos hacia convenciones de redacción de determinadas revistas o tipos de estudio.
- **Dependencia de la segmentación de frases**: el modelo espera frases ya segmentadas; una segmentación deficiente afecta a la calidad de las etiquetas. La función `label_sentences` del repositorio resuelve esto en un solo paso.
- **Riesgo de seguridad en la carga**: los archivos joblib son pickles y pueden ejecutar código arbitrario al cargarse; solo deben cargarse desde fuentes de confianza (el propio repositorio del autor).
- **Compatibilidad de versiones**: guardado con scikit-learn 1.9.1; cargarlo con versiones distintas puede producir avisos o errores.
- **Licencia MIT**: permite uso comercial y modificación, pero conviene revisar las condiciones de los datos de origen (PubMed) si se redistribuye el modelo o los datos derivados.
- **Sin soporte de contexto largo ni conversación**: no es adecuado para tareas generativas, de diálogo o de razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/pubmed-sentence-roles
- Repositorio GitHub de pubmed-appraiser: https://github.com/victoria-lpt/pubmed-appraiser
- Demo Space de la herramienta completa: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Clasificador de tipo de estudio relacionado: https://huggingface.co/victoria-lpt/pubmed-study-type-classifier
