# ueuegio/LightPFN

## Resumen

LightPFN 2 es un modelo fundacional para datos tabulares (clasificación y regresión) desarrollado por el autor independiente ueuegio (usuario de Hugging Face) y publicado junto al paquete `lightpfn` en PyPI. Se trata de un prior-data-fitted network (PFN) entrenado exclusivamente con datos sintéticos: el método `fit` codifica las filas etiquetadas de entrenamiento como contexto y `predict_proba`, `predict` y `predict_quantiles` las leen con pesos fijos, sin entrenamiento sobre los datos del usuario ni ajuste de hiperparámetros. Resuelve el problema clásico de selección de modelo y tuning en machine learning tabular, sustituyéndolo por inferencia en contexto.

El modelo emplea una arquitectura de aprendizaje en contexto tipo hub-and-spoke: las embeddings de celda pasan por etapas de columna y fila, seguidas de once bloques de in-context learning, con un hub rotatorio de hasta K filas de contexto y 32 tokens aprendidos, más un bloque de atención lineal Hedgehog que resume todas las filas. Esta disposición mantiene el coste de las interacciones de contexto lineal en el número de filas, lo que permite meter millones de filas de entrenamiento en contexto en una sola GPU.

Es relevante ahora porque compite con modelos tabulares fundacionales como TabICLv2, Kumo Tabular o LimiX-2 en los protocolos TabArena-Lite y BeyondArena-Lite, con tiempos de entrenamiento y predicción notablemente más cortos, licencia Apache 2.0 tanto en código como en pesos y soporte para CUDA, ROCm y CPU. La ficha se refiere al repositorio `ueuegio/LightPFN`, que contiene los subdirectorios `classifier/` y `regressor/`; el dato de safetensors del repo (4.603.088 parámetros) no coincide con las cifras de la model card para cada submodelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de aprendizaje en contexto con bloques hub-and-spoke (softmax con hub rotatorio) y un bloque de atención lineal Hedgehog; embeddings de celda con etapas de columna y fila |
| Parametros totales | Clasificador: 27.505.320; regresor: 27.702.159 (dato de safetensors del repo: 4.603.088) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 60.000 filas de entrenamiento en preentrenamiento; en inferencia, presupuesto de contexto de 200.000 a 500.000 filas por estimador en GPU (20.000 en clasificador y 50.000 en regresor sobre CPU); `max_context=None` usa todas las filas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo para datos tabulares, no textual) |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LightPFN 2 es un prior-data-fitted network (PFN) para tablas. Las embeddings de celda atraviesan etapas de columna y de fila y después once bloques de in-context learning. En cada uno de los diez bloques softmax, un hub rotatorio de hasta K filas de contexto y 32 tokens aprendidos atiende a todo el contexto, mientras que el resto de filas de contexto y las filas de test atienden solo al hub; un ordenamiento de baja discrepancia mantiene cada clase (o cuantil objetivo) cerca de su proporción en cada ventana del hub. Un bloque de atención lineal Hedgehog en medio de la pila resume todas las filas, y un decodificador de recuperación lee las filas de contexto para cada fila de test.

El entrenamiento usa únicamente priors sintéticos: el clasificador se entrena con priors de clasificación sintéticos sobre tablas de hasta 60.000 filas y se afina sobre hasta 500 características; el regresor hace lo propio con priors de regresión sintéticos. La model card declara explícitamente que no se usaron datasets reales, destilación ni pesos u outputs de otros modelos tabulares fundacionales. El clasificador soporta de 2 a 10 clases de forma nativa (con descomposición binaria por defecto) y más mediante jerarquías de clases; el regresor produce media predictiva y 999 cuantiles (niveles 0,001 a 0,999). Los valores por defecto de inferencia son `n_estimators=8`, `max_context="auto"` y `max_features=500`.

## Capacidades

- Clasificación tabular con 2 a 10 clases nativas y más clases mediante jerarquías de clases.
- Regresión tabular con media predictiva y 999 cuantiles (niveles 0,001 a 0,999).
- Aprendizaje en contexto: no requiere entrenamiento sobre los datos del usuario ni tuning de hiperparámetros.
- Entrada de NumPy arrays o pandas DataFrames con valores numéricos, categóricos, de cadena, booleanos y valores faltantes.
- Escalado a tablas grandes: millones de filas de entrenamiento en contexto en una sola GPU gracias al coste lineal de las interacciones de contexto.
- Ejecución en CUDA, ROCm y CPU.
- Integración con scikit-learn mediante las clases `LightPFNClassifier` y `LightPFNRegressor` del paquete `lightpfn`.
- Capacidad de tool calling, agentes, visión, audio o modo thinking: no disponible (no aplica a este modelo).

## Casos de uso

