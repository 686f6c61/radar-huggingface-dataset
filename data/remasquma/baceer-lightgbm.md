# remasquma/baceer-lightgbm

## Resumen

Baceer LightGBM V3 es un clasificador binario de aprendizaje automatico supervisado especializado en la deteccion de payloads de inyeccion en parametros HTTP. Lo desarrolla el usuario remasquma bajo el paraguas del proyecto "baseerasec" y esta publicado en Hugging Face con licencia Apache 2.0. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un modelo de gradient boosting sobre arboles de decision implementado con LightGBM 4.7.0, que clasifica cadenas de texto como benignas o maliciosas.

El modelo aborda un problema concreto de seguridad de aplicaciones web: distinguir trafico legitimo de intentos de inyeccion SQL, XSS, inyeccion de comandos (CMDi) y path traversal en el valor de un parametro HTTP. Para ello combina un vectorizador TF-IDF a nivel de caracter y de palabra con n-gramas de hasta orden 4, y un clasificador LightGBM entrenado sobre datasets auditados que incluyen muestras de OWASP y negativos duros benignos.

Su relevancia practica radica en el coste computacional: al ser un modelo de arboles con un vectorizador TF-IDF, la inferencia es del orden de microsegundos a milisegundos por muestra en CPU, lo que lo hace apto para filtrar peticiones en linea dentro de un WAF o un proxy inverso. Las metricas declaradas por el autor son recall 96,7 %, precision 96,1 % y F1 de 0,964. El repositorio no contiene pesos en el momento de la consulta (tamano 0.0 GB), por lo que la disponibilidad efectiva del artefacto no esta confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre arboles de decision (LightGBM 4.7.0) con vectorizacion TF-IDF |
| Parametros totales | no disponible (no es una red neuronal; el numero de arboles y hojas no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el tamano de entrada lo determina el vocabulario TF-IDF, no una ventana de atencion) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de arboles; el artefacto nativo seria un fichero de modelo LightGBM) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (LightGBM exporta tipicamente a .txt o .pkl; el repositorio figura vacio) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas clasico de machine learning tabular aplicado a texto. Primero, un `TfidfVectorizer` de scikit-learn 1.9.1 extrae caracteristicas con `ngram_range=(1,4)` y frecuencia de termino sublineal, combinando analisis a nivel de caracter y a nivel de palabra. Despues, un clasificador LightGBM 4.7.0, basado en boosting de arboles con crecimiento leaf-wise, produce una salida binaria: clase 0 para BENIGN y clase 1 para MALICIOUS.

El entrenamiento se realizo sobre datasets de seguridad web auditados que el autor enumera como OWASP, SQLi, CMDi, XSS, Path Traversal y negativos duros benignos ("Benign Hard-Negatives"). No se especifican el numero de muestras, la particion train/validacion/test, la estrategia de validacion cruzada, el numero de arboles, la profundidad maxima, la tasa de aprendizaje ni si hubo calibracion de umbral. Tampoco se documenta ningun proceso de RLHF, DPO o ajuste fino posterior, algo por otra parte ajeno a este tipo de modelo. La innovacion tecnica destacable es el uso de n-gramas de caracter hasta orden 4, que captura patrones sintacticos de payloads (comillas, parentesis, secuencias de escape, etiquetas HTML) sin necesidad de ingenieria de caracteristicas manual.

## Capacidades

- Clasificacion binaria de cadenas de texto como BENIGN o MALICIOUS, orientada a valores de parametros HTTP y payloads de inyeccion aislados.
- Deteccion de inyeccion SQL (SQLi) en parametros de peticion.
- Deteccion de cross-site scripting (XSS) reflejado en el valor del parametro.
- Deteccion de inyeccion de comandos del sistema operativo (CMDi).
- Deteccion de path traversal en rutas y parametros.
- Robustez frente a negativos duros benignos, es decir, cadenas legitimas que se parecen superficialmente a un payload malicioso.
- Inferencia en CPU con latencia muy baja, adecuada para filtrado en linea.
- No soporta tool calling ni function calling: no es un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente: emite una unica etiqueta por entrada.
- Capacidad multilingue limitada al ingles segun la model card; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Filtrado en linea en un WAF o proxy inverso: el modelo clasifica el valor de cada parametro HTTP antes de que llegue a la aplicacion, con latencia de milisegundos en CPU, lo que permite inspeccionar todo el trafico sin degradar el tiempo de respuesta.
- Pre-filtro en un pipeline de deteccion por etapas: se usa como primera barrera de bajo coste que descarta peticiones claramente benignas y deriva solo las sospechosas a analisis mas caros (reglas complejas, modelos de lenguaje o revision humana).
- Enriquecimiento de logs y alertas SOC: clasificar retroactivamente parametros registrados en logs para priorizar eventos maliciosos y reducir el volumen de alertas que llega a los analistas.
- Pruebas de seguridad automatizadas (DAST): integrar el clasificador en un escáner para etiquetar las respuestas y payloads generados durante un fuzzing de parametros y validar si una entrada es explotable.
- Deteccion de inyeccion de comandos en APIs internas: aplicar el modelo a los parametros de servicios que invocan utilidades del sistema, donde un CMDi tiene impacto critico.
- Formacion y concienciacion: usar el modelo como oraculo en ejercicios de laboratorio para mostrar a los desarrolladores que entradas se consideran maliciosas y por que.
- Control de calidad de datasets de seguridad: clasificar corpus etiquetados para detectar muestras mal etiquetadas antes de reutilizarlos en el entrenamiento de otros detectores.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son las metricas agregadas de clasificacion. No se aporta matriz de confusion, tamano del conjunto de test ni comparacion con otros sistemas.

