# SafeVixAI/road-risk-scorer-onnx

## Resumen

SafeVixAI Road Risk Scorer (ONNX) es un clasificador tabular binario empaquetado en formato ONNX que estima la probabilidad de que un tramo de carretera presente condiciones de alto riesgo. Lo desarrolla SafeVixAI y se distribuye con licencia MIT. El modelo resuelve un problema acotado: dada una tupla de cinco variables (tipo de via, hora, presencia de lluvia, limite de velocidad y numero de accidentes previos), devuelve una etiqueta `0`/`1` y una probabilidad asociada. Su interes practico no esta en la capacidad predictiva sino en el formato: 22.021 bytes de pesos que permiten inferencia en navegador con `onnxruntime-web` o en Python con `onnxruntime`, sin servidor.

Tecnicamente no es un modelo de lenguaje ni una red neuronal profunda: es un `GradientBoostingClassifier` de scikit-learn con 50 estimadores y profundidad maxima 4, exportado con `skl2onnx`. El espacio de entrada esta fijado a un tensor `float32` de forma `[N, 5]`, lo que lo convierte en una pieza de infraestructura para puntuacion de riesgo en el borde (edge) mas que en un modelo generalista.

Es relevante ahora por su encaje en arquitecturas de seguridad vial de bajo coste: al ser un artefacto de 21,5 KiB puede embeberse en aplicaciones moviles, paneles embebidos o demos web interactivas sin dependencia de backend. Conviene subrayar, no obstante, que el autor declara que el objetivo de entrenamiento fue sintetizado por reglas, no calibrado con telemetria real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (`sklearn.ensemble.GradientBoostingClassifier`) |
| Parametros totales | no disponible (50 estimadores, `max_depth=4`; no se publica recuento de nodos ni hojas) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 5 caracteristicas) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye ya en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`risk_model.onnx`), exportado con `skl2onnx` |

Detalles adicionales del contrato de entrada/salida:

| Elemento | Especificacion |
|---|---|
| Entrada | `features`, `float32`, forma `[N, 5]` |
| Salida 1 | `output_label`, `int64`, valores `0` o `1` |
| Salida 2 | `output_probability`, secuencia de mapas `int64 -> float32` |
| Tamano del artefacto | 22.021 bytes (~21,5 KiB) |
| Exportador | `skl2onnx`, `FloatTensorType([None, 5])` |

Orden y codificacion de las cinco caracteristicas:

| Indice | Caracteristica | Valores validos |
|---:|---|---|
| 0 | `road_type` | `0` National Highway (NH), `1` State Highway (SH), `2` Major District Road (MDR), `3` Village Road (VR) |
| 1 | `hour` | Entero `0..23` |
| 2 | `is_rain` | `0` seco / despejado, `1` lloviendo |
| 3 | `speed_limit` | Limite en km/h: `40`, `60`, `80`, `100` |
| 4 | `prev_accidents` | Numero historico de accidentes del tramo (`>= 0`) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de boosting sobre arboles de decision, no un transformer ni un modelo secuencial. La configuracion declarada es `n_estimators=50` y `max_depth=4`, lo que produce un predictor de baja capacidad y alta interpretabilidad estructural, adecuado para tablas pequenas y despliegue en dispositivos con recursos minimos. La exportacion a ONNX fija la firma de entrada a cinco variables numericas, sin soporte para texto, imagenes ni secuencias de longitud variable.

El entrenamiento se realizo sobre 5.000 registros sinteticos de sensores de carretera, generados para modelar heuristicas de riesgo nocturno (franja 22:00-04:00), clima humedo y vias de categoria National/State Highway. El notebook de generacion (`Risk_Model_ONNX_Training`) reside en el hub de datasets del autor. No se documenta validacion cruzada, division train/test, metricas de ajuste ni proceso de calibracion probabilistico. La etiqueta objetivo `high_risk` fue sintetizada por reglas, no derivada de siniestralidad observada, lo que limita la interpretacion de las probabilidades de salida como frecuencias calibradas.

## Capacidades

