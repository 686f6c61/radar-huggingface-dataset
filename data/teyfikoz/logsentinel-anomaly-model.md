# teyfikoz/logsentinel-anomaly-model

## Resumen

LogSentinel Anomaly Model v1.0.0 es un clasificador basado en Gradient Boosting (arboles de decision potenciados por gradiente) disenado para la deteccion de anomalias en registros de sistema (logs). Lo publica el usuario teyfikoz en Hugging Face bajo licencia MIT y se distribuye en formato ONNX con una libreria propia de acompanamiento llamada `logsentinel`. No es un modelo de lenguaje: es un modelo tabular de clasificacion binaria o de scoring que opera sobre caracteristicas extraidas de cada linea de log.

El modelo se entrena sobre 50.000 entradas de log sinteticas con una distribucion que el autor describe como realista, y utiliza un conjunto reducido de features: nivel de log (`log_level`), componente (`component`), numero de palabras (`word_count`) y la presencia de palabras clave como exception, timeout, connection o error_code. Su proposito es servir como pieza de filtrado o priorizacion dentro de pipelines de observabilidad, senalando que lineas de log merecen atencion.

La relevancia de esta ficha es limitada: se trata de un artefacto muy pequeno (repo de 0.0 GB), sin descargas ni interacciones, con un AUC reportado de 1.0000 sobre datos sinteticos, lo que sugiere sobreajuste o una separacion trivial en el conjunto de prueba. No es comparable a un LLM ni a un detector de anomalias basado en embeddings; es un clasificador tabular ligero que conviene evaluar con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient Boosting (clasificador de arboles sobre features tabulares) |
| Parametros totales | no disponible (no es una red neuronal; el numero de arboles y profundidad no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera linea a linea, no sobre secuencias) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0.0 GB |
| Features de entrada | log_level, component, word_count, keywords (exception, timeout, connection, error_code) |
| Libreria | logsentinel (propia del autor) |

## Arquitectura y entrenamiento

El modelo es un clasificador Gradient Boosting, una familia de ensembles de arboles de decision que construye arboles secuencialmente corrigiendo los residuos del anterior. No emplea atencion, embeddings contextuales ni representaciones densas de texto: la entrada se reduce a un vector tabular de caracteristicas derivadas de cada linea de log (nivel, componente, longitud y coincidencia de palabras clave). El resultado se exporta a ONNX, lo que permite inferencia portable en CPU sin dependencias de frameworks de deep learning.

El entrenamiento se realizo sobre 50.000 entradas de log sinteticas generadas con una distribucion que el autor califica de realista. No se documentan hiperparametros (numero de estimadores, profundidad maxima, tasa de aprendizaje), ni proceso de validacion, ni split train/test, ni tecnicas de regularizacion. Tampoco se menciona calibracion de probabilidades ni umbral de decision. La unica metrica reportada es AUC = 1.0000, valor que en un conjunto sintetico con features tan directamente correlacionadas con la etiqueta es esperable y no constituye evidencia de generalizacion a logs reales.

## Capacidades

