# operasoapopera/predictive-real-estate-pricing

## Resumen

`predictive-real-estate-pricing` es un modelo de regresión tabular supervisada publicado por el usuario `operasoapopera` en Hugging Face. No es una red neuronal ni un modelo de lenguaje: se trata de un estimador clásico de Ridge Regression (regularización L2, con alpha = 1.0) implementado con scikit-learn y serializado en formato joblib. Su objetivo es la tasación automatizada de viviendas residenciales en el estado de Washington (EE. UU.), prediciendo el precio de mercado en dólares a partir de características estructurales del inmueble y de codificación geográfica.

El modelo se entrenó sobre 4.549 registros de transacciones inmobiliarias reales tras filtrar 51 anomalías (precios de 0, habitaciones o baños a 0), con una partición 80/20 (3.639 filas de entrenamiento y 910 de test, random state 42). La variable objetivo `price` se transforma con logaritmo natural durante el entrenamiento para estabilizar la varianza y se invierte al evaluar. El pipeline incluye un `StandardScaler` para las 12 variables numéricas y codificación one-hot para las variables categóricas `city` y `statezip` (119 columnas dummy).

Su relevancia es limitada pero concreta: es un ejemplo reproducible de pipeline de tasación automatizada (AVM, *automated valuation model*) orientado a *underwriting* hipotecario y análisis de carteras REIT. El repositorio tiene 0 descargas y 0 likes, tamaño 0.0 GB y fue creado en diciembre de 2026, por lo que debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ridge Regression (regresión lineal con regularización L2), alpha = 1.0 |
| Parametros totales | No disponible (coeficientes del estimador; el número exacto no se reporta, pero el espacio de entrada es de 131 features: 12 numéricas + 119 dummy) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica (no es red neuronal; los artefactos se serializan en joblib) |
| Idiomas soportados | `id` (indonesio) y `en` (inglés) según la model card; las variables categóricas son nombres de ciudad y códigos postales de EE. UU. |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |
| Tarea | Tabular regression (supervised) |
| Variable objetivo | `price` (USD, con transformación log(1+y) en entrenamiento) |
| Features de entrada | 12 estructurales numéricas + 119 geográficas one-hot (`city`, `statezip`) |
| Métricas declaradas | R², MAE, RMSE, MAPE |

## Arquitectura y entrenamiento

El modelo es un estimador lineal de Ridge Regression con penalización L2 y alpha = 1.0, entrenado con scikit-learn. El pipeline de preprocesado aplica `StandardScaler` a las 12 variables numéricas estructurales (`bedrooms`, `bathrooms`, `sqft_living`, `sqft_lot`, `floors`, `waterfront`, `view`, `condition`, `sqft_above`, `sqft_basement`, `yr_built`, `yr_renovated`) y one-hot encoding a las categóricas `city` y `statezip`, generando 119 columnas dummy adicionales. No hay red neuronal, ni capas de atención, ni mecanismo de decodificación: es un modelo lineal clásico.

El entrenamiento se realizó sobre el dataset "US Residential Real Estate Transactions (Washington State Area)" a partir del fichero `modified_data.csv`, con 4.549 muestras tras eliminar 51 registros anómalos. La partición fue 80/20 (3.639 / 910) con `random_state=42`. La variable objetivo se transformó con logaritmo natural `log(1+y)` para estabilizar la varianza y homogeneizar los residuos, y se invirtió con la transformación inversa al evaluar en escala USD. No se reporta uso de RLHF, DPO ni técnicas de ajuste fino; tampoco se mencionan validación cruzada ni búsqueda de hiperparámetros más allá de la selección de alpha = 1.0.

## Capacidades

- Predicción de precio de vivienda en USD a partir de 12 atributos estructurales y dos variables geográficas (ciudad y código postal).
- Regresión tabular supervisada con salida escalar continua.
- Manejo de variables numéricas estandarizadas y categóricas codificadas en one-hot.
- Transformación logarítmica interna de la variable objetivo, con inversión automática en la evaluación.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo de agentes ni tiene modo "thinking".
- Capacidad multilingüe: no aplica realmente; las etiquetas de ciudad y código postal son de EE. UU. y la model card está redactada en indonesio e inglés.

## Casos de uso

