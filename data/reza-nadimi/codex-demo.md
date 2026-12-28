# Reza-Nadimi/codex-demo

## Resumen

`Reza-Nadimi/codex-demo` no es un modelo de lenguaje, sino un clasificador clasico de scikit-learn serializado con joblib. Lo publica el usuario Reza-Nadimi en Hugging Face dentro de la libreria sklearn y resuelve una tarea acotada de clasificacion de flores del dataset Iris de Kaggle (tres especies: setosa, versicolor y virginica) a partir de cuatro caracteristicas numericas.

El artefacto principal es un modelo de regresion logistica entrenado con scikit-learn 1.7.0 sobre 120 muestras de entrenamiento y evaluado en 30 muestras reservadas, con resultados declarados por el autor de 96,67 % de accuracy y 96,66 % de F1 macro en el conjunto de prueba. El repositorio ocupa 0,0 GB y la unica pieza descargable que se menciona es el fichero `best_model.joblib`.

Su relevancia es documental y pedagogica: sirve como ejemplo minimo reproducible de un flujo de trabajo con sklearn, validacion cruzada estratificada y publicacion en el Hub. No aporta arquitectura neuronal, pesos en safetensors, tokenizador ni capacidad generativa alguna, por lo que no debe evaluarse como alternativa a LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica de scikit-learn (modelo lineal para clasificacion multiclase), serializada con joblib |
| Parametros totales | No disponible (no se publica el numero de coeficientes ni la forma de la matriz de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada de 4 caracteristicas numericas del dataset Iris) |
| Tipos de cuantizacion | No disponible (no aplica a un modelo de sklearn) |
| Idiomas soportados | No disponible (no aplica; la salida es una etiqueta de clase) |
| Licencia | No disponible |
| Formato de pesos | joblib (`.joblib`, fichero `best_model.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica de scikit-learn, es decir, una funcion lineal seguida de una transformacion en probabilidades para clasificacion multiclase. Segun la model card, el autor uso 120 muestras de entrenamiento procedentes del dataset Iris de Kaggle, con 3 folds estratificados, semilla 42 y un F1 macro medio de 95,85 % durante la validacion. El conjunto de test reservado contenia 30 flores y dio accuracy 96,67 %, precision macro 96,97 %, recall macro 96,67 % y F1 macro 96,66 %.

No se describe preprocesado (escalado, estandarizacion, seleccion de caracteristicas), hiperparametros (C, regularizacion, solver) ni pesos por clase, y no hubo fases de RLHF, DPO ni ajuste por instrucciones, al tratarse de un clasificador tabular. La version de libreria declarada es scikit-learn 1.7.0 y la carga se hace con `joblib.load` sobre el fichero descargado del Hub con `hf_hub_download`.

## Capacidades

- Clasificacion multiclase tabular de flores Iris en tres etiquetas (setosa, versicolor, virginica) a partir de 4 variables numericas.
- Inferencia puntual en CPU con latencia minima; no requiere GPU.
- Carga directa con scikit-learn 1.7.0 y joblib, tanto en local como descargando el artefacto del Hub.
- Reproducible: el autor documenta semilla 42, particiones estratificadas de 3 folds y el codigo en un repositorio de GitHub.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, capacidad de agentes ni multilingue.

## Casos de uso

- Docencia y formacion en machine learning: sirve como ejemplo minimo de entrenamiento, validacion cruzada estratificada y despliegue de un modelo de sklearn cargado con joblib, util para practicas de laboratorio.
- Pruebas de infraestructura de modelos en Hugging Face: permite verificar un pipeline de descarga con `hf_hub_download`, carga de artefactos joblib y ejecucion en CPU sin dependencias pesadas.
- Prototipado de un servicio de clasificacion tabular: se puede envolver en una API minimalista para demostrar el ciclo completo entrada de 4 caracteristicas, salida de etiqueta y log de predicciones.
- Validacion de pipelines de CI/CD de modelos: sirve como smoke test rapido de entornos con scikit-learn 1.7.0 fijada, comprobando compatibilidad de version y carga de artefactos.
- Comparacion de baselines tabulares: por su simplicidad, se usa como referencia linea base frente a modelos mas complejos (arboles, random forest, gradient boosting) en el mismo dataset.
- Reproduccion de experimentos academicos: al documentar semilla, folds y metricas, permite replicar el resultado declarado de aproximadamente 96,7 % de accuracy en el split de prueba.
- Ejemplo de publicacion en el Hub: su estructura (README con metricas, imagen de resultados y checkpoint) sirve de plantilla para publicar clasificadores sklearn con la etiqueta `library_name: sklearn`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 macro medio (3 folds estratificados) | 95,85 % | Entrenamiento/validacion (120 muestras) |
| Accuracy | 96,67 % | Test reservado (30 muestras) |
| Precision macro | 96,97 % | Test reservado (30 muestras) |
| Recall macro | 96,67 % | Test reservado (30 muestras) |
| F1 macro | 96,66 % | Test reservado (30 muestras) |

No se han publicado comparaciones frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB; el modelo es una regresion logistica de sklearn y se ejecuta en CPU.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Cabe en cualquier equipo consumer, incluido un portatil basico o Raspberry Pi, por el tamano del artefacto joblib (repo de 0,0 GB declarado).
- Opciones de despliegue: ejecucion nativa en Python con `joblib.load` y scikit-learn 1.7.0; opcionalmente servida con FastAPI, Flask o un script batch. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; con 4 caracteristicas de entrada la inferencia es del orden de microsegundos por muestra, dominada por el coste de carga del entorno Python.

## Comparativa con modelos similares

No se dispone de informacion de modelos comparables en la documentacion proporcionada. Como referencia generica de categoria (clasificadores tabulares de sklearn sobre Iris), existirian random forest, SVC o gradient boosting del mismo ecosistema, pero no hay datos publicados en esta ficha para comparar parametros, licencia ni rendimiento.

| Modelo | Tipo | Datos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reza-Nadimi/codex-demo | Regresion logistica (sklearn, joblib) | Kaggle Iris | No aplica | No disponible | Hub de Hugging Face |
| Alternativas sklearn (RF, SVC, GBM) | Clasificadores tabulares | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo clasifica flores Iris; su dominio de aplicacion es nulo fuera de esas 4 caracteristicas y 3 clases.
- El conjunto de test tiene solo 30 muestras, por lo que las metricas declaradas (96,67 %) tienen una varianza elevada: un unico error cambia el accuracy en 3,33 puntos porcentuales.
- No se documenta la licencia, lo que impide asumir uso comercial sin consultar al autor.
- No se detalla el preprocesado, de modo que la reproducibilidad en datos nuevos puede fallar si las caracteristicas no siguen la misma escala que en el entrenamiento.
- Se requiere scikit-learn 1.7.0 segun la model card; el artefacto joblib puede no cargar correctamente en versiones distintas por incompatibilidades de serializacion.
- Ausencia de model card de datos: se desconoce si hubo estandarizacion, gestion de nulos o seleccion de valores atipicos.
- No presenta sesgos conocidos relevantes al estar restringido al dataset Iris, pero las metricas agregadas no desglosan comportamiento por clase.
- No es adecuado como componente de un pipeline conversacional ni para tareas de generacion o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Reza-Nadimi/codex-demo
- Repositorio GitHub: https://github.com/rezaxr14/codex-demo
- Dataset Iris de Kaggle: https://www.kaggle.com/datasets/uciml/iris
- Imagen de resultados referenciada en la model card: `./results_dashboard.png` en el repositorio de Hugging Face (no se ha verificado su disponibilidad publica).
