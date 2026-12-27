# Subhasish1982/predictive-maintenance-engine

## Resumen

`Subhasish1982/predictive-maintenance-engine` es un clasificador binario de tablas basado en XGBoost, publicado por el usuario Subhasish1982, orientado a mantenimiento predictivo de motores. Predice, a partir de seis lecturas de sensores (RPM, presión y temperatura de aceite y refrigerante, presión de combustible), si el estado corresponde a operación normal (`0`) o requiere mantenimiento (`1`). El problema que aborda es el scoring de condicion de maquinaria con datos tabulares, un caso de uso industrial clasico donde los modelos de gradient boosting suelen ser competitivos frente a alternativas mas pesadas.

El modelo se selecciono mediante una busqueda de 81 combinaciones de hiperparametros con validacion cruzada de 3 folds y metrica objetivo ROC-AUC, obteniendo un ROC-AUC de 0,7027 en validacion. Sobre el conjunto de test retenido reporta Accuracy 0,6637, Precision 0,6894, Recall 0,8490, F1 0,7609 y ROC-AUC 0,7014. No es un modelo de lenguaje ni una red neuronal: es un artefacto XGBoost serializado, publicado bajo licencia MIT, con solo unos pocos KB de pesos e instrucciones de uso en Python.

Su relevancia es limitada y de nicho: se publica como ejemplo reproducible de pipeline MLOps (entrenamiento, metricas, importancias, aplicacion Streamlit y demo en Spaces), no como un modelo de proposito general. Para produccion real conviene tratar sus cifras como referencia de un dataset concreto y no como rendimiento garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (XGBoost, clasificador binario) |
| Parametros totales | no disponible (modelo de arboles; no se publica numero de nodos ni parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada tabular de 6 columnas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (`best_model.pkl`) y JSON nativo de XGBoost (`best_model.json`) |

## Arquitectura y entrenamiento

La arquitectura es un `XGBClassifier` de XGBoost, es decir, un ensamblado de arboles de decision con refuerzo de gradiente. La configuracion seleccionada es `max_depth=3`, `n_estimators=100`, `learning_rate=0.05`, `subsample=0.8` y `colsample_bytree=1.0`. El modelo tiene seis variables de entrada: `engine_rpm`, `lub_oil_pressure`, `fuel_pressure`, `coolant_pressure`, `lub_oil_temp` y `coolant_temp`. Las importancias publicadas asignan el mayor peso a `engine_rpm` (0,4702), seguido de `fuel_pressure` (0,1710), `lub_oil_temp` (0,1213), `lub_oil_pressure` (0,0985), `coolant_pressure` (0,0716) y `coolant_temp` (0,0674).

El entrenamiento se realizo sobre 15.628 filas con seleccion por ROC-AUC en validacion cruzada de 3 folds, explorando 81 combinaciones de hiperparametros. La model card no especifica el origen del dataset, la composicion de la clase positiva, ni si hubo ingenieria de caracteristicas o preprocesado adicional; tampoco se menciona RLHF/DPO ni refuerzo por otra via (no aplica a este tipo de modelo). No se documenta ninguna innovacion tecnica mas alla del tuning y el empaquetado de artefactos de evaluacion.

## Capacidades

- Clasificacion binaria tabular: devuelve `0` (operacion normal) o `1` (requiere mantenimiento), y expone probabilidad via `predict_proba`.
- Inferencia rapida sobre un vector de seis caracteristicas numericas en unidades fisicas (rev/min, bar, grados C).
- Seleccion de umbral ajustable en la aplicacion: la prediccion se obtiene comparando la probabilidad con un umbral (0,5 por defecto en el ejemplo).
- Interpretabilidad basica mediante `feature_importance.json` y el informe de evaluacion, con matriz de confusion y reporte de clasificacion.
- Soporte de tool calling y function calling: no disponible; no es un modelo de lenguaje.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; la salida es numerica, la documentacion esta en ingles.
- Capacidades especiales (modo thinking, vision, audio, texto generativo): no disponible.

## Casos de uso

- Mantenimiento preventivo en planta: el modelo puntua lecturas de sensores de motor y marca activos con probabilidad alta de requerir mantenimiento, permitiendo priorizar inspecciones antes de una averia.
- Integracion en sistemas SCADA o historizadores: con seis columnas numericas y un modelo de arboles de pocos nodos, la inferencia se puede ejecutar en cada lectura o en lotes horarios sin latencia apreciable.
- Priorizacion de ordenes de trabajo: dado su recall de 0,8490 en test, serviria para reducir falsos negativos y oso atender primero las alertas; los falsos positivos se gestionan con revision humana porque la precision es 0,6894.
- Prueba de concepto de MLOps: el repositorio incluye `model_metadata.json`, `metrics.json` y `evaluation_report.json`, lo que facilita reproducir el flujo de entrenamiento, evaluacion y despliegue en pipelines de CI/CD.
- Demo interactiva para equipos no tecnicos: la aplicacion Streamlit incluida y el Space asociado permiten simular escenarios variando RPM, presiones y temperaturas y ver la probabilidad de mantenimiento.
- Deteccion de derivas sencilla: al ser un modelo ligero y de features fisicas, sirve como linea base contra la que comparar modelos mas complejos o futuras versiones reentrenadas.
- Analisis de sensibilidad de variables: las importancias publicadas permiten argumentar que sensores monitorizar con mas frecuencia (`engine_rpm` concentra casi la mitad del peso).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test retenido:

| Metrica | Valor |
|---|---:|
| Accuracy | 0,6637 |
| Precision | 0,6894 |
| Recall | 0,8490 |
| F1-score | 0,7609 |
| ROC-AUC | 0,7014 |
| ROC-AUC (3-fold CV, mejor configuracion) | 0,7027 |

No se han publicado resultados comparativos frente a otros modelos del mismo dataset en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo se ejecuta en CPU. No se ha publicado el tamano exacto de los archivos, pero el repositorio indemostrar 0,0 GB en la informacion de Hugging Face, propio de un artefacto XGBoost de pocos nodos.
- GPU recomendadas: no necesaria. Cualquier CPU sirve; una GPU no aporta beneficio relevante para 100 arboles de profundidad 3.
- Cabe en cualquier equipo consumer, incluso en microcontroladores o entornos embebidos si se compila el modelo (avenible usando XGBoost en un servicio).
- Opciones de despliegue: `joblib` en Python (`joblib.load("best_model.pkl")`), `xgboost.XGBClassifier().load_model("best_model.json")`, contenedor Docker incluido en el repositorio y Streamlit Community Cloud. vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; para inferencia por lotes de 100 arboles de profundidad 3 sobre 6 features se espera un orden de microsegundos a milisegundos por fila en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparaciones frente a otros modelos en la informacion disponible. Como alternativas genericas de la misma categoria (clasificacion tabular binaria), se considerarian habitualmente `LightGBM`, `CatBoost`, `Random Forest` o una regresion logistica regularizada, pero no hay datos medidos para establecer diferencias frente a este modelo.

| Modelo | Tipo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Subhasish1982/predictive-maintenance-engine | XGBoost | no disponible | 6 features tabulares | ROC-AUC 0,7014 en test | MIT | Hugging Face |
| LightGBM / CatBoost / Random Forest | Boosting / ensamblados | no disponible | tabular | no disponible | MIT / Apache 2.0 | librerias publicas |

## Limitaciones y advertencias

- Modelo altamente especifico: asume exactamente seis caracteristicas numericas en las unidades indicadas (rev/min, bar, grados C); cualquier cambio de nombre, unidades o escala invalida la inferencia.
- Rendimiento modesto: ROC-AUC 0,7014 y Accuracy 0,6637 indican una separacion limitada entre clases; no debe usarse como unico criterio para decidir paradas de planta.
- Precision 0,6894 implica una proporcion apreciable de falsos positivos, con coste asociado en inspecciones innecesarias.
- No se documenta el dataset de origen, el metodo de particion train/test ni si existe fuga de datos; sin esa informacion las metricas pueden no ser extrapolables a otros entornos.
- Riesgo de sobreajuste al rango de operacion del dataset: no se han publicado analisis de deriva ni validacion fuera de dominio.
- No soporta texto, vision, audio ni herramientas; no es un modelo de lenguaje, y la mayoria de las secciones habituales de una ficha de LLM no aplican.
- Licencia MIT: permite uso comercial y modificaciones sin restriccion relevante, siempre que se conserve el aviso de copyright.
- El repositorio muestra 0 descargas y 0 likes, sin evidencia de validacion por terceros; tratese como material experimental.
- No se documenta si el modelo requiere preprocesado (escalado, imputacion de nulos); el ejemplo de uso pasa el DataFrame directamente, por lo que entradas con valores ausentes pueden fallar o comportarse de forma no prevista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Subhasish1982/predictive-maintenance-engine
- Repositorio GitHub: https://github.com/subhasish1982-hue/Project-11-Predictive-Maintenance
- Demo interactiva en Spaces: https://huggingface.co/spaces/Subhasish1982/predictive-maintenance-demo
- Aplicacion Streamlit: se inicia con `streamlit run app.py` desde el repositorio GitHub, o con el Dockerfile incluido o Streamlit Community Cloud.
