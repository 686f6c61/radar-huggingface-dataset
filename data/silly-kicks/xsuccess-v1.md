# silly-kicks/xsuccess-v1

## Resumen

xSuccess (`default`, variante TF-61) es un modelo tabular de clasificacion entrenado con XGBoost que estima la probabilidad de exito de una accion con balon en futbol, `P(success | pre-action context)`, para todos los tipos de accion sobre el balon. Lo desarrolla el autor de Hugging Face `silly-kicks` como componente del paquete `silly_kicks`, donde lo consume `VAEP.rate_adjusted` para eliminar el sesgo de resultado en la valoracion de acciones.

No es un modelo de lenguaje ni una red neuronal profunda: es un booster de arboles calibrado con regresion isotonica, entrenado sobre 3.961 partidos y 7.964.268 filas de acciones on-ball procedentes de statsbomb-open (competiciones 2, 7, 9, 11, 12, 16, 35, 37, 43, 44, 49, 53, 55, 72, 81, 87, 116, 131, 135, 182, 223, 1238, 1267 y 1470, en las temporadas indicadas en la model card). La etiqueta es `result_id == success` del esquema SPADL.

Su rasgo diferencial es que es deliberadamente "end-blind": las caracteristicas usan solo geometria anclada al inicio de la accion, tipo de accion, parte del cuerpo y tiempo, nunca la posicion final realizada. En una accion fallida, el final SPADL es el propio resultado (el punto de interceptacion o muerte de la accion), por lo que un modelo que usara el final seria una postdiccion que reintroduciria el sesgo que VAEP ajustado pretende eliminar. Esta propiedad esta protegida por un test de invarianza respecto a la ubicacion final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted trees) con calibracion isotonica |
| Parametros totales | no disponible (no se publica numero de arboles ni profundidad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular por accion, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (no hay cuantizacion de pesos); serializacion en booster-JSON |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | booster-JSON de XGBoost + metadatos + sobre con SHA256 y contrato de caracteristicas |

| Parametro adicional | Valor |
|---|---|
| Pipeline de Hugging Face | no disponible |
| Tarea | clasificacion binaria (exito/fallo de accion on-ball) |
| Corpus de entrenamiento | 3.961 partidos, 7.964.268 filas on-ball (statsbomb-open) |
| Validacion | GroupKFold agrupado por partido (out-of-fold) |
| AUC out-of-fold | 0,894 |
| Brier out-of-fold | 0,084 (tasa base 0,835) |
| Politica de valores faltantes | caracteristica no finita devuelve probabilidad NaN, nunca un valor fabricado |
| Carga segura | `load()` fail-closed; sin pickle; sobre con SHA256, contrato de caracteristicas y sonda de quiralidad |

## Arquitectura y entrenamiento

El modelo es un conjunto de arboles potenciados por gradiente (XGBoost, Chen & Guestrin 2016) entrenado para predecir si una accion con balon termina en exito. En el ajuste se combina xgboost con calibracion isotonica; en servicio se usa xgboost mas una implementacion de isotonica en NumPy puro, de modo que el paquete no necesita `sklearn` en tiempo de ejecucion.

El corpus abarca 3.961 partidos de statsbomb-open con 7.964.268 filas, con identidad verificable mediante SHA256 (`f0446a673cf837060ea5f282414547411a6869536eb3191974d9aba6e5be8a56`). La evaluacion se hace con GroupKFold agrupado por partido para evitar fuga de informacion entre particiones. Se conservan todos los tipos de accion on-ball, incluidos aquellos estructuralmente unilaterales (por ejemplo `clearance` o `bad_touch`), y el modelo aprende su tasa base. La validacion alcanza AUC 0,894 y Brier 0,084 frente a una tasa base de exito de 0,835; los detalles de fiabilidad y calibracion por tipo de accion estan en `metrics.json`.

La innovacion tecnica principal es la restriccion end-blind: las caracteristicas se construyen solo con geometria anclada en el inicio, tipo, parte del cuerpo y tiempo, jamas con el final realizado de la accion. Esto es una condicion de correccion, no una limitacion. El procedimiento esta inspirado en Paul, Klemp y Memmert (2025), "Beyond Outcome Bias", cuyo objetivo es construir metricas de valoracion de acciones libres de sesgo de resultado.

## Capacidades

- Estimacion de probabilidad de exito de acciones on-ball para todos los tipos de accion (pases, conducciones, tiros, despejes, malos controles, etc.).
- Calibracion probabilistica: la salida es una probabilidad calibrada, utilizable directamente como factor en metricas de valoracion como VAEP ajustado.
- Funciona como modulo consumible dentro de `silly_kicks` mediante `XSuccessModel.bundled()`.
- Sin dependencias de `sklearn` en tiempo de servicio (isotonic en NumPy puro).
- Politica explicita de valores faltantes: devuelve NaN en lugar de estimaciones fabricadas.
- Integridad y reproducibilidad: sobre con SHA256, contrato de caracteristicas, sonda de quiralidad, carga fail-closed y registro de commit de entrenamiento (`12df2a92fb1c7fe90bf5ab8d0555cd8670ccc148`, arbol limpio para el bundle).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidad multilingue: es un modelo tabular de una unica tarea.

## Casos de uso

- Valoracion de jugadores y acciones: alimentar `VAEP.rate_adjusted` con la probabilidad de exito previa a la accion para separar la calidad de la ejecucion del resultado observado.
- Analisis de scouting: comparar tasas de exito ajustadas por tipo de accion y contexto geometrico entre jugadores de distintos equipos y temporadas.
- Evaluacion tactica de decisiones: cuantificar cuanto reduce o aumenta la probabilidad de exito una accion dada respecto a la linea base de su tipo.
- Modelado de riesgo en salida corta y conduccion: identificar patrones de contexto inicial (distancia, presion geometrica, parte del cuerpo) asociados a menor probabilidad de exito.
- Investigacion academica en analitica deportiva: reproducir o contrastar el marco de Paul, Klemp y Memmert (2025) sobre sesgo de resultado con un componente calibrado y auditable.
- Auditoria de pipelines de datos SPADL: la sonda de quiralidad y el contrato de caracteristicas permiten detectar cambios incompatibles en la extraccion de caracteristicas antes de reintroducir el modelo en produccion.
- Estudio de acciones estructuralmente unilaterales: usar la tasa base aprendida por tipo para calibrar el analisis de eventos como despejes o malos controles.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| AUC (out-of-fold, GroupKFold por partido) | 0,894 | - |
| Brier (out-of-fold) | 0,084 | tasa base 0,835 |
| Partidos de entrenamiento | 3.961 | statsbomb-open |
| Filas on-ball | 7.964.268 | statsbomb-open |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de AUC y Brier out-of-fold. Los datos de fiabilidad y calibracion por tipo de accion y la calibracion global ("calibration-in-the-large") se referencian en `metrics.json`, pero sus valores no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al ser un booster XGBoost en JSON, la huella en memoria depende del numero de arboles, no publicado. En la practica, este tipo de modelo suele caber en memoria de CPU y carece de sentido hablar de VRAM.
- GPU: no requiere GPU. Puede ejecutarse en CPU; XGBoost admite aceleracion por GPU de forma opcional, aunque el bundle de servicio usa NumPy puro para la isotonica.
- GPU de consumo: irrelevante; cabe en cualquier maquina con memoria suficiente para el booster JSON y el tensor de caracteristicas.
- Opciones de despliegue: carga mediante `silly_kicks.xsuccess.XSuccessModel.bundled()` dentro del paquete `silly_kicks`; no se documentan servidores de inferencia especificos (vLLM, llama.cpp, Ollama, TGI no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion proporcionada. Como referencias conceptuales de la misma categoria (modelos de exito de accion en futbol con datos SPADL), la model card cita el marco de Paul, Klemp y Memmert (2025), pero no aporta resultados numericos de dichos modelos para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xSuccess (`default`, TF-61) | no disponible | no aplica | AUC 0,894; Brier 0,084 | no disponible | https://huggingface.co/silly-kicks/xsuccess-v1 |
| Paul/Klemp/Memmert 2025 (referencia metodologica) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos de datos: el corpus proviene de statsbomb-open, con cobertura desigual por competicion y temporada; los tipos de accion con pocas observaciones pueden tener calibracion menos fiable, aunque la model card remite a `metrics.json` para el detalle por tipo.
- Riesgo de alucinacion: no aplica en sentido generativo; sin embargo, las caracteristicas con valores no finitos producen NaN deliberadamente, de modo que el consumidor debe gestionar esos casos y no sustituirlos por valores arbitrarios.
- Restriccion critica de uso: el modelo debe consumirse con caracteristicas end-blind. Introducir la ubicacion final de la accion invalida su garantia de correccion y reintroduce el sesgo de resultado; la sonda de quiralidad y el test de invarianza existen para detectarlo.
- Contexto e idioma: no aplica; es un modelo tabular sin tratamiento de texto.
- Licencia: no disponible en la informacion proporcionada. Antes de uso comercial es necesario consultar el repositorio y el fichero NOTICE, que atribuye a Paul/Klemp/Memmert 2025 y a XGBoost (Chen & Guestrin 2016).
- Trazabilidad: el bundle exige carga fail-closed; no se recomienda relajar las comprobaciones de SHA256 ni el contrato de caracteristicas en produccion.
- Modelo con escasa adopcion publica en el momento de la consulta (0 descargas y 0 likes), sin pipeline declarado y sin licencia o idiomas declarados en la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/silly-kicks/xsuccess-v1
- Referencia metodologica citada: Paul, Klemp y Memmert (2025), "Beyond Outcome Bias" (sin URL en la informacion disponible)
- Referencia de XGBoost: Chen y Guestrin (2016) (sin URL en la informacion disponible)
- Datos: statsbomb-open (sin URL en la informacion disponible)
