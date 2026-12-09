# talhaakbar1036/GlobalLife-Latencyrate-prediction

## Resumen

"GlobalLife-Latencyrate-prediction" es el nombre del repositorio de Hugging Face publicado por el usuario talhaakbar1036, que en realidad contiene un proyecto de ciencia de datos tabular sobre indicadores de salud del Banco Mundial (2015-2024), no un modelo de lenguaje. El trabajo aborda tres tareas: regresión de la tasa de mortalidad infantil, clasificación del gasto sanitario por encima o por debajo de la mediana global y una previsión específica del gasto sanitario de Pakistán hasta 2026 mediante ARIMA, Prophet y LSTM.

El artefacto principal es un Random Forest ajustado que predice la mortalidad infantil (RMSE 5,47, MAE 3,14, R² 0,89) a partir de indicadores de sistema sanitario y nutrición. Se complementa con un clasificador Random Forest para el gasto sanitario, cuyo rendimiento es modesto (accuracy 0,60, ROC-AUC 0,50), y con tres modelos de series temporales para la proyección pakistaní.

Es relevante como ejemplo reproducible de un pipeline completo de machine learning clásico (limpieza, EDA, comparación de modelos, tuning y despliegue con Gradio) sobre datos abiertos del Banco Mundial, más que como modelo generativo. El repositorio pesa 0,0 GB, no tiene descargas ni likes, y la model card no documenta arquitectura de red neuronal más allá de mencionar una red neuronal y un LSTM entre los modelos comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (regresor y clasificador), regresión lineal, red neuronal, SVM, ARIMA, Prophet y LSTM (modelos tabulares y de series temporales, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no procesa texto) |
| Tipos de cuantizacion | no disponible (artefactos en .pkl, .json y .h5) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; el README está en inglés) |
| Licencia | MIT (según la model card) |
| Formato de pesos | .pkl (Random Forest, ARIMA), .json (Prophet), .h5 (LSTM) |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo de lenguaje ni una red profunda de gran escala. La tarea de regresión de mortalidad infantil compara cuatro aproximaciones: regresión lineal, red neuronal, XGBoost y Random Forest, seleccionando este último tras ajuste de hiperparámetros. La clasificación del gasto sanitario emplea regresión logística, Random Forest y SVM sobre cinco variables (crecimiento poblacional, urbanización, mortalidad infantil, incidencia de tuberculosis y prevalencia de diabetes). La previsión de Pakistán usa ARIMA, Prophet y LSTM sobre nueve años de datos anuales.

Los datos provienen de World Bank Health, Nutrition and Population Statistics (2015-2024), en formato ancho que se reestructura a tabla país-año durante el preprocesado. Los indicadores se reportan con calendarios distintos según el país, por lo que el cuaderno gestiona valores faltantes por tarea en lugar de descartar países. No se documenta número de tokens, composición de dataset de entrenamiento ni técnicas de RLHF o DPO, al no tratarse de un modelo generativo.

## Capacidades

- Predicción de la tasa de mortalidad infantil (por 1.000 nacidos vivos) a partir de indicadores sanitarios y nutricionales.
- Clasificación binaria del nivel de gasto sanitario (% del PIB) respecto a la mediana global.
- Previsión de series temporales del gasto sanitario de Pakistán hasta 2026 con tres métodos independientes.
- Demo interactiva en Gradio que autorrellena los sliders con los valores más recientes de cada país.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- No es un modelo de chat ni de generación de texto.

## Casos de uso

