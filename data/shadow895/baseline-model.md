# Shadow895/baseline-model

## Resumen

Shadow895/baseline-model es un clasificador clásico de identificación de paráfrasis publicado por el usuario Shadow895 en Hugging Face. No es un modelo neuronal: se trata de un pipeline de scikit-learn que combina vectorización TF-IDF (unigramas y bigramas, `min_df=2`, `sublinear_tf=True`) con una regresión logística entrenada con el solver `liblinear` y regularización C=10. El objetivo es determinar si un par de frases son paráfrasis (etiqueta 1) o no (etiqueta 0).

El repositorio contiene tres subcarpetas con modelos entrenados por separado sobre los datasets MRPC, QQP y PAWS, cada una con su propio fichero `model.joblib` que empaqueta la tupla `(vectorizer, classifier)`. La representación de cada par no usa directamente los vectores TF-IDF, sino un conjunto de características derivadas: similitud coseno entre vectores, solapamiento Jaccard de palabras, diferencia absoluta de longitud dividida entre 10, y los conteos `|A − B|` (palabras solo en una frase) y `A × B` (palabras en ambas).

Su relevancia es la de un baseline reproducible y ligero para tareas de paráfrasis: sirve como referencia mínima frente a la que comparar modelos neuronales (BiLSTM, BERT, DeBERTa) y como ejemplo de evaluación de transferencia entre dominios, ya que la model card reporta resultados cruzados entre QQP, MRPC y PAWS. El tamaño del repositorio es de 0.0 GB y las descargas y likes registrados son 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clásico de scikit-learn: TF-IDF (unigramas + bigramas) + regresión logística (`liblinear`) sobre características de par |
| Parametros totales | No disponible (no es un modelo neuronal; el número de coeficientes depende del vocabulario TF-IDF de cada dataset) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay ventana de contexto; se procesan pares de frases de forma independiente) |
| Tipos de cuantizacion | No aplica (pesos en joblib, sin cuantización) |
| Idiomas soportados | No disponibles (los datasets MRPC, QQP y PAWS son en inglés, pero la model card no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | `model.joblib` (serialización joblib de scikit-learn 1.7.2); requiere `features.py` para construir las entradas |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal clásico en dos etapas. Primero, cada frase se convierte en un vector TF-IDF con unigramas y bigramas, `min_df=2` y `sublinear_tf=True`, con el vocabulario ajustado únicamente sobre las frases de entrenamiento para evitar fuga de información. Segundo, cada par de frases se representa mediante cinco características derivadas: similitud coseno de los vectores TF-IDF, solapamiento Jaccard de palabras, diferencia absoluta de longitud en palabras dividida entre 10, `|A − B|` (palabras presentes solo en una frase) y `A × B` (palabras presentes en ambas). Sobre esas características se entrena una regresión logística con solver `liblinear`.

El hiperparámetro C se seleccionó entre {0.1, 1, 10} evaluando F1 sobre el conjunto de desarrollo; C=10 resultó el mejor para los tres datasets (MRPC, QQP y PAWS). No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que no es un modelo generativo. La innovación técnica es mínima por diseño: se trata de un baseline interpretable y barato de entrenar, pensado para medir cuánto aporta la ingeniería de características frente a modelos neuronales.

## Capacidades

- Clasificación binaria de pares de frases: paráfrasis (1) o no paráfrasis (0).
- Cálculo de probabilidad de paráfrasis mediante `predict_proba`.
- Tres modelos independientes, uno por dataset de entrenamiento (MRPC, QQP y PAWS), seleccionables según el dominio de aplicación.
- Evaluación de transferencia entre dominios: la model card reporta resultados cruzados (QQP → PAWS, QQP → MRPC).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; los datasets de origen son en inglés.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Baseline de referencia en investigación sobre paráfrasis: permite fijar un suelo de rendimiento (por ejemplo, F1 0.830 en MRPC) antes de entrenar modelos neuronales como BERT o DeBERTa, y justificar así el coste computacional adicional.
- Detección de preguntas duplicadas en foros o sistemas de soporte: el modelo entrenado en QQP puede puntuar pares de preguntas de usuarios y agrupar las equivalentes para evitar respuestas redundantes, con un coste de inferencia mínimo.
- Deduplicación de contenidos en pipelines de datos: al usar similitud coseno y solapamiento Jaccard sobre TF-IDF, puede filtrar pares de frases casi idénticas en corpus de entrenamiento o en bases de conocimiento antes de indexarlas.
- Evaluación de robustez y transferencia entre dominios: los resultados cruzados QQP → PAWS (exactitud 0.469) y QQP → MRPC (exactitud 0.502) sirven para estudiar cómo degrada un modelo de paráfrasis al cambiar de distribución, un análisis útil para diseñar conjuntos de test adversariales.
- Clasificación de bajo coste en entornos sin GPU: al ser un pipeline de scikit-learn, puede desplegarse en CPU en servicios con recursos muy limitados, por ejemplo para prefiltrar candidatos antes de pasar solo los pares ambiguos a un modelo neuronal.
- Prototipado rápido de tareas de similitud textual: la combinación de características (coseno, Jaccard, longitudes, conteos de solapamiento) es reutilizable como punto de partida para tareas relacionadas como detección de duplicados o recuperación de paráfrasis en dominios nuevos.
- Enseñanza de ingeniería de características en PLN: el repositorio ilustra de forma completa el flujo vectorizador → características de par → clasificador lineal, con selección de hiperparámetros mediante F1 en desarrollo.

## Benchmarks y rendimiento

Resultados de test reportados en la model card:

| Entrenamiento | Test | Accuracy | F1 |
|---|---|---|---|
| MRPC | MRPC | 0.750 | 0.830 |
| QQP | QQP | 0.778 | 0.676 |
| PAWS | PAWS | 0.570 | 0.626 |
| QQP | PAWS | 0.469 | 0.601 |
| QQP | MRPC | 0.502 | 0.444 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU con scikit-learn y joblib.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib.load` y `huggingface_hub.hf_hub_download`; también puede servirse mediante un endpoint propio o integrarse en pipelines de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo lineal sobre características dispersas, la inferencia es del orden de microsegundos a milisegundos por par en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en paráfrasis | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shadow895/baseline-model | TF-IDF + regresión logística | No disponible (depende del vocabulario) | No aplica | F1 0.830 en MRPC, 0.676 en QQP, 0.626 en PAWS (según model card) | No disponible | Hugging Face, 0 descargas |
| Modelos neuronales tipo BERT-base en MRPC | Transformer encoder | ~110 M | 512 tokens | No disponible en la información proporcionada | No disponible | No disponible |
| Modelos tipo DeBERTa en MRPC/QQP | Transformer encoder | ~140 M (base) | 512 tokens | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos comparativos verificados en la información proporcionada para establecer una comparativa numérica con alternativas concretas; la tabla anterior solo refleja lo que consta en la model card del modelo analizado.

## Limitaciones y advertencias

- Rendimiento bajo en PAWS (accuracy 0.570), un dataset diseñado con pares adversariales de alta superposición léxica; el modelo depende en gran medida de características superficiales (Jaccard, coseno) y no captura estructura sintáctica o semántica profunda.
- Degradación severa en transferencia entre dominios: QQP → PAWS cae a accuracy 0.469 y QQP → MRPC a 0.502, por debajo o cerca del azar, lo que desaconseja su uso fuera del dominio de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas sistemáticas en pares con solapamiento léxico alto y significado distinto, o con sinónimos sin coincidencia de palabras.
- No hay información sobre sesgos; al entrenarse sobre MRPC, QQP y PAWS (inglés), no se ha evaluado su comportamiento en otros idiomas ni en dominios especializados.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Los ficheros `model.joblib` se cargan con joblib, que puede ejecutar código arbitrario al deserializar; la propia model card advierte de cargar solo ficheros de fuentes de confianza.
- Requiere el fichero `features.py` del repositorio para construir las entradas; no es un pipeline autocontenido en un único artefacto.
- Guardado con scikit-learn 1.7.2: puede haber incompatibilidades al cargarlo con versiones distintas de la librería.
- El repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento ni validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadow895/baseline-model
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
