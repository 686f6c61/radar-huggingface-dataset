# rista123/uas-bds

## Resumen

El repositorio `rista123/uas-bds` aloja un artefacto de aprendizaje automatico orientado a la prediccion del precio de la accion de Apple (`AAPL`) a partir de datos historicos de cotizacion. No se trata de un modelo de lenguaje ni de una red neuronal profunda: la model card describe un pipeline clasico de scikit-learn serializado con `joblib`, compuesto por un estimador (`model.joblib`), un escalador (`scaler.joblib`) y un fichero de metadatos (`metadata.joblib`). El autor lo presenta como un trabajo academico (las siglas `uas` y `bds` sugieren una asignatura universitaria) para tareas de analisis de datos y prediccion de series temporales o datos tabulares.

El conjunto de datos empleado es `AAPL_dataset_copied.csv`, con 1.258 filas que cubren el periodo del 27 de mayo de 2015 al 22 de mayo de 2020 y 15 columnas crudas (identificador, simbolo, fecha, precios open/high/low/close, volumen, precios y volumenes ajustados, dividendo en efectivo y factor de split). El modelo consume 12 variables numericas y trata `symbol` y `date` como categoricas mediante codificacion one-hot.

La relevancia de esta ficha es limitada en terminos de IA generativa: no hay arquitectura transformer, ni parametros, ni contexto, ni capacidades linguisticas. Se documenta como ejemplo de publicacion de un modelo tabular de prediccion financiera en Hugging Face, con las carencias de informacion tipicas de un repositorio academico sin completar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de scikit-learn; estimador concreto no especificado) |
| Parametros totales | No disponible (no es un modelo neuronal; el numero de parametros depende del estimador y de la codificacion one-hot) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial con ventana de contexto) |
| Tipos de cuantizacion | No disponible (serializacion `joblib`; no se documentan variantes GGUF, AWQ ni similares) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | `joblib` (`model.joblib`, `scaler.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

La model card no especifica la familia de estimador utilizada (regresion lineal, arbol de decision, random forest, gradient boosting u otro). Lo que si se documenta es el preprocesado: las 12 variables numericas (`open`, `high`, `low`, `close`, `volume`, `adjOpen`, `adjHigh`, `adjLow`, `adjClose`, `adjVolume`, `divCash`, `splitFactor`) se estandarizan con el `scaler` guardado, y las variables categoricas (`symbol`, `date`) se expanden mediante one-hot encoding, generando columnas del tipo `symbol_<valor>` y `date_<valor>`. El vector de entrada final se construye a partir de la lista `FITUR` almacenada en `metadata.joblib`.

No se indica el numero de tokens de entrenamiento (no aplica), la composicion del dataset mas alla del CSV citado, ni si hubo validacion cruzada, ajuste de hiperparametros o tecnicas de regularizacion. Tampoco se especifica el split train/test ni el tratamiento de la fuga de informacion temporal, un aspecto critico en prediccion de series financieras. No se documentan innovaciones tecnicas.

## Capacidades

- Prediccion de un valor objetivo derivado de los precios historicos de `AAPL` (el tipo de tarea, regresion o clasificacion, queda sin concretar en la model card).
- Procesamiento de datos tabulares con 12 variables numericas y variables categoricas codificadas one-hot.
- Inferencia por lotes mediante `model.predict(X)` sobre un `DataFrame` preprocesado.
- Serializacion y recarga del pipeline completo (`model`, `scaler`, `metadata`) con `joblib`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia y practicas academicas: el repositorio sirve como plantilla de entrega de un trabajo de ciencia de datos, mostrando el flujo completo desde el CSV hasta la serializacion con `joblib`.
- Reproduccion de un pipeline tabular minimo: util para comparar el preprocesado (escalado mas one-hot) con otras aproximaciones en asignaturas de aprendizaje automatico.
- Analisis exploratorio de series financieras: el dataset de 1.258 filas y 15 columnas permite estudiar la relacion entre precios ajustados, volumen y eventos corporativos (dividendos, splits).
- Prueba de integracion de artefactos `joblib` en un servicio de inferencia: permite validar el patron de carga de `model`, `scaler` y `metadata` en un endpoint sencillo.
- Ejemplo de contrato de datos: la funcion `siapren_baris` (en la model card, `siapkan_baris`) ilustra como mapear un diccionario de entrada a un vector de caracteristicas con las columnas esperadas.
- Referencia negativa en revisiones de modelos: util para ilustrar que publicar en Hugging Face un modelo sin licencia, sin metricas y sin tipo de tarea declarado dificulta su reutilizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tabla de metricas de la model card contiene unicamente marcadores de plantilla sin rellenar (nombre de metrica y valor pendientes), por lo que no existen cifras de MAE, RMSE, R2, accuracy ni F1 que se puedan citar.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; un pipeline de scikit-learn de este tamano se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente para inferencia sobre una fila o lotes pequenos.
- Compatibilidad con GPU de consumo: no aplica; no hay dependencia de CUDA.
- Opciones de despliegue: script de Python con `joblib`, `numpy` y `pandas`; servicio HTTP ligero (por ejemplo, FastAPI o Flask) envolviendo `model.predict`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependeran del estimador concreto y del numero de columnas one-hot generadas a partir de `date`, que puede ser elevado al cubrir casi cinco anos de cotizaciones diarias.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rista123/uas-bds` | Pipeline tabular scikit-learn | No disponible | No aplica | No disponible | Hugging Face |
| Alternativas de prediccion tabular financiera | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Cualquier comparacion con estimadores de referencia (por ejemplo, ARIMA, Prophet o gradient boosting sobre el mismo dataset) requeriria reentrenar y evaluar con el mismo split, dato que no se publica.

## Limitaciones y advertencias

- Ausencia total de metricas: la model card deja sin rellenar el tipo de tarea, el significado del target y la tabla de rendimiento, por lo que es imposible evaluar la calidad del modelo.
- Licencia no declarada: no se puede determinar si el uso comercial esta permitido; en la practica, debe considerarse no apto para produccion hasta que el autor la concrete.
- Riesgo de fuga de informacion temporal: al tratar `date` como categorica one-hot y usar precios del mismo dia como entrada, el modelo puede estar aprendiendo a memorizar fechas en lugar de patrones generalizables, algo no aclarado en la documentacion.
- Sobreajuste probable: con 1.258 filas y una codificacion one-hot de fechas diarias, el numero de caracteristicas puede acercarse o superar el numero de muestras.
- Ambito limitado a un unico activo (`AAPL`) y a un periodo concreto (2015-2020), sin garantia de validez fuera de ese rango.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta instrucciones ni conversacion; no debe presentarse como tal.
- Riesgo de alucinacion en sentido figurado: al ser un modelo de regresion, puede producir predicciones con apariencia precisa pero sin base estadistica validada.
- Dependencia de version: la model card pide fijar `scikit-learn==[isi_versi_sklearn]`, pero el valor queda sin especificar, lo que puede provocar incompatibilidades al cargar los `joblib`.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validacion por parte de terceros.
- No debe utilizarse para decisiones de inversion: se trata de un trabajo academico sin validacion financiera.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rista123/uas-bds
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios de codigo ni demos.
