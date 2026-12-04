# ysmttan/used-car-price-prediction

## Resumen

El modelo `ysmttan/used-car-price-prediction` es un regresor tabular supervisado basado en regresión Ridge con un parámetro de regularización `alpha=10.0`, entrenado para estimar el valor de mercado de vehículos de segunda mano en dólares estadounidenses. Lo desarrolla el usuario ysmttan y se publica en Hugging Face como un artefacto de scikit-learn serializado con joblib, orientado a concesionarios, tasadores y compradores particulares que necesiten una referencia objetiva de precio. No es un modelo de lenguaje: es un pipeline clásico de machine learning tabular.

El modelo se apoya en siete variables de entrada (fabricante, modelo, año, cilindrada, kilometraje, tipo de combustible y transmisión) y devuelve un precio continuo en un rango observado de 6.704,95 a 41.780,50 USD. Se entrenó sobre un conjunto de 1.000 registros procedentes de un dataset público de Kaggle, con una partición 80/20 (800 filas de entrenamiento y 200 de test) fijada con `random_state=42`.

Su relevancia es acotada y de tipo práctico: sirve como línea base reproducible para tareas de regresión tabular con variables categóricas codificadas como dummies y escalado previo de las numéricas. No incorpora arquitecturas de deep learning, ni capacidades generativas, ni soporte multilingüe. El repositorio ocupa 0,0 GB según Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion Ridge (regresion lineal regularizada L2) sobre pipeline de scikit-learn |
| Parametros totales | no disponible (los coeficientes dependen del numero de features tras one-hot encoding; no se publica el recuento exacto) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (no se publican pesos en formatos cuantizados; se distribuye en joblib) |
| Idiomas soportados | no disponible (no procesa texto libre; las categorias estan en ingles: Audi, BMW, Ford, Honda, Toyota) |
| Licencia | no disponible |
| Formato de pesos | joblib (scikit-learn 1.6.1); incluye `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib` y `metadata.joblib` |

## Arquitectura y entrenamiento

El modelo es una regresión Ridge, es decir, una regresión lineal con penalización L2 sobre los coeficientes, con `alpha=10.0`. El pipeline incluye un escalador (`scaler.joblib`) aplicado a las variables numéricas y una codificación one-hot de las variables categóricas, gestionada a través de la lista de features y de metadatos (`feature_names.joblib` y `metadata.joblib`). El autor no documenta el número exacto de coeficientes resultantes ni el detalle de la ingeniería de variables más allá de esta codificación.

El entrenamiento se realizó sobre el dataset Car Price Prediction de Kaggle (1.000 registros, 7 features de entrada y 1 target continuo), con partición 80/20 y semilla fija `random_state=42`. No se menciona uso de validación cruzada, búsqueda de hiperparámetros más allá del valor de `alpha`, ni técnicas de aumento de datos. Tampoco se documenta ningún proceso de RLHF, DPO ni ajuste fino adicional, algo esperable en un modelo de este tipo. La innovación técnica es nula por diseño: se trata de un baseline lineal regularizado.

## Capacidades

