# yhatlabs/ChakraTS

## Resumen

ChakraTS es un modelo fundacional de previsión de series temporales desarrollado por YHat Labs. Se distribuye exclusivamente como servicio a través de una API alojada: el repositorio de Hugging Face contiene únicamente la model card y no ofrece pesos descargables. El modelo genera previsiones probabilísticas (cuantiles por cada paso futuro) sobre series nuevas sin necesidad de entrenamiento previo, admite covariables pasadas y futuras conocidas, y trabaja con cualquier frecuencia regular, desde segundos hasta años.

La propuesta de valor es sustituir pilas clásicas de previsión (ARIMA, ETS, Prophet y pipelines de ML artesanales) por un único modelo cero-disparo con contexto de hasta 32.768 puntos por serie y horizonte de hasta 2.048 pasos. Según el autor, ocupa el primer puesto en fev-bench de Amazon y el primero entre modelos cero-disparo en GIFT-Eval de Salesforce y en TIME.

La relevancia actual radica en que combina previsión probabilística, soporte de covariables y multiobjetivo en una sola llamada de API, con presets de latencia (fast y pro) y ajuste opcional sobre datos propios. La información pública no detalla la arquitectura interna ni el número de parámetros del modelo servido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles no publicados) |
| Parametros totales | no disponible para el modelo servido por API (existe una variante abierta de 10M, ChakraTS-OS-10M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 puntos pasados por serie |
| Horizonte de prediccion | hasta 2.048 pasos |
| Tipos de cuantizacion | no disponible (servicio alojado; sin pesos publicados) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | yhat-labs-api-terms (licencia propia, enlazada a https://yhatlabs.com/terms) |
| Formato de pesos | no disponible (sin pesos en el repositorio; solo model card) |
| Covariables | pasadas y futuras conocidas, numericas o categoricas |
| Salida | cuantiles a cualquier nivel (por defecto 0,1 a 0,9) y trayectorias muestrales |
| Presets | fast (por defecto) y pro (mayor precision, mas lento) |
| Batching | hasta 256 series por peticion (la libreria Python divide entradas mayores) |
| Valores faltantes | admitidos, marcados como null |

## Arquitectura y entrenamiento

La informacion publica no especifica la arquitectura interna del modelo servido por API: no se detalla si es un transformer, un modelo basado en parches, un modelo de mezcla de expertos o una arquitectura hibrida, ni se indica el numero de parametros, la composicion del corpus de entrenamiento o el volumen de tokens o series utilizadas. Tampoco se documenta si hubo ajuste por refuerzo o preferencias, algo poco habitual en prevision de series temporales.

Lo que si se describe es el comportamiento funcional: el modelo opera en regimen cero-disparo sobre series no vistas, procesa contexto de hasta 32.768 puntos, genera cuantiles para cada paso del horizonte y acepta covariables pasadas y futuras conocidas de tipo numerico o categorico. Permite predecir varios objetivos de una misma serie de forma conjunta y ofrece ajuste opcional sobre el historial propio del usuario mediante la funcion `yh.tune` de la API. Existe una variante abierta de 10 millones de parametros (ChakraTS-OS-10M) para ejecucion local, pero sus caracteristicas tecnicas no se detallan en la informacion disponible.

## Capacidades

- Prevision probabilistica: devuelve un array de cuantiles por paso (por defecto niveles 0,1 a 0,9), con la mediana como prediccion puntual.
- Prevision cero-disparo: predice series nuevas sin entrenamiento previo.
- Covariables: incorpora variables pasadas y futuras conocidas, numericas o categoricas (por ejemplo, previsiones meteorologicas, promociones o festivos).
- Multiobjetivo: pronostica varios objetivos de una serie de forma conjunta.
- Frecuencias flexibles: funciona con cualquier frecuencia regular, desde segundos hasta anos.
- Valores faltantes: admite huecos marcados como null en la serie de entrada.
- Trayectorias muestrales: ademas de cuantiles, puede generar muestras de trayectorias futuras.
- Ajuste opcional: permite afinar el modelo sobre el historial propio del usuario a traves de la API.
- Procesamiento por lotes: hasta 256 series por peticion, con division automatica en la libreria Python.

## Casos de uso

- Prevision de demanda energetica: introducir la carga historica de la red y las previsiones meteorologicas como covariables futuras para obtener cuantiles de carga horaria; el contexto de 32.768 puntos permite capturar estacionalidades anuales e intradia.
- Demanda minorista por producto y tienda: enviar en lote hasta 256 series con promociones, precios y efectos de calendario como covariables para planificar reposicion y aprovisionamiento con intervalos de incertidumbre.
- Planificacion de capacidad en la nube: pronosticar metricas de uso y trafico con horizonte de hasta 2.048 pasos para dimensionar recursos y anticipar picos.
- Prevision de ingresos y flujos de caja: modelar KPIs financieros y macroindicadores con bandas de cuantiles que alimenten escenarios presupuestarios y analisis de riesgo.
- Salud publica y epidemiologia: prever admisiones hospitalarias o propagacion de enfermedades incorporando calendarios y variables exogenas conocidas, con intervalos que reflejen la incertidumbre.
- Backtesting y evaluacion de escenarios: generar trayectorias muestrales y cuantiles sobre periodos historicos para validar estrategias de decision antes de desplegarlas en produccion.
- Monitorizacion de sensores e IoT: detectar desviaciones comparando lecturas reales con las bandas de cuantiles previstas por el modelo en series de alta frecuencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), obtenidos con el preset `pro`:

| Benchmark | Metrica | Resultado | Posicion declarada |
|---|---|---|---|
| fev-bench (Amazon), 100 tareas | Win rate | 0,901 | 1.º entre todos los modelos |
| fev-bench (Amazon), 100 tareas | Skill score (scaled quantile loss) | 51,4 | 1.º entre todos los modelos |
| GIFT-Eval (Salesforce) | MASE (media geometrica, relativa a seasonal naive) | 0,640 | 1.º entre modelos cero-disparo |
| GIFT-Eval (Salesforce) | CRPS (media geometrica, relativa a seasonal naive) | 0,436 | 1.º entre modelos cero-disparo |
| TIME, 98 tareas | MASE (media geometrica, relativa a seasonal naive) | 0,623 | 1.º entre modelos cero-disparo |
| TIME, 98 tareas | CRPS (media geometrica, relativa a seasonal naive) | 0,522 | 1.º entre modelos cero-disparo |

En GIFT-Eval y TIME las metricas estan normalizadas respecto a seasonal naive, de modo que valores inferiores a 1 indican mejora sobre la referencia. Los ficheros de resultados y el codigo de reproduccion estan en el repositorio yhatlabs-cookbook.

## Requisitos de hardware

- Inferencia del modelo servido: no requiere hardware propio; se ejecuta en la infraestructura de YHat Labs mediante API.
- VRAM estimada: no disponible para el modelo servido por API.
- GPU recomendadas: no aplicable al servicio alojado; no disponible para la variante abierta.
- Ejecucion en GPU de consumo: no disponible; existe la variante ChakraTS-OS-10M orientada a ejecucion en maquina propia, pero sin requisitos publicados en la informacion disponible.
- Opciones de despliegue: API REST (endpoint https://api.yhatlabs.com/v1/series/forecast) y libreria Python `yhatlabs` (`pip install yhatlabs`).
- Latencia y throughput: no se publican cifras; el preset `fast` es el mas rapido y `pro` el mas preciso pero mas lento. El limite de 256 series por peticion acota el rendimiento por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChakraTS | no disponible (API); 10M en variante abierta | 32.768 puntos | Fundacional probabilistico con covariables | yhat-labs-api-terms | API alojada |
| Chronos (Amazon) | ~20M a ~710M segun variante | limitado por ventana de parches | Fundacional probabilistico basado en tokenizacion | Apache 2.0 | Pesos abiertos |
| TimesFM (Google) | ~200M | ~512 puntos | Fundacional de prediccion puntual | Apache 2.0 | Pesos abiertos |
| Moirai (Salesforce) | ~14M a ~311M | variable | Fundacional multimodal con covariables | Apache 2.0 | Pesos abiertos |

La comparacion de rendimiento con estas alternativas no puede establecerse con los datos disponibles: la model card solo declara posiciones en los leaderboards de fev-bench, GIFT-Eval y TIME, sin cifras desglosadas por modelo competidor. La diferencia principal de ChakraTS frente a Chronos, TimesFM y Moirai es la disponibilidad exclusiva via API y una licencia propia en lugar de una licencia abierta.

## Limitaciones y advertencias

- Sin pesos descargables: el repositorio no contiene el modelo; el uso exige la API de YHat Labs y una clave (`YHAT_API_KEY`).
- Licencia restrictiva: la licencia yhat-labs-api-terms condiciona el uso comercial; es imprescindible revisar los terminos antes de integrar el modelo en produccion.
- Resultados no verificados: todos los benchmarks estan marcados como no verificados y proceden del propio autor.
- Opacidad tecnica: no se publican arquitectura, numero de parametros, datos de entrenamiento ni proceso de ajuste, lo que dificulta la auditoria y la reproducibilidad.
- Dependencia de servicio: la latencia, la disponibilidad y los costes dependen de un proveedor externo; no hay opcion de despliegue on-premise para el modelo completo.
- Limites operativos: 32.768 puntos de contexto, 2.048 pasos de horizonte y 256 series por peticion; entradas mayores requieren division o troceado.
- Ambito numerico: el modelo no procesa lenguaje ni textos; las capacidades multilingues no aplican.
- Riesgo de extrapolacion: como todo modelo cero-disparo, puede degradarse ante regimenes no vistos (cambios estructurales, shocks) y sus cuantiles no deben interpretarse como garantias.
- Idiomas soportados: no disponible, al no tratarse de un modelo linguistico.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/yhatlabs/ChakraTS
- Sitio web de YHat Labs: https://yhatlabs.com
- Registro y acceso a la API: https://yhatlabs.com/models/signup
- Documentacion: https://yhatlabs.com/models/docs
- Terminos de licencia: https://yhatlabs.com/terms
- Notebook de inicio en Colab: https://colab.research.google.com/github/yhatlabs/yhatlabs-cookbook/blob/main/getting-started/chakrats.ipynb
- Libreria Python en GitHub: https://github.com/yhatlabs/yhatlabs-python
- Repositorio de recetas y benchmarks: https://github.com/yhatlabs/yhatlabs-cookbook
- Resultados de benchmarks: https://github.com/yhatlabs/yhatlabs-cookbook/tree/main/benchmarks
- Variante abierta de 10M: https://huggingface.co/yhatlabs/ChakraTS-OS-10M
- Modelo tabular relacionado: https://huggingface.co/yhatlabs/ChakraTab
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
