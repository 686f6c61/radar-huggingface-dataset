# unionai/rightsize-trees

## Resumen

RightSize trees es un modelo de regresión por cuantiles basado en árboles de gradiente boosting, empaquetado con scikit-learn y serializado en formato skops. Lo desarrolla Union.ai (autor identificado como Niels Bantilan) y su propósito no es la generación de lenguaje, sino la predicción de peticiones de recursos (CPU, memoria y memoria de GPU) para pods de Kubernetes en plataformas de orquestación de flujos de trabajo como Flyte. El modelo estima, a partir de 209 características calculables por el planificador antes de arrancar el pod, la distribución del consumo real de recursos y la probabilidad de que una tarea requiera GPU.

Técnicamente se compone de 19 modelos `HistGradientBoostingRegressor` que predicen los cuantiles 0,05 a 0,95 del log2 de la necesidad de cada eje de recursos, más un clasificador que estima la probabilidad de uso de GPU. Los cuantiles definen una CDF lineal a trozos y la probabilidad de cada celda de petición se obtiene como la masa de esa CDF entre sus extremos. Es la aproximación clásica más fuerte del benchmark RightSize Bench (release k8s-2), y el artefacto publicado es un refit determinista sobre las mismas filas del benchmark que reproduce el 100,00 % de las peticiones publicadas.

Su relevancia es doble: por un lado, ofrece una línea base reproducible y ligera (0,1 GB) para el problema del sobredimensionamiento de recursos en clústeres; por otro, evidencia con datos las limitaciones del enfoque tabular clásico frente a familias de código no vistas durante el entrenamiento. No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 19 `HistGradientBoostingRegressor` (regresión por cuantiles) más 1 clasificador de necesidad de GPU |
| Parametros totales | no disponible (árboles de decisión, sin recuento de parámetros publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 209 características) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de árboles; serialización skops) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | skops (`model.skops`), más `rightsize_config.json` con la lista de características |
| Librería | scikit-learn |
| Tarea (pipeline) | tabular-classification |
| Dataset de referencia | `unionai/rightsize-bench` (configs `flyte_tasks` y `jobs`; splits `test` y `unseen`) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un ensemble puramente tabular. Para cada eje de recursos (memoria, CPU y memoria de GPU) se entrenan 19 regresores de gradiente boosting con histogramas que predicen los cuantiles 0,05 a 0,95 del log2 de la necesidad, y un clasificador adicional estima la probabilidad de que la tarea requiera GPU. La salida se interpreta como una CDF lineal a trozos: la probabilidad asignada a cada celda de petición es la masa de la CDF comprendida entre sus extremos. La lectura final que convierte cuantiles en una petición concreta (memoria consciente de coste, umbral de GPU de 0,3) se implementa en `resource_tuner.bench_all.arms.decode_all`.

Las características de entrada (209) son las que un planificador puede calcular antes de que arranque el pod; su implementación de referencia es `resource_tuner.bench_all.features.row_features` en el repositorio `unionai-oss/model-factory`. El artefacto publicado es un refit determinista sobre las mismas filas empleadas en la ejecución del benchmark, de modo que reproduce exactamente el 100,00 % de las peticiones publicadas. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset de entrenamiento ni uso de RLHF o DPO, que además no aplican a este tipo de modelo.

## Capacidades

- Predicción de cuantiles (0,05 a 0,95) del consumo de memoria, CPU y memoria de GPU en log2 de MiB.
- Clasificación binaria de necesidad de GPU con probabilidad calibrada (`predict_proba`).
- Construcción de una CDF lineal a trozos por eje de recursos a partir de los cuantiles predichos.
- Asignación de probabilidad a cada celda de petición de recursos mediante la masa de CDF entre sus extremos.
- Inferencia determinista y reproducible sobre las filas del benchmark.
- Integración directa con el ecosistema scikit-learn y carga mediante skops.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: su entrada es exclusivamente tabular.

## Casos de uso

