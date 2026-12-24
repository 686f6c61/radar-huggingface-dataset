# victoria-lpt/pubmed-study-type-classifier

## Resumen

`victoria-lpt/pubmed-study-type-classifier` es un clasificador de texto biomedico desarrollado por el usuario victoria-lpt que lee el titulo y el resumen de un articulo de PubMed y predice su diseno de estudio entre diez categorias: ensayo aleatorizado, cohorte, casos y controles, transversal, metaanalisis, revision sistematica, revision narrativa, ensayo no aleatorizado, caso clinico y estudio preclinico (laboratorio o animal). No es un modelo neuronal: es un `Pipeline` de scikit-learn de unos 11 MB que combina un `TfidfVectorizer` con una regresion logistica multinomial, entrenado en un minuto sobre CPU de portatil.

Su relevancia practica radica en que actua como primera fase de `pubmed-appraiser`, una herramienta que evalua si un estudio de PubMed tiene evidencia suficiente para respaldar su propia conclusion. El diseno del estudio marca el techo del tipo de afirmacion que un articulo puede sostener: un ensayo puede demostrar causalidad, mientras que una encuesta solo puede mostrar asociacion. Al ser un modelo pequeno, transparente y de licencia MIT, sirve como linea base reproducible y rapida para clasificacion de texto biomedico.

El entrenamiento se realizo sobre 3.960 resumenes (unos 400 por clase), etiquetados automaticamente a partir de la indexacion de la National Library of Medicine de EE. UU. en lugar de anotacion manual. El modelo obtuvo una precision del 0,816 y un F1 macro de 0,812 en un conjunto de validacion retenido del 20%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `TfidfVectorizer` (unigramas y bigramas de palabra, `min_df=2`, `max_df=0.9`, TF sublineal) + `LogisticRegression` multinomial (`C=8`, pesos de clase balanceados, 10 clases) |
| Parametros totales | No disponible como numero de parametros; 104.038 caracteristicas TF-IDF y 10 clases. El artefacto completo pesa aproximadamente 11 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el modelo procesa titulo y resumen completos como bolsa de n-gramas, sin ventana definida |
| Tipos de cuantizacion | No aplica; el modelo se distribuye como fichero `joblib` sin cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `joblib` (pickle serializado de scikit-learn), fichero `design_classifier.joblib` con SHA-256 `24c5200cff4ca0e3b351911f6faf9507d2de2158bf4734b1ffcad6a5c433fab5` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal clasico, no un transformer. El `TfidfVectorizer` genera representaciones de unigramas y bigramas de palabra con `min_df=2`, `max_df=0.9`, ponderacion TF sublineal, minusculas y eliminacion de acentos, produciendo 104.038 caracteristicas. Sobre esa representacion se aplica una regresion logistica multinomial con `C=8` y pesos de clase balanceados para diez categorias. El modelo ve unicamente el titulo y el resumen, nunca la indexacion, de modo que aprende a reconocer el diseno a partir del texto: es lo que se necesita para articulos nuevos aun no indexados.

Los datos de entrenamiento proceden de busquedas en PubMed por clase que recogen articulos etiquetados por los indexadores de la National Library of Medicine con tipos de publicacion y encabezados MeSH de diseno de estudio (por ejemplo, `"Randomized Controlled Trial"[pt]` excluyendo metaanalisis y revisiones sistematicas, o `"Cohort Studies"[mh]` excluyendo ensayos, revisiones, casos y controles y estudios transversales). Todas las busquedas se limitaron a articulos en ingles publicados entre 2012 y 2025 con resumen, se barajaron antes del muestreo y descartaron resumenes de menos de 200 caracteres. El conjunto final es de 3.960 resumenes (unos 400 por clase) y el modelo publicado se reentreno sobre los 3.960 tras la evaluacion. No se empleo RLHF, DPO ni ningun proceso de ajuste por preferencias.

## Capacidades

- Clasificacion de diseno de estudio en diez clases: ensayo aleatorizado, estudio de cohorte, casos y controles, transversal, metaanalisis, revision sistematica, revision narrativa, ensayo no aleatorizado, caso clinico y estudio preclinico (laboratorio o animal).
- Inferencia de probabilidades por clase mediante `predict_proba`, util para umbrales de confianza o revision humana.
- Entrada estrictamente textual: titulo y resumen concatenados con formato `"{title}\n{abstract}"`, que es el formato usado en entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision, audio ni generacion de texto libre.
- Multilingue: no; solo ingles.

## Casos de uso