- Modelado tabular rápido en producción: `LightPFNClassifier().fit(X_train, y).predict_proba(X_test)` sustituye pipelines de selección de modelo y tuning por una única llamada de inferencia, adecuado cuando hay que desplegar un clasificador sin ciclo de experimentación.
- Predicción con incertidumbre en regresión: `predict_quantiles` con 999 niveles permite construir intervalos de predicción calibrados para scoring de riesgo, previsión de demanda o estimación de precios.
- Tablas de gran volumen en una sola GPU: con `max_context="auto"` se pueden meter de 200.000 a 500.000 filas por estimador; en el caso sintético de 10M de filas por 500 características, el modelo hizo fit y predijo 20.000 filas de test en 13 minutos en una RTX PRO 6000.
- Datos con valores faltantes y tipos mixtos: al aceptar numéricos, categóricos, cadenas, booleanos y nulos directamente, evita el preprocesado manual intensivo en pipelines con datos sucios.
- Clasificación multiclase con jerarquías: útil en problemas con muchas categorías (por ejemplo, taxonomías de producto) mediante la descomposición por jerarquías de clases.
- Prototipado e investigación en AutoML: al no requerir entrenamiento, sirve como baseline fuerte y reproducible en experimentos comparativos de modelos tabulares.
- Despliegue en entornos sin GPU: la ejecución en CPU con presupuestos de contexto reducidos (20.000 filas en clasificador, 50.000 en regresor) permite usar el modelo en servidores sin acelerador.

## Benchmarks y rendimiento

Resultados reportados por el autor según los protocolos TabArena-Lite y BeyondArena-Lite (código oficial, valores por defecto de la release, una RTX PRO 6000), comparados con las entradas cacheadas de las leaderboards públicas; no es aún una entrada oficial en leaderboard.

| Benchmark | Resultado |
|---|---|
| TabArena-Lite, 51 datasets | 1.613 Elo (+78 / -77), 20.º de 115 configuraciones de método único, 200 puntos por encima de LightPFN 1.5 |
| TabArena-Lite, clasificación / regresión | 19.º de 113 / 30.º de 111 |
| BeyondArena-Lite, 142 tareas | 1.228 Elo (+32 / -30), 15.º de 49 configuraciones de método único; tiempo de predicción más corto de las 49 (0,22 s por 1.000 filas de test) |
| Tabla binaria sintética, 10M filas x 500 características, un estimador | Fit y predicción de 20.000 filas de test en 13 minutos en una RTX PRO 6000 (pico de memoria GPU +61 GiB) |

Comparativa en tablas binarias sintéticas de 20 características y 1.000 filas de test, un ajuste y predicción por modelo y tamaño, un estimador por modelo, todas las filas y columnas en contexto, misma GPU:

| Modelo | 1.048.576 filas: fit y predict | Tamaño máximo probado completado |
|---|---:|---:|
| LightPFN 2 | 3,7 s | 20M filas (10M en 25 s) |
| FirePFN | 41 s | 50M filas (10M en 4,7 min) |
| TabICLv2 | 93 s | 2,1M filas |
| Kumo Tabular S | 109 s | 1M filas |
| Kumo Tabular | 365 s | 1M filas |
| Causilo 1.5 | 414 s | 1M filas (out of memory a 2,1M) |
| LimiX-2 | más de 20 min | 524k |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el caso de 10M de filas x 500 características con un estimador registró un incremento de pico de 61 GiB en una RTX PRO 6000.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluación del autor); soporte declarado para CUDA y ROCm.
- Cabe en GPU de consumo: no disponible; el modelo también ejecuta en CPU con presupuestos de contexto reducidos.
- Opciones de despliegue: paquete `lightpfn` (pip), con clases compatibles con scikit-learn; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,22 s por 1.000 filas de test en BeyondArena-Lite (el más corto de las 49 configuraciones); 3,7 s para fit y predicción de 1.048.576 filas en el caso sintético.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (sintético 1M filas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightPFN 2 | 27,5M (clasificador) / 27,7M (regresor) | Hasta 60.000 filas en preentrenamiento; 200k-500k filas por estimador en GPU | 3,7 s | Apache 2.0 | Hugging Face + PyPI |
| FirePFN | no disponible | no disponible | 41 s | no disponible | no disponible |
| TabICLv2 | no disponible | no disponible | 93 s | no disponible | no disponible |
| Kumo Tabular | no disponible | no disponible | 365 s | no disponible | no disponible |
| Causilo 1.5 | no disponible | no disponible | 414 s | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de TabArena-Lite y BeyondArena-Lite son ejecuciones propias del autor contra entradas cacheadas de leaderboards públicas; no constituyen una entrada oficial y el hardware difiere entre entradas comparadas.
- El preentrenamiento usa solo datos sintéticos; el comportamiento en distribuciones reales muy alejadas de los priors sintéticos no está caracterizado en la información disponible.
- El clasificador está limitado a 2-10 clases de forma nativa; más clases requieren jerarquías de clases, con la complejidad añadida que ello implica.
- El coste de memoria crece con el número de filas en contexto: el caso de 10M de filas x 500 características consumió 61 GiB de VRAM adicionales, lo que excede GPUs de consumo.
- En CPU, el contexto se reduce a 20.000 filas (clasificador) y 50.000 (regresor), lo que limita el uso en tablas grandes sin GPU.
- No hay información sobre sesgos, tasas de alucinación ni evaluación multilingüe (no aplica a datos tabulares, pero no se documenta).
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor.
- Existe una discrepancia entre el recuento de parámetros de safetensors del repo (4.603.088) y las cifras de la model card por submodelo; conviene verificarla antes de dimensionar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ueuegio/LightPFN
- Código en GitHub: https://github.com/GioOtto/LightPFN
- Paquete en PyPI: https://pypi.org/project/LightPFN/
- Paper LightPFN 2 (PDF): https://huggingface.co/ueuegio/LightPFN/blob/main/LightPFN2_paper.pdf
- Licencia: https://github.com/GioOtto/LightPFN/blob/main/LICENSE
