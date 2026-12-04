# ricardofitas/vibefer2-runtime-predictors

## Resumen

Vibefer2 mixed-radix runtime predictors es un par de modelos de regresion tabular publicados por ricardofitas en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje: son dos estimadores de scikit-learn (un regresor Extra Trees y un perceptron multicapa) que predicen el tiempo relativo de GPU de configuraciones de busqueda de numeros de Fermat generalizados (GFN-17) con descomposicion mixed-radix. Un valor predicho de 1,10 indica que una configuracion se estima un 10 % mas lenta que la referencia de 32x32x64, 128 hilos y 8 columnas sobre la misma entrada y dispositivo.

El paquete resuelve un problema de autotuning: en lugar de medir cada combinacion de parametros (radix, hilos, tile, columnas) en la GPU, los modelos predicen el coste relativo y permiten ordenar candidatos antes de lanzar la ejecucion real. Los estimadores se distribuyen en `models.joblib` bajo las claves `extra_trees` y `neural_network`, e incluyen la estandarizacion de entradas en el caso de la red neuronal.

La relevancia es acotada y muy especifica: el modelo esta entrenado exclusivamente para dos dispositivos (RTX 4060 y RTX 4060 Ti) y para el kernel concreto del piloto GFN-17 de Vibefer2. Se apoya en un dataset companero (`ricardofitas/vibefer2-gfn17-benchmark`) y en un articulo con DOI en Zenodo. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor Extra Trees y perceptron multicapa (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresion tabular) |
| Tipos de cuantizacion | no disponible (serializacion joblib) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (`models.joblib`) |

## Arquitectura y entrenamiento

El paquete contiene dos estimadores clasicos de scikit-learn aplicados a regresion tabular. Las entradas describen el dispositivo (RTX 4060 o RTX 4060 Ti), la descomposicion en radices, los ajustes de hilos y tile, los recuentos de operaciones derivados y el estado de entrada base junto con tres estadisticos. El orden exacto de las caracteristicas lo define el preprocesado de `learn_vibefer.py`. El perceptron multicapa incorpora estandarizacion de entrada dentro del propio pipeline serializado.

Ambos modelos se ajustaron sobre 1.270 registros de tiempos agrupados. La evaluacion conjunta en held-out comprende 240 registros agrupados, repartidos en tres bases reales y seis topologias reservadas para test sobre los mismos dos modelos de GPU. Los errores absolutos porcentuales medios archivados son 4,21 % para Extra Trees y 6,84 % para la red neuronal. En un barrido de confirmacion independiente, el mejor de cinco candidatos nuevos propuestos por los modelos resulto un 2,04 % mas lento que la referencia historica en la RTX 4060 y un 1,13 % mas lento en la RTX 4060 Ti, con la mediana del tiempo relativo de GPU sobre seis bases reales. No se documenta RLHF, DPO ni tecnicas de decodificacion, por tratarse de un problema de regresion y no de generacion de texto.

## Capacidades

- Prediccion del tiempo relativo de GPU de configuraciones mixed-radix para GFN-17 en RTX 4060 y RTX 4060 Ti.
- Ranking de candidatos de configuracion (radix, hilos, tile, columnas) por coste estimado.
- Regresion tabular sobre caracteristicas derivadas del dispositivo, la descomposicion y el estado de entrada.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: dos estimadores alternativos (Extra Trees con menor error archivado, red neuronal como segunda opcion) y script de evaluacion reproducible `evaluate.py`.

## Casos de uso

- Autotuning previo a la ejecucion en GPU: dado un conjunto de configuraciones candidatas, el modelo predice el tiempo relativo y permite descartar las mas costosas antes de medirlas en hardware real, reduciendo el numero de barridos.
- Seleccion de parametros de kernel en el piloto GFN-17: elegir radix, hilos y tile para una base concreta sobre RTX 4060 o RTX 4060 Ti usando el ranking del estimador.
- Reproduccion de experimentos: el script `evaluate.py` junto con el dataset companero permite reconstruir las caracteristicas held-out y comparar el error de prediccion con `fit.json`.
- Planificacion de presupuesto de computo: estimar de antemano cuanto tiempo relativo consume cada configuracion y asignar recursos en consecuencia.
- Comparacion de dispositivos: las caracteristicas incluyen el modelo de GPU, de modo que se puede contrastar el coste esperado de una misma configuracion entre RTX 4060 y RTX 4060 Ti.
- Base para transferencia a otros kernels o arquitecturas: sirve como punto de partida metodologico, aunque el autor advierte que el rendimiento en otra arquitectura u otros kernels requiere mediciones separadas.
- Integracion en pipelines de busqueda automatizada: el modelo puede actuar como filtro de bajo coste en un bucle de optimizacion que solo ejecute en GPU los candidatos mejor clasificados.

