# unionai/rightsize-residual-trees

## Resumen

RightSize residual trees (G-9) es un modelo de aprendizaje automatico supervisado para una tarea muy concreta: estimar las solicitudes de recursos (request) de CPU, memoria y memoria de GPU que debe declarar un pod en Kubernetes para ejecutar tareas de codigo con un coste bajo sin provocar fallos por falta de recursos. Lo desarrolla Union.ai (autor Niels Bantilan) en el contexto del benchmark RightSize Bench, un conjunto de datos que relaciona caracteristicas del codigo y del planificador con el consumo real de recursos.

El modelo no es una red neuronal ni un transformer: es un conjunto de 19 regresores `HistGradientBoostingRegressor` de scikit-learn que predicen cuantiles (0,05 a 0,95) del residuo en escala log2 entre la necesidad real y una regla heuristica de referencia ("rule-sized", el run anterior mas cercano escalado por el tamano de entrada). Se sirve como artefacto `skops` y se acompaña de un script Python (`rightsize_residual.py`) que reproduce exactamente las peticiones del run de benchmark.

Es relevante para equipos de plataforma e ingenieria de datos que aprovisionan recursos en Kubernetes para pipelines y tareas de computo: ofrece una alternativa aprendida a las reglas manuales y a los valores por defecto generosos, con una caida controlada a la regla base cuando el codigo es novedoso respecto al de entrenamiento. El repositorio es pequeno (0,1 GB) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 19 `HistGradientBoostingRegressor` (scikit-learn) sobre 209 caracteristicas; prediccion por cuantiles con correccion por novedad y seleccion por coste esperado |
| Parametros totales | no disponible (modelo de arboles, no aplica recuento de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada tabular de 209 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto `skops`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | `skops` (artefacto de scikit-learn) mas script Python `rightsize_residual.py` y `rightsize_config.json` |

## Arquitectura y entrenamiento

El modelo parte de una regla determinista: la peticion "rule-sized" se obtiene del run anterior mas cercano escalado por el tamano de entrada. Sobre esa base, para cada uno de los tres recursos (memoria, CPU y memoria de GPU) se entrenan varios `HistGradientBoostingRegressor` que predicen los cuantiles 0,05 a 0,95 de `log2(necesidad) - log2(regla)` a partir de las 209 caracteristicas visibles para el planificador que incluye la configuracion `features` del dataset. La peticion final se elige como la de menor coste esperado entre todas las peticiones conjuntas (estrategia "joint-emp").

La innovacion principal es el mecanismo de retroceso ante codigo novedoso: el residuo se multiplica por `s = 1 / (1 + 0,3 x novelty)`, donde `novelty` es la distancia media a las 10 filas de entrenamiento mas cercanas, normalizada respecto al cuantil 0,9 de las distancias de validacion (2,602) y recortada a cero por abajo. Asi, cuando el codigo se parece poco al de entrenamiento, la prediccion converge hacia la regla base en lugar de extrapolar.

El ajuste se realizo sobre 36.106 filas de entrenamiento y es deterministico. Segun la model card, el script cargado desde el repositorio reproduce las peticiones del run de benchmark en el 100,00% de los pods evaluados bajo `k8s-2` y bajo `rt-k8sval-3`.

## Capacidades

- Prediccion de peticiones de recursos (CPU, memoria y memoria de GPU) para pods de Kubernetes a partir de caracteristicas del codigo y del planificador.
- Regresion por cuantiles (0,05 a 0,95) para modelar la incertidumbre de la necesidad real.
- Seleccion de la peticion conjunta de menor coste esperado entre las opciones disponibles.
- Deteccion implicita de novedad del codigo de entrada y retroceso controlado a la regla heuristica.
- Reproducibilidad exacta de las peticiones del run de benchmark mediante el script incluido.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Aprovisionamiento de recursos en pipelines de datos: el modelo estima las peticiones de CPU y memoria de cada tarea a partir de sus caracteristicas, reduciendo el sobredimensionamiento tipico de los valores por defecto en clústeres de Kubernetes.
- Planificacion de tareas Flyte: con la configuracion `flyte_tasks` del benchmark, se pueden generar peticiones para tareas orquestadas en Flyte y ajustar el coste del clúster.
- Ajuste de jobs batch: para la configuracion `jobs`, el modelo predice recursos de trabajos por lotes, donde el coste de una peticion excesiva se acumula a lo largo de muchas ejecuciones.
- Asignacion de memoria de GPU en entrenamiento e inferencia: el modelo incluye un tercer recurso (memoria de GPU), lo que permite dimensionar pods con aceleradores sin reservar de mas.
- Politicas de aprovisionamiento con garantia de retroceso: en codigo nuevo o poco representado en el entrenamiento, el factor de novedad hace que la peticion se acerque a la regla base, lo que reduce el riesgo de infradimensionar en produccion.
- Evaluacion comparativa de heuristicas: el modelo sirve como referencia en experimentos internos para medir el regret de reglas manuales frente a una politica aprendida sobre el mismo conjunto de caracteristicas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados). Metrica: regret medio (%) frente a la peticion mas barata que ejecuta cada pod, con el modelo de coste k8s-2.

| Lectura | Job, test | Job, unseen | Flyte, test | Flyte, unseen |
|---|---:|---:|---:|---:|
| `g9-trees` | 6,9 | 32,2 | 6,1 | 33,1 |

El regret se dispara en las particiones `unseen` (32,2 y 33,1), coherente con el mecanismo de retroceso a la regla cuando el codigo es novedoso.

## Requisitos de hardware

- Inferencia en CPU; no requiere GPU. El artefacto ocupa unos 0,1 GB en el repositorio.
- Dependencias: `numpy`, `scikit-learn`, `skops` y `huggingface_hub`.
- Cabe en cualquier maquina de desarrollo o nodo de clúster sin requisitos especiales de memoria.
- Despliegue como libreria Python dentro de un controlador o admission webhook de Kubernetes, o como servicio ligero que reciba las 209 caracteristicas y devuelva indices de peticion.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser arboles de gradient boosting sobre 209 caracteristicas, la inferencia es de orden de microsegundos a milisegundos por fila, aunque no se aporta medicion oficial.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card solo compara contra la regla heuristica base del propio benchmark.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rightsize-residual-trees | no disponible (arboles) | no disponible (tabular) | regret 6,1-33,1 segun particion | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (dimensionado de recursos en Kubernetes) y no es un modelo de lenguaje: no genera texto ni responde a instrucciones.
- El regret en particiones `unseen` es alto (32,2 y 33,1), lo que indica que en codigo alejado del de entrenamiento la prediccion se apoya en la regla y pierde precision.
- Los resultados del model-index estan marcados como no verificados; conviene reproducirlos antes de usarlos en decisiones de produccion.
- El artefacto `skops` debe cargarse revisando los tipos no confiables con `skops.io.get_untrusted_types`; la model card indica que deberian ser solo de scikit-learn y NumPy.
- Requiere reconstruir las 209 caracteristicas en el orden de `rightsize_config.json["features"]` y disponer de la regla base (`rule_log2` y `rule_values`), lo que anade dependencia del codigo de `model-factory-resource-tuner`.
- No se documentan sesgos, cobertura idiomatica ni comportamiento fuera de los conjuntos de datos del benchmark; la generalizacion a otros clústeres o cargas de trabajo no esta avalada por datos publicados.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-residual-trees
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Repositorio del codigo de la regla y del benchmark: https://github.com/unionai-oss/model-factory/tree/main/model-factory-resource-tuner
- Sitio de Union.ai: https://www.unionai.ai/