- Ajuste automático de peticiones de recursos en Kubernetes: el modelo predice la distribución del consumo real de un pod a partir de características del planificador y permite fijar `requests` de CPU y memoria con un nivel de confianza elegido, reduciendo el sobredimensionamiento sin provocar desalojos por OOM.
- Planificación de trabajos por lotes en Flyte: al conocer la CDF del consumo antes de lanzar la tarea, el orquestador puede seleccionar el nodo o la clase de instancia adecuada y evitar colas por recursos insuficientes.
- Decisión de reserva de GPU: el clasificador devuelve una probabilidad de necesidad de GPU; con el umbral 0,3 documentado, el planificador puede enrutar tareas a nodos con GPU solo cuando la probabilidad lo justifica, ahorrando coste en clústeres heterogéneos.
- Línea base para evaluación de modelos de asignación de recursos: al ser la aproximación clásica más fuerte del RightSize Bench y reproducir el 100 % de las peticiones publicadas, sirve como referencia contra la que medir enfoques basados en código o en aprendizaje profundo.
- Auditoría de políticas de dimensionamiento: comparar las peticiones históricas de un clúster con las predichas por el modelo permite detectar servicios crónicamente sobredimensionados y cuantificar el ahorro potencial.
- Detección de deriva en cargas de trabajo: la caída de rendimiento entre los splits `test` y `unseen` (regret medio de 16,8 a 73,8 en `jobs`) convierte al modelo en una señal útil para identificar cuándo aparecen familias de código nuevas que el dimensionamiento histórico no cubre.
- Prototipado rápido en notebooks: al ser un artefacto skops de 0,1 GB, se carga y ejecuta en CPU sin infraestructura especial, lo que facilita experimentar con umbrales y funciones de coste antes de desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). Métrica: regret medio (%) frente a la petición más barata que ejecuta cada pod.

| Lectura | Job, test | Job, unseen | Flyte, test | Flyte, unseen |
|---|---:|---:|---:|---:|
| `gbt-dist` | 16,77 | 73,76 | 19,79 | 73,92 |

El propio autor señala que los árboles están entre las mejores aproximaciones sobre código familiar y entre las peores sobre familias no vistas, porque no disponen de información sobre tokens de código que no aparecieron en el entrenamiento.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un conjunto de árboles de gradiente boosting; no requiere GPU.
- VRAM estimada: 0 GB (no aplica).
- Memoria RAM: el repositorio ocupa 0,1 GB; la carga completa en memoria es del orden de cientos de MB, incluyendo scikit-learn y NumPy.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente. Si se dispone de GPU, no aporta ventaja para este modelo.
- Cabe en cualquier equipo de consumo, incluidos portátiles básicos y contenedores pequeños.
- Opciones de despliegue: carga directa con `skops.io.load` en Python, servicio HTTP propio con FastAPI o Flask, o inclusión en un operador o controlador de Kubernetes. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; al ser árboles con histogramas y 209 características, la inferencia por pod es del orden de milisegundos en CPU, aunque no se publica una cifra oficial.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos publicados en la misma categoría (dimensionamiento de recursos de Kubernetes mediante aprendizaje automático) ni de sus métricas, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, dentro del propio RightSize Bench el autor sitúa a este modelo como la mejor aproximación clásica y lo contrasta con enfoques que sí explotan tokens de código, que generalizan mejor a familias no vistas.

| Modelo | Tipo | Contexto | Regret test (Job) | Regret unseen (Job) | Licencia |
|---|---|---:|---:|---:|---|
| rightsize-trees | GBT por cuantiles | no aplica | 16,77 | 73,76 | Apache 2.0 |
| Alternativas del benchmark | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pobre generalización a código no visto: el regret medio sube de 16,77 a 73,76 en `jobs` y de 19,79 a 73,92 en `flyte_tasks` al pasar del split `test` al split `unseen`. No hay señal para tokens de código ausentes en el entrenamiento.
- Dependencia fuerte de las características: el modelo asume exactamente las 209 características de `row_features`; cambios en el planificador, en la versión de Kubernetes o en la extracción de características invalidan las predicciones.
- Reproduce el benchmark por construcción: al ser un refit determinista sobre las mismas filas, su ajuste perfecto al conjunto publicado no debe interpretarse como evidencia de generalización.
- Riesgo de calibración: las probabilidades de la CDF y del clasificador de GPU no están verificadas de forma independiente; conviene recalibrarlas sobre datos propios antes de usarlas para decisiones de coste.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre cargas de trabajo de Union.ai y Flyte puede heredar sesgos de esa distribución (tipos de tarea, lenguajes, tamaños de entrada) y comportarse peor en otros ecosistemas.
- Seguridad en la carga: `skops.io.load` requiere revisar los tipos listados por `get_untrusted_types`; deben ser exclusivamente de scikit-learn y NumPy. Cargar artefactos skops de origen no confiable es un riesgo de ejecución de código.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se documentan restricciones adicionales.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento, código ni tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-trees
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Repositorio de código (features y lectura de cuantiles): https://github.com/unionai-oss/model-factory/tree/main/model-factory-resource-tuner
- Citación del benchmark (Bantilan, 2026, Union.ai): https://huggingface.co/datasets/unionai/rightsize-bench
- Web de Union.ai: https://www.unionai.ai/
