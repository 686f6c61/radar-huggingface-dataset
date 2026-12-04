# Tabloop/looped-tabiclv2-regression-stage2-40k

## Resumen

Looped TabICLv2 regressor stage 2 es un modelo de regresion tabular basado en aprendizaje en contexto (in-context learning), publicado por Tabloop como continuacion del checkpoint de stage 1 de tejasvaidhya. Se trata de una variante "looped" del regresor oficial TabICLv2: en lugar de aplicar 12 bloques transformer independientes una sola vez, el modelo mantiene 4 bloques distintos y los aplica k veces con ataduras de pesos (weight tying) e inyeccion de entrada. El resultado es un modelo de tan solo 11,4 millones de parametros frente a los 28,5 millones del regresor oficial, con un rendimiento superior en la mayoria de datasets de TabArena-Lite.

El modelo resuelve el problema de regresion tabular en contexto: dado un conjunto de filas de entrenamiento (contexto) y una fila objetivo, predice la distribucion del valor continuo mediante 999 cuantiles. No requiere ajuste fino por tarea; la inferencia es directa sobre el contexto proporcionado. Su relevancia radica en que demuestra que el apilamiento iterativo de bloques (looping) permite reducir drasticamente el numero de parametros manteniendo o mejorando la calidad predictiva, lo que abarata el despliegue en produccion.

