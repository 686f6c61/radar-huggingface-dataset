# victoria-lpt/pubmed-study-type-classifier

## Resumen

El modelo `pubmed-study-type-classifier`, publicado por el usuario victoria-lpt, es un clasificador de texto supervisado que predice el tipo de diseno de estudio de un articulo biomedico a partir de su titulo y resumen. No es una red neuronal ni un transformer: se trata de un pipeline clasico de scikit-learn que combina una vectorizacion TF-IDF (unigramas y bigramas de palabras, 104.038 caracteristicas) con una regresion logistica multinomial de 10 clases. El artefacto completo pesa aproximadamente 11 MB y se entrena en torno a un minuto sobre CPU.

Su proposito es servir como primer paso del proyecto `pubmed-appraiser`, una herramienta que evalua si un estudio de PubMed tiene evidencia suficiente para respaldar su propia conclusion. La relevancia practica reside en que el diseno de un estudio establece el techo epistemico de lo que puede afirmar: un ensayo aleatorizado puede demostrar causalidad, mientras que una encuesta solo puede mostrar asociacion. El modelo clasifica 10 categorias (rct, cohort, case_control, cross_sectional, meta_analysis, systematic_review, narrative_review, non_randomised_trial, case_report y preclinical) en abstracts en ingles.

El modelo se distribuye como un bundle joblib con el pipeline y metadatos (`n_train`, `heldout_accuracy`, `heldout_macro_f1`), bajo licencia MIT, y esta disponible en Hugging Face junto con una demo en Spaces, una extension de Chrome y el codigo fuente en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer (unigramas y bigramas, `min_df=2`, `max_df=0.9`, TF sublinear, tildes eliminadas, minusculas) + LogisticRegression (`C=8`, pesos de clase balanceados, 10 clases) |
| Parametros totales | 104.038 caracteristicas TF-IDF con un coeficiente por clase en la regresion logistica; no disponible el recuento exacto de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el modelo procesa titulo y resumen completos del articulo, sin ventana fija documentada |
| Tipos de cuantizacion | No disponible (modelo clasico de sklearn, no se aplica cuantizacion de pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | joblib / pickle (`design_classifier.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal sobre representacion dispersa TF-IDF. El `TfidfVectorizer` extrae unigramas y bigramas de palabras con frecuencia de documento minima 2 y maxima 0,9, aplica TF sublinear, elimina tildes y normaliza a minusculas, produciendo 104.038 caracteristicas. Sobre esa representacion se entrena una `LogisticRegression` con `C=8`, pesos de clase balanceados y 10 clases. No hay decodificacion especulativa, atencion lineal ni componentes neuronales: es un modelo estadistico clasico.

El conjunto de entrenamiento consta de 3.960 abstracts, aproximadamente 400 por clase, extraidos de PubMed mediante una busqueda por clase usando las etiquetas de indizacion del NLM (`publication types` y encabezados MeSH de diseno de estudio). No hubo etiquetado manual: las etiquetas provienen de la indizacion oficial. Las busquedas se limitaron a articulos en ingles de 2012 a 2025 con abstract, se mezclaron antes del muestreo y se descartaron abstracts de menos de 200 caracteres. El modelo solo ve titulo y abstract, nunca la indizacion, de modo que aprende a reconocer el diseno a partir del texto, lo que permite clasificar articulos aun no indizados. El modelo publicado se reentreno sobre los 3.960 ejemplos completos tras la evaluacion.

## Capacidades

- Clasificacion de diseno de estudio en 10 categorias: rct, cohort, case_control, cross_sectional, meta_analysis, systematic_review, narrative_review, non_randomised_trial, case_report y preclinical.
- Prediccion con probabilidades por clase (`predict_proba`), util para umbrales de confianza.
- Entrada de texto en formato `titulo\nabstract`, que es el formato usado en entrenamiento.
- Procesamiento rapido en CPU sin necesidad de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles: no se ha entrenado ni evaluado en otros idiomas.
- No genera texto nuevo; es exclusivamente un clasificador.

## Casos de uso

- Triaje de resultados de PubMed: ordenar los articulos devueltos por una busqueda segun su diseno de estudio para priorizar ensayos y revisiones sistematicas sobre estudios observacionales. Es adecuado porque clasifica en milisegundos de CPU y permite procesar lotes grandes sin GPU.
- Precarga de tablas de evidencia: en revisiones sistematicas, prellenar la columna de diseno de estudio de cada articulo antes de la revision manual, reduciendo el trabajo de cribado. La precision por clase es alta en categorias como case_report (F1 0,95) y cross_sectional (F1 0,93).
- Evaluacion automatizada de afirmaciones, como en `pubmed-appraiser`: decidir que comprobaciones aplicar a un articulo y que fuerza puede tener su conclusion segun el diseno detectado. El modelo es el primer paso de ese pipeline.
- Filtrado de alertas de literatura: en un sistema de vigilancia bibliografica, enrutar articulos a revisores o flujos distintos segun el diseno (p. ej., ensayos a un equipo de evidencia clinica, revisiones a otro).
- Agrupacion y analisis bibliometrico: clasificar corpus de abstracts para estudiar la distribucion de disenos en un area o periodo. Dado que solo necesita titulo y abstract, funciona con articulos sin indizacion completa.
- Linea base transparente para clasificacion de texto biomedico: servir como referencia rapida y reproducible frente a modelos neuronales o basados en transformers, con entrenamiento en un minuto.
- Clasificacion de articulos no indizados: al no depender de las etiquetas NLM en inferencia, puede aplicarse a preprints o nuevos articulos antes de su indizacion, con la cautela de que no se evaluo en esos dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un split estratificado del 20 % (792 abstracts no vistos, `random_state=13`):

| Clase | Precision | Recall | F1 | n |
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
| **Global** | | | **Accuracy 0,816** | 792 |
| **Macro average** | 0,81 | 0,82 | 0,81 | 792 |

Los resultados del model-index oficial son accuracy 0,816 y macro F1 0,812, ambos marcados como `verified: false`. El autor senala que las etiquetas de referencia provienen de la indizacion del NLM, que no es perfecta, por lo que parte del error es ruido de etiquetas. Las clases mas debiles son non_randomised_trial (recall 0,58), systematic_review sin meta-analisis (0,70) y cohort (0,71).

## Requisitos de hardware

- VRAM para inferencia: no aplica; el modelo corre en CPU y pesa aproximadamente 11 MB, sin requisitos de GPU.
- GPU recomendadas: no es necesaria ninguna GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: irrelevante para el despliegue; puede ejecutarse en cualquier maquina, incluso en un portatil o en contenedores de bajo consumo.
- Opciones de despliegue: scikit-learn en Python (carga con joblib), integrado en `pubmed-appraiser`, o expuesto mediante un microservicio (FastAPI, Flask). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: el autor indica que el entrenamiento tarda aproximadamente un minuto en CPU; no se han publicado cifras de latencia ni throughput en inferencia. Dado el tamano del modelo, la inferencia por lote deberia ser muy rapida en CPU, pero no hay numeros oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks para modelos alternativos en la informacion proporcionada, por lo que los valores de rendimiento no son comparables con cifras verificadas.

| Criterio | pubmed-study-type-classifier | Alternativa neuronal (p. ej. PubMedBERT fine-tuned) | Indizacion NLM directa (publication types) |
|---|---|---|---|
| Parametros | Regresion logistica sobre 104.038 caracteristicas TF-IDF | Cientos de millones (aproximado; no disponible en la informacion) | No aplica |
| Contexto | Titulo y abstract completos, sin ventana documentada | No disponible | No aplica |
| Rendimiento | Accuracy 0,816 / macro F1 0,812 | No disponible | No disponible |
| Licencia | MIT | No disponible | No aplica |
| Disponibilidad | Hugging Face, GitHub release | No disponible | Metadatos de PubMed |
| Hardware | CPU | GPU recomendada | No aplica |

Cabe senalar que el propio autor compara su enfoque con la indizacion del NLM: cuando la indizacion existe, `pubmed-appraiser` la usa directamente; el modelo esta pensado para articulos aun no indizados.

## Limitaciones y advertencias

- Dominio limitado: solo abstracts en ingles de 2012 a 2025. No se ha evaluado en articulos antiguos, otros idiomas, preprints ni resumenes de conferencias.
- Cobertura de clases limitada a 10 categorias; disenos como la aleatorizacion mendeliana no estan cubiertos.
- Sesgos y ruido: las etiquetas de referencia provienen de la indizacion del NLM, que no es perfecta, y parte del error del modelo es ruido de etiquetas. Las clases non_randomised_trial, systematic_review y cohort tienen recall bajo (0,58, 0,70 y 0,71).
- Riesgo de clasificacion erronea: al tratarse de un clasificador de texto, puede asignar un diseno incorrecto cuando el abstract no es explicito sobre la metodologia o cuando el articulo usa terminologia ambigua.
- Seguridad al cargar: el formato joblib es un pickle que puede ejecutar codigo al cargarse. Solo deben cargarse ficheros de confianza; el autor proporciona el SHA-256 `24c5200cff4ca0e3b351911f6faf9507d2de2158bf4734b1ffcad6a5c433fab5` y `pubmed-appraiser download-models` lo verifica.
- Compatibilidad de versiones: el modelo se guardo con scikit-learn 1.9.1; versiones distintas pueden generar avisos al deserializar.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas. No obstante, no es adecuado para decisiones clinicas ni para sustituir la indizacion del NLM o la lectura de metodos por un revisor.
- Sin soporte de idiomas distintos del ingles ni de capacidades generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/pubmed-study-type-classifier
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Repositorio en GitHub: https://github.com/victoria-lpt/pubmed-appraiser
- Release de modelos (`models-v1`): https://github.com/victoria-lpt/pubmed-appraiser/releases/tag/models-v1
- Extension de Chrome: https://chromewebstore.google.com/detail/pubmed-appraiser/pknfbbcojkoknmnpmkmapdonjdnkflcl