- Clasificacion binaria tabular: predice `high_risk` (`0`/`1`) a partir de cinco caracteristicas numericas codificadas.
- Puntuacion probabilistica: devuelve la probabilidad asociada a cada clase mediante `output_probability`.
- Inferencia en el borde: ejecutable en navegador con `onnxruntime-web` y en Python con `onnxruntime`, sin llamada a servidor.
- Integracion en pipelines de datos: compatible con cualquier runtime ONNX estandar.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de capacidades multilingues: no procesa lenguaje natural.
- No incorpora vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Senalizacion dinamica en paneles de carretera: el modelo puntua cada tramo con los cinco campos disponibles (tipo de via, hora, lluvia, limite, accidentes previos) y activa avisos cuando la probabilidad supera un umbral; su tamano de 21,5 KiB permite ejecutarlo en el controlador del panel sin backend.
- Aplicacion movil de conduccion asistida: integracion del `.onnx` en la app para calcular riesgo local en cada actualizacion de posicion, con latencia de microsegundos y sin coste de red.
- Demo web interactiva de seguridad vial: el espacio publicado por el autor usa `onnxruntime-web` para mostrar en tiempo real como varian las probabilidades al modificar los controles de entrada.
- Priorizacion de inspecciones de tramos: uso por parte de equipos de conservacion para ordenar candidatos a revision a partir de un inventario tabular de vias, combinando la salida del modelo con el listado verificado de puntos negros (`blackspot_seed.csv`).
- Filtro previo en pipelines de analitica: capa de triaje que descarta tramos de bajo riesgo antes de aplicar modelos o revisiones manuales mas costosas.
- Prototipado y docencia: ejemplo reproducible de exportacion `skl2onnx` y despliegue multiplataforma para ensenar el ciclo completo de un clasificador tabular en produccion.
- Simulacion de escenarios what-if: evaluacion del efecto de cambios en el limite de velocidad o en el historial de accidentes sobre la probabilidad estimada, util en estudios preliminares de reordenacion viaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, precision, recall, F1, AUC-ROC ni matrices de confusion, ni comparaciones con clasificadores alternativos sobre el mismo conjunto de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El artefacto ocupa 22.021 bytes y el consumo de memoria en tiempo de ejecucion es del orden de kilobytes.
- GPU recomendadas: no requiere GPU. Cualquier CPU x86-64 o ARM moderna es suficiente; opcionalmente puede ejecutarse en GPU via `onnxruntime-gpu` sin beneficio practico para este tamano.
- Cabe en cualquier GPU de consumo y en practicamente cualquier SoC, incluidos dispositivos moviles y microcontroladores con soporte ONNX.
- Opciones de despliegue: `onnxruntime` (Python, C++, C#, Java), `onnxruntime-web` (navegador), `onnxruntime-mobile`, y conversion adicional a TensorFlow Lite u otros formatos si el pipeline lo requiere.
- Latencia y throughput: no se publican mediciones. Por la naturaleza del modelo (50 arboles de profundidad 4) se espera latencia sub-milisegundo por muestra en CPU, aunque esta cifra no esta documentada por el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, un `GradientBoostingClassifier` de scikit-learn sin exportar ofrece la misma capacidad predictiva pero requiere el stack de Python y no es portable a navegador; la ventaja diferencial de este artefacto es exclusivamente el formato ONNX y su tamano reducido.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeVixAI Road Risk Scorer (ONNX) | 50 arboles, `max_depth=4` | no aplica (5 features) | no disponible | MIT | ONNX en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El objetivo `high_risk` fue sintetizado por reglas heuristicas, no calibrado con telemetria de trafico real; las probabilidades de salida no deben interpretarse como frecuencias empiricas de siniestralidad.
- El autor advierte explicitamente que las salidas deben usarse como indicadores heuristicos junto a conjuntos verificados de puntos negros, nunca como unica base para decisiones de dispatch criticas para la seguridad.
- El espacio de entrada esta cerrado a cinco caracteristicas y a valores codificados concretos (cuatro tipos de via, cuatro limites de velocidad); entradas fuera de ese dominio no estan cubiertas por el entrenamiento.
- Los 5.000 registros sinteticos limitan la generalizacion a geografias, condiciones meteorologicas y tipologias viarias no representadas en la generacion.
- No se documentan sesgos demograficos ni geograficos, pero la codificacion de tipos de via (NH, SH, MDR, VR) responde a la nomenclatura vial india, lo que puede no trasladarse a otros paises.
- No se publican metricas de validacion, curvas de calibracion ni analisis de errores; la calidad predictiva no es verificable a partir de la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no impone restricciones adicionales, pero tampoco ofrece garantias.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- No apto para decisiones de seguridad critica sin validacion independiente sobre datos reales de siniestralidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafeVixAI/road-risk-scorer-onnx
- Repositorio de la aplicacion: https://github.com/SafeVixAI/SafeVixAI
- Dataset Hub: https://huggingface.co/datasets/SafeVixAI/SafeVixAI-Dataset-Hub
- Demo interactiva: https://huggingface.co/spaces/SafeVixAI/safevixai-road-safety-demo