- Análisis exploratorio de salud pública: usar los indicadores del Banco Mundial y el cuaderno para estudiar correlaciones entre médicos por 1.000 habitantes, camas hospitalarias y mortalidad infantil en un conjunto de países.
- Priorización de intervenciones sanitarias: el regresor de mortalidad infantil permite estimar el efecto de mejorar el acceso a agua potable o la densidad de personal médico sobre la tasa de mortalidad.
- Clasificación presupuestaria preliminar: el clasificador de gasto sanitario sirve como cribado rápido para identificar países con gasto por debajo de la mediana global, con la advertencia de su ROC-AUC de 0,50.
- Planificación fiscal en Pakistán: las proyecciones ARIMA, Prophet y LSTM ofrecen tres escenarios de gasto sanitario (% del PIB) hasta 2026 para discusión de política pública, señalando la divergencia entre métodos.
- Docencia y reproducción de pipelines: el repositorio incluye cuaderno, dataset, artefactos y app, lo que lo hace útil como material didáctico de comparación de modelos tabulares.
- Integración en un panel de indicadores: la app Gradio puede adaptarse para consultas rápidas de mortalidad infantil por país sin escribir código.
- Evaluación de modelos de forecasting con pocos datos: el caso pakistaní (nueve años anuales) ejemplifica las limitaciones de ARIMA, Prophet y LSTM en series cortas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test:

| Tarea | Modelo | RMSE | MAE | R² / Accuracy / ROC-AUC |
|---|---|---|---|---|
| Mortalidad infantil (regresión) | Regresión lineal | 8,48 | 5,81 | R² 0,73 |
| Mortalidad infantil (regresión) | Red neuronal | 8,14 | 5,32 | R² 0,75 |
| Mortalidad infantil (regresión) | XGBoost | 5,91 | 3,08 | R² 0,87 |
| Mortalidad infantil (regresión) | Random Forest (ajustado) | 5,47 | 3,14 | R² 0,89 |
| Gasto sanitario (clasificación) | Regresión logística | — | — | Accuracy 0,60 / ROC-AUC 0,67 |
| Gasto sanitario (clasificación) | Random Forest | — | — | Accuracy 0,60 / ROC-AUC 0,50 |
| Gasto sanitario (clasificación) | SVM | — | — | Accuracy 0,40 / ROC-AUC 0,33 |

Previsión del gasto sanitario de Pakistán (% del PIB):

| Año | ARIMA | Prophet | LSTM |
|---|---|---|---|
| 2024 | 2,18 | 2,93 | 2,68 |
| 2025 | 2,10 | 2,95 | 2,75 |
| 2026 | 2,08 | — | 2,78 |

No se han publicado resultados en benchmarks estándar de IA (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- Inferencia en CPU: los modelos Random Forest, ARIMA y Prophet se ejecutan sin GPU; el LSTM en .h5 puede correr en CPU o GPU según el framework.
- VRAM estimada: no disponible; no se documenta el tamaño de la red neuronal ni del LSTM.
- GPU recomendadas: no aplica para los modelos de árboles; para el LSTM, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente dada la escala del proyecto.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Despliegue: app Gradio incluida (`app/app.py`), con `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en el sentido habitual de LLM o modelos fundacionales; el proyecto es un conjunto de modelos tabulares y de series temporales sobre datos del Banco Mundial. Como referencia metodológica podría compararse con otros cuadernos de forecasting sanitario, pero no se dispone de datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El nombre del repositorio ("Latencyrate-prediction") no coincide con el contenido real (predicción de mortalidad infantil y gasto sanitario), lo que puede inducir a error.
- El clasificador de gasto sanitario tiene ROC-AUC de 0,50 para Random Forest, equivalente a azar; no debe usarse para decisiones reales.
- El forecasting de Pakistán se basa en solo nueve años de datos anuales; los tres métodos divergen en dirección, lo que refleja alta incertidumbre.
- Los indicadores del Banco Mundial se reportan con calendarios irregulares y contienen valores faltantes, gestionados de forma ad hoc por tarea.
- No hay documentación de sesgos, evaluación de robustez ni validación externa fuera del conjunto de test.
- No es un modelo de lenguaje: no procesa texto libre, no soporta tool calling ni agentes, y no debe presentarse como tal.
- La licencia MIT indicada en la model card debe verificarse en el archivo LICENSE del repositorio antes de uso comercial.
- El repositorio no tiene descargas ni likes y fue creado en 2026-12-09, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/talhaakbar1036/GlobalLife-Latencyrate-prediction
- Dataset de origen (World Bank Health, Nutrition and Population Statistics): no disponible como enlace directo en la información proporcionada.
