# WissalHalimi/archmind-classifier

## Resumen

ArchMind AI Classifier es un clasificador de texto supervisado desarrollado por WissalHalimi como segundo componente de Machine Learning del pipeline ArchMind AI, un agente de ayuda al diseno de arquitectura de software. Recibe requisitos software extraidos previamente por un LLM y predice su categoria dentro de una taxonomia de 12 etiquetas, ademas de asignar una puntuacion de confianza para señalizar desacuerdos entre el LLM y el clasificador. No es una red neuronal ni un modelo de lenguaje: es un pipeline clasico de scikit-learn basado en TF-IDF y un SVM lineal.

El modelo esta entrenado sobre el corpus Promise+ (3.677 requisitos en ingles anotados por expertos) combinado con 359 requisitos traducidos al frances y ponderados por tres, lo que da un total de 4.876 ejemplos. Su relevancia practica reside en la separacion entre requisitos funcionales y no funcionales, donde alcanza un F1 de 0,893 en test estricto en frances, mientras que la clasificacion fina en 12 clases es debil (accuracy 0,352) por el reducido tamano del dataset frances.

El proyecto esta publicado bajo licencia MIT, soporta frances e ingles, y se distribuye como ficheros joblib junto con metricas y un informe de entrenamiento. Su uso previsto es como "segunda opinion" en un flujo donde el LLM razona, el ML percibe y el humano arbitra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: FeatureUnion de TF-IDF de palabras (1-2gramas) y TF-IDF de caracteres (2-5gramas) + LinearSVC con class_weight="balanced" |
| Parametros totales | No disponible (modelo clasico, no neuronal; el numero de pesos depende del vocabulario TF-IDF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa cada requisito de forma independiente) |
| Tipos de cuantizacion | No aplica (se distribuye en joblib, sin cuantizacion) |
| Idiomas soportados | Frances (fr) e ingles (en); otros idiomas no testados |
| Licencia | MIT |
| Formato de pesos | joblib (pickle serializado de scikit-learn) |

## Arquitectura y entrenamiento

El clasificador utiliza un pipeline de scikit-learn con una `FeatureUnion` que concatena dos representaciones TF-IDF: una de palabras con n-gramas de 1 a 2, que captura el vocabulario de dominio de ingenieria de requisitos, y otra de caracteres con n-gramas de 2 a 5, que aporta robustez frente a variaciones entre frances e ingles y frente a errores tipograficos. El clasificador final es un `LinearSVC` con `class_weight="balanced"`, seleccionado tras validacion cruzada de 10 folds frente a regresion logistica y Random Forest.

Los datos de entrenamiento combinan el corpus Promise+ en ingles (3.677 requisitos anotados por expertos) con 359 requisitos traducidos al frances ponderados por un factor de 3 para equilibrar el peso linguistico, sumando 4.876 ejemplos en el modelo final. Se reserva un conjunto de test estricto en frances de 122 requisitos escritos a mano y nunca vistos durante el entrenamiento. El entrenamiento usa semilla fija (42) y registro opcional en MLflow bajo el run `classifier_exigences`. Los ficheros de entrenamiento armonizados en parquet se publican en el dataset `WissalHalimi/archmind-datasets`.

Junto al SVM se distribuye un segundo modelo de regresion logistica no ponderada (`classifier_logreg.joblib`) cuya funcion es proporcionar probabilidades y un score de confianza. En produccion se aplica un umbral de confianza del 60 % para marcar los casos dudosos y derivarlos a revision humana.

## Capacidades

- Clasificacion de requisitos software en 12 categorias de la taxonomia ArchMind.
- Distincion funcional frente a no funcional con F1 de 0,893 en test estricto frances y 0,902 en validacion cruzada de 5 folds.
- Asignacion de puntuacion de confianza mediante probabilidades de regresion logistica.
- Deteccion de desacuerdos entre la prediccion del clasificador y la extraccion previa del LLM, para arbitraje humano.
- Clasificacion de requisitos en frances e ingles.
- Procesamiento de requisitos individuales de forma independiente (no hay razonamiento multi-paso ni memoria de contexto).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; no es un modelo generativo.

## Casos de uso

- Clasificacion de requisitos en pipelines de ingenieria de requisitos asistida por LLM: tras la extraccion de requisitos por un modelo generativo, el clasificador asigna categoria y confianza a cada requisito, y los casos con confianza inferior al 60 % se marcan para revision humana.
- Separacion automatica de requisitos funcionales y no funcionales: con un F1 de 0,893 en test estricto frances, es adecuado para particionar un backlog de requisitos en dos bloques antes de asignarlos a equipos o plantillas de documentacion.
- Control de calidad en documentacion de arquitectura: comparar la categoria propuesta por el LLM con la prediccion del clasificador permite detectar requisitos mal etiquetados o ambiguedades antes de publicar especificaciones.
- Triage de requisitos no funcionales por subcategoria: el ejemplo de la model card (`NFR_PERF` para requisitos de rendimiento como "responder en menos de 2 segundos") muestra su uso para etiquetar requisitos de rendimiento, seguridad, cifrado, etc., con revision humana en las categorias de baja confianza.
- Analisis de corpus historicos de requisitos en ingles: los 3.677 requisitos de Promise+ permiten entrenar y validar el modelo sobre un dominio conocido de ingenieria de requisitos, util para clasificar backlogs heredados.
- Integracion en herramientas de gestion de requisitos: al ser un pipeline scikit-learn cargable con joblib, se puede invocar desde scripts o servicios Python en un flujo de preprocesado de tickets o historias de usuario.
- Experimentacion academica y reentrenamiento: los scripts `python -m src.ml.prepare_data` y `python -m src.ml.train` y el dataset parquet publicado permiten reproducir el entrenamiento con semilla fija y comparar con otros clasificadores.

