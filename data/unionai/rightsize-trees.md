# unionai/rightsize-trees

## Resumen

RightSize trees es un conjunto de modelos de gradient boosting sobre árboles, empaquetados con `skops` y publicados por Union.ai, que estima los recursos que necesita un pod de Kubernetes (memoria, CPU y memoria de GPU) a partir de 209 características que un planificador puede calcular antes de arrancar el contenedor. No es un modelo de lenguaje: es un modelo tabular de regresión cuantílica y clasificación binaria, orientado a la asignación de `requests` en clústeres.

Técnicamente, el artefacto agrupa 19 `HistGradientBoostingRegressor` por cada eje de recurso (memoria, CPU y memoria de GPU), que predicen los cuantiles 0,05 a 0,95 del `log2` de la necesidad, más un clasificador que estima la probabilidad de que la tarea requiera GPU. Los cuantiles definen una CDF lineal a trozos y la masa de probabilidad entre los bordes de cada celda de `request` permite elegir el valor con un criterio consciente del coste.

Su relevancia es doble: por un lado, es la entrada clásica más fuerte del benchmark RightSize Bench (release k8s-3) para el problema de dimensionar peticiones de recursos a partir de código; por otro, sirve como línea base reproducible y de bajo coste computacional frente a enfoques basados en modelos de lenguaje. El repositorio ocupa 0,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre árboles de decisión (`HistGradientBoostingRegressor` de scikit-learn) para regresión cuantílica, más un clasificador binario |
| Parametros totales | No disponible (no es una red neuronal; el repo pesa 0,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el modelo consume un vector de 209 características tabulares por pod |
| Tipos de cuantizacion | No aplica; serialización nativa con `skops` (sin cuantización) |
| Idiomas soportados | No disponible (modelo tabular, sin entrada de texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | `skops` (`model.skops`) más `rightsize_config.json` con la lista de características |

## Arquitectura y entrenamiento

El modelo es un ensamblado clásico de árboles con boosting por histogramas. Para cada uno de los tres ejes de recurso (memoria, CPU y memoria de GPU) se entrenan 19 regresores que predicen los cuantiles 0,05, 0,10, ..., 0,95 del `log2` de la necesidad en MiB o en unidades de CPU. Un clasificador adicional estima `P(tarea necesita GPU)`. La salida se convierte en una CDF lineal a trozos cuyos tramos permiten calcular la probabilidad de que la necesidad real caiga dentro de una celda de `request` concreta.

Las características de entrada son 209 variables calculables por el planificador antes del arranque del pod, definidas en `resource_tuner.bench_all.features.row_features` del repositorio `unionai-oss/model-factory`. El modelo publicado es un reajuste determinista sobre las mismas filas del benchmark y, según la model card, reproduce exactamente el 100,00 % de las peticiones publicadas. La decodificación de cuantiles a `request` (memoria consciente del coste y umbral de GPU de 0,3) está implementada en `resource_tuner.bench_all.arms.decode_all`. No se documenta en la información disponible el número de filas de entrenamiento, la composición del dataset ni si hubo ajuste fino posterior.

## Capacidades

- Regresión cuantílica tabular sobre tres ejes de recurso: memoria, CPU y memoria de GPU.
- Clasificación binaria de necesidad de GPU (`clf.predict_proba`).
- Generación de una CDF lineal a trozos a partir de los 19 cuantiles por eje, apta para calcular probabilidades por celda de `request`.
- Entrada puramente numérica: 209 características precalculadas por el planificador; no procesa texto, código ni imágenes directamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Inferencia determinista y de coste muy bajo (modelos de árboles, sin GPU necesaria).

## Casos de uso

- Dimensionado automático de `requests` en Kubernetes: dado un pod candidato, se calculan sus 209 características y se obtienen los cuantiles de memoria y CPU; la decodificación consciente del coste elige el `request` que minimiza el coste esperado sujeto a una probabilidad de OOM aceptable.
- Planificación de trabajos por lotes en clústeres compartidos: el clasificador de GPU permite decidir si un job debe enrutarse a un nodo con GPU antes de su arranque, evitando reservas innecesarias.
- Políticas de admisión y `LimitRange` dinámicos: integrando el modelo en un admission controller, se pueden proponer valores por defecto por tipo de tarea en lugar de aplicar cuotas fijas.
- Línea base para evaluación de enfoques basados en LLM: el modelo sirve como referencia reproducible (regret medio publicado) contra la que comparar sistemas que infieren recursos a partir del código fuente.
- Ajuste de capacidad en pipelines de orquestación tipo Flyte: los cuantiles por tarea permiten estimar el consumo agregado de un DAG antes de lanzarlo y reservar capacidad en consecuencia.
- Detección de tareas mal dimensionadas en producción: comparando el `request` actual con la CDF predicha se identifican pods con sobreasignación sistemática o con riesgo alto de OOM.
- Análisis de coste por equipo o proyecto: agregando las predicciones por etiqueta de namespace se obtiene una estimación de coste evitable sin instrumentar la ejecución real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados). Métrica: regret medio (%) frente a la petición más barata que ejecuta cada pod, con el read-out `gbt-dist`.

| Read-out | Job, test | Job, unseen | Flyte, test | Flyte, unseen |
|---|---:|---:|---:|---:|
| `gbt-dist` | 16,8 | 73,8 | 19,8 | 73,9 |

El autor señala que los árboles están entre los mejores enfoques en código familiar y entre los peores en familias no vistas, porque no tienen información sobre tokens de código que no aparecieron en el entrenamiento. No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros) por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: los modelos de árboles de scikit-learn no requieren GPU; el repositorio de 0,7 GB se carga en memoria RAM y la latencia por pod es del orden de milisegundos.
- VRAM estimada: 0 GB (no usa GPU para inferencia).
- GPU recomendadas: no aplica; cualquier CPU sirve. No se necesita A100, H100 ni RTX 4090.
- Cabe en cualquier máquina, incluidos portátiles y contenedores pequeños.
- Despliegue: carga directa con `skops.io.load` y `scikit-learn`; también puede servirse detrás de una API propia o integrarse en un admission controller de Kubernetes. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza de `HistGradientBoostingRegressor` y el tamaño del ensamblado (19 regresores por eje más un clasificador), se espera un coste de inferencia muy bajo por muestra.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría. La model card menciona que RightSize trees es "el enfoque clásico más fuerte" de RightSize Bench (release k8s-3), pero no detalla los modelos alternativos ni sus métricas. Como referencia cualitativa, los enfoques basados en modelos de lenguaje sobre código suelen tener mejor generalización a familias no vistas, mientras que este modelo de árboles es más barato de entrenar y ejecutar y rinde mejor en código familiar.

