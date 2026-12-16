# Synthefy/Nori-1-5

## Resumen

Nori 1.5 es un modelo fundacional para regresion tabular desarrollado por Synthefy, disenado para resolver tareas de regresion mediante aprendizaje en contexto (in-context learning, ICL). A partir de un conjunto de filas etiquetadas que actuan como contexto, el modelo predice sobre nuevas filas en una unica pasada hacia adelante, sin necesidad de entrenamiento especifico por tarea ni fine-tuning.

La version actual del checkpoint es la variante Model v3 de ~62,6 millones de parametros (62.575.969), entrenada integramente con datos sinteticos. Emplea una arquitectura de dos fases: un codificador de celdas de 6 capas y un codificador de filas de 16 capas, con atencion entre filas mediada por 512 puntos inductores aprendidos y una compuerta de escala de consulta aprendida.

Es relevante porque ofrece un enfoque unificado para regresion tabular sin entrenamiento por tarea, con resultados competitivos frente a modelos de mayor tamano de la misma familia (Nori-30M y Nori-100M) y un coste computacional notablemente menor: 76 segundos para ajustar y predecir sobre las suites TabArena y TALENT completas en una H100, frente a 269 s de Nori-6M y 725 s de Nori-30M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos fases (codificador de celdas + codificador de filas), Model v3 |
| Parametros totales | ~62,6 M (62.575.969) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 50.000 filas de contexto en evaluacion; atencion densa O(N²) limita el contexto practico |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `nori.pt` (PyTorch), libreria `synthefy-nori>=0.26.0` |

## Arquitectura y entrenamiento

Nori 1.5 es un transformer de dos fases. Un codificador de celdas de 6 capas (embedding de 128, 4 cabezas) lee las caracteristicas en grupos de tres, con envoltura sobre la ultima columna. La atencion entre filas pasa por 512 puntos inductores aprendidos en lugar de atender a cada fila de contexto, y la atencion entre caracteristicas de una fila mantiene un conjunto de latentes persistentes. A continuacion, un codificador de filas de 16 capas (8 cabezas) procesa cuatro tokens objetivo por fila. Cada fila incorpora una compuerta de escala de consulta aprendida: las consultas de atencion se escalan por log(tamano de contexto) × (1 + tanh(MLP(query))), de modo que el modelo aprende con que nitidez atender.

El entrenamiento se realizo integramente sobre datos sinteticos, sin usar datos de benchmarks. El checkpoint corresponde a la ejecucion de entrenamiento v11.8.4, tier 3, paso de optimizador 299.000, con pesos EMA lentos (0.9999). La configuracion de inferencia `model_v4_inference.json` esta almacenada dentro de `nori.pt` y define un ensamblado de preprocesamiento fijo de 4 miembros (las variantes de 6M/30M/100M usan 8).

## Capacidades

- Regresion tabular mediante aprendizaje en contexto: predice en una sola pasada hacia adelante sin entrenamiento por tarea.
- Aprendizaje en contexto con hasta 50.000 filas de contexto en evaluacion.
- Sin fine-tuning: el metodo `fit` solo almacena las filas etiquetadas como contexto.
- Ejecucion en GPU cuando hay una disponible, con respaldo automatico a CPU.
- Interfaz tipo scikit-learn (`NoriRegressor`) y helper de una sola llamada (`predict`).
- Soporte de configuracion de inferencia personalizable mediante `inference_config=`.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades linguisticas: es un modelo especifico de regresion tabular.

## Casos de uso

- Prediccion de precios o demanda en tablas de tamano pequeno a medio: el modelo usa las filas historicas etiquetadas como contexto y predice sobre nuevas filas en una sola pasada, sin reentrenar por producto o region.
- Prototipado rapido de modelos de regresion: con `predict(X_train, y_train, X_test, task="regression", model="nori-1-5")` se obtiene una linea base sin pipeline de entrenamiento ni seleccion de hiperparametros.
- Evaluacion de datos sinteticos: al estar entrenado integramente con datos sinteticos, sirve como referencia para medir la fidelidad de generadores de datos tabulares frente a tareas reales de regresion.
- Regresion en entornos con restricciones de entrenamiento: al no requerir fine-tuning, es adecuado cuando no se pueden ejecutar ciclos de entrenamiento por tarea pero si se dispone de un conjunto etiquetado como contexto.
- Analisis exploratorio de tablas de OpenML/TabArena/TALENT: el modelo esta evaluado sobre 95 tareas publicas de regresion de estas tres suites, lo que facilita comparar resultados con lineas base conocidas.
- Despliegue en infraestructura modesta: con ~62,6 M de parametros y respaldo a CPU, puede ejecutarse en entornos sin GPU dedicada para inferencia por lotes de tablas pequenas.
- Integracion en pipelines de ciencia de datos con scikit-learn: la API `NoriRegressor` imita el flujo `fit`/`predict`, lo que simplifica su sustitucion en codigo existente.

