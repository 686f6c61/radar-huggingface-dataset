# victoria-lpt/pubmed-sentence-roles

## Resumen

`pubmed-sentence-roles` es un clasificador de frases para resúmenes (abstracts) de PubMed, desarrollado por victoria-lpt, que asigna a cada frase de un abstract las etiquetas **background**, **methods**, **results** o **conclusions**. Su objetivo es recuperar la estructura lógica del resumen incluso cuando este no incluye encabezados —como ocurre en la mayoría de los resultados devueltos por una búsqueda en PubMed—, permitiendo localizar de forma automática las conclusiones y los resultados experimentales.

Se trata del segundo paso del proyecto `pubmed-appraiser`, una herramienta que verifica si un estudio de PubMed cuenta con evidencia suficiente para respaldar su propia conclusión. Para comparar la afirmación con los datos que la sustentan, el sistema necesita saber primero qué frase es la conclusión y cuáles contienen los resultados.

A diferencia de otros clasificadores biomédicos basados en modelos neuronales, este es un `Pipeline` de scikit-learn de unos 5,6 MB que combina TF-IDF con regresión logística y decodificación de Viterbi con restricción de orden. No requiere GPU, su inferencia es muy rápida y funciona en local o dentro de una extensión de navegador. Los datos publicados por el autor reportan una precisión (accuracy) de 0,935 sobre 848 abstracts no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer (unigramas y bigramas de palabras, `min_df=3`, `max_df=0.5`, TF sublineal, 75.121 características) + LogisticRegression (`C=4`, 4 clases) + decodificación de Viterbi ordenada |
| Parametros totales | No disponible (no aplica: modelo lineal; el artefacto `sentence_roles.joblib` pesa aproximadamente 5,6 MB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: las características son por frase más la posición relativa dentro del abstract (décima en que cae y si es la primera o la última), sin ventana de atención más allá de la secuencia de frases del abstract |
| Tipos de cuantizacion | No disponible (no aplica a un modelo de scikit-learn) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`sentence_roles.joblib`), librería `sklearn` |

## Arquitectura y entrenamiento

El modelo es un clasificador de frases construido sobre scikit-learn. Cada frase se preprocesa sustituyendo todos los números por el token `__num__` y se le añaden tokens de posición: `__pos0__`..`__pos9__` según el décimo del abstract en que aparece, más `__first__` y `__last__` para la primera y la última frase. Sobre esas secuencias se aplica un `TfidfVectorizer` de unigramas y bigramas y una `LogisticRegression` de cuatro clases. La predicción final no es independiente por frase: se decodifica el abstract completo mediante Viterbi, restringiendo la secuencia a un orden no decreciente (background → methods → results → conclusions). Así se evita que una frase atípica reintroduzca `methods` a mitad de los resultados.

Los datos de entrenamiento proceden de 4.240 abstracts estructurados de PubMed (inglés, búsquedas de 2012 a 2025), tomados de las mismas diez búsquedas por tipo de estudio que el clasificador `pubmed-study-type-classifier`. Las etiquetas se obtienen sin anotación manual: las secciones estructuradas tienen encabezados con categorías estándar NLM (`NlmCategory`) que se mapean a las cuatro clases (BACKGROUND/OBJECTIVE → background, METHODS → methods, RESULTS → results, CONCLUSIONS → conclusions), y las secciones sin categoría estándar se mapean por el texto del encabezado; se descartan secciones adicionales como "Trial registration". Solo se conservan abstracts con al menos tres secciones etiquetadas y tres roles distintos. Los encabezados se eliminan antes del entrenamiento para que el modelo aprenda el lenguaje propio de cada rol y no la posición del encabezado. El modelo publicado se reentrenó con todos los abstracts tras la evaluación. No se reporta RLHF, DPO ni ajuste fino con supervisión humana.

## Capacidades

- Clasificación de frases de abstracts biomédicos en cuatro roles: background, methods, results y conclusions.
- Funciona sobre abstracts sin encabezados, reconstruyendo su estructura lógica.
- Decodificación ordenada de Viterbi para imponer una secuencia de roles no decreciente a lo largo del abstract.
- Normalización de números (`__num__`) y rasgos de posición relativa para capturar la estructura típica de un abstract.
- Clasificación por lotes de un abstract completo; no es un modelo generativo ni responde en lenguaje natural.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Solo inglés.

## Casos de uso

- Resumen de evidencia para búsquedas en PubMed: dado un conjunto de abstracts devueltos por una búsqueda sin encabezados, el modelo identifica la frase de conclusión y las frases de resultados, de modo que una interfaz puede destacar automáticamente esas partes.
- Auditoría de estudios biomédicos: como paso previo a `pubmed-appraiser`, el clasificador separa la afirmación (conclusiones) de la evidencia (resultados) para compararlas y detectar conclusiones no respaldadas por los datos.
- Construcción de bases de datos estructuradas de literatura: extraer y almacenar por separado métodos, resultados y conclusiones de miles de abstracts para análisis bibliométricos o revisiones sistemáticas.
- Integración en extensión de navegador: el bajo coste computacional (5,6 MB, sin GPU) permite ejecutar el modelo en local al visitar una página de PubMed y marcar las secciones relevantes.
- Filtrado y priorización de abstracts: etiquetar abstracts que contienen secciones de resultados bien definidas para alimentar pipelines posteriores de extracción de entidades o minería de textos.
- Educación en lectura crítica: mostrar a estudiantes e investigadores la estructura reconstruida del abstract para localizar rápidamente la pregunta, el método, los datos y la conclusión.
- Análisis de tendencias sobre corpus: agrupar abstracts por la proporción de frases de conclusiones o resultados y detectar cambios en la composición de la literatura a lo largo del tiempo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 848 abstracts retenidos (10.899 frases), partición por artículo (`GroupShuffleSplit`, `random_state=7`):