- Clasificacion de lineas de log como anomalas o normales (o generacion de una puntuacion de anomalia; la model card no especifica la salida exacta).
- Extraccion implicita de features a partir de nivel de log, componente, longitud y palabras clave de error.
- Inferencia via ONNX, apta para CPU y despliegue ligero.
- Integracion mediante la libreria `logsentinel` con una API de una sola llamada (`LogSentinel().analyze(texto)`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; las palabras clave documentadas estan en ingles.

## Casos de uso

- Filtrado de ruido en pipelines de observabilidad: usar el modelo para descartar lineas de log con baja probabilidad de anomalia antes de enviarlas a un sistema de alertas o a un almacenamiento costoso, reduciendo volumen y coste.
- Priorizacion de alertas en operaciones: puntuar cada linea entrante y enrutar las de mayor score a un canal de guardia, mientras el resto se agrega en dashboards.
- Preetiquetado para revision humana: generar candidatos a anomalia que un ingeniero de SRE revisa manualmente, acelerando la construccion de un conjunto de datos etiquetado propio.
- Deteccion de patrones de error conocidos: identificar lineas con exception, timeout, connection refused o error_code como senal de fallo, util en sistemas con formatos de log estables.
- Prototipado rapido de un detector de anomalias: servir como linea base antes de invertir en un modelo basado en embeddings o en un LLM, dado su bajo coste computacional y su formato ONNX.
- Clasificacion en entornos con recursos limitados: desplegar en dispositivos edge o contenedores pequenos donde no cabe un modelo de lenguaje, gracias al reducido tamano del artefacto ONNX.
- Enriquecimiento de un SIEM o sistema de correlacion: anadir un score de anomalia por linea como feature adicional para reglas de correlacion existentes.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| AUC | 1.0000 | Datos sinteticos de entrenamiento/evaluacion (no se especifica split) |

No se han publicado resultados sobre conjuntos de referencia publicos (LogHub, HDFS, BGL, Thunderbird) ni comparaciones con detectores establecidos como DeepLog, LogAnomaly o PCA-based detectors. El unico dato disponible es el AUC = 1.0000 reportado por el autor, que no debe interpretarse como rendimiento en produccion.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El repositorio ocupa 0.0 GB, por lo que el artefacto ONNX es de pocos megabytes o menos.
- GPU: no necesaria. Cualquier CPU moderna es suficiente; opcionalmente puede acelerarse con ONNX Runtime en GPU, pero no aporta beneficio relevante a este tamano.
- Cabe en cualquier GPU consumer y en entornos sin GPU (Raspberry Pi, contenedores pequenos, funciones serverless).
- Despliegue: ONNX Runtime es la via natural; tambien puede servirse detras de una API propia usando la libreria `logsentinel`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Por la naturaleza del modelo (arboles de decision sobre features simples) se espera latencia de microsegundos a pocos milisegundos por linea en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LogSentinel Anomaly Model v1.0.0 | Gradient Boosting tabular | Features de log | MIT | Hugging Face | AUC 1.0 en datos sinteticos; sin validacion externa |
| DeepLog (referencia academica) | LSTM sobre secuencias de log | Secuencias de plantillas | Codigo de investigacion | GitHub | Requiere preprocesado con parser de plantillas |
| LogAnomaly (referencia academica) | LSTM + embeddings semantico | Secuencias de plantillas | Codigo de investigacion | GitHub | Mas pesado; necesita GPU para entrenamiento |
| Detectores clasicos (PCA, Isolation Forest) | Estadistico / arboles | Features agregadas | Multiples | Multiples | Linea base habitual en la literatura de log anomaly detection |

La comparacion directa es dificil porque LogSentinel no reporta resultados en los conjuntos de referencia habituales. Frente a DeepLog o LogAnomaly, es orders of magnitude mas ligero y no requiere parser de plantillas ni GPU, pero carece de modelado secuencial y de validacion publica.

## Limitaciones y advertencias

- El AUC de 1.0000 sobre datos sinteticos es una senal de alarma: indica separacion trivial entre clases o fuga de informacion, no capacidad predictiva real. No debe citarse como evidencia de calidad.
- Entrenado exclusivamente con datos sinteticos; el comportamiento sobre logs reales de produccion es desconocido y probablemente degradado.
- Las features se limitan a nivel, componente, longitud y cuatro palabras clave en ingles; no captura semantica, secuencias ni contexto entre lineas.
- No modela dependencias temporales ni correlaciones entre eventos, por lo que no detecta anomalias que solo emergen a nivel de secuencia.
- Idiomas no documentados; las palabras clave estan en ingles, lo que limita su uso con logs en otros idiomas.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion independiente.
- La libreria `logsentinel` es propia del autor y no se documenta su madurez, mantenimiento ni seguridad; conviene auditar el codigo antes de integrarlo.
- Licencia MIT permite uso comercial, pero la ausencia de garantias y de validacion hace recomendable un piloto controlado antes de cualquier despliegue en produccion.
- Riesgo de falsos positivos y negativos no cuantificado; no se documenta umbral de decision ni calibracion.

## Enlaces

- Hugging Face: https://huggingface.co/teyfikoz/logsentinel-anomaly-model
- Repositorio de la libreria `logsentinel`: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