- Predicción de precio continuo de vehículos de segunda mano en USD a partir de siete atributos tabulares.
- Manejo de variables categóricas (fabricante, modelo, combustible, transmisión) mediante codificación one-hot.
- Normalización interna de variables numéricas (año, cilindrada, kilometraje) mediante el escalador incluido en el repositorio.
- Inferencia determinista y reproducible: misma entrada produce misma salida.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Tasación inicial en concesionarios: dado un vehículo con marca, modelo, año, cilindrada, kilometraje, combustible y transmisión, el modelo devuelve un precio de referencia en USD que el tasador puede usar como punto de partida antes de la inspección física.
- Herramienta de trade-in: integrar el pipeline en el flujo de compraventa para ofrecer una estimación automática al cliente que entrega su coche, sabiendo que el error medio absoluto es de aproximadamente 1.808 USD.
- Comparador de precios para particulares: una web o app puede llamar al modelo con los datos del anuncio y contrastar si el precio pedido se aleja del valor estimado, usando el RMSE de 2.233 USD como banda de referencia.
- Filtro previo en plataformas de anuncios clasificados: detectar anuncios con precios anómalos (muy por encima o por debajo de la predicción) para revisión manual, aprovechando que el modelo es barato computacionalmente y se ejecuta en CPU.
- Docencia y prototipado de pipelines tabulares: sirve como ejemplo reproducible de extremo a extremo (carga con `hf_hub_download`, escalado, one-hot y predicción) para cursos de scikit-learn.
- Baseline en proyectos de valoración de activos: punto de comparación antes de probar modelos no lineales (gradient boosting, random forest) sobre el mismo dataset, dado su R² de 0,8178 en test.
- Simulación de sensibilidad de precio: variar el kilometraje o el año manteniendo el resto de variables para observar el efecto marginal estimado por el modelo, útil en análisis exploratorios.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test (n = 200):

| Metrica | Valor |
|---|---|
| RMSE | 2.232,75 USD |
| MAE | 1.807,72 USD |
| MSE | 4.985.169,20 |
| R² | 0,8178 |

No se han publicado comparaciones con otros modelos (gradient boosting, random forest, regresión lineal sin regularizar) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y los artefactos joblib son de tamaño reducido (coeficientes de una regresión sobre un conjunto de 1.000 filas).
- Opciones de despliegue: script Python con scikit-learn 1.6.1 y joblib; servicio HTTP ligero con FastAPI o Flask; integración en notebooks; no requiere vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no publicados; por la naturaleza del modelo (una multiplicación matriz-vector) la latencia por predicción es del orden de microsegundos a milisegundos en CPU, aunque no se aporta medición oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ysmttan/used-car-price-prediction | Ridge (alpha=10.0) | no disponible | no aplica | no disponible | Hugging Face |
| Regresion lineal sin regularizar sobre el mismo dataset | Lineal | no disponible | no aplica | no disponible | no publicada |
| Gradient boosting (p. ej. XGBoost o LightGBM) sobre el mismo dataset | Ensemble de arboles | no disponible | no aplica | no disponible | no publicada |

No se dispone de datos públicos de benchmarks de alternativas sobre este mismo dataset en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El dataset carece de indicadores de estado físico (historial de accidentes, mantenimiento, desgaste de neumáticos y frenos, acabados), que explican el 18,2 % restante de la varianza no capturada (1 − R²).
- Solo es válido para vehículos dentro de la distribución de entrenamiento: años 2000–2021 y las cinco marcas listadas (Audi, BMW, Ford, Honda, Toyota). Extrapolar a años más recientes o a marcas de lujo requiere reentrenamiento.
- Los coeficientes reflejan correlaciones estadísticas, no relaciones causales de valoración ingenieril; no deben interpretarse como el efecto causal de una variable sobre el precio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones poco fiables fuera de rango: entradas con kilometraje superior a 199.867 millas o cilindradas fuera de 1,0–4,5 L quedan fuera de la distribución observada.
- La licencia no está disponible, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- Dependencia estricta de `scikit-learn==1.6.1`; versiones distintas pueden romper la deserialización del joblib.
- El modelo no procesa texto libre ni mantiene conversación; cualquier interfaz de usuario debe construir las siete variables estructuradas antes de llamar al pipeline.
- No se documentan sesgos demográficos ni geográficos, pero el dataset de origen (Kaggle) puede no representar el mercado español ni europeo; los precios están en USD y asociados a la distribución de ese conjunto concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysmttan/used-car-price-prediction
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/amjadzhour/car-price-prediction/data
- Documentación de scikit-learn (Ridge): https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html
- Documentación de joblib: https://joblib.readthedocs.io/
- Documentación de huggingface_hub (`hf_hub_download`): https://huggingface.co/docs/huggingface_hub/guides/download
