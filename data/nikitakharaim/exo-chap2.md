# NikitaKharaim/exo-chap2

## Resumen

`NikitaKharaim/exo-chap2` es un clasificador tabular basado en Random Forest publicado por Nikita Kharaim el 8 de diciembre de 2026. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto de Scikit-learn entrenado con el clasico dataset Iris para predecir la especie de una flor (Setosa, Versicolor o Virginica) a partir de cuatro medidas morfologicas en centimetros. Su relevancia es exclusivamente didactica y de demostracion de flujos MLOps basicos.

El modelo emplea 100 estimadores de arbol con `random_state=42` y se distribuye bajo licencia MIT. El pipeline declarado en Hugging Face es `tabular-classification` y el unico idioma etiquetado es ingles, aunque el modelo no procesa texto: la etiqueta de idioma es irrelevante para su funcionamiento real.

Dado que se entrena sobre las 150 observaciones del dataset Iris (120 para entrenamiento, 30 para test), su huella es minima y no requiere GPU. Es un ejemplo de referencia para probar integraciones de Hugging Face con modelos clasicos de Scikit-learn, no una herramienta para entornos de produccion con datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (Scikit-learn `RandomForestClassifier`) |
| Parametros totales | no disponible (no aplica; 100 arboles de decision) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no aplica (modelo tabular); etiquetado como `en` |
| Licencia | MIT |
| Formato de pesos | pickle serializado (`models/iris_classifier.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es un bosque aleatorio de 100 arboles de decision sobre cuatro variables de entrada (longitud y anchura del sepal, longitud y anchura del petalo, en centimetros). El entrenamiento se realizo con Scikit-learn sobre el dataset Iris incluido en la propia libreria, con un split 80/20 (`test_size=0.2`) y semilla `random_state=42`, resultando en 120 observaciones de entrenamiento y 30 de evaluacion. El dataset original es equilibrado: 50 muestras por especie.

No hay fases de RLHF, DPO ni preentrenamiento con corpus de texto. La reproducibilidad esta documentada en la model card con un commit SHA (`515f3f20bb6f26566e818769902637232f820b20`) y comandos de entrenamiento basados en `uv` (`uv sync` y `uv run train.py`). El hash del dataset y el run ID de MLflow figuran como no disponibles.

## Capacidades

- Clasificacion tabular multiclase en tres categorias: Setosa, Versicolor y Virginica.
- Entrada de cuatro variables numericas continuas en centimetros.
- Salida de etiqueta de clase (y, segun la implementacion, probabilidades por clase via `predict_proba`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de machine learning: sirve como primer ejemplo end-to-end de entrenamiento, evaluacion y publicacion de un modelo en Hugging Face, con comandos reproducibles documentados.
- Pruebas de integracion MLOps: util para validar pipelines que cargan artefactos pickle desde el Hub y ejecutan inferencia tabular en CI.
- Benchmark de referencia en tutoriales: el dataset Iris es un estandar de facto, lo que permite comparar rapidamente flujos de trabajo entre frameworks.
- Validacion de entornos de ejecucion: al no requerir GPU ni dependencias pesadas, es adecuado para comprobar que un entorno con Scikit-learn y Python funciona correctamente.
- Demostracion de serializacion segura: permite ilustrar las precauciones al cargar ficheros pickle de terceros, tal como advierte la propia model card.
- Ejemplo de documentacion de model cards: el README del autor incluye secciones de factores, metricas, consideraciones eticas y reproducibilidad que pueden servir de plantilla.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---:|---|
| Accuracy | 1.00 | Test (30 obs.) |
| Precision macro | 1.00 | Test (30 obs.) |
| Recall macro | 1.00 | Test (30 obs.) |
| F1 macro | 1.00 | Test (30 obs.) |

Desglose por clase en el conjunto de test (segun la model card):

| Clase | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| Setosa | 1.00 | 1.00 | 1.00 | 10 |
| Versicolor | 1.00 | 1.00 | 1.00 | 9 |
| Virginica | 1.00 | 1.00 | 1.00 | 11 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo. El 100 % de acierto sobre 30 observaciones no es estadisticamente concluyente.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el artefacto pickle ocupa del orden de kilobytes a pocos megabytes.
- Opciones de despliegue: carga directa con `pickle`/`joblib` y Scikit-learn; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; en la practica la inferencia es del orden de microsegundos a milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Dataset | Accuracy reportada | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| NikitaKharaim/exo-chap2 | Random Forest (100 arboles) | Iris | 1.00 (test 30 obs.) | MIT | Hugging Face |
| Clasificadores Iris de Scikit-learn (referencia) | Multiples (SVM, Logistic Regression, etc.) | Iris | ~0.95-1.00 tipico | BSD-3 | Incluidos en la libreria |
| Modelos tabulares del Hub con pipeline `tabular-classification` | Variable | Variable | no disponible | Variable | Hugging Face |

La comparativa se limita a clasificadores del mismo dataset porque no hay modelos directamente equivalentes con metricas publicadas en la informacion disponible.

## Limitaciones y advertencias

- Dataset muy pequeno (150 observaciones), lo que limita la significacion estadistica de las metricas.
- Solo cubre tres especies de Iris; no generaliza a otras plantas ni a otros dominios.
- El 100 % de accuracy en 30 muestras de test no garantiza rendimiento perfecto en datos reales; se recomienda validacion cruzada adicional.
- Sensible a errores de medida, valores faltantes y cambios en la distribucion de las variables.
- Los ficheros pickle pueden ejecutar codigo arbitrario al cargarse: solo deben cargarse desde fuentes de confianza.
- La etiqueta de idioma `en` es irrelevante; el modelo no procesa lenguaje natural.
- Uso previsto exclusivamente educativo; no apto para decisiones criticas.
- No hay informacion sobre sesgos especificos mas alla de la ausencia de datos personales en el dataset.

## Enlaces

- Hugging Face: https://huggingface.co/NikitaKharaim/exo-chap2
- Dataset Iris en Scikit-learn: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html
- Documentacion de `RandomForestClassifier`: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
