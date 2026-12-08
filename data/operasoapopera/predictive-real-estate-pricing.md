# operasoapopera/predictive-real-estate-pricing

## Resumen

`predictive-real-estate-pricing` es un modelo de regresión supervisada publicado por el usuario `operasoapopera` en Hugging Face, orientado a la estimación del precio de transacción de propiedades residenciales. No se trata de un modelo de lenguaje ni de una red neuronal: es un estimador lineal serializado con `joblib` que implementa una **Ridge Regression** (regresión de cresta con regularización L2, `alpha=1.0`) sobre `scikit-learn` 1.6.1. El pipeline declarado en el Hub es `tabular-regression`.

El modelo se entrenó sobre un dataset de transacciones inmobiliarias del estado de Washington (EE. UU.), con 4.549 registros tras filtrar anomalías y 131 características de entrada: 12 variables estructurales numéricas estandarizadas y 119 variables geográficas codificadas mediante one-hot encoding (ciudad y código postal). El objetivo es predecir el valor monetario final en dólares estadounidenses, transformado previamente a escala logarítmica natural.

Su relevancia práctica es acotada y muy específica: sirve como referencia metodológica para quien necesite un baseline de valoración inmobiliaria reproducible, con métricas declaradas (R² de 0,767 en escala logarítmica, MAPE del 19,63 %) y advertencias explícitas sobre sesgo geográfico y temporal. El repositorio ocupa 0,0 GB, no registra descargas ni likes, y la model card está redactada en indonesio. No debe confundirse con un modelo fundacional: carece de arquitectura transformer, de contexto y de capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión lineal con regularización L2 (Ridge Regression), `alpha=1.0`; pipeline de `scikit-learn` 1.6.1 con `StandardScaler` y one-hot encoding |
| Parametros totales | No disponible (no se declara el número de coeficientes; con 131 características de entrada más intercepto, el orden de magnitud sería de 132 coeficientes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (serialización `joblib`; no hay cuantización de pesos) |
| Idiomas soportados | `id` (indonesio) según metadatos del Hub; las variables de entrada son nombres de columna en inglés |
| Licencia | MIT |
| Formato de pesos | `joblib` (incluye `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib` y `metadata.joblib` según el ejemplo de uso) |

## Arquitectura y entrenamiento

El modelo es un estimador lineal Ridge, es decir, una regresión por mínimos cuadrados con penalización L2 sobre los coeficientes, con hiperparámetro `alpha=1.0`. El preprocesado incluye estandarización (`StandardScaler`) de las 12 variables estructurales numéricas (`bedrooms`, `bathrooms`, `sqft_living`, `sqft_lot`, `floors`, `waterfront`, `view`, `condition`, `sqft_above`, `sqft_basement`, `yr_built`, `yr_renovated`) y codificación one-hot de `city` y `statezip`, que generan 119 columnas adicionales. La variable objetivo se transforma a logaritmo natural durante el entrenamiento y se revierte con `y = e^(y_log) - 1` en inferencia.

Los datos de entrenamiento provienen del fichero `modified_data.csv`, con transacciones del área de Washington State (Seattle, Renton, Bellevue y alrededores). Se partió de un conjunto mayor del que se eliminaron 51 registros anómalos (precios de 0 USD, cero habitaciones o cero baños), quedando 4.549 propiedades. La evaluación se realizó sobre un 20 % de datos de test aislados. No se documenta el número de épocas (no aplica), ni el uso de validación cruzada, ni técnicas de regularización adicionales, ni ajuste de hiperparámetros más allá del valor fijo de `alpha`. Tampoco se describe ninguna innovación técnica: es un baseline lineal clásico sin componentes de atención, sin decodificación especulativa y sin mecanismos de razonamiento.

## Capacidades

- Predicción de valor monetario continuo (regresión) para propiedades residenciales dentro del área metropolitana de Seattle y alrededores.
- Procesamiento de 12 variables estructurales numéricas y 2 variables categóricas geográficas (`city`, `statezip`) expandidas a 119 columnas one-hot.
- Reversión automática de la escala logarítmica a dólares nominales en la salida.
- Inferencia instantánea en CPU, sin necesidad de GPU ni de frameworks de deep learning.
- Serialización portable mediante `joblib`, cargable con `scikit-learn` 1.6.1.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- No dispone de capacidades multilingües en sentido estricto: los metadatos declaran `id`, pero las entradas son columnas tabulares en inglés.

## Casos de uso

- **Baseline de valoración automática (AVM) en prototipos**: sirve como referencia inicial para comparar modelos más complejos (gradient boosting, redes tabulares) sobre el mismo conjunto de datos de Washington State, gracias a sus métricas declaradas y a su reproducibilidad con `scikit-learn` 1.6.1.
- **Análisis de sensibilidad de carteras inmobiliarias**: al ser un modelo lineal con coeficientes interpretables, permite estimar cómo varía el precio ante cambios en `sqft_living`, `condition` o `yr_renovated`, útil para informes exploratorios de analistas financieros.
- **Docencia y formación en regresión regularizada**: el pipeline completo (escalado, one-hot, transformación logarítmica de la objetivo, Ridge con `alpha=1.0`) es un ejemplo didáctico cerrado para explicar fuga de datos, colinealidad y efecto de outliers.
- **Filtro previo en procesos de underwriting hipotecario**: puede emplearse como primera estimación de valor en un flujo de concesión de crédito, siempre que se restrinja a propiedades del área de Seattle y se complemente con una tasación profesional.
- **Detección de anomalías de precio**: comparando la predicción del modelo con el precio real de una transacción, se pueden marcar operaciones con desviaciones superiores al MAPE del 19,63 % para revisión manual.
- **Pruebas de integración de pipelines de datos tabulares**: al ocupar 0,0 GB y cargarse con `joblib`, es adecuado para tests unitarios de sistemas de ingesta y validación de esquemas de 131 columnas en entornos CI.
- **Estimación rápida en cuadros de mando internos**: para visualizaciones de precio medio por código postal dentro del estado de Washington, con la advertencia de que los datos subyacentes son de 2014.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, evaluados sobre el 20 % de test aislado. No se proporcionan comparaciones con otros modelos.

| Metrica | Escala logaritmica | Escala USD nominal |
|---|---|---|
| R² | 0,7671 (76,71 %) | -2,3817 (-238,17 %) |
| MAE | 0,1595 log units | 120.421,51 USD |
| MAPE | No disponible | 19,63 % |
| RMSE | No disponible (la etiqueta figura en los metadatos pero no se reporta el valor) | No disponible |

El R² negativo en escala nominal se explica en la propia model card por el efecto desproporcionado de propiedades de lujo con precios de varios millones de dólares, que penalizan la suma de errores al cuadrado. Este comportamiento es coherente con una pérdida cuadrática aplicada sobre una distribución de cola pesada.

## Requisitos de hardware

- **VRAM**: no requiere GPU. El modelo se ejecuta íntegramente en CPU; el repositorio ocupa 0,0 GB.
- **GPU recomendadas**: no aplica. Cualquier CPU x86 o ARM moderna es suficiente.
- **GPU de consumo**: irrelevante; no hay soporte CUDA ni ventaja alguna en usar una RTX 4090, A100 o H100.
- **Memoria RAM**: unos pocos megabytes para cargar los cuatro artefactos `joblib` (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`).
- **Opciones de despliegue**: `joblib.load` en Python con `scikit-learn` 1.6.1; también es posible exportar los coeficientes a un servicio REST ligero (FastAPI, Flask) o integrarlo en un notebook. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no se publican mediciones. Para una regresión lineal con 131 características, la latencia esperada por predicción es del orden de microsegundos en CPU, aunque el dato no está confirmado por el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual de la misma categoría (regresión tabular sobre datos inmobiliarios), podrían considerarse alternativas genéricas como `scikit-learn` `GradientBoostingRegressor`, `XGBoost` o `LightGBM`, pero no se han publicado resultados de benchmarks de este modelo frente a ellas, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `predictive-real-estate-pricing` | No disponible (132 coeficientes aprox.) | No aplica | R² 0,7671 (log), MAPE 19,63 % | MIT | Hugging Face, 0 descargas |
| Alternativas tabulares (XGBoost, LightGBM, GradientBoosting) | No disponible | No aplica | No disponible | Según implementación | No disponible |

## Limitaciones y advertencias

- **Sesgo geográfico**: entrenado exclusivamente con datos de Washington State (Seattle, Renton, Bellevue y alrededores). No es fiable para valorar propiedades fuera de esa área, tal como advierte la propia model card.
- **Sesgo temporal**: los datos de transacción son de 2014. El modelo no incorpora inflación, tipos de interés ni dinámicas de mercado posteriores, lo que invalida su uso para valoraciones actuales sin recalibración.
- **Sensibilidad a outliers**: la pérdida cuadrática de Ridge hace que las propiedades de lujo (varios millones de USD) generen desviaciones nominales muy elevadas; el R² en escala USD es de -238,17 %.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de predicciones absurdas si se introducen valores fuera del dominio de entrenamiento (por ejemplo, códigos postales no vistos, que el one-hot codificará como vector nulo).
- **Supuesto de linealidad**: la relación entre características y precio se modela como lineal; interacciones como `sqft_living` × `city` no se capturan sin ingeniería de características adicional.
- **Licencia MIT**: permite uso comercial y modificación, pero no exime de responsabilidad sobre las decisiones financieras tomadas a partir de las predicciones.
- **Caveat de producción**: la serialización depende de `scikit-learn` 1.6.1; cargar el modelo con otra versión puede producir avisos o errores de compatibilidad. Además, el ejemplo de código de la model card es incompleto (no muestra la llamada a `predict`).
- **Idioma de la documentación**: la model card está en indonesio, lo que puede dificultar la revisión por parte de equipos hispanohablantes o angloparlantes.
- **Sin mantenimiento aparente**: 0 descargas, 0 likes y un único commit; no hay garantía de soporte ni de corrección de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/operasoapopera/predictive-real-estate-pricing
- Documentación de `scikit-learn` (versión 1.6.1 requerida): https://scikit-learn.org/stable/
- Documentación de `joblib`: https://joblib.readthedocs.io/
- Referencia de Ridge Regression en `scikit-learn`: https://scikit-learn.org/stable/modules/linear_model.html#ridge-regression
- No se han encontrado papers, blogs, repositorios ni demos adicionales asociados a este modelo en la búsqueda web realizada.
