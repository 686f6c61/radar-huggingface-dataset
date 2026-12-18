# Vaneboyyy/memprediksi-saham

## Resumen

`Vaneboyyy/memprediksi-saham` es un clasificador binario tabular entrenado con scikit-learn que predice si el precio de cierre de Hyundai Motor Company (ticker 005380.KS) subira al dia siguiente respecto al cierre actual. El modelo lo desarrolla el usuario Vaneboyyy como trabajo academico de la asignatura Business Data Science (MN1135) y se publica en Hugging Face bajo licencia MIT con el pipeline `tabular-classification`.

Tecnicamente es un `RandomForestClassifier` de 200 arboles entrenado sobre 1.517 filas (80 % de 1.897 filas validas) con 11 caracteristicas numericas derivadas de precios y volumen diarios (OHLC, Adj Close, Volume, Daily_Return, HL_PCT, MA5, MA20 y Volume_Change) extraidas del dataset Hyundai Motor Company Stock Data de Kaggle, con rango temporal del 4 de enero de 2016 al 17 de noviembre de 2023.

El interes practico es limitado: el propio autor reporta ROC-AUC de 0,5126 y F1 de 0,4417 sobre las 380 filas de test, valores compatibles con un predictor apenas mejor que el azar. Es relevante como ejemplo docente de pipeline tabular completo (entrenamiento, persistencia en joblib, publicacion en Hugging Face) y como caso de estudio de los peligros del particionado aleatorio en series temporales financieras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn 1.6.1), 200 arboles, `max_depth=None`, `min_samples_leaf=10`, `class_weight="balanced"` |
| Parametros totales | no disponible (modelo basado en arboles; el numero de nodos no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 11 caracteristicas) |
| Tipos de cuantizacion | no aplica (persistencia nativa en joblib; no hay cuantizacion) |
| Idiomas soportados | no disponible (entrada y salida numericas, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_saya.joblib`, `feature_names.joblib`, `scaler.joblib`) |
| Tamano del repositorio | 0,0 GB (inferior a 1 MB) |
| Libreria / version | scikit-learn 1.6.1 (requerida para compatibilidad de deserializacion) |
| Tarea | Clasificacion binaria tabular |
| Numero de caracteristicas | 11 |
| Escalado de entrada | Ninguno (el `scaler.joblib` incluido no se utiliza) |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de 200 arboles de decision sin limite de profundidad y con `min_samples_leaf=10`, configurado con `class_weight="balanced"` para compensar el desbalance de clases (44,6 % de clase positiva en entrenamiento). No hay red neuronal, atencion ni mecanismo secuencial: cada prediccion es una funcion determinista de 11 valores numericos. La salida es una probabilidad de clase 1 obtenida por voto agregado de los arboles (`predict_proba`).

El dataset de partida contiene 1.934 filas brutas, de las que 1.897 quedan tras eliminar filas con valores nulos o infinitos. La particion es 80:20 (1.517 entrenamiento, 380 test) con muestreo aleatorio estratificado y `random_state=42`. Las caracteristicas son OHLC, Adj Close, Volume, Daily_Return, HL_PCT, MA5, MA20 y Volume_Change; todas numericas y sin normalizacion. No se documenta ningun proceso de validacion temporal, ajuste de hiperparametros, regularizacion adicional ni entrenamiento por refuerzo. La innovacion tecnica es inexistente: se trata de un baseline clasico de machine learning tabular.

## Capacidades

- Clasificacion binaria tabular: predice si el cierre del dia siguiente sera estrictamente mayor que el cierre actual (clase 1) o no (clase 0).
- Salida probabilistica mediante `predict_proba`, con umbral implicito de 0,5.
- Entrada de 11 caracteristicas numericas sin escalado; no requiere preprocesado adicional mas alla de calcular las variables derivadas (medias moviles, retornos, cambios de volumen).
- Inferencia local en CPU con coste minimo (milisegundos por lote pequeno).
- No soporta generacion de texto, codigo, matematicas, vision, audio ni razonamiento multi-paso.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificacion.
- No tiene capacidades multilingues ni modo de pensamiento.
- Persistencia portable: el modelo se serializa y carga con `joblib` y se distribuye via `huggingface_hub`.

## Casos de uso

- Docencia y aprendizaje de pipelines tabulares: sirve como ejemplo completo de entrenamiento, serializacion en joblib y publicacion en Hugging Face, con codigo de inferencia reproducible en la model card.
- Reproduccion de experimentos academicos: permite verificar el flujo completo de un trabajo de asignatura (carga del CSV de Kaggle, ingenieria de caracteristicas, particion 80:20, evaluacion con F1, recall, precision y ROC-AUC).
- Estudio de fugas de informacion en series temporales: el modelo es un caso practico para ilustrar por que un particionado aleatorio con medias moviles solapadas produce metricas optimistas y como sustituirlo por una particion cronologica.
- Comparacion de baselines en investigacion financiera: su ROC-AUC de 0,5126 sirve como referencia minima frente a la que contrastar modelos secuenciales (LSTM, Transformers temporales) o modelos con variables exogenas.
- Prototipo de integracion de modelos tabulares en Hugging Face Hub: util para validar flujos de descarga con `hf_hub_download` y carga con `joblib` en un entorno controlado.
- Analisis de sensibilidad de caracteristicas: al ser un bosque aleatorio, permite inspeccionar importancias de variables para entender que peso tienen MA5, MA20, HL_PCT o Volume_Change en la prediccion, aunque la calidad del modelo limite las conclusiones.
- Filtro preliminar en un cuadro de mando experimental: podria integrarse como senal adicional en un sistema de monitorizacion, siempre que se trate como variable de investigacion y no como recomendacion de inversion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre las 380 filas de test:

| Metrica | Valor |
|---|---|
| F1 | 0,4417 |
| Recall | 0,4260 |
| Precision | 0,4586 |
| ROC-AUC | 0,5126 |
| Accuracy | no disponible |
| Log-loss | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible comparando con otros modelos. Los valores anteriores son los unicos datos de rendimiento disponibles y corresponden a una particion aleatoria, no cronologica.

## Requisitos de hardware

- VRAM: 0 GB; el modelo es un bosque de 200 arboles serializado en joblib y cabe en memoria RAM convencional (unos pocos MB).
- GPU recomendadas: ninguna; la inferencia es en CPU y no se beneficia de aceleracion GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles basicos y Raspberry Pi.
- Opciones de despliegue: script Python con `scikit-learn==1.6.1`, `pandas`, `joblib` y `huggingface_hub`; tambien puede servirse mediante un endpoint FastAPI o Flask que cargue el joblib al arrancar. No aplica vLLM, llama.cpp, Ollama ni TGI, que son runners para modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del modelo (200 arboles con `min_samples_leaf=10`) se espera del orden de milisegundos por prediccion individual en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vaneboyyy/memprediksi-saham | RandomForestClassifier (scikit-learn) | 11 numericas, sin contexto secuencial | MIT | Hugging Face |
| Baselines de regresion logistica sobre las mismas 11 caracteristicas | Modelo lineal | 11 numericas | no disponible | no disponible |
| Modelos secuenciales tipo LSTM o Transformer temporal sobre 005380.KS | Red neuronal | Ventana de precios y volumen | no disponible | no disponible |
| Prophet o ARIMA sobre la serie de cierres | Serie temporal estadistica | Serie univariante o multivariante | no disponible | no disponible |

No se dispone de resultados de benchmarks publicados para estos modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa. La unica referencia objetiva es el ROC-AUC de 0,5126 del modelo descrito, que se situa en el entorno de un clasificador aleatorio.

## Limitaciones y advertencias

- Rendimiento cercano al azar: ROC-AUC de 0,5126 y recall de 0,426 indican que el modelo apenas distingue dias de subida de dias sin subida y que pierde la mayoria de las subidas reales.
- Fuga temporal probable: la particion aleatoria 80:20 sobre datos de series temporales permite que filas de test sean contiguas a filas de entrenamiento, y las caracteristicas MA5, MA20 y Daily_Return se solapan entre dias consecutivos. Las metricas reportadas son probablemente optimistas respecto a un uso real.
- Cobertura estrecha: solo es valido para el ticker 005380.KS y para un regimen de mercado similar al del periodo 2016-2023. No debe aplicarse a otras acciones ni a condiciones de mercado muy distintas.
- Sin variables exogenas: no incorpora noticias, resultados trimestrales, tipos de interes, tipo de cambio ni factores macroeconomicos, por lo que no captura causas, solo patrones estadisticos de precio y volumen.
- Dependencia de version: requiere `scikit-learn==1.6.1` para deserializar correctamente el joblib; versiones distintas pueden fallar o producir comportamiento inconsistente.
- `scaler.joblib` se distribuye pero no se usa; quien lo aplique por error alterara la entrada respecto al entrenamiento.
- Sin informacion sobre sesgos demograficos o linguisticos porque el modelo no procesa texto ni datos personales; el sesgo relevante es el de seleccion del activo y del periodo historico.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion, pero el propio autor declara que el modelo es academico y no constituye asesoramiento financiero.
- No debe usarse como base para decisiones de compra o venta de valores; cualquier uso en produccion financiera requeriria validacion cronologica, datos adicionales y supervision regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/Vaneboyyy/memprediksi-saham
- Dataset de origen citado en la model card: Hyundai Motor Company Stock Data (`005380.KS.csv`), Kaggle (URL exacta no disponible en la informacion proporcionada)
- Paper, blog o repositorio adicional: no disponible
