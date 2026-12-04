# roboco-io/static-pdn-ir-drop-prediction

## Resumen

Static PDN maximum IR drop prediction es un modelo de regresion de roboco-io que estima la caida maxima de tension estatica (IR drop) en mV de una red de distribucion de potencia (PDN) de un chip. El modelo parte de una resolucion numerica sobre una rejilla resistiva de 30 por 30 y aplica una correccion residual ajustada, en lugar de resolver directamente un sistema nodal de mayor tamano. El objetivo es acelerar una parte del flujo de verificacion de integridad de senal y potencia en diseno de circuitos integrados.

No es un modelo de lenguaje: no tiene parametros neuronales en el sentido habitual, ni contexto, ni capacidades generativas. Se distribuye como un conjunto de pesos en JSON (`model.json`) que se cargan junto a un modulo Python (`model.py`) y dependen de NumPy y SciPy. Fue entrenado desde cero, sin pesos preentrenados, sobre datos sinteticos generados por analisis nodal disperso en una rejilla de 120 por 120.

Su relevancia es acotada y muy especifica: demuestra un enfoque hibrido (solver reducido mas correccion aprendida) para una tarea de ingenieria concreta, con una evaluacion publicada sobre un conjunto sintetico de 60 casos. No hay evidencia de uso en produccion ni de validacion sobre layouts reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de correccion residual sobre solver de rejilla resistiva reducida (30 x 30); no es un transformer |
| Parametros totales | no disponible (pesos almacenados en `model.json`, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (pesos en JSON de coma flotante, sin variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`model.json`), cargado con Python, NumPy y SciPy |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de su funcion: el modelo recibe una descripcion de caso (layout de baja conductividad codificado como cadena, coordenadas del centro, anchura, fraccion uniforme y corriente total) y devuelve la prediccion de IR drop maximo en mV. El procedimiento consiste en resolver una rejilla resistiva de 30 por 30 y corregir el resultado con un residuo ajustado. No se especifica el tipo de regresor ni el numero de caracteristicas ni de pesos.

El entrenamiento se realizo desde cero, sin pesos preentrenados, sobre datos sinteticos de pares layout y carga generados mediante analisis nodal disperso sobre una rejilla de 120 por 120, publicados en el repositorio `roboco-io/silicon-model-factory` bajo licencia Apache-2.0. No se indica el numero de muestras, la composicion del dataset, ni si hubo tecnicas de regularizacion o validacion cruzada. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de IR drop maximo estatico en mV para una configuracion de PDN dada.
- Entrada basada en casos estructurados: layout de baja conductividad, posicion del centro de carga, anchura, fraccion uniforme y corriente total en amperios.
- Procesamiento por lotes: la funcion `predict` acepta una lista de casos y devuelve una lista de predicciones.
- Ejecucion local ligera: solo requiere NumPy y SciPy, sin GPU ni runtime de inferencia neuronal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni generacion de texto.
- No dispone de modo de razonamiento (thinking) ni de vision ni audio.

## Casos de uso

- Exploracion temprana de PDN en diseno de chips: estimar rapidamente la caida maxima de tension para variantes de layout antes de lanzar un analisis nodal completo, usando la salida del modelo como filtro previo.
- Barrido de parametros de carga: evaluar como varia el IR drop maximo al modificar la corriente total o la posicion del centro de carga, aprovechando el procesamiento por lotes de `predict`.
- Priorizacion de casos en verificacion: ordenar un conjunto de configuraciones candidatas por IR drop estimado para centrar el solver completo en las mas criticas.
- Prototipado de metodologias surrogate en EDA: servir como referencia reproducible de un enfoque solver reducido mas correccion aprendida para equipos que investigan aceleracion de analisis de potencia.
- Docencia e investigacion en integridad de potencia: usar el modelo y sus datos sinteticos para ilustrar el flujo de analisis nodal disperso y la correccion residual sobre una rejilla reducida.
- Integracion en scripts de CI para disenos sinteticos: ejecutar comprobaciones rapidas de IR drop en pipelines que trabajan con layouts generados, dado que solo depende de NumPy y SciPy.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| synthetic-pdn-layout-heldout-v1 (60 casos, 20 familias de layout) | MAE media por familia | 2,037483 mV |
| reduced-grid-20-v1 (baseline) | MAE media por familia | 5,170083 mV |

La evaluacion se realizo el 2026-12-04. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con NumPy y SciPy.
- GPU recomendadas: ninguna; no requiere aceleracion grafica.
- Cabe en cualquier maquina consumer: el coste depende del tamano de `model.json` y de la resolucion de la rejilla de 30 por 30, no de memoria de GPU.
- Opciones de despliegue: ejecucion directa en Python desde el directorio del modelo, importando `predict` desde `model.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| static-pdn-ir-drop-prediction (roboco-io) | Surrogate de IR drop estatico | Rejilla reducida 30 x 30 mas correccion residual | Apache-2.0 | Hugging Face |
| reduced-grid-20-v1 | Baseline de referencia | Rejilla reducida 20 x 20 sin correccion | no disponible | Citado como baseline en la model card |
| Solver nodal completo (120 x 120) | Referencia numerica | Analisis nodal disperso | no aplica | Generador de datos del autor |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La evaluacion cubre exclusivamente rejillas resistivas sinteticas de una sola capa, con tomas de alimentacion fijas y perfiles de carga gaussianos.
- La precision sobre layouts reales, otras configuraciones de alimentacion y caida de tension transitoria no se ha medido.
- Solo predice IR drop estatico maximo; no modela efectos dinamicos ni transitorios.
- El modelo esta entrenado desde cero sobre datos sinteticos, por lo que puede no generalizar fuera de la distribucion de generacion.
- No hay informacion sobre sesgos, calibracion ni intervalos de confianza de las predicciones.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de validacion sobre silicio real desaconseja su uso como unica fuente en decisiones de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion externa.

## Enlaces

- Hugging Face: https://huggingface.co/roboco-io/static-pdn-ir-drop-prediction
- Repositorio de datos sinteticos y tarea: https://github.com/roboco-io/silicon-model-factory/blob/main/tasks/static-pdn-ir-drop-prediction/count_samples.py
