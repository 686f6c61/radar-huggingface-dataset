# ysmttan/laptop-price-prediction-model

## Resumen

`ysmttan/laptop-price-prediction-model` es un modelo de regresion tabular basado en Support Vector Regression (SVR) de scikit-learn 1.6.1 que estima el precio de un portatil a partir de nueve especificaciones tecnicas: marca, tipo, familia de procesador, RAM, disco duro, peso, densidad de pixeles de pantalla y la presencia de pantalla tactil y panel IPS. Lo desarrolla Daniel Lee como proyecto final del curso MN1135 Business Data Science del Management Program, y esta pensado para que minoristas o marketplaces comprueben si un anuncio esta razonablemente valorado y para que compradores juzguen una oferta.

No es un modelo de lenguaje ni una red neuronal: es un pipeline clasico de machine learning sobre datos estructurados, serializado con joblib y publicado con la etiqueta `tabular-regression`. El target se almacena en escala logaritmica natural, de modo que el precio real se obtiene aplicando `exp()` a la prediccion. El valor devuelto corresponde a la mediana del precio para esas especificaciones, no a una estimacion exacta.

El conjunto de datos de partida tiene 1.273 filas brutas (1.271 tras eliminar dos duplicados), 9 caracteristicas de entrada y 1 variable objetivo, con precios expresados en rupias indias (INR) segun la fuente de Kaggle. El modelo se selecciono con un protocolo fijado antes de ver los resultados y se ajusto con validacion cruzada de 5 pliegues unicamente sobre el conjunto de entrenamiento, lo que aporta cierta garantia metodologica pese a la simplicidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Support Vector Regression (SVR) con kernel RBF, pipeline de scikit-learn 1.6.1 |
| Parametros totales | no disponible (modelo no neuronal; hiperparametros: kernel=rbf, gamma=0.1, epsilon=0.05, C=1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 9 caracteristicas, 23 columnas tras preprocesado) |
| Tipos de cuantizacion | no disponible (serializacion joblib; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | joblib (`laptop_price_model.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un Support Vector Regressor con kernel RBF, ajustado mediante scikit-learn 1.6.1. El preprocesado incluye la fusion de niveles categoricos raros (menos de 10 filas de entrenamiento) en la categoria `Other`, la codificacion one-hot de las variables categoricas (con el nivel mas frecuente como referencia) y la estandarizacion de las columnas numericas con `StandardScaler`. El resultado son 23 columnas de entrada cuyo orden queda fijado en `feature_names.joblib`.

El conjunto de datos se dividio 80:20 (1.016 filas de entrenamiento y 255 de test) con `random_state=42` y estratificacion por deciles de precio. El ajuste de hiperparametros se realizo con validacion cruzada de 5 pliegues exclusivamente sobre el entrenamiento, con un protocolo de seleccion fijado antes de observar los resultados. La mejor puntuacion de validacion cruzada en RMSE de escala logaritmica fue 0.2450 (± 0.0182) y los mejores hiperparametros resultaron `{'kernel': 'rbf', 'gamma': 0.1, 'epsilon': 0.05, 'C': 1}`. No se documenta uso de RLHF, DPO ni tecnicas de ajuste fino adicionales, algo esperable en un modelo de regresion tabular.

## Capacidades

- Regresion tabular: estima el precio de un portatil a partir de nueve especificaciones (RAM, peso, PPI, HDD, tactil, IPS, marca, tipo y familia de CPU).
- Prediccion en escala logaritmica con conversion a precio mediante `exp()`, devolviendo la mediana condicional del precio.
- Manejo de variables categoricas con regla explicita para niveles raros (fusion en `Other`) y codificacion one-hot consistente entre entrenamiento e inferencia.
- Estandarizacion de variables numericas con un `StandardScaler` ajustado en entrenamiento y reutilizado en inferencia.
- Inferencia sobre una unica fila mediante la funcion `prepare_row` documentada en la model card, que evita el problema de columnas perdidas al aplicar `pd.get_dummies` sobre una sola fila.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; el modelo no procesa lenguaje natural.
- Capacidades especiales: no disponible; se incluye una aplicacion Gradio (`app.py`) para uso interactivo.

## Casos de uso

- Verificacion de precios en marketplaces: un marketplace puede pasar las especificaciones de un anuncio nuevo por el modelo y comparar el precio estimado con el publicado para detectar listados atipicamente caros o baratos, usando la prediccion como referencia orientativa.
- Asistencia a compradores: una tienda o comparador puede mostrar al usuario un rango de precio esperado para una configuracion concreta (por ejemplo, 8 GB de RAM, 1,37 kg, panel IPS, CPU Intel Core i5) y ayudarle a juzgar una oferta.
- Valoracion de inventario para reventa: un minorista de equipos reacondicionados puede estimar el precio de referencia de cada unidad a partir de sus especificaciones antes de fijar el precio de venta.
- Fijacion inicial de precios en catalogos: para un nuevo modelo de portatil, el equipo comercial puede obtener una estimacion base y ajustarla segun estrategia, usando el modelo como punto de partida cuantitativo.
- Deteccion de anomalias en publicaciones: integrado en un pipeline de moderacion, el modelo puede marcar anuncios cuyo precio se aleje mucho del valor estimado para sus especificaciones, como senal para revision manual.
- Analisis de sensibilidad de precios: un analista puede variar una especificacion (por ejemplo, RAM de 8 a 16 GB o pasar de HDD a SSD) y observar el efecto estimado sobre el precio para entender que componentes explican mas la diferencia.
- Prototipado rapido en docencia o demos: al ser un modelo ligero serializado con joblib y acompanado de una app Gradio, sirve para ilustrar un flujo completo de regresion tabular en cursos o pruebas de concepto.

## Benchmarks y rendimiento

Resultados calculados una sola vez sobre los 255 portatiles de test no usados en entrenamiento ni ajuste:

| Metrica | Escala logaritmica (ln precio) | Unidad de precio (INR) |
|---|---|---|
| MAE | 0.1720 | 10.312 |
| MSE | 0.05060 | 220.404.905 |
| RMSE | 0.2249 | 14.846 |
| R² | 0.8662 | 0.8178 |
| MAPE | no disponible | 17,70 % |

- Intervalo de confianza bootstrap al 95 % para RMSE en escala logaritmica: [0.2036, 0.2456]; para R² en escala logaritmica: [0.8297, 0.8945].
- El rango de prediccion del 80 % (a partir de residuos out-of-fold de entrenamiento) contiene el precio real en el 82,0 % de los portatiles de test.
- Mejor puntuacion de validacion cruzada durante el ajuste (RMSE en escala logaritmica): 0.2450 (± 0.0182).

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un SVR serializado con joblib que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Compatibilidad con GPU de consumo: si, pero innecesaria; el modelo corre en cualquier CPU convencional.
- Opciones de despliegue: ejecucion directa con Python y scikit-learn 1.6.1 (version fijada en `requirements.txt`), carga de artefactos con `joblib` y `huggingface_hub`, y aplicacion Gradio incluida (`app.py`) para uso interactivo local.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por la naturaleza del modelo (SVR sobre 23 columnas) se espera una latencia muy baja por prediccion, aunque no se documentan cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo de regresion tabular especifico para un dataset concreto de precios de portatiles, sin benchmarks publicados frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ysmttan/laptop-price-prediction-model | no disponible (SVR) | no aplica | R² 0.8178 en test (escala de precio) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo devuelve una estimacion de referencia, no un precio exacto; la propia model card lo advierte explicitamente.
- Entrenado sobre 1.271 filas, un tamano reducido que limita la generalizacion a configuraciones poco representadas o fuera del rango observado (RAM 2-64 GB, peso 0,69-4,7 kg, PPI 90,58-352,47, HDD 0-2000 GB).
- El origen exacto del dataset no esta documentado en el fichero del curso; se infiere que deriva del dataset publico de Kaggle "Laptop Price Prediction using specifications" de Arnab Chaki, con precios en INR. La aplicabilidad a otros mercados o divisas no esta validada.
- Las predicciones se refieren a la mediana condicional del precio; la dispersion real puede ser amplia, como refleja el MAPE del 17,70 % y el intervalo de prediccion del 80 % que cubre el 82,0 % de los casos.
- Riesgo de extrapolacion: al ser un SVR con kernel RBF, las predicciones para entradas muy alejadas de la distribucion de entrenamiento pueden ser poco fiables.
- Sesgos conocidos: no documentados en la informacion disponible; al provenir de un dataset comercial concreto, puede reflejar sesgos de precios del mercado de origen.
- Licencia no disponible: no se especifican condiciones de uso comercial, por lo que su utilizacion en produccion requiere contactar con el autor o verificar los terminos del repositorio.
- Dependencia estricta de la version de scikit-learn (1.6.1) y del orden de columnas en `feature_names.joblib`; cambiar el pipeline de preprocesado puede romper la compatibilidad.
- Idiomas: la etiqueta indica `en`, pero el modelo no procesa texto; la limitacion relevante es la cobertura del dataset, no linguistica.
- No dispone de benchmarks publicados frente a alternativas, lo que dificulta evaluar su calidad relativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysmttan/laptop-price-prediction-model
- Dataset de origen inferido en Kaggle (Arnab Chaki): https://www.kaggle.com/datasets/arnabchaki/laptop-price-prediction
- Repositorio de scikit-learn: https://scikit-learn.org
- Documentacion de joblib: https://joblib.readthedocs.io
- Documentacion de huggingface_hub: https://huggingface.co/docs/huggingface_hub
- Documentacion de Gradio: https://www.gradio.app