## Benchmarks y rendimiento

Baseline en ingles (Promise+, validacion cruzada estratificada de 10 folds, n = 3.677):

| Modelo | Accuracy | F1 ponderado | F1 macro | Funcional/NF |
|---|---:|---:|---:|---:|
| SVM lineal | 0,817 | 0,816 | 0,665 | 0,888 |
| Regresion logistica | 0,752 | 0,763 | 0,626 | 0,837 |
| Random Forest | 0,766 | 0,762 | 0,613 | 0,826 |

Modelo desplegado bilingue, evaluado en frances:

| Evaluacion | Accuracy (12 clases) | F1 ponderado | 5 categorias | Funcional/NF |
|---|---:|---:|---:|---:|
| Test estricto (122 requisitos nunca vistos) | 0,352 | 0,340 | 0,664 | 0,893 |
| Validacion cruzada 5 folds | 0,418 | 0,398 | 0,721 | 0,902 |

La model card senala explicitamente que la taxonomia fina de 12 clases es dificil sobre un dataset frances pequeno, motivo por el cual se fija un umbral de confianza del 60 % en produccion. La metrica fiable es la separacion funcional frente a no funcional, con valores de 0,89 a 0,90 en ambos regimenes de test.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es un pipeline scikit-learn en CPU, sin requisitos de GPU.
- GPU recomendadas: no aplica; no se requiere aceleracion por hardware.
- Ejecucion en consumer: si, en cualquier CPU moderna; el coste de inferencia es el de aplicar TF-IDF y un SVM lineal sobre un requisito individual.
- Opciones de despliegue: carga directa con `joblib.load` en Python; dependencias `scikit-learn==1.9.1`, `joblib` y `pandas`. La version de scikit-learn debe coincidir con la de entrenamiento. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del pipeline (TF-IDF + SVM lineal) se espera del orden de milisegundos por requisito en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en clasificacion de requisitos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ArchMind AI Classifier | TF-IDF + LinearSVC (scikit-learn) | No disponible | No aplica | F1 funcional/NF 0,893 en test estricto FR; accuracy 12 clases 0,352 | MIT | Hugging Face (`WissalHalimi/archmind-classifier`) |
| Regresion logistica (misma FeatureUnion) | TF-IDF + LogisticRegression | No disponible | No aplica | Accuracy 0,752 y F1 ponderado 0,763 en baseline EN (segun la model card) | MIT (mismo repo) | Incluido en el repo como `classifier_logreg.joblib` |
| Random Forest (misma FeatureUnion) | TF-IDF + RandomForest | No disponible | No aplica | Accuracy 0,766 y F1 ponderado 0,762 en baseline EN (segun la model card) | MIT (mismo repo) | Incluido en el repo como comparativa de entrenamiento |
| Clasificadores basados en LLM para requisitos | Modelos generativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada otros modelos comparables de clasificacion de requisitos software publicados en Hugging Face; las alternativas listadas son las comparadas internamente por el autor durante el entrenamiento.

## Limitaciones y advertencias

- El clasificador produce una segunda opinion, no un veredicto: la model card indica que el humano arbitra en caso de desacuerdo.
- La accuracy en 12 clases sobre el test estricto en frances es baja (0,352), atribuida a la taxonomia fina combinada con un dataset pequeno; no debe usarse como clasificador unico sin revision humana.
- Los requisitos deben estar redactados en frances o ingles; otros idiomas no han sido testados.
- La version de scikit-learn debe coincidir exactamente con la de entrenamiento (`scikit-learn==1.9.1`); una version distinta puede romper la carga o alterar las predicciones.
- Los ficheros `pickle`/`joblib` implican ejecucion de codigo al cargarse: solo deben cargarse ficheros de confianza.
- El modelo procesa requisitos de forma aislada, sin contexto entre ellos, por lo que no puede resolver ambiguedades que dependan de requisitos vecinos.
- No se han publicado datos sobre sesgos; al entrenarse sobre Promise+ y traducciones al frances, puede reflejar los sesgos de anotacion del corpus original.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de etiquetado erroneo con alta confianza en categorias poco representadas en el dataset frances.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere un proyecto reciente y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WissalHalimi/archmind-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/WissalHalimi/archmind-datasets
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