| Rol | Precision | Recall | F1 | Frases |
|---|---|---|---|---|
| background | 0.98 | 0.94 | 0.96 | 2.064 |
| methods | 0.93 | 0.95 | 0.94 | 3.085 |
| results | 0.93 | 0.93 | 0.93 | 3.839 |
| conclusions | 0.91 | 0.92 | 0.91 | 1.911 |
| Accuracy (decodificación ordenada) | | | 0.935 | 10.899 |
| Accuracy (frase a frase, independiente) | | | 0.928 | 10.899 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.). La métrica `accuracy` del model-index está marcada como no verificada.

## Requisitos de hardware

- No requiere GPU: el modelo es un artefacto `joblib` de aproximadamente 5,6 MB con un pipeline de TF-IDF y regresión logística.
- Despliegue en CPU en portátiles, servidores modestos y entornos sin acceso a aceleradores.
- Librerías necesarias: `scikit-learn`, `joblib`, `numpy` y `huggingface_hub` para la descarga.
- Consumo de memoria muy bajo (decenas de MB en el peor caso con los vocabularios y pesos cargados).
- Latencia y throughput: no se han publicado mediciones, pero por su naturaleza se espera un procesado de abstracts en milisegundos por documento en CPU estándar.
- No aplica a motores de inferencia como vLLM, llama.cpp, Ollama o TGI; el despliegue se hace mediante Python/`joblib` y, si se desea, empaquetado en un servicio web o en una extensión de navegador.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | Tamaño | Licencia | Uso principal |
|---|---|---|---|---|---|
| `victoria-lpt/pubmed-sentence-roles` | TF-IDF + regresión logística + Viterbi | inglés | ~5,6 MB | MIT | Roles de frases en abstracts de PubMed |
| `victoria-lpt/pubmed-study-type-classifier` | No disponible en la información | inglés | no disponible | no disponible | Tipo de estudio de un abstract |
| Modelos BERT biomédicos (p. ej. BioBERT) | Transformer contextual | inglés | cientos de millones de parámetros | según variante | Clasificación y NER biomédicos |

No hay datos comparativos de rendimiento entre estos modelos en la información disponible. La ventaja práctica de `pubmed-sentence-roles` frente a modelos neuronales es su tamaño (5,6 MB), su coste de inferencia en CPU y la restricción de orden por Viterbi, que impone coherencia estructural a nivel de abstract. Como contrapartida, no dispone de representación contextual y está limitado a inglés y al estilo de los abstracts de PubMed.

## Limitaciones y advertencias

- Solo soporta inglés y está entrenado con abstracts de PubMed de las búsquedas de 2012 a 2025; su aplicación a otras fuentes (ensayos clínicos, notas de prensa, artículos no indexados) no está validada.
- No es un modelo contextual: las decisiones dependen de TF-IDF por frase y de la posición relativa, por lo que frases con poca señal léxica propia pueden clasificarse por la decodificación de Viterbi en lugar de por su contenido real.
- Los datos de entrenamiento proceden de abstracts estructurados con encabezados NLM, y el modelo se evalúa sobre abstracts retenidos del mismo dominio; el rendimiento en abstracts no estructurados, aunque es el objetivo declarado, puede diferir del reportado.
- Riesgo de error en encabezados atípicos o poco frecuentes: se mapean por el texto del encabezado y las secciones sin categoría estándar (como "Trial registration") se descartan, lo que puede introducir sesgos hacia estructuras de abstract convencionales.
- La métrica de accuracy (0,935) está marcada como no verificada en el model-index del autor.
- La decodificación de Viterbi impone un orden fijo (background → methods → results → conclusions); abstracts con estructuras no convencionales (por ejemplo, conclusiones intercaladas o resultados antes de métodos) se verán forzados a ese orden.
- Se requiere un paso de división de frases externo (por ejemplo, `pubmed_appraiser.ml.sentence_roles.label_sentences`); la segmentación incorrecta degrada las etiquetas.
- Licencia MIT: permite uso comercial sin atribución obligatoria más allá del aviso de la licencia, pero se recomienda comprobar el cumplimiento con los datos y artefactos derivados.
- El modelo tiene 0 descargas y 0 "likes" en el momento de la consulta; no cuenta aún con validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/pubmed-sentence-roles
- Demo Space: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Extensión de Chrome: https://chromewebstore.google.com/detail/pubmed-appraiser/pknfbbcojkoknmnpmkmapdonjdnkflcl
- GitHub del proyecto: https://github.com/victoria-lpt/pubmed-appraiser
- Clasificador de tipo de estudio: https://huggingface.co/victoria-lpt/pubmed-study-type-classifier
