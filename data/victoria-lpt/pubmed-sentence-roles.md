# victoria-lpt/pubmed-sentence-roles

## Resumen
`victoria-lpt/pubmed-sentence-roles` es un clasificador de frases para resúmenes (abstracts) de PubMed que etiqueta cada oración como `background`, `methods`, `results` o `conclusions`. Lo desarrolla el usuario de Hugging Face victoria-lpt como segundo paso de su herramienta [pubmed-appraiser](https://github.com/victoria-lpt/pubmed-appraiser), que comprueba si un estudio tiene evidencia suficiente para respaldar su propia conclusión. El problema que resuelve es práctico: la mayoría de los resultados de una búsqueda en PubMed devuelven abstracts sin encabezados, por lo que no se distingue a simple vista dónde están los resultados y la conclusión.

No es un modelo neuronal, sino un `Pipeline` de scikit-learn de unos 5,6 MB basado en TF-IDF y regresión logística, con una etapa de decodificación de Viterbi que impone el orden de las secciones. Está entrenado sin anotación manual a partir de 4.240 abstracts estructurados de PubMed (inglés, 2012-2025) y declara una precisión (accuracy) de 0,935 sobre 848 abstracts no vistos. Su relevancia radica en que ofrece una alternativa ligera y ejecutable en CPU para tareas de extracción de evidencia en texto biomédico, con licencia MIT.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: TfidfVectorizer + LogisticRegression, con decodificación ordenada (Viterbi) |
| Parámetros totales | no disponible (5,6 MB de artefacto en formato joblib) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa un abstract completo como secuencia de oraciones; entrada por oración con tokens de posición) |
| Tipos de cuantización | no aplica (artefacto joblib de scikit-learn) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | joblib (`sentence_roles.joblib`, cargado con `joblib.load`) |
| Librería | sklearn |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento
El modelo es un `Pipeline` de scikit-learn compuesto por dos etapas. Primero, un `TfidfVectorizer` con unigramas y bigramas de palabras, `min_df=3`, `max_df=0.5` y frecuencia de término sublineal, que produce 75.121 características. Segundo, una `LogisticRegression` con `C=4` sobre 4 clases. Las características incluyen cada oración con todos los números sustituidos por `__num__` y tokens posicionales que indican en qué décima parte del abstract cae la oración y si es la primera o la última. Sobre las probabilidades predichas se aplica una decodificación ordenada mediante Viterbi que elige la secuencia más probable que nunca retrocede en el orden `background → methods → results → conclusions`.

El entrenamiento no usa anotación manual: se aprovechan los encabezados de los abstracts estructurados y sus categorías `NlmCategory` de PubMed para asignar etiquetas automáticamente (BACKGROUND y OBJECTIVE → background; METHODS → methods; RESULTS → results; CONCLUSIONS → conclusions). Las secciones sin categoría estándar se mapean por el texto del encabezado y se descartan extras como "Trial registration". Se dividen las secciones en oraciones y cada oración hereda la etiqueta de su sección. El conjunto son 4.240 abstracts estructurados en inglés (2012-2025), procedentes de diez búsquedas por tipo de estudio, y solo se conservan abstracts con al menos tres secciones etiquetadas y tres roles distintos. Los encabezados se eliminaron antes del entrenamiento, de modo que el modelo aprende cómo suena cada rol y no dónde está el encabezado. El modelo publicado se reentrenó con todos los abstracts tras la evaluación.

## Capacidades
- Clasificación de oraciones de abstracts biomédicos en cuatro roles: background, methods, results y conclusions.
- Funciona con abstracts sin encabezados, donde la etiqueta no es evidente por la estructura.
- Decodificación secuencial ordenada: garantiza que la asignación de roles nunca retroceda en el orden background → methods → results → conclusions.
- Robustez a números: sustituye cifras por `__num__` y utiliza la posición relativa de la oración dentro del abstract.
- Extracción de la conclusión y de las oraciones de resultados para tareas de comprobación de evidencia.
- Salida de probabilidades por clase (`predict_proba`), apta para umbrales o integración en pipelines posteriores.
- Solo procesa texto en inglés.

## Casos de uso
- Extracción de evidencia biomédica: etiquetar las oraciones de un abstract para separar la afirmación final (conclusion) de las pruebas (results), como hace la herramienta pubmed-appraiser para evaluar si la conclusión está respaldada por los resultados.
- Revisión sistemática y cribado de literatura: procesar en lote abstracts devueltos por búsquedas en PubMed y acceder solo a las oraciones de results/conclusions sin necesidad de leer el texto completo.
- Estructuración de abstracts no estructurados: reconstruir la estructura implícita de resúmenes sin encabezados para indexarlos, mostrarlos o resumirlos por secciones.
- Sistemas de问答 sobre PubMed en producción: servir como localizador de evidencia en pipelines de recuperación aumentada (RAG) que necesitan resaltar la frase de resultados o la conclusión.
- Integración en extensiones de navegador o front-ends: su tamaño (~5,6 MB) y su ejecución en CPU permiten usarlo en cliente o en un servicio ligero que inspecciona abstracts tal como aparecen en la página de PubMed.
- Filtrado de evidencia para clasificadores de tipo de estudio: combinarlo con otros clasificadores (como el study-type classifier del mismo autor) para enrutar estudios a paneles de evidencia o alertas bibliográficas.
- Investigación sobre texto científico: utilidad como línea base ligera y reproducible (licencia MIT) para comparar contra modelos neurónicos en la clasificación de roles de oraciones en abstracts.

