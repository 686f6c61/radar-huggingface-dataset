# teyfikoz/aeronavx-delay-model

## Resumen

AeroNavX Delay Predictor v1.0.0 es un modelo predictivo tabular publicado por el usuario teyfikoz en Hugging Face bajo el identificador `teyfikoz/aeronavx-delay-model`. No es un modelo de lenguaje ni una red neuronal generativa: se trata de un artefacto de inferencia en formato ONNX que resuelve dos tareas simultaneas sobre datos de vuelos comerciales, una clasificacion binaria (probabilidad de que un vuelo sufra retraso) y una regresion (minutos estimados de retraso en caso de producirse). El modelo se distribuye integrado en la libreria propia `aeronavx`, que expone una clase `DelayModelLoader` con un metodo `predict` de alto nivel.

El modelo opera exclusivamente sobre siete caracteristicas tabulares precalculadas: codificacion del operador (`carrier_enc`), codificacion del aeropuerto de origen (`origin_enc`), codificacion del destino (`dest_enc`), mes, dia de la semana, hora de salida y distancia en kilometros. No procesa texto libre, imagenes ni secuencias; su entrada es una fila estructurada y su salida son dos valores numericos. El repositorio ocupa 0.0 GB, lo que sugiere un artefacto de muy pequeno tamano, coherente con un modelo tabular clasico (arbol de decision, regresion logistica o red densa de pocas capas) exportado a ONNX.

La relevancia de esta ficha es limitada pero ilustrativa: el modelo declara metricas publicadas de AUC 0.5054 en clasificacion y MAE de 14.57 minutos en regresion. Un AUC de 0.5054 es practicamente equivalente a una clasificacion aleatoria (0.5), lo que indica que el clasificador no discrimina entre vuelos retrasados y puntuales por encima del azar. Esta circunstancia debe tenerse muy en cuenta antes de cualquier evaluacion o uso, y se detalla en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo tabular exportado a ONNX; no se especifica el estimador subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 7 caracteristicas, sin secuencia) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles; los identificadores de aerolinea y aeropuerto son codigos IATA) |
| Licencia | MIT |
| Formato de pesos | ONNX (segun los tags del repositorio) |
| Tamano del repositorio | 0.0 GB |
| Libreria de carga | `aeronavx` (clase `DelayModelLoader`) |
| Tarea | Clasificacion binaria de retraso + regresion de minutos de retraso |
| Caracteristicas de entrada | `carrier_enc`, `origin_enc`, `dest_enc`, `month`, `day_of_week`, `dep_hour`, `distance_km` |
| Fecha de creacion | 2026-12-05 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del estimador. Lo unico verificable es que el artefacto se exporta a ONNX y que la libreria `aeronavx` lo carga mediante `DelayModelLoader`. Por el perfil de las entradas (siete variables tabulares, tres de ellas codificaciones categoricas de alta cardinalidad potencial como `origin_enc` y `dest_enc`) y por el tamano declarado del repositorio (0.0 GB), es razonable situarlo en la familia de modelos tabulares clasicos: arboles potenciados por gradiente, bosques aleatorios o una red densa de pocas capas. No obstante, esta inferencia no esta confirmada por el autor y debe tratarse como no disponible.

Tampoco se documentan el volumen de datos de entrenamiento, el periodo temporal cubierto, la fuente del dataset de vuelos, el procedimiento de validacion ni si hubo ajuste de hiperparametros. La unica informacion cuantitativa de entrenamiento o evaluacion son las dos metricas declaradas: AUC 0.5054 para el clasificador y MAE 14.57 minutos para el regresor. No se menciona ninguna innovacion tecnica (atencion, decodificacion especulativa, mecanismos de propagacion de retrasos en red) ni ningun proceso de calibracion.

## Capacidades

- Clasificacion binaria de retraso: devuelve `delay_prob`, una probabilidad entre 0 y 1 de que el vuelo sufra retraso, a partir de siete caracteristicas tabulares.
- Regresion de magnitud: devuelve `delay_minutes_if_delayed`, una estimacion en minutos del retraso condicionada a que este ocurra.
- Inferencia sobre datos estructurados: acepta codigos IATA de aerolinea y aeropuerto, mes, dia de la semana, hora de salida y distancia en kilometros.
- Ejecucion via ONNX: el formato permite inferencia portable en CPU sin dependencias de GPU.
- Integracion mediante API Python: la clase `DelayModelLoader` encapsula la carga y la prediccion en una sola llamada.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: los datos de entrada son codigos y valores numericos, con etiquetas en ingles.

## Casos de uso

- Estimacion preliminar de riesgo de retraso en paneles internos: el modelo puede alimentar un indicador de probabilidad por vuelo en un dashboard operativo, siempre que se acompanie de una advertencia explicita sobre su AUC cercano al azar y no se use como unica senal de decision.
- Priorizacion de asistencia en aeropuerto: dado un vuelo con hora de salida y ruta conocidas, el valor `delay_minutes_if_delayed` puede servir como entrada secundaria para dimensionar personal de atencion en mostradores, combinado con otras fuentes.
- Prototipado rapido de pipelines de datos de aviacion: la API `DelayModelLoader.predict` permite integrar una prediccion en un notebook o script de validacion en pocas lineas, util para probar el flujo de datos antes de sustituir el modelo por uno con mejor rendimiento.
- Generacion de caracteristicas derivadas: las dos salidas pueden emplearse como variables auxiliares en un modelo posterior de mayor capacidad (por ejemplo, un estimador de coste operativo), nunca como decision final.
- Docencia y demostracion de despliegue ONNX: el artefacto es un ejemplo minimo de como empaquetar un modelo tabular de dos cabezas (clasificador y regresor) y exponerlo mediante una libreria Python.
- Pruebas de integracion en sistemas de reservas: sirve para validar el contrato de entrada y salida (nombres de campos, tipos, formato de respuesta en diccionario) antes de conectar un modelo en produccion.
- No se recomienda su uso en produccion para decisiones que afecten a pasajeros, tripulaciones o planificacion de flota, dado el rendimiento declarado.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los siguientes:

| Metrica | Tarea | Valor declarado |
|---|---|---|
| AUC | Clasificacion de retraso | 0.5054 |
| MAE | Regresion de minutos de retraso | 14.57 minutos |

No se han publicado resultados de benchmarks adicionales (accuracy, precision, recall, F1, RMSE, R2) ni comparaciones con lineas base en la informacion disponible. Un AUC de 0.5054 indica una capacidad de discriminacion practicamente nula, equivalente a asignar probabilidades al azar; el MAE de 14.57 minutos debe interpretarse con cautela porque no se especifica la distribucion de la variable objetivo ni el error de una prediccion trivial (por ejemplo, la media del conjunto de prueba).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: ninguna; no se requiere aceleracion grafica.
- Compatibilidad con GPU de consumo: irrelevante para este artefacto; el cuello de botella es el acceso a datos, no el computo.
- Opciones de despliegue: ONNX Runtime en CPU, integrado a traves de la libreria `aeronavx`; tambien puede servirse con cualquier runtime compatible con ONNX si se extrae el grafo del paquete.
- Latencia y throughput estimados: no disponibles; por la naturaleza del modelo (siete caracteristicas de entrada, salida de dos valores) se espera una latencia del orden de microsegundos a pocos milisegundos por peticion en CPU, aunque no hay mediciones publicadas.
- Almacenamiento: el repositorio ocupa 0.0 GB, por lo que el espacio en disco es irrelevante.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AeroNavX Delay Predictor v1.0.0 | Tabular ONNX (clasificacion + regresion) | no disponible | no aplica | AUC 0.5054; MAE 14.57 min | MIT | Hugging Face, 0 descargas |
| AeroFlux (referencia encontrada en la busqueda) | Modelo de prediccion de retrasos con historial operativo de la aeronave | no disponible | no disponible | no disponible | no disponible | Referencia web; no se detalla repositorio |
| Linea base trivial (media o clase mayoritaria) | Estadistico | 0 | no aplica | AUC esperado ~0.5 | no aplica | Implementacion directa |

La busqueda web solo ha devuelto una referencia a AeroFlux, un trabajo que modela la propagacion de retrasos a partir del historial operativo completo de la aeronave, en contraste con modelos de vuelo unico como el que nos ocupa. No se dispone de sus metricas ni de su licencia, por lo que la comparacion cuantitativa no es posible. Frente a una linea base trivial, el AUC declarado de 0.5054 no supone una mejora apreciable.

## Limitaciones y advertencias

- Rendimiento practicamente aleatorio en clasificacion: un AUC de 0.5054 implica que el clasificador no distingue vuelos retrasados de puntuales por encima del azar. No debe usarse para decisiones operativas.
- MAE sin contexto: los 14.57 minutos no se acompanan de la desviacion tipica del objetivo ni de una comparacion con una prediccion constante, por lo que no permiten concluir que el regresor aporte valor.
- Ausencia de documentacion de entrenamiento: se desconoce el dataset, el periodo, la procedencia de los datos y el procedimiento de validacion, lo que impide evaluar la representatividad y el riesgo de fuga de informacion.
- Arquitectura no declarada: al no especificarse el estimador subyacente, no es posible auditar el modelo ni reproducir el entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de extrapolacion silenciosa ante codigos de aerolinea o aeropuerto no vistos durante el entrenamiento, sin que el modelo senalice incertidumbre.
- Cobertura geografica y temporal limitada: las codificaciones `origin_enc` y `dest_enc` implican un vocabulario cerrado de aeropuertos; rutas o meses fuera de la distribucion de entrenamiento pueden producir predicciones sin sentido.
- Idioma: la unica lengua declarada es el ingles; los codigos IATA son independientes del idioma, pero la documentacion y las etiquetas estan en ingles.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no exime al usuario de validar el modelo con datos propios antes de desplegarlo.
- Madurez: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo dia (2026-12-05), sin senales de mantenimiento ni de validacion por la comunidad.
- Dependencia de una libreria propia: el uso comodo requiere la libreria `aeronavx`, cuya documentacion y soporte no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teyfikoz/aeronavx-delay-model
- Referencia a AeroFlux (prediccion de retrasos con historial operativo): http://go/v1/AWSF1iXvwjiVaxR95AGXfYFWPPRAanKSYLWkmrSMgaGeeg1e6FX2_mx9KXSqmbwoc0XuxIZCLoH4Xp6htZZZOlYv8-E9R9ptJILasnrmfg1cIiTMdgvP6BrEosp57xwuv0SDbNOBYe9ZZj_keu5mFdBfMGNin-wezzJrdNWjhMFsSwYz1tqSl4vd8_CrRmRCLWFHJxU-YfAkRaVemMZ6YP2e4FMT6G7kw50QCA
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