| Metrica | Valor |
|---|---|
| Recall | 96,7 % |
| Precision | 96,1 % |
| F1-Score | 0,964 |
| MMLU / HumanEval / GSM8K | no disponible (no aplica a un clasificador) |

No se han publicado resultados de benchmarks comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo es de arboles y se ejecuta en CPU; el consumo de memoria depende del numero de arboles y del vocabulario TF-IDF, que no se publica, pero en modelos de este tipo suele situarse en el rango de decenas a pocos cientos de MB de RAM.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente; una GPU no aporta ventaja significativa en LightGBM para inferencia por muestra.
- Cabe en cualquier equipo de consumo, incluidos portatiles de gama baja y dispositivos edge, siempre que se disponga de RAM suficiente para el vectorizador y el modelo.
- Opciones de despliegue: servicio Python con LightGBM y scikit-learn (por ejemplo, FastAPI o Flask), ONNX Runtime si se exporta el pipeline a ONNX, o incrustado como libreria dentro de un proxy o middleware.
- Latencia y throughput: no se publican cifras. En clasificadores LightGBM con TF-IDF de n-gramas de caracter el coste dominante suele ser la vectorizacion; se espera latencia de orden de milisegundos o inferior por muestra en CPU, pero es una estimacion no confirmada por el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no cita alternativas ni benchmarks frente a otros detectores de inyeccion (por ejemplo, reglas de ModSecurity/CRS, clasificadores basados en transformers o modelos comerciales de WAF). Por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baceer LightGBM V3 | no disponible | no aplica | F1 0,964 (test no documentado) | Apache 2.0 | Repositorio sin pesos en la consulta |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio figura con tamano 0.0 GB y 0 descargas; no esta confirmado que los pesos del modelo esten efectivamente publicados y sean descargables.
- Las metricas (recall 96,7 %, precision 96,1 %, F1 0,964) no van acompanadas del tamano ni la composicion del conjunto de test, por lo que no pueden validarse de forma independiente.
- El modelo solo soporta ingles segun la model card; el rendimiento en payloads con codificaciones Unicode, dobles codificaciones URL u ofuscaciones exoticas no esta documentado.
- Al ser un clasificador TF-IDF sobre n-gramas, es vulnerable a evasiones por ofuscacion (concatenacion de cadenas, comentarios SQL, codificacion hexadecimal) que no aparezcan en el vocabulario de entrenamiento.
- Riesgo de falsos positivos en entradas legitimas con caracteres especiales (formularios, expresiones regulares, fragmentos de codigo enviados por usuarios), aunque el autor declara haber usado negativos duros benignos.
- Riesgo de falsos negativos en tecnicas de inyeccion no representadas en el dataset (NoSQLi, SSTI, LDAP injection, XXE), que no se mencionan entre las clases entrenadas.
- No es un modelo generativo: no puede explicar sus decisiones ni producir texto; la interpretabilidad depende de herramientas externas de atribucion de caracteristicas (SHAP, importancia de variables).
- Licencia Apache 2.0 permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; para produccion en seguridad conviene combinarlo con otras capas de defensa.
- No se documenta el sesgo del dataset ni la procedencia exacta de las muestras, lo que dificulta auditar la cobertura real de ataques.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/remasquma/baceer-lightgbm
- LightGBM (repositorio oficial): https://github.com/microsoft/LightGBM
- Documentacion de LightGBM: https://lightgbm.readthedocs.io/
- scikit-learn, TfidfVectorizer: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- OWASP (referencia de seguridad web citada por el autor): https://owasp.org/
- Paper de LightGBM (Ke et al., 2017): https://papers.nips.cc/paper/6907-lightgbm-a-highly-efficient-gradient-boosting-decision-tree