## Benchmarks y rendimiento
Los resultados son los declarados por el autor en el model-index y la model card (no verificados, `verified: false`).

| Rol | Precisión | Recall | F1 | Oraciones |
|---|---|---|---|---|
| background | 0,98 | 0,94 | 0,96 | 2.064 |
| methods | 0,93 | 0,95 | 0,94 | 3.085 |
| results | 0,93 | 0,93 | 0,93 | 3.839 |
| conclusions | 0,91 | 0,92 | 0,91 | 1.911 |

| Métrica | Valor | Conjunto |
|---|---|---|
| Accuracy con decodificación ordenada | 0,935 | 848 abstracts / 10.899 oraciones |
| Accuracy con cada oración por separado | 0,928 | 848 abstracts / 10.899 oraciones |

Evaluación: 20 % de abstracts retenidos por artículo (`GroupShuffleSplit`, `random_state=7`), sin compartir oraciones entre entrenamiento y prueba.

## Requisitos de hardware
- VRAM estimada: no requiere GPU; es un `Pipeline` de scikit-learn de unos 5,6 MB que se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: ejecutable en CPU sobre portátil o servidor ligero, sin consumo de VRAM.
- Opciones de despliegue: llamada directa con `joblib` y `huggingface_hub` (descarga del `.joblib`), empaquetado en un servicio Python propio, o integración en `pubmed-appraiser` (`pubmed_appraiser.ml.sentence_roles.label_sentences`). No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI, porque no son pesos de transformer.
- Latencia y throughput estimados: no disponibles en los metadatos; por la naturaleza del modelo (TF-IDF + regresión logística + Viterbi sobre un abstract), el coste dominante es la vectorización de las oraciones.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de características de modelos comparables en la información proporcionada.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `victoria-lpt/pubmed-sentence-roles` | TF-IDF + regresión logística + Viterbi | no disponible (artefacto de 5,6 MB) | no disponible | MIT | Hugging Face, GitHub (`pubmed-appraiser`) |
| `victoria-lpt/pubmed-study-type-classifier` (mencionado por el autor) | Clasificador de tipo de estudio, detalles no disponibles | no disponible | no disponible | no disponible en la información | enlace indicado en la model card |
| Alternativas neuronales de clasificación de abstracts | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo inglés: el entrenamiento usa abstracts en inglés (2012-2025) y no hay evidencia de transferencia a otros idiomas.
- Sesgo por tipo de datos: los datos provienen de diez búsquedas por tipo de estudio de PubMed; abstracts de revistas o dominios fuera de ese muestreo pueden estar peor cubiertos.
- Dependencia del segmentado de oraciones: la calidad de la salida depende de cómo se divida el abstract en oraciones; la model card recomienda usar `pubmed_appraiser.ml.sentence_roles.label_sentences`.
- Asume abstracts con al menos tres secciones/roles durante el entrenamiento: abstracts muy cortos o con estructura atípica pueden degradar la precisión.
- Decodificación ordenada: impone explícitamente que las etiquetas no retrocedan en el orden background → methods → results → conclusions; los abstracts que no siguen el orden canónico pueden etiquetarse de forma errónea.
- No es un modelo generativo: no produce texto ni razonamiento; no tiene tool calling ni capacidades de agentes.
- Licencia MIT: permite uso comercial con atribución y aviso de licencia; no es un modelo de pesos neuronales y no admite cuantización.
- Los resultados de benchmarks están declarados por el autor y figuran como `verified: false`; conviene reproducirlos antes de usarlos como referencia en producción.
- Riesgo de sobreajuste al dominio: sustituye números por `__num__`, por lo que no interpreta magnitudes ni unidades, solo el papel estructural de la oración.

## Enlaces
- Hugging Face: https://huggingface.co/victoria-lpt/pubmed-sentence-roles
- GitHub del proyecto: https://github.com/victoria-lpt/pubmed-appraiser
- Demo Space: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Extensión de Chrome: https://chromewebstore.google.com/detail/pubmed-appraiser/pknfbbcojkoknmnpmkmapdonjdnkflcl
- Clasificador de tipo de estudio (citado por el autor): https://huggingface.co/victoria-lpt/pubmed-study-type-classifier
