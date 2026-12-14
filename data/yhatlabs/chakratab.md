# yhatlabs/ChakraTab

## Resumen

ChakraTab es un modelo fundacional para prediccion sobre datos tabulares desarrollado por YHat Labs, distribuido exclusivamente como API alojada. No se publican pesos: el repositorio de Hugging Face actua unicamente como model card y punto de descubrimiento. El modelo resuelve el problema de construir predictores sobre tablas etiquetadas sin pipeline de entrenamiento, sin busqueda de hiperparametros y sin preprocesado manual de variables numericas, categoricas, de texto o con valores ausentes.

La aproximacion es de aprendizaje en contexto (in-context learning): en cada peticion se envia la tabla de entrenamiento con la columna objetivo y las filas a puntuar, y el modelo ajusta implicitamente su prediccion sobre esos datos. Devuelve probabilidades calibradas para clasificacion (binaria y multiclass) y predicciones puntuales con intervalos por cuantiles para regresion. Se posiciona como sustituto directo de XGBoost, LightGBM, CatBoost y plataformas AutoML en cargas de trabajo tabulares clasicas.

Su relevancia actual deriva de los resultados declarados en benchmarks independientes: tercer puesto en TabArena con Elo 1904 sobre los 51 datasets, tercer puesto en RamanBench con Elo 1512 sobre 135 tareas y tercer puesto por puntuacion en STRABLE con 0,833. La informacion disponible no detalla arquitectura, numero de parametros ni longitud de contexto, por lo que las especificaciones internas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite operativo declarado: 200.000 filas por llamada) |
| Tipos de cuantizacion | no aplica (modelo servido como API; no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | yhat-labs-api-terms (licencia "other", sujeta a los terminos de YHat Labs) |
| Formato de pesos | no disponible (no hay pesos descargables; acceso via API REST y SDK de Python) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo: no se indica si es un transformer, un modelo tabular especializado, un ensemble o un hibrido, ni se detalla el numero de parametros, la composicion del corpus de entrenamiento o el volumen de tokens procesados. Tampoco se documenta si hubo etapas de ajuste por refuerzo, preferencias o calibracion post-entrenamiento.

La innovacion tecnica declarada es el mecanismo de ajuste en contexto en tiempo de peticion: el modelo recibe la tabla etiquetada y las filas objetivo en la misma llamada y produce predicciones sin fase de entrenamiento separada. La clasificacion se optimiza y selecciona por log loss, lo que explica que las probabilidades se presenten como calibradas y utilizables directamente. El modelo expone presets de coste y precision (`fast`, `medium`, `pro`) que intercambian latencia por exactitud, y mantiene el ajuste vivo para reutilizarlo en predicciones posteriores, intervalos y calculo de importancia de columnas.

## Capacidades

- Clasificacion binaria y multiclass sobre tablas con columna objetivo, con salida de probabilidades calibradas por clase.
- Regresion con predicciones puntuales e intervalos mediante cuantiles configurables (por ejemplo, `quantiles=[0.05, 0.95]`).
- Tratamiento nativo de variables numericas, categoricas, de texto y valores ausentes sin preprocesado previo.
- Ajuste en contexto en tiempo de peticion, sin pipeline de entrenamiento ni busqueda de hiperparametros.
- Reutilizacion del ajuste: un fit se conserva para puntuar nuevas filas, generar intervalos y calcular importancia de columnas.
- Presets de rendimiento (`fast`, `medium`, `pro`) para modular latencia frente a exactitud.
- Integracion con scikit-learn mediante `ChakraTabClassifier` y `ChakraTabRegressor`.
- Acceso por API REST para lenguajes distintos de Python y SDK oficial `yhatlabs`.
- Capacidad declarada en dominios cientificos: actividad y toxicidad molecular, estructura de proteinas, espectros Raman y propiedades de materiales.
- No soporta pronostico de series temporales (para ello YHat Labs ofrece ChakraTS).

## Casos de uso

- Scoring de riesgo de credito: se envia el historico de solicitudes con la etiqueta de impago y las nuevas solicitudes; el modelo devuelve probabilidad calibrada de default, aprovechable directamente para umbrales de decision porque la clasificacion se optimiza por log loss.
- Deteccion de fraude transaccional: con una tabla de transacciones etiquetadas, el modelo puntua operaciones nuevas en segundos con el preset `fast`, lo que permite integrarlo en un flujo de autorizacion con latencia acotada.
- Prediccion de churn y conversion: el ejemplo de la propia documentacion (`yh.fit(train, target="churned")`) encaja en equipos de producto y marketing que necesitan un primer modelo solido sobre una tabla nueva sin dedicar ciclos a AutoML.
- Tarificacion y valoracion de activos: regresion sobre inmuebles, vehiculos o primas de seguros con intervalos por cuantiles, utiles para acotar el riesgo de la estimacion y no solo el valor central.
- Mantenimiento predictivo y salud de equipos: tablas de sensores y produccion con etiquetas de fallo o contaminacion, donde el tratamiento automatico de valores ausentes y variables mixtas evita ingenieria de caracteristicas previa.
- Riesgo clinico y reingresos hospitalarios: puntuacion de pacientes a partir de tablas clinicas etiquetadas, con la ventaja de obtener probabilidades calibradas para priorizar intervenciones.
- Descubrimiento cientifico: prediccion de actividad y toxicidad molecular, propiedades de materiales o clasificacion de espectros Raman, respaldado por el tercer puesto declarado en RamanBench sobre 135 tareas.
- Modelo base de analitica: establecer una referencia fuerte sobre datos propios de retencion en pocas llamadas y comparar contra ella el esfuerzo de un pipeline artesanal.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo:

| Benchmark | Organizacion | Puesto | Resultado | Detalle |
|---|---|---|---|---|
| TabArena | Amazon | 3.º entre todos los modelos | Elo 1904 | Verificado por el equipo de TabArena sobre los 51 datasets |
| RamanBench | HTW Berlin | 3.º entre todos los modelos | Elo 1512 | Ejecutado por el equipo de RamanBench sobre las 135 tareas |
| STRABLE | Inria | 3.º por puntuacion | 0,833 | No se especifica el numero de tareas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites de lenguaje, lo cual es coherente con la naturaleza tabular del modelo. Tampoco se aportan metricas desagregadas por dataset (AUC, log loss, RMSE) ni intervalos de confianza.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local; ChakraTab se consume como API alojada y no se distribuyen pesos que puedan ejecutarse en hardware propio.
- GPU recomendadas: no disponibles; el computo corre en la infraestructura de YHat Labs.
- Ejecucion en GPU de consumo: no es posible con el modelo alojado. La model card menciona acuerdos enterprise y on-premises bajo peticion, sin detallar requisitos de hardware para ese supuesto.
- Opciones de despliegue: SDK de Python (`pip install yhatlabs`), API REST para otros lenguajes, integracion con scikit-learn mediante `ChakraTabClassifier` y `ChakraTabRegressor`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos publicados.
- Latencia y throughput: no se publican cifras concretas. El preset `fast` responde "en segundos" segun la model card; `medium` y `pro` son mas precisos y mas lentos. El limite operativo es de 200.000 filas por llamada.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChakraTab | Modelo fundacional tabular como API | no disponible | no disponible (limite de 200.000 filas por llamada) | Elo 1904 en TabArena; Elo 1512 en RamanBench; 0,833 en STRABLE | yhat-labs-api-terms | Solo API alojada, sin pesos |
| XGBoost | Gradient boosting clasico | no aplica | no aplica | Referencia habitual en tablas; sin dato comparable en la informacion | Apache 2.0 | Codigo abierto, ejecucion local |
| LightGBM | Gradient boosting clasico | no aplica | no aplica | Referencia habitual en tablas; sin dato comparable en la informacion | MIT | Codigo abierto, ejecucion local |
| CatBoost | Gradient boosting clasico | no aplica | no aplica | Referencia habitual en tablas; sin dato comparable en la informacion | Apache 2.0 | Codigo abierto, ejecucion local |

La comparativa cuantitativa frente a los boosting clasicos no puede completarse con la informacion disponible: la model card afirma que ChakraTab sustituye a XGBoost, LightGBM, CatBoost y AutoML, y su tercer puesto en TabArena implica superar a buena parte de ellos en ese leaderboard, pero no se aportan las puntuaciones Elo individuales de cada alternativa.

## Limitaciones y advertencias

- No hay pesos descargables: cualquier uso requiere cuenta, clave de API y dependencia de la disponibilidad del servicio de YHat Labs.
- Limite de 200.000 filas por llamada; para tablas mayores hay que muestrear o agregar previamente, lo que puede degradar la representatividad del ajuste.
- No esta disenado para pronostico de series temporales; para ese caso el proveedor remite a ChakraTS.
- No es adecuado cuando la senal reside en texto libre y no en la estructura tabular del registro.
- Sesgos conocidos: no documentados en la informacion disponible. Al aprender de la tabla enviada en cada peticion, el modelo hereda los sesgos presentes en esos datos etiquetados, incluidos posibles sesgos historicos en credito, seguros o salud.
- Riesgo de alucinacion: no evaluado en la informacion disponible. En regresion conviene apoyarse en los intervalos por cuantiles en lugar de confiar solo en la prediccion puntual.
- Idiomas soportados: no disponibles; se desconoce el comportamiento con variables de texto en idiomas distintos del ingles.
- Restricciones de licencia: el uso comercial se permite bajo los terminos de YHat Labs, que no son una licencia de codigo abierto; las condiciones de redistribucion, limites de uso y acuerdos on-premises deben revisarse en dichos terminos.
- Privacidad y datos: el proveedor declara que no usa los datos del cliente para entrenar ni mejorar sus modelos, pero se conservan datos cuyo alcance y plazo hay que consultar en la pagina de data handling antes de enviar informacion sensible o regulada.
- Verificacion de benchmarks: la model card describe el resultado de TabArena como verificado por su equipo, pero el campo `verified` del model-index aparece como `false`; conviene contrastar directamente en el leaderboard.
- Trazabilidad limitada: sin arquitectura, parametros ni datos de entrenamiento publicados, es dificil auditar el modelo o reproducir sus resultados.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/yhatlabs/ChakraTab
- Sitio web de YHat Labs: https://yhatlabs.com
- Registro y obtencion de API key: https://yhatlabs.com/models/signup
- Documentacion: https://yhatlabs.com/models/docs
- Politica de manejo de datos: https://yhatlabs.com/models/docs/resources/data-handling
- Terminos de uso: https://yhatlabs.com/terms
- Notebook de inicio en Colab: https://colab.research.google.com/github/yhatlabs/yhatlabs-cookbook/blob/main/getting-started/chakratab.ipynb
- Libreria Python en GitHub: https://github.com/yhatlabs/yhatlabs-python
- Modelo de series temporales ChakraTS: https://huggingface.co/yhatlabs/ChakraTS
- Leaderboard de TabArena: https://huggingface.co/spaces/TabArena/leaderboard
- Leaderboard de RamanBench: https://huggingface.co/spaces/HTW-KI-Werkstatt/RamanBench
- STRABLE (Inria): https://soda-inria.github.io/strable
- Contacto: founders@yhatlabs.com
