# Sellenee/prediksi-adopsi-tik-bos2022

## Resumen

`Sellenee/prediksi-adopsi-tik-bos2022` es un modelo de regresion tabular publicado en Hugging Face por el usuario Sellenee. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un `RandomForestRegressor` de scikit-learn serializado con joblib, entrenado para predecir el nivel de adopcion de tecnologias de la informacion y la comunicacion (TIC) en segmentos de empresas de Nueva Zelanda. El objetivo (`tingkat_adopsi`) es un porcentaje entre 0 y 100 que representa la proporcion de negocios de un segmento que seleccionan una opcion de respuesta concreta en la encuesta.

El modelo se apoya en el dataset publico Business Operations Survey 2022 — Information and Communications Technology, publicado por Stats NZ. A partir de 8.699 filas brutas se retuvieron 6.660 tras eliminar filas vacias y agregados, y tras el encoding de variables categoricas se generaron 250 columnas de entrada. La tarea es de regresion supervisada sobre datos de encuesta agregados, no sobre empresas individuales.

Su relevancia es acotada y practica: sirve como herramienta de analisis para proveedores de soluciones TIC y para equipos que disenan programas de digitalizacion empresarial, permitiendo estimar tasas de adopcion por industria, sector y tipo de pregunta de encuesta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestRegressor (scikit-learn 1.6.1), ensemble de arboles de decision |
| Parametros totales | no disponible (no aplica; modelo basado en arboles, no en pesos neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 250 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | no disponible (las etiquetas del dataset estan en ingles, procedentes de Stats NZ) |
| Licencia | no disponible |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de regresion implementado con scikit-learn 1.6.1. Las variables categoricas (`line_code`, `tema`, `jenis_jawaban`, `industry`, `sektor`) se codificaron hasta alcanzar 250 columnas de entrada, y las numericas (`jumlah_opsi` y `jumlah_bisnis_segmen`) se transformaron, aplicando log10 a `jumlah_bisnis_segmen` antes del escalado. El pipeline incluye un `scaler` serializado de forma independiente, lo que indica un preprocesamiento separado del estimador.

El ajuste de hiperparametros se realizo mediante Randomized Search con validacion cruzada de 5 folds. La evaluacion final se hizo sobre un conjunto de prueba no utilizado durante el tuning. No se documenta el numero de arboles, la profundidad maxima, el criterio de impureza ni el espacio de busqueda explorado, por lo que no es posible reproducir la configuracion exacta a partir de la model card. Tampoco se menciona ningun proceso de calibracion ni de validacion temporal.

## Capacidades

- Prediccion de regresion de un unico objetivo continuo (`tingkat_adopsi`) en el rango 0-100 por ciento.
- Manejo de variables categoricas de alta cardinalidad mediante encoding one-hot (hasta 250 columnas resultantes).
- Entrada de caracteristicas tabulares heterogeneas: codigos de linea, temas TIC, tipos de respuesta, industria, sector, numero de opciones y tamano del segmento empresarial.
- Transformacion logaritmica de la variable de tamano de segmento para estabilizar la escala.
- Inferencia por lotes mediante joblib en Python.
- Interfaz de aplicacion incluida (`app.py` con `requirements.txt`) para uso interactivo.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Priorizacion de programas de digitalizacion: dado un sector e industria, estimar la tasa de adopcion TIC esperada y decidir donde concentrar recursos de formacion o incentivos.
- Segmentacion de mercado para proveedores TIC: estimar la penetracion por tipo de tecnologia y tamano de segmento para dimensionar oportunidades comerciales.
- Analisis comparativo entre industrias: usar las predicciones por `industry` y `sektor` para identificar brechas de adopcion y justificar estudios adicionales.
- Validacion de encuestas propias: comparar los resultados de una encuesta interna con las estimaciones del modelo entrenado sobre BOS 2022 como referencia externa.
- Docencia y prototipado de pipelines tabulares: ejemplo completo de encoding, escalado, Randomized Search y evaluacion con MAE/RMSE/R² sobre datos publicos de Stats NZ.
- Generacion de escenarios what-if: variar `jumlah_opsi` y `jumlah_bisnis_segmen` para observar como cambia la tasa de adopcion estimada en un segmento.
- Soporte a la redaccion de informes de politica publica: aportar estimaciones cuantitativas preliminares que despues deben contrastarse con datos actualizados.

## Benchmarks y rendimiento

| Metrica | Resultado en test |
|---|---:|
| MAE | 4.9927 |
| MSE | 56.5815 |
| RMSE | 7.5221 |
| R² | 0.9133 |

No se han publicado comparaciones con otros modelos en la informacion disponible. Las metricas corresponden al conjunto de prueba reservado, con hiperparametros seleccionados mediante validacion cruzada de 5 folds.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna sirve para inferencia; el coste dominante es la carga del artefacto joblib y el coste de memoria del bosque.
- Memoria RAM: no disponible el numero exacto de arboles; con 250 caracteristicas y un bosque tipico de scikit-learn, el uso esperado es de decenas a pocos cientos de MB.
- Cabe en cualquier equipo de consumo, incluidos portatiles de gama baja y entornos serverless.
- Despliegue: Python con joblib y scikit-learn 1.6.1; la model card incluye un `app.py` con `requirements.txt`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La inferencia por lotes con `predict` es la via recomendada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sellenee/prediksi-adopsi-tik-bos2022 | RandomForestRegressor | no aplica | no aplica | R² 0.9133, RMSE 7.5221 | no disponible | Hugging Face (0 descargas) |
| Alternativas de regresion tabular (XGBoost, LightGBM, CatBoost) | Gradient boosting | no disponible | no aplica | no disponible | licencias propias de cada libreria | amplia |
| Regresion lineal / Ridge sobre el mismo dataset | Modelo lineal | no aplica | no aplica | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de modelos alternativos sobre este mismo dataset en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Los datos provienen de la encuesta BOS 2022 de Stats NZ (Nueva Zelanda); las predicciones no son necesariamente extrapolables a otros anos ni a otros paises.
- El dataset es una tabla de resumenes de encuesta, no datos por empresa: la prediccion no puede interpretarse como la probabilidad de adopcion de una empresa concreta.
- El modelo aprende patrones estadisticos y no establece relaciones causales.
- Los segmentos de industria con pocas empresas pueden producir estimaciones mas inestables.
- Antes de usar las predicciones para decisiones de negocio deben contrastarse con datos recientes y validarse por un analista.
- Licencia no declarada: no hay garantia de uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de mantenimiento ni de validacion externa.
- Dependencia de la version exacta de scikit-learn (1.6.1); versiones distintas pueden alterar la serializacion o el comportamiento del scaler.
- No hay informacion sobre sesgos demograficos o sectoriales mas alla de la advertencia sobre segmentos pequenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sellenee/prediksi-adopsi-tik-bos2022
- Dataset original (Stats NZ, Business Operations Survey 2022): https://www.stats.govt.nz/information-releases/business-operations-survey-2022/
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
