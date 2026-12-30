# Subhasish1982/predictive-maintenance-engine

## Resumen

`Subhasish1982/predictive-maintenance-engine` es un clasificador tabular binario basado en XGBoost que predice si un motor requiere mantenimiento (`1`) o se encuentra en operación normal (`0`). Lo publica el usuario Subhasish1982 en Hugging Face el 27 de diciembre de 2026, dentro de un proyecto personal de mantenimiento predictivo que incluye repositorio en GitHub, una demo interactiva en Hugging Face Spaces y una aplicación Streamlit con Dockerfile. No es un modelo de lenguaje: es un árbol potenciado sobre seis variables numéricas de telemetría del motor (RPM, presión de aceite lubricante, presión y temperatura de combustible, presión y temperatura de refrigerante).

El problema que aborda es el típico de mantenimiento industrial: convertir lecturas de sensores en una señal de alerta temprana con una única etiqueta binaria. La relevancia es acotada, porque el rendimiento declarado es moderado: ROC-AUC de 0,7014 en el conjunto de prueba reservado, exactitud de 0,6637 y recall de 0,8490, lo que indica un modelo con sesgo hacia la clase positiva (alto recall, precisión baja de 0,6894). Se entrenó con 15.628 filas y ajuste de 81 combinaciones de hiperparámetros mediante validación cruzada de 3 pliegues.