- Triaje y ordenacion de resultados de PubMed: clasificar por diseno los articulos recuperados en una busqueda para agruparlos o filtrarlos (por ejemplo, mostrar primero ensayos aleatorizados) antes de la lectura humana.
- Rellenado previo de tablas de evidencia: preasignar la columna de diseno de estudio en revisiones sistematicas o metaanalisis, que el revisor luego confirma o corrige.
- Seleccion de comprobaciones metodologicas en `pubmed-appraiser`: decidir que listas de verificacion aplican a un articulo y que fuerza de afirmacion puede sostener, en funcion del diseno predicho.
- Linea base rapida para clasificacion de texto biomedico: entrenamiento en torno a un minuto en CPU y artefacto de 11 MB, adecuado como referencia frente a modelos transformers en experimentos comparativos.
- Clasificacion de articulos aun no indexados: cuando no existe indexacion de la NLM, el modelo infiere el diseno a partir del propio texto del titulo y el resumen.
- Procesamiento por lotes de ficheros de citas: clasificar conjuntos de resumenes exportados de PubMed en local sin GPU, con un coste de inferencia minimo.
- Filtrado editorial o de contenidos: detectar rapida y aproximadamente el diseno de estudio de articulos entrantes en flujos de curacion bibliografica.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre una particion estratificada retenida del 20% (792 resumenes no vistos), `random_state=13`, con la indexacion de la NLM como verdad de referencia:

| Clase | Precision | Recall | F1 | n |
|---|---:|---:|---:|---:|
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

No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos. Las métricas anteriores figuran como no verificadas en el model-index.

## Requisitos de hardware

- Inferencia en CPU unicamente: el artefacto ocupa aproximadamente 11 MB y no requiere GPU.
- VRAM estimada: no aplica (modelo de bolsa de n-gramas + regresion logistica ejecutado en CPU).
- GPU recomendadas: ninguna; funciona en cualquier equipo, incluidos portatiles.
- Cabe en cualquier consumer GPU y en equipos sin GPU dedicada.
- Despliegue: carga directa con `joblib` en Python tras descargar con `huggingface_hub`; el repositorio `pubmed-appraiser` ofrece `uv sync` y `uv run pubmed-appraiser download-models`, que verifica el hash SHA-256. No compatible con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de pesos tipo transformer.
- Version de scikit-learn recomendada: 1.9.1, con la que se serializo el modelo, para evitar avisos al deserializar.
- Latencia y throughput estimados: no disponibles; el autor solo indica que el entrenamiento completo, con 3.960 resumenes, tarda aproximadamente un minuto en CPU de portatil.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoria (clasificacion de diseno de estudio en PubMed) con datos de parametros, contexto, licencia y rendimiento. Por tanto, la comparativa cuantitativa se considera no disponible. La referencia mas proxima es el propio flujo `pubmed-appraiser`, que utiliza este clasificador solo cuando no existe indexacion de la NLM.

## Limitaciones y advertencias

- Solo contempla resumenes en ingles de 2012 a 2025; articulos antiguos, en otros idiomas, preprints y resumenes de congresos no fueron probados.
- Diez clases unicamente: la aleatorizacion mendeliana y los estudios de exactitud diagnostica se reconocen mediante reglas de redaccion en `pubmed-appraiser`, no por el modelo.
- Las etiquetas de referencia proceden de la indexacion de la NLM, que no es perfecta, por lo que parte del error es ruido de etiqueta.
- Clases debiles: ensayos no aleatorizados (recall 0,58), revisiones sistematicas sin metaanalisis (0,70) y estudios de cohorte (0,71).
- Uso previsto: triaje y herramientas de investigacion; no debe usarse para decisiones clinicas ni para sustituir la indexacion de la NLM o la lectura de los metodos por un revisor.
- Riesgo de seguridad al cargar el fichero: los ficheros `joblib` son pickles y pueden ejecutar codigo al deserializarse; verificar el SHA-256 indicado antes de usar.
- Licencia MIT: permisiva para uso comercial y modificacion, siempre que se conserve el aviso de copyright y la licencia.
- El artefacto fue serializado con scikit-learn 1.9.1; versiones distintas pueden producir avisos de deserializacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/pubmed-study-type-classifier
- Repositorio GitHub de `pubmed-appraiser`: https://github.com/victoria-lpt/pubmed-appraiser
- Demo Space: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Extension de Chrome: https://chromewebstore.google.com/detail/pubmed-appraiser/pknfbbcojkoknmnpmkmapdonjdnkflcl
- Release con el fichero del modelo: https://github.com/victoria-lpt/pubmed-appraiser/releases/tag/models-v1
