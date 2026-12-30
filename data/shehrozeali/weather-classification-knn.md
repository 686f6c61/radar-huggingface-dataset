# shehrozeali/weather-classification-knn

## Resumen

`shehrozeali/weather-classification-knn` no es un modelo de aprendizaje profundo al uso, sino un repositorio asociado a una aplicación web de clasificación meteorológica binaria (`Rain` / `No Rain`) implementada con el algoritmo K-Nearest Neighbors de scikit-learn. Lo publica el usuario de Hugging Face `shehrozeali` y la model card describe el proyecto completo: un dataset CSV, un script en Python con Flask que entrena el clasificador y sirve un formulario web, y una plantilla HTML para la interfaz. El modelo no se distribuye como pesos entrenados en formato estándar, sino como código que entrena el clasificador al arrancar la aplicación a partir de un fichero de 102 muestras.

El problema que resuelve es didáctico: mostrar de extremo a extremo un flujo de clasificación supervisada con `StandardScaler` + `KNeighborsClassifier`, expuesto a través de una página web local en `http://127.0.0.1:5050`. El usuario introduce temperatura (°C), humedad (%), velocidad del viento (km/h) y presión (hPa), elige opcionalmente `k` (3, 5 o 7) y obtiene la clase predicha, el recuento de votos y el desglose de los `k` vecinos más cercanos.

Su relevancia es limitada desde el punto de vista de investigación en IA: 102 muestras equilibradas (51 `Rain` y 51 `No Rain`), 4 variables numéricas, sin model card técnica con arquitectura de red, sin benchmarks y sin licencia declarada. Sirve como ejemplo reproducible de un pipeline de clasificación clásica con interfaz web, no como modelo de producción. En el momento de la consulta registra 0 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K-Nearest Neighbors (KNN) con escalado previo (`StandardScaler` + `KNeighborsClassifier` de scikit-learn) |
| Parametros totales | No disponible (el "modelo" es un conjunto de 102 muestras en memoria; no hay pesos de red neuronal) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificación tabular sobre 4 variables numéricas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el clasificador se entrena al ejecutar `knn_app.py` y no se publican artefactos serializados) |

## Arquitectura y entrenamiento

El sistema implementa un clasificador KNN no paramétrico sobre un vector de 4 características numéricas: temperatura en grados Celsius, humedad en porcentaje, velocidad del viento en kilómetros por hora y presión en hectopascales. Antes de calcular distancias, las variables se normalizan con `StandardScaler`, paso imprescindible porque las escalas (por ejemplo, presión en hPa frente a velocidad del viento en km/h) son muy dispares y dominarían la métrica de distancia sin este ajuste. Después se aplica `KNeighborsClassifier` con `k` configurable entre 3, 5 y 7.

El conjunto de entrenamiento es `weather_classification_knn_dataset.csv`, con 102 muestras repartidas de forma equilibrada: 51 `Rain` y 51 `No Rain`. La model card no detalla la procedencia de los datos, la métrica de distancia empleada (por defecto, Euclídea), las particiones de entrenamiento y validación, ni ninguna búsqueda de hiperparámetros. No hay datos sobre uso de RLHF, DPO ni de ningún proceso de ajuste. La innovación técnica es mínima: se trata de un ejemplo didáctico de integración entre un clasificador clásico y una aplicación Flask.

## Capacidades

- Clasificación binaria de presencia de lluvia (`Rain` / `No Rain`) a partir de 4 variables meteorológicas numéricas.
- Selección del número de vecinos `k` entre 3, 5 y 7 desde la interfaz web.
- Salida interpretable: clase predicha, recuento de votos y listado de los `k` vecinos más cercanos con su etiqueta.
- Interfaz web local en Flask con formulario de una sola columna y validación de entradas.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades multilingües relevantes (la interfaz está en inglés según la model card).
- Sin capacidades de pensamiento extendido ni modo de razonamiento.

## Casos de uso