## Benchmarks y rendimiento

| Metrica | Extra Trees | Red neuronal |
|---|---|---|
| MAPE en held-out agrupado (240 registros) | 4,21 % | 6,84 % |
| Desviacion del mejor candidato en barrido de confirmacion, RTX 4060 | no disponible por estimador | no disponible por estimador |
| Desviacion del mejor candidato en barrido de confirmacion, RTX 4060 Ti | no disponible por estimador | no disponible por estimador |

El barrido de confirmacion conjunto reporta que el mejor de cinco candidatos propuestos tardo un 2,04 % mas que la referencia en RTX 4060 y un 1,13 % mas en RTX 4060 Ti (mediana sobre seis bases reales). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; son modelos tabulares de scikit-learn y no requieren GPU para predecir.
- GPU recomendadas: no aplica para la inferencia; el entrenamiento y la generacion de datos se realizaron sobre RTX 4060 y RTX 4060 Ti.
- Cabe en cualquier GPU consumer y tambien en CPU; el coste de inferencia de Extra Trees y de un MLP pequeno es despreciable frente a la ejecucion del kernel.
- Opciones de despliegue: Python 3.12 con `requirements.txt`, carga de `models.joblib` mediante joblib y scikit-learn; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del estimador se espera latencia de microsegundos a milisegundos por prediccion, sin datos publicados que lo cuantifiquen.

## Comparativa con modelos similares

| Modelo | Tipo | Ambito | Error reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vibefer2 runtime predictors (Extra Trees) | Regresion tabular | GFN-17 mixed-radix en RTX 4060 / 4060 Ti | MAPE 4,21 % | Apache 2.0 | Hugging Face |
| Vibefer2 runtime predictors (MLP) | Regresion tabular | GFN-17 mixed-radix en RTX 4060 / 4060 Ti | MAPE 6,84 % | Apache 2.0 | Hugging Face |
| Alternativas genericas de autotuning (p. ej. optimizadores bayesianos) | Busqueda de hiperparametros | Generico | no disponible | variable | variable |

No se dispone de informacion sobre modelos comparables especificos para prediccion de tiempos de kernels GFN-17; la comparativa con alternativas genericas de autotuning queda como no disponible en cuanto a cifras.

## Limitaciones y advertencias

- Ambito muy restringido: entrenado solo para RTX 4060 y RTX 4060 Ti y para el kernel del piloto GFN-17; el autor advierte que el rendimiento en otra arquitectura, otros kernels o ejecuciones completas de generacion de pruebas requiere mediciones separadas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-step; cualquier uso en ese sentido es inadecuado.
- Riesgo de extrapolacion: las predicciones fuera del espacio de configuraciones y dispositivos cubiertos por los 1.270 registros de entrenamiento no estan validadas.
- Error no nulo: incluso en held-out el MAPE es del 4,21 % (Extra Trees) y del 6,84 % (MLP), por lo que el ranking puede invertirse en configuraciones con diferencias de coste pequenas.
- Los resultados de confirmacion (2,04 % y 1,13 % de desviacion) corresponden a la mediana sobre seis bases reales y a un unico barrido; no constituyen una garantia general.
- Licencia Apache 2.0 para los modelos, scripts e informes; los terminos de las mediciones de entrenamiento se rigen por el dataset companero, que debe consultarse por separado.
- Sin descargas ni likes registrados y con fecha de creacion en diciembre de 2026; no hay evidencia de uso independiente ni validacion por terceros en la informacion disponible.
- No se documentan sesgos en el sentido habitual de modelos de lenguaje, pero si un sesgo de dominio claro hacia el hardware y el kernel medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ricardofitas/vibefer2-runtime-predictors
- Dataset companero: https://huggingface.co/datasets/ricardofitas/vibefer2-gfn17-benchmark
- Articulo (DOI): https://doi.org/10.5281/zenodo.24758567
- Repositorio GitHub: https://github.com/ricardofitas/vibefer2