El repo ocupa 0,0 GB, no tiene descargas ni likes en el momento de la consulta, la fecha de creación es del 27 de diciembre de 2026 y la actualización de la misma fecha. No se describe arquitectura de red neuronal ni un contexto de tokens: en este contexto, "contexto" se refiere a las seis entradas tabulares del modelo, no a ninguna ventana de longitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost classifier (gradient boosted decision trees), clasificación binaria tabular |
| Parametros totales | No disponible (modelo arbóreo: 100 estimadores, `max_depth=3`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en sentido de tokens; entrada fija de 6 variables numéricas (engine_rpm, lub_oil_pressure, fuel_pressure, coolant_pressure, lub_oil_temp, coolant_temp) |
| Tipos de cuantizacion | No disponible (el formato nativo de XGBoost no usa cuantización estándar de LLM; se distribuye en PKL con joblib y JSON nativo de XGBoost) |
| Idiomas soportados | `en` (etiqueta de la model card; la salida es una etiqueta binaria 0/1, sin generación de texto) |
| Licencia | MIT |
| Formato de pesos | `best_model.pkl` (joblib, usado por la app Streamlit) y `best_model.json` (formato nativo XGBoost, cargable con `xgboost.XGBClassifier().load_model`) |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost entrenado para clasificación binaria tabular con la métrica de selección `roc_auc` en validación cruzada de 3 pliegues. Los hiperparámetros seleccionados son `colsample_bytree=1.0`, `learning_rate=0.05`, `max_depth=3`, `n_estimators=100` y `subsample=0.8`, resultado de un ajuste sobre 81 combinaciones. El conjunto de entrenamiento contiene 15.628 filas y el entrenamiento se registró a las 2026-12-27 05:29:41 UTC.

No se documenta en la model card el origen de los datos, el número de tokens (no aplica a datos tabulares), ni si hubo muestreo, balanceo de clases, normalización, ingeniería de características o validación temporal. Tampoco se describe RLHF, DPO ni ningún mecanismo de ajuste por preferencias, algo que no corresponde a un modelo de este tipo. Las importancias de características indican que `engine_rpm` domina la predicción (0,4702), seguida de `fuel_pressure` (0,1710) y `lub_oil_temp` (0,1213); las tres restantes suman el 23,75 % restante.

## Capacidades

- Clasificación binaria tabular: devuelve `0` (operación normal) o `1` (mantenimiento requerido) a partir de seis variables numéricas de motor.
- Estimación de probabilidad mediante `predict_proba`: expone la probabilidad de la clase `1`, lo que permite ajustar el umbral por encima del 0,5 usado como referencia.
- Carga en dos formatos: joblib (`best_model.pkl`) y JSON nativo de XGBoost (`best_model.json`).
- Integración en pipelines de MLOps: los artefactos de metadatos, métricas, matriz de confusión, informe de clasificación e importancias se distribuyen como ficheros JSON separados.
- Servido como aplicación interactiva: la model card especifica una demo en Streamlit y un Dockerfile para despliegue.
- No tiene capacidad de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, agentes ni multi-step reasoning. No se mencionan modos de pensamiento ni etiquetas think.

## Casos de uso

- Monitorización de flota industrial con sensores DCS/SCADA: el modelo toma las seis lecturas de cada motor y emite una probabilidad de fallo; con un umbral ajustado se puede priorizar qué activos revisar antes de seguir con las rutas de inspección programadas.
- Integración en un pipeline de MLOps existente: al distribuirse en formato JSON nativo de XGBoost y con un `model_metadata.json` que documenta los hiperparámetros seleccionados, se puede versionar y cargar directamente en servicios de inferencia sin reelaborar la lógica de entrenamiento.
- Demo interactiva para validación con partes interesadas: la aplicación Streamlit y el Dockerfile permiten enseñar el comportamiento del modelo con lecturas de ejemplo sin escribir código, útil para validar el concepto con equipos de mantenimiento.
- Filtro de segundo nivel tras un sistema de alertas: por su recall de 0,8490, resulta adecuado como cribado que minimiza falsos negativos antes de un análisis más caro con datos de vibración o inspección física.
- Estudio de sensibilidad de variables: las importancias publicadas (`feature_importance.json`, con `engine_rpm` al 47,02 %) sirven para orientar qué sensores priorizar en la instrumentación y en la recogida de datos de futuros proyectos.
- Base de referencia (baseline) para proyectos de mantenimiento predictivo: al tratarse de un árbol potenciado sencillo y con licencia MIT, es un punto de partida razonable para comparar contra modelos más complejos antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de prueba reservado (held-out test):

| Metrica | Valor |
|---|---:|
| Accuracy | 0.6637 |
| Precision | 0.6894 |
| Recall | 0.8490 |
| F1-score | 0.7609 |
| ROC-AUC | 0.7014 |

| Validacion | Valor |
|---|---:|
| ROC-AUC (mejor, 3-fold CV) | 0.7027 |
| Filas de entrenamiento | 15.628 |
| Combinaciones de hiperparámetros probadas | 81 |

No se han publicado comparativas frente a otros modelos en la información disponible. Tampoco hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), que no son aplicables a un clasificador tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Es un modelo arbóreo de 100 árboles con profundidad máxima 3 sobre 6 características; el estado necesario es de kilobytes a unos pocos megabytes, por lo que se puede ejecutar en CPU sin GPU.
- GPU recomendadas: ninguna; no se requiere GPU. Cualquier GPU (A100, H100, RTX 4090 u otras) es innecesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo y también en CPU de portátil o Raspberry Pi; no se documentan requisitos concretos.
- Opciones de despliegue: aplicación Streamlit con Dockerfile (según el repositorio), carga directa con `joblib.load("best_model.pkl")` o `xgboost.XGBClassifier().load_model("best_model.json")`, y exposición mediante Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos similares en la información disponible. Por tipo de tarea (clasificación tabular binaria de mantenimiento), alternativas razonables serían modelos como LightGBM, CatBoost, regresión logística regularizada o árboles de decisión individuales, pero la model card no aporta resultados de ninguno de ellos. Tampoco se dispone de datos sobre datasets públicos de referencia (por ejemplo, sensores de motor) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Rendimiento moderado: con un ROC-AUC de 0,7014 y una exactitud de 0,6637 en prueba reservada, la capacidad discriminativa es limitada y el modelo no es fiable como único criterio de decisión de mantenimiento.
- Desbalance manifiesto entre precisión y recall: recall de 0,8490 frente a precisión de 0,6894 implica un número considerable de falsos positivos; en producción habría que ajustar el umbral de forma explícita.
- Sin información sobre el dataset original: no se detalla origen, periodo de captura, distribución de clases, ni si las 15.628 filas son mediciones reales o sintéticas; no se puede evaluar el riesgo de sobreajuste ni la generalización a otros motores.
- Sensibilidad al dominio: las entradas son únicamente seis variables de telemetría; cualquier motor con unidades o rangos distintos requerirá recalibración o reentrenamiento.
- Sin validación temporal ni detección de deriva documentada: no se describe cómo se degrada el modelo ante cambios de régimen de operación o mantenimiento.
- Idiomas: la etiqueta de idioma es `en`; no hay interfaz de texto ni soporte multilingüe, aunque en la práctica las columnas de entrada son numéricas.
- Licencia MIT: permite uso comercial y modificaciones, pero el aviso de copyright debe conservarse; la licencia no supone ninguna garantía sobre los datos de entrenamiento ni sobre el uso en sistemas críticos.
- Riesgo de alucinación: no aplica en el sentido habitual de los modelos generativos; no genera texto, por lo que el riesgo se traslada a falsos positivos y negativos en la clasificación.
- Valor de producción: la falta de documentación del conjunto de datos y de validación independiente aconseja no usarlo tal cual en entornos de seguridad de maquinaria sin una fase de verificación propia.
- Repositorio recién creado (27 de diciembre de 2026) y sin descargas ni likes: no hay evidencia de uso ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Subhasish1982/predictive-maintenance-engine
- Repositorio GitHub: https://github.com/subhasish1982-hue/Project-11-Predictive-Maintenance
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/Subhasish1982/predictive-maintenance-demo