- Demostración docente de un pipeline completo de aprendizaje supervisado: el proyecto permite a un estudiante ver la secuencia carga de CSV, escalado, entrenamiento de KNN y exposición mediante Flask, todo en un único script.
- Prototipado rápido de una aplicación web local: el servidor arranca en `http://127.0.0.1:5050` y abre el navegador automáticamente, lo que simplifica probar una idea de clasificación sin desplegar infraestructura.
- Comparación entre distintos valores de `k`: el formulario permite alternar entre 3, 5 y 7 y observar el efecto sobre la clase predicha y el recuento de votos, útil para entender el compromiso sesgo-varianza.
- Análisis de interpretabilidad básica: la lista de `k` vecinos más cercanos permite ver qué muestras de entrenamiento motivan la predicción, algo útil en contextos educativos o auditorías informales.
- Integración como módulo de referencia en un TFG o posgrado: el código (`knn_app.py`, `templates/index.html`, `requirements.txt`) se puede reutilizar como esqueleto para ejercicios con otros datasets tabulares similares.
- Pruebas de validación de formularios: la plantilla incorpora validación de entradas y es reutilizable como base para interfaces de predicción sencillas con Flask y Bootstrap o CSS propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo carga 102 filas en memoria y atiende una consulta con `k` alrededor de 3–7 vecinos; cualquier CPU moderna sirve.
- GPU: no necesaria. No hay requisitos de CUDA ni de robótica acelerada.
- Cabe en cualquier equipo con Python 3 y los paquetes `pandas`, `scikit-learn` y `flask` instalados.
- Despliegue: el propio proyecto arranca con `python knn_app.py` y sirve Flask en el puerto 5050. No hay artefactos GGUF, safetensors ni opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia: no hay mediciones publicadas; por el tamaño del conjunto (102 muestras, 4 dimensiones) el cálculo de los `k` vecinos es prácticamente instantáneo.
- Memoria: el dataset cabe en unos pocos kilobytes; el grueso del consumo procede del intérprete de Python y de las dependencias de Flask y scikit-learn.

## Comparativa con modelos similares

No hay modelos comparables publicados en Hugging Face con la misma categoría (clasificador KNN tabular sobre 4 variables meteorológicas). Las alternativas en la práctica serían implementaciones directas de scikit-learn o regresores logísticos y árboles de decisión entrenados sobre el mismo CSV; no se dispone de datos de rendimiento comparativo para ofrecer una tabla cuantitativa.

| Alternativa | Tipo | Datos de comparación |
|---|---|---|
| KNN (este repositorio) | Algoritmo no paramétrico | `k` entre 3 y 7, 102 muestras, licencia no disponible |
| Regresión logística en el mismo CSV | Modelo lineal | No disponible (no se ha publicado comparativa) |
| Árbol de decisión en el mismo CSV | Modelo de árbol | No disponible (no se ha publicado comparativa) |

## Limitaciones y advertencias

- Tamaño muestral muy reducido (102 muestras) y sin partición de validación documentada: el modelo sobreajusta y no se puede evaluar su generalización.
- La model card no indica licencia; no se puede asumir uso comercial permitido por defecto.
- No se distribuyen pesos ni el CSV dentro del repositorio de Hugging Face en la información disponible; el usuario debe recrear los ficheros a partir de la descripción.
- La model card incluye rutas de Windows concretas (`C:\Users\Kh Usman\Desktop\Weather classification\`), lo que sugiere que el código puede no estar limpio para distribución más allá del entorno del autor.
- Ausencia de documentación sobre métricas (accuracy, precisión, recall, matriz de confusión) y sobre el origen y fiabilidad del dataset.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí existe riesgo de predicciones poco fiables dada la escasa cobertura de posibles combinaciones meteorológicas en la frontera de decisión.
- No está pensado para uso en producción: el propio autor lo describe como "a simple KNN weather classifier running in the browser".
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shehrozeali/weather-classification-knn
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información proporcionada.