La arquitectura combina una etapa de procesamiento por columnas y por filas (sin cambios respecto al diseno original) con una etapa de in-context learning de 4 bloques aplicados k veces. El numero de iteraciones k es un parametro libre en inferencia (por defecto 3). El modelo se distribuye con licencia BSD-3-Clause y formato de checkpoint nativo de TabICLv2, junto con un parche de runtime que adapta el paquete publico `tabicl` 2.2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con etapa ICL looped (4 bloques aplicados k veces, weight tying, input injection) |
| Parametros totales | 11,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 400-10.240 filas por tabla durante entrenamiento (79-81 % de ocupacion de contexto); limite exacto de tokens no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en fp32, atencion fp16) |
| Idiomas soportados | no aplica (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoint `.ckpt` en formato oficial TabICLv2 (`icl_num_blocks: 4`, nombres de parametros oficiales, estado del optimizador eliminado) |

## Arquitectura y entrenamiento

El modelo sigue la receta oficial de regresion de TabICLv2 con una modificacion estructural clave: la etapa de in-context learning consta de 4 bloques transformer distintos que se aplican k veces de forma iterativa con pesos compartidos (weight tying) e inyeccion de la entrada en cada iteracion. Las etapas de procesamiento por columnas y por filas se mantienen identicas al diseno original. Durante el entrenamiento, k se muestrea por cada forward pass de forma uniforme en {2, 3, 4}; en inferencia, k es un dial libre controlado por el flag `--loops` (valor por defecto 3). El entrenamiento utiliza retropropagacion truncada en el tiempo (truncated BPTT) sobre las ultimas 8 aplicaciones del bucle.

El stage 2 parte del checkpoint de stage 1 en el paso 500.000 con optimizador reiniciado y se entrena durante 40.000 pasos adicionales con 400 pasos de warmup y decaimiento coseno de 1e-4 a 1e-7. Cada paso procesa 64 tablas de entre 400 y 10.240 filas (distribucion log-uniforme), con una tabla por micro-lote y ocupacion de contexto del 79-81 %. El optimizador es Muon sobre todos los parametros, con weight decay 0,01 y recorte de gradiente 10, en precision fp32 con atencion fp16 y escalado dinamico de perdida. La funcion de perdida es pinball sobre 999 cuantiles, y el prior de datos es el grafo-SCM oficial de TabICLv2 con ambos filtros de aprendibilidad. El entrenamiento se ejecuto en 4x A100 80GB en bloques de 3 horas, con perdida final suavizada de 0,058 y sin pasos omitidos.

## Capacidades

- Regresion tabular en contexto: predice la distribucion completa de una variable objetivo continua mediante 999 cuantiles, sin necesidad de reentrenamiento por dataset.
- Aprendizaje en contexto (ICL): utiliza las filas de entrenamiento proporcionadas en el contexto para condicionar la prediccion, sin ajuste de pesos.
- Control dinamico de computo: el parametro k (`--loops`) permite intercambiar precision por coste computacional en inferencia (k=2, 3 o 4).
- Manejo de tablas de hasta 10.240 filas en contexto durante entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente tabular.
- No tiene capacidades multilingues ni de generacion de texto: no procesa lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de precios inmobiliarios: dado un conjunto de viviendas con caracteristicas y precios historicos como contexto, el modelo estima la distribucion del precio de nuevas viviendas sin reentrenar, aprovechando su capacidad de ICL sobre tablas de hasta 10.240 filas.
- Estimacion de riesgo crediticio: con un historico de solicitudes etiquetadas (impago o no) y variables socioeconomicas, el modelo predice la probabilidad de impago mediante los cuantiles de la distribucion, util para scoring en tiempo real sin pipeline de entrenamiento.
- Prevision de demanda en retail: introduciendo ventas historicas por producto y variables exogenas como contexto, el modelo genera intervalos de prediccion para la demanda futura, lo que facilita la gestion de inventario con incertidumbre cuantificada.
- Analisis de ensayos clinicos exploratorios: con datos de pacientes y variables de respuesta continua (biomarcadores, dosis), el modelo estima la distribucion de la respuesta para nuevos pacientes sin ajuste especifico, agilizando estudios piloto.
- Mantenimiento predictivo industrial: usando lecturas de sensores y tiempos hasta fallo como contexto, el modelo predice la vida util restante de componentes, con cuantiles que permiten priorizar intervenciones segun el riesgo.
- Evaluacion rapida de datasets tabulares en investigacion: al no requerir entrenamiento por tarea, sirve como baseline fuerte en experimentos de AutoML y comparativas de metodos de regresion, con la ventaja de su reducido tamano (11,4 M de parametros) frente al regresor oficial.

## Benchmarks y rendimiento

Resultados en TabArena-Lite regression (13 datasets, split 0), con el mismo wrapper de evaluacion (commit 698b3d92 de TabArena) y Elo calculado contra los resultados cacheados de todos los demas metodos:

| Modelo | Elo (IC 95 %) | RMSE geo-mean vs untied | Datasets mejores que untied |
|---|---|---|---|
| Este modelo, k = 4 | 1866 (+376/-208) | 0,996 | 9/13 |
| Este modelo, k = 3 | 1832 (+324/-193) | 0,998 | 8/13 |
| Replicacion untied 12 bloques, stage 2 40K | 1818 (+362/-204) | 1 | - |
| Este modelo, k = 2 | 1742 (+296/-170) | 1,012 | 5/13 |
| Regresor oficial TabICLv2 (mismo wrapper) | 1709 (+278/-140) | 1,014 | 3/13 |

El modelo con k=4 supera al regresor oficial TabICLv2 en 9 de 13 datasets y obtiene un Elo de 1866 frente a 1709 del oficial, con solo el 40 % de los parametros (11,4 M frente a 28,5 M).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,8 GB en disco; con 11,4 M de parametros en fp32, el modelo cabe holgadamente en cualquier GPU consumer. La VRAM real dependera del tamano del contexto tabular (hasta 10.240 filas) y del valor de k.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para contextos moderados; A100 80GB fue el hardware de entrenamiento, pero no es necesario para inferencia.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido numero de parametros.
- Opciones de despliegue: paquete `tabicl==2.2.0` con el parche `looped_patch.py` aplicado antes de construir el modelo; el repositorio incluye `inference.py` como cargador y demo. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo tabular).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo TabArena-Lite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (k=4) | 11,4 M | hasta 10.240 filas (entrenamiento) | 1866 | BSD-3-Clause | Hugging Face |
| Regresor oficial TabICLv2 | 28,5 M (12 bloques ICL) | no disponible | 1709 | no disponible en la informacion | Hugging Face |
| Replicacion untied 12 bloques (stage 2 40K) | no disponible (12 bloques) | no disponible | 1818 | no disponible en la informacion | Hugging Face (tejasvaidhya) |
| Looped TabICLv2 stage 1 (500K) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (tejasvaidhya) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con el prior grafo-SCM oficial de TabICLv2, puede heredar los sesgos de ese prior sintetico, que no refleja necesariamente distribuciones reales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones pueden ser poco calibradas fuera de la distribucion de datos vista en entrenamiento (tablas de 400-10.240 filas, 79-81 % de contexto).
- Limitaciones de contexto: el modelo se entreno con tablas de hasta 10.240 filas; contextos mayores no estan validados. El numero de columnas y su tipologia no se detalla en la informacion disponible.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; es necesario conservar el aviso de copyright.
- Caveat para produccion: es obligatorio instalar el parche `looped_patch.py` antes de construir el modelo; sin el, los checkpoints no cargan correctamente en el paquete `tabicl` publico. La verificacion reportada indica una diferencia relativa maxima de 2,5e-6 a k=3 entre la implementacion nativa de TabLoop y `tabicl` 2.2.0 con parche.
- El modelo no procesa texto ni lenguaje natural: no es adecuado para tareas de NLP, agentes o generacion.
- El checkpoint no incluye estado del optimizador, por lo que no es reanudable para entrenamiento sin reinicializar el optimizador.
- No hay datos publicados sobre latencia, throughput ni consumo de VRAM en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-regression-stage2-40k
- Checkpoint de stage 1: https://huggingface.co/tejasvaidhya/looped-tabiclv2-regression-stage1-500k
- Contrapartida untied 12 bloques: https://huggingface.co/tejasvaidhya/tabiclv2-regression-replication-stage2-stage3
- TabArena (evaluacion, commit 698b3d92): no disponible como enlace directo en la informacion proporcionada
- Paquete `tabicl` 2.2.0: no disponible como enlace directo en la informacion proporcionada