## Benchmarks y rendimiento

R² medio y mediano en 95 tareas publicas de regresion de tres suites:

| Suite | Datasets | Nori-6M | Nori 1.5 (62M) | Nori-30M | Nori-100M |
|---|---:|---:|---:|---:|---:|
| TabArena | 13 | 0,8069 / 0,8772 | **0,8211 / 0,8939** | 0,8098 / 0,8831 | 0,8120 / 0,8901 |
| TALENT | 71 | 0,7561 / 0,8915 | 0,7500 / **0,8968** | 0,7525 / 0,8942 | 0,7539 / 0,8944 |
| OpenML | 11 | 0,6367 / 0,5719 | **0,6583** / 0,6272 | 0,6435 / 0,6217 | 0,6488 / 0,6313 |
| **Global** | **95** | 0,7493 / 0,8705 | 0,7491 / **0,8939** | 0,7477 / 0,8752 | 0,7497 / 0,8799 |

Nori 1.5 obtiene la mediana global mas alta y la media mas alta en TabArena y OpenML. Por tarea, supera a Nori-6M y Nori-30M en mas de 0,001 R² en 74 de las 95 tareas y queda por detras en 4. Sus medias en TALENT y global estan lastradas por una unica tabla, `CookbookReviews`, donde obtiene R² −1,86 (Nori-6M −0,37, Nori-30M −0,63); sin esa tabla, su media global seria 0,7769 frente a 0,7624 de Nori-30M y 0,7611 de Nori-6M.

Tiempo de ajuste y prediccion sobre TabArena y TALENT completas en una H100: 76 s para Nori 1.5, frente a 269 s de Nori-6M y 725 s de Nori-30M. Metodologia: `synthefy-nori-eval` con `--max-elements-budget 2000000` y hasta 50.000 filas de contexto, una H100 por modelo, configuracion de inferencia por defecto. TALENT excluye `topo_2_1`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~62,6 M de parametros en precision completa el peso ocupa del orden de 250 MB, mas el estado de atencion sobre el contexto (hasta 50.000 filas), que es el factor dominante.
- GPU recomendadas: el modelo se evaluo en H100; por su tamano es compatible con GPU de consumo, aunque el coste de atencion O(N²) crece con el numero de filas de contexto.
- Cabe en GPU de consumo: si, para contextos moderados; el limite practico lo marca la atencion densa sobre filas, no los pesos.
- Opciones de despliegue: libreria `synthefy-nori>=0.26.0` (PyTorch), con ejecucion en GPU y respaldo a CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 76 s para ajustar y predecir sobre TabArena y TALENT completas en una H100; no se publican cifras de latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R² mediano global | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Nori 1.5 (62M) | ~62,6 M | Hasta 50.000 filas | 0,8939 | Apache-2.0 | Hugging Face (publico) |
| Nori-6M | No disponible | No disponible | 0,8705 | Apache-2.0 | Hugging Face |
| Nori-30M | No disponible | No disponible | 0,8752 | Apache-2.0 | Hugging Face |
| Nori-100M | No disponible | No disponible | 0,8799 | Apache-2.0 | Hugging Face |

Nori 1.5 es el checkpoint de mayor mediana global de la familia y el mas rapido de los cuatro en la evaluacion sobre TabArena y TALENT (76 s frente a 269 s de Nori-6M y 725 s de Nori-30M). No se dispone de comparacion con modelos fundacionales tabulares de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La atencion densa O(N²) sobre muestras limita el tamano practico de contexto; la mayor brecha frente a las mejores lineas base aparece en tablas de N grande y contexto largo.
- Entrenado integramente con datos sinteticos, sin datos de benchmarks; el comportamiento en distribuciones muy alejadas de las sinteticas no esta caracterizado.
- Casos patologicos documentados: en `CookbookReviews` obtiene R² −1,86, muy inferior a Nori-6M (−0,37) y Nori-30M (−0,63).
- No es un modelo linguistico: no soporta generacion de texto, codigo, vision ni tool calling.
- Las versiones de `synthefy-nori` anteriores a 0.26.0 no pueden cargar este checkpoint.
- El checkpoint anterior de ~21M de parametros (v9.6.4 tier 4) sigue accesible en el historial del repositorio en el commit `67cfc16070d439990522e2a394fbb4f19273baaa`.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion habituales.
- Descarga publica sin token; solo se recomienda configurar `HF_TOKEN` si se alcanzan limites de descarga anonima.

## Enlaces

- Hugging Face: https://huggingface.co/Synthefy/Nori-1-5
- Documentacion: https://docs.synthefy.com/nori/
- Repositorio: https://github.com/Synthefy/synthefy-nori
- Checkpoint anterior (~21M): https://huggingface.co/Synthefy/Nori-1-5/tree/67cfc16070d439990522e2a394fbb4f19273baaa