| Modelo | Tipo | Contexto | Rendimiento (regret test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rightsize-trees | Gradient boosting tabular | No aplica (209 features) | 16,8 (Job) / 19,8 (Flyte) | Apache 2.0 | Hugging Face |
| Alternativas en RightSize Bench | No disponibles | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Generalización pobre a familias de código no vistas: regret medio de 73,8 y 73,9 en los splits `unseen`, frente a 16,8 y 19,8 en `test`.
- Depende de 209 características calculadas por el planificador; si el pipeline de extracción cambia, las predicciones dejan de ser válidas.
- El modelo publicado es un reajuste determinista sobre las filas del benchmark; existe riesgo de sobreajuste a la distribución de ese dataset.
- Al cargar con `skops` es necesario revisar los tipos listados por `get_untrusted_types`; según la model card deberían ser todos de scikit-learn y NumPy.
- No procesa texto ni código de forma directa: la información semántica del código debe llegar ya codificada en las características.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de redistribución.
- No hay información sobre sesgos, cobertura de idiomas ni comportamiento fuera de los dominios Job y Flyte evaluados.
- El umbral de GPU (0,3) y la decodificación consciente del coste son hiperparámetros del read-out; cambiarlos altera el compromiso entre coste y riesgo de OOM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-trees
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Repositorio con las características y la decodificación: https://github.com/unionai-oss/model-factory/tree/main/model-factory-resource-tuner
- Web de Union.ai: https://www.unionai.ai/
- Página de empresa de Union.ai: https://www.unionai.ai/col_37/
