# zoiiiizxk/ci-failure-risk

## Resumen

`zoiiiizxk/ci-failure-risk` es un modelo de clasificación tabular basado en scikit-learn que predice, antes de que se inicie una ejecución de GitHub Actions, la probabilidad de que esta falle. Lo desarrolla el usuario `zoiiiizxk` como proyecto de la asignatura CT-378 Machine Learning y lo publica en Hugging Face con el pipeline `tabular-classification`. No es un modelo de lenguaje ni una red neuronal profunda: es un `Pipeline` de scikit-learn con un `HistGradientBoostingClassifier` ponderado por clase, serializado en un fichero `joblib`.

El modelo transforma 17 características del contexto de la ejecución (tamaño del cambio, rama, evento disparador, hora, día de la semana e historial de ejecuciones del repositorio y del workflow) en una probabilidad calibrada mediante escalado de Platt (sigmoide) y la mapea a tres niveles de riesgo: Low, Medium y High. Su relevancia práctica reside en que permite a desarrolladores y gestores de release obtener un aviso temprano antes de consumir minutos de CI o de desplegar, algo útil en repositorios con alto volumen de ejecuciones.

El artefacto se entrenó con datos del dataset GADFPD (GitHub Actions CI/CD Failure Prediction Dataset, 2016-2026) más una recolección propia de 23.818 ejecuciones de 14 repositorios públicos entre abril y noviembre de 2026. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con `HistGradientBoostingClassifier` ponderado por clase y calibración sigmoide (Platt) |
| Parametros totales | No disponible (modelo de árboles, no se reporta recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 17 características) |
| Tipos de cuantizacion | No disponible (artefacto `joblib`, no se publican cuantizaciones) |
| Idiomas soportados | No disponibles (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | `joblib` (`ci_failure_model.joblib`), acompañado de `ci_utils.py` |

## Arquitectura y entrenamiento

El modelo es un `Pipeline` de scikit-learn cuyo estimador final es un `HistGradientBoostingClassifier` con ponderación de clases. Se seleccionó por macro-F1 en validación entre seis algoritmos ajustados (regresión logística, árbol de decisión, KNN, SVM lineal, Random Forest y Histogram Gradient Boosting) mediante `RandomizedSearchCV` con `TimeSeriesSplit(5)`. Las 17 características de entrada cubren tamaño del cambio (`additions`, `deletions`, `files_modified`, `msg_len`), banderas y contexto (`is_merge`, `branch_is_main`, `event`, `hour`, `dow`) e historial por repositorio y por workflow (`repo_prior_runs`, `repo_prev`, `repo_failures_last10`, `wf_has_history`, `wf_prior_runs`, `wf_prev`, `wf_failures_last10`).

Los datos de entrenamiento provienen de dos fuentes: el dataset GADFPD (Faruna, J. et al., 2026, Mendeley Data V1, DOI 10.17632/mggwn7rj9f.1, licencia CC BY 4.0), que cubre del 8 de agosto de 2016 al 18 de abril de 2026, y una recolección propia de 23.818 ejecuciones de workflow de 14 repositorios públicos entre el 19 de abril y el 20 de noviembre de 2026, obtenida con la API REST de GitHub (`collect_binary_runs.py`). Solo se conservan ejecuciones con resultado claro de éxito o fallo y de primer intento; los nombres de repositorio y actor se hashean y no se almacena el texto de los mensajes de commit. Los datos se ordenan temporalmente y se dividen 70/15/15 en entrenamiento, validación y test. La salida del clasificador se calibra con escalado sigmoide (Platt) sobre la partición de validación ordenada en el tiempo antes de mostrarse como probabilidad estimada de fallo.

## Capacidades

- Predicción binaria de fallo de una ejecución de GitHub Actions antes de su inicio, a partir de 17 características tabulares.
- Salida de probabilidad calibrada (escalado de Platt) y mapeo a niveles de riesgo Low, Medium y High mediante bandas configurables (`risk_bands`).
- Umbral de decisión ajustable (`threshold`) almacenado en el artefacto junto con las métricas de test.
- Función auxiliar `predict` en `ci_utils.py` que aplica validación de entrada, construcción de características, calibración, umbral y bandas de riesgo.
- Transformación `log1p_clip` necesaria para desempaquetar el pipeline.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Aviso temprano en pipelines de CI: antes de lanzar un workflow, el modelo estima la probabilidad de fallo a partir del tamaño del cambio, la rama y el evento disparador; si el nivel es High, el equipo puede revisar el cambio o pedir una ejecución manual antes de consumir minutos de CI.
- Priorización de colas de ejecución: en repositorios con muchas ejecuciones concurrentes, ordenar los jobs por riesgo estimado permite reservar runners para las ejecuciones más propensas a fallar y reducir el tiempo hasta la detección de errores.
- Control de calidad en pull requests: integrar el score en un bot de revisión que marque PRs con riesgo alto para revisión humana adicional, usando las características de cambio (`additions`, `deletions`, `files_modified`) y el historial del workflow.
- Planificación de releases: un gestor de release puede consultar el riesgo de las ejecuciones del workflow de despliegue antes de aprobar un release, apoyándose en el historial de las últimas 10 ejecuciones (`wf_failures_last10`, `wf_prev`).
- Monitorización de deriva operativa: al registrar las probabilidades estimadas y compararlas con los resultados reales, los equipos pueden detectar cuándo el modelo se desvía y programar un reentrenamiento periódico.
- Análisis de fiabilidad por repositorio o workflow: agregar los scores por workflow permite identificar los pipelines con mayor tasa de fallo histórica y priorizar su refactorización.
- Filtrado de ejecuciones en repositorios nuevos: aunque la señal principal proviene del historial, en repositorios sin historial el modelo sigue produciendo una estimación basada en tamaño del cambio y evento disparador, útil como orientación inicial.

## Benchmarks y rendimiento

Métricas sobre el conjunto de test retenido, ordenado temporalmente y evaluado una sola vez:

| Metrica | Valor |
|---|---|
| macro-F1 | 0.690 |
| failure F1 | 0.449 |
| failure precision | 0.540 |
| failure recall | 0.384 |
| ROC-AUC | 0.845 |
| PR-AUC | 0.504 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto es un modelo de árboles sobre datos tabulares que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU con Python 3.12.
- Cabe en cualquier equipo, incluidos portátiles y contenedores de CI con recursos mínimos.
- Opciones de despliegue: carga directa con `joblib` y `huggingface_hub.hf_hub_download`; también puede servirse detrás de una API propia o integrarse en un paso de GitHub Actions.
- Dependencias fijadas: `scikit-learn==1.9.1`, `numpy==2.5.4`, `pandas==3.0.6`, `joblib==1.6.0` (Python 3.12). Otras versiones pueden fallar al desempaquetar el artefacto.
- Latencia y throughput: no disponibles; al ser un `HistGradientBoostingClassifier` sobre 17 características, la inferencia es de milisegundos por muestra en CPU, aunque no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de predicción de fallos de CI/CD publicados en Hugging Face con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los fallos son relativamente raros, por lo que el umbral seleccionado puede producir tanto falsas alarmas como fallos no detectados; conviene revisar las métricas de test regeneradas en el artefacto.
- La mayor parte de la señal proviene del historial de ejecuciones; un repositorio o workflow nuevos se predicen principalmente a partir del tamaño del cambio y del evento disparador.
- GADFPD cubre del 8 de agosto de 2016 al 18 de abril de 2026 y la recolección propia del 19 de abril al 20 de noviembre de 2026; la tasa de fallo difiere entre ambas fuentes y los repositorios cambian con el tiempo, por lo que el modelo puede sufrir deriva y debe reentrenarse periódicamente.
- Las ejecuciones recolectadas se muestrearon a lo largo de varios días, de modo que su historial de "últimas 10 ejecuciones" no es estrictamente consecutivo.
- Dos de los 16 repositorios objetivo no están en los datos: `kubernetes/kubernetes` no devolvió ejecuciones y `golang/go` devolvió solo 7, que se eliminaron.
- La licencia no está declarada en la información disponible, lo que impide confirmar si el uso comercial está permitido.
- El modelo no procesa texto libre, imágenes ni audio; su ámbito se limita a las 17 características tabulares definidas.
- Las versiones de dependencias están fijadas de forma estricta; entornos con versiones distintas de `scikit-learn`, `numpy`, `pandas` o `joblib` pueden no cargar el artefacto.
- El propio autor advierte de que la probabilidad mostrada es una estimación y no una garantía, y que la calibración puede desviarse a medida que cambian repositorios y workflows.

## Enlaces

- Hugging Face: https://huggingface.co/zoiiiizxk/ci-failure-risk
- Dataset GADFPD (Mendeley Data V1, DOI 10.17632/mggwn7rj9f.1): https://doi.org/10.17632/mggwn7rj9f.1
- Demo en vivo: enlazada desde el README del proyecto (no se proporciona URL directa en la información disponible)
