# Tabloop/untied4-control-tabiclv2-regression-stage2-stage3

## Resumen

Untied4-control-tabiclv2-regression-stage2-stage3 es un checkpoint de investigación publicado por Tabloop (cuenta de Hugging Face del autor tejasvaidhya) que contiene las etapas 2 y 3 del modelo de control de un experimento sobre TabICLv2, un transformer especializado en regresión tabular mediante in-context learning. El objetivo del release es servir de referencia "compute-matched" frente a un regresor TabICLv2 con bloques de atención recurrentes (looped): este control usa los mismos 4 bloques transformer del modelo looped, pero desligados (untied) y aplicados una sola vez, sin atado de pesos ni inyección de entrada.

El modelo es, en la práctica, un regresor TabICLv2 estándar con `icl_num_blocks: 4`, por lo que se carga con el paquete oficial `tabicl` sin parches. Tiene 11,40 M de parámetros, frente a los 28,5 M del regresor oficial de 12 bloques, y se entrenó con el mismo flujo de datos y receta que el modelo looped y que una réplica de 12 bloques, de modo que las comparaciones de rendimiento entre las tres variantes sean atribuibles a la arquitectura y no al presupuesto de cómputo.

Es relevante ahora porque forma parte de un conjunto de ablaciones reproducibles sobre TabICLv2 (etapas 1, 2 y 3 step-matched) que permiten aislar el efecto del looping de bloques en modelos de predicción tabular. El checkpoint final es `stage3-10k.ckpt`; los benchmarks completos sobre TabArena aún no estaban publicados en el momento del release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TabICLv2 para regresión tabular con in-context learning; 4 bloques ICL untied aplicados una vez (k = 1, sin atado de pesos ni inyección de entrada); etapas de columnas y filas sin cambios respecto al original |
| Parametros totales | 11,40 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el contexto es el conjunto de entrenamiento tabular en contexto; filas por tabla de 400 a 60.000 en etapa 3, hasta 1-100 features) |
| Tipos de cuantizacion | no disponible (checkpoints en fp32/fp16 de entrenamiento; no se documentan cuantizaciones para inferencia) |
| Idiomas soportados | no disponible (modelo numérico-tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Checkpoints `.ckpt` (PyTorch) con `config`, `state_dict` y `curr_step`; 46 MB por fichero tras eliminar el estado del optimizador |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de TabICLv2: un transformer que procesa tablas de entrenamiento y consulta en contexto, con etapas separadas de codificación de columnas y de filas, y una cabeza de regresión que predice cuantiles. En esta variante concreta, la etapa de in-context learning consta de 4 bloques transformer desligados y aplicados una sola vez (k = 1), en contraste con el regresor looped que reutiliza esos bloques de forma recurrente. El modelo es un TabICLv2 estándar con `icl_num_blocks: 4`, compatible con el paquete `tabicl==2.2.0`.

El entrenamiento se dividió en tres etapas. La etapa 1 (685.000 pasos, publicada en otro repositorio) se ajustó por FLOPs para equivaler a 500.000 pasos de los modelos looped y de 12 bloques. Las etapas 2 (40.000 pasos) y 3 (10.000 pasos) están step-matched con esos dos modelos y usan la receta oficial de TabICLv2 para regresión: 64 tablas por paso, programación coseno hasta 1e-7, Muon con momento 0,9 sobre todos los parámetros, weight decay 0,01, matmuls en TF32 y semilla 43. La etapa 2 usa 400-10.240 filas por tabla (log-uniforme) con LR pico 1e-4 y warmup de 400 pasos; la etapa 3 usa 400-60.000 filas con LR pico 2e-5, warmup de 100 pasos y gradient clip de 1. La precisión de atención es fp16 en q/k/v con loss scaling, como en la receta oficial, y ninguna actualización se descartó por el escalador de pérdida.

El prior de datos es el graph-SCM oficial de TabICLv2 con ambos filtros de aprendibilidad y entre 1 y 100 features, y la función de pérdida es pinball sobre 999 cuantiles. El entrenamiento se ejecutó en 4x A100 o 4x H100, en bloques de 3 horas reanudados desde el último checkpoint. La pérdida final suavizada fue de 0,059 en etapa 2 y 0,063 en etapa 3.

## Capacidades

- Regresión tabular mediante in-context learning: predice la distribución de la variable objetivo a partir de un conjunto de entrenamiento pasado en contexto, sin reentrenamiento por tarea.
- Predicción por cuantiles: la pérdida pinball sobre 999 cuantiles permite obtener intervalos de predicción, no solo la media.
- Manejo de tablas heterogéneas: entre 1 y 100 features y hasta 60.000 filas por tabla en la etapa final.
- Inferencia sin ajuste de hiperparámetros específicos por dataset: el modelo consume `X_train`, `y_train` y `X_test` mediante la API `fit`/`predict` del paquete `tabicl`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Investigación en arquitecturas de in-context learning tabular: sirve como control compute-matched para medir el efecto del looping de bloques frente al modelo looped y a la réplica de 12 bloques, usando el mismo flujo de datos y receta.
- Predicción de valores continuos en tablas pequeñas y medianas: con 11,40 M de parámetros, se puede ejecutar en CPU o en GPU de gama baja para prototipos de regresión sobre datasets de hasta decenas de miles de filas.
- Estimación de incertidumbre en regresión: la salida por cuantiles permite construir intervalos de predicción en aplicaciones como previsión de demanda o estimación de precios.
- Evaluación reproducible de TabICLv2: al cargarse con `tabicl==2.2.0` sin parches, se puede integrar en pipelines de evaluación existentes y comparar con el regresor oficial de 28,5 M de parámetros.
- Docencia y experimentación: el checkpoint de 46 MB por fichero y la API de scikit-learn facilitan demostraciones de in-context learning tabular en entornos con recursos limitados.
- Baseline en competiciones y estudios de ablación: proporciona una referencia de 4 bloques untied para aislar el impacto de la profundidad y del atado de pesos en la calidad de la regresión.
- Validación de implementaciones: el propio autor verificó que el código oficial reproduce las salidas de TabLoop con una diferencia relativa máxima de 1,5e-06 en modo entrenamiento, lo que lo hace útil como caso de prueba de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los números completos sobre TabArena (regresión) se añadirán cuando finalice la evaluación. Como dato parcial, el autor reporta el RMSE de la demo de diabetes con `tabicl==2.2.0`: 55,66 para la etapa 2 y 55,67 para la etapa 3, frente a 55,48 del regresor oficial.

| Modelo | RMSE demo diabetes |
|---|---|
| Untied4 control, etapa 2 | 55,66 |
| Untied4 control, etapa 3 | 55,67 |
| Regresor oficial TabICLv2 | 55,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 11,40 M de parámetros y checkpoints de 46 MB, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU para tablas moderadas.
- GPU recomendadas: no se requieren GPU de datacenter para inferencia; A100/H100 solo se usaron para el entrenamiento (4x A100 o 4x H100).
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente con al menos unos pocos GB de VRAM; el cuello de botella es el tamaño de la tabla en contexto, no los pesos.
- Opciones de despliegue: paquete oficial `tabicl==2.2.0` con scikit-learn y `huggingface_hub`; el repositorio incluye `inference.py` con una función `load_regressor` y una demo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / filas por tabla | Bloques ICL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Untied4 control (este) | 11,40 M | hasta 60.000 filas, 1-100 features | 4, untied, k = 1 | BSD-3-Clause | Hugging Face |
| Regresor looped TabICLv2 (etapa 2) | 11,40 M | misma receta | 4, looped | no disponible en la información | Hugging Face |
| Réplica 12 bloques TabICLv2 (etapas 2-3) | no disponible | misma receta | 12 | no disponible en la información | Hugging Face |
| Regresor oficial TabICLv2 | 28,5 M | receta oficial | 12 | no disponible en la información | Hugging Face / paquete tabicl |

## Limitaciones y advertencias

- Es un checkpoint de investigación y control experimental, no un modelo listo para producción; el autor no publica benchmarks completos en el momento del release.
- Solo realiza regresión tabular; no genera texto, código ni mantiene conversaciones.
- El contexto útil está limitado por el número de filas y features con el que se entrenó (hasta 60.000 filas y 100 features en etapa 3); tablas fuera de ese rango pueden degradar el rendimiento.
- Riesgo de sobreajuste al prior de entrenamiento (graph-SCM con filtros de aprendibilidad): el comportamiento sobre distribuciones tabulares muy distintas no está caracterizado.
- No se documentan sesgos ni evaluaciones de equidad; al ser un modelo numérico, los sesgos provendrían de los datos de entrada del usuario.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso, pero al ser un artefacto de investigación conviene validar su comportamiento en el dominio concreto antes de desplegarlo.
- Los checkpoints están en formato `.ckpt` de PyTorch con nombres de parámetros oficiales; requieren el paquete `tabicl` para cargarse y no son directamente compatibles con runtimes de LLM.
- No se especifican cuantizaciones ni optimizaciones de inferencia; el rendimiento en latencia no está medido.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/untied4-control-tabiclv2-regression-stage2-stage3
- Checkpoint de etapa 1: https://huggingface.co/tejasvaidhya/untied4-control-tabiclv2-regression-stage1-685k
- Regresor looped, etapa 2: https://huggingface.co/tejasvaidhya/looped-tabiclv2-regression-stage2-40k
- Réplica de 12 bloques, etapas 2-3: https://huggingface.co/tejasvaidhya/tabiclv2-regression-replication-stage2-stage3
- Colección Tabloop (regresión) etapas 2/3: https://huggingface.co/collections/tejasvaidhya/tabloop-regression-stage-2-3-6adc57418a9fcd3cba7667c6
- Receta de entrenamiento de referencia (soda-inria/tabicl): https://github.com/soda-inria/tabicl