- **Underwriting hipotecario automatizado**: el modelo puede generar una tasación instantánea de una vivienda a partir de sus atributos estructurales y ubicación, sustituyendo la primera estimación manual en el proceso de concesión de préstamos. Es adecuado porque la entrada son datos que el banco ya recoge en la solicitud (superficie, habitaciones, año de construcción, código postal).
- **Análisis de carteras REIT**: permite valorar agregados de propiedades residenciales en Washington State para estimar el valor de mercado de una cartera y detectar activos sobrevalorados o infravalorados. La salida en USD nominal facilita la agregación financiera directa.
- **Mitigación de riesgo crediticio inmobiliario**: combinado con el precio de compra declarado, el modelo sirve para marcar operaciones donde el precio solicitado se desvía significativamente de la estimación (por ejemplo, más de un 20 % según el MAPE reportado), señalando posible sobrevaloración.
- **Priorización de tasaciones presenciales**: en un flujo de peritaje, el modelo actúa como filtro previo para decidir qué propiedades requieren inspección física y cuáles pueden resolverse con tasación automática, reduciendo coste y tiempo.
- **Análisis exploratorio de mercado inmobiliario**: investigadores pueden usar el modelo para estudiar la elasticidad del precio respecto a variables como `sqft_living`, `condition` o `view` gracias a la interpretabilidad directa de los coeficientes de una regresión lineal.
- **Prototipado de APIs de valoración**: el pipeline de joblib (modelo + scaler + feature_names + metadata) se puede envolver en un servicio HTTP para ofrecer estimaciones en tiempo real a portales inmobiliarios o herramientas internas de banca.
- **Detección de outliers en transacciones**: comparando el precio real de una transacción con la predicción del modelo se pueden identificar operaciones atípicas (ventas entre familiares, errores de registro, fraude) que merezcan revisión.

## Benchmarks y rendimiento

| Metrica | Escala logaritmica | Escala USD original |
|---|---|---|
| R² | 76.71 % | -238.17 % |
| MAE | 0.1595 log units | 120.421,51 USD |
| RMSE | No disponible | 723.259,15 USD |
| MAPE | No disponible | 19.63 % |

El autor explica que el R² negativo en escala USD se debe a la sensibilidad cuadrática del estadístico ante outliers de propiedades de lujo con precios de decenas de millones de dólares. En el 95 % del segmento residencial común, el MAPE del 19.63 % se presenta como indicador operativo de precisión. No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- **VRAM**: no aplica; es un modelo de regresión lineal serializado en joblib, sin requisitos de GPU.
- **CPU**: cualquier CPU moderna es suficiente; la inferencia es una multiplicación matriz-vector de dimensión 131.
- **GPU recomendadas**: ninguna; no se requiere aceleración hardware.
- **Consumer GPU**: no aplica.
- **Memoria RAM**: unos pocos megabytes para cargar los artefactos joblib (el repositorio ocupa 0.0 GB según Hugging Face).
- **Opciones de despliegue**: carga directa con `joblib.load` en Python; se puede envolver en FastAPI, Flask o cualquier framework de serving. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- **Latencia y throughput**: no se reportan mediciones; por la naturaleza del modelo (regresión lineal sobre 131 features), la latencia esperada es de microsegundos a milisegundos por predicción en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `operasoapopera/predictive-real-estate-pricing` | Ridge Regression (scikit-learn) | No disponible (131 features de entrada) | No aplica | R² 76.71 % en log, MAPE 19.63 % en USD | MIT | Hugging Face |
| XGBoost / LightGBM para tasación (referencia genérica) | Gradient boosting | No disponible | No aplica | Habitualmente superior en tabular | Apache 2.0 / MIT | Librerías open source |
| Random Forest Regressor (scikit-learn) | Ensemble de árboles | No disponible | No aplica | Comparable o superior en tabular | BSD-3 | Librerías open source |
| Zillow Zestimate (servicio propietario) | No disponible | No disponible | No aplica | No disponible | Propietaria | Servicio comercial |

No se han publicado comparativas directas con modelos alternativos en la información disponible. La comparación con XGBoost, LightGBM y Random Forest es una referencia genérica de la categoría (regresión tabular), no un benchmark reportado por el autor.

## Limitaciones y advertencias

- **R² negativo en escala USD (-238.17 %)**: el modelo no explica bien la varianza en dólares nominales debido a outliers de propiedades de lujo; no debe usarse para valorar inmuebles de gama alta sin revisión humana.
- **Sesgo geográfico**: entrenado exclusivamente con datos de Washington State (EE. UU.); no es extrapolable a otras regiones sin reentrenamiento.
- **Tamaño de muestra reducido**: 4.549 registros, con solo 910 en test; la significancia estadística de las métricas es limitada.
- **Riesgo de alucinación**: no aplica en el sentido de modelos generativos, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento (ciudades o códigos postales no vistos, superficies extremas, años de construcción atípicos).
- **Dependencia del pipeline de preprocesado**: el modelo requiere cargar conjuntamente `scaler.joblib`, `feature_names.joblib` y `metadata.joblib`; un desajuste en el orden o codificación de las 131 features produce predicciones erróneas sin aviso.
- **Licencia MIT**: permite uso comercial, modificación y redistribución con atribución; no impone restricciones adicionales.
- **Estado del repositorio**: 0 descargas, 0 likes, creado en diciembre de 2026; no hay evidencia de mantenimiento, validación externa ni uso en producción.
- **Model card en indonesio**: la documentación está redactada principalmente en indonesio, lo que puede dificultar su revisión por parte de equipos hispanohablantes o angloparlantes.
- **Sin información sobre calibración**: no se reportan intervalos de confianza ni análisis de residuos por segmento, lo que limita la evaluación de fiabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/operasoapopera/predictive-real-estate-pricing
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
