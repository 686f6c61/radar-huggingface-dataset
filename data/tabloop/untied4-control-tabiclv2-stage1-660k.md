# Tabloop/untied4-control-tabiclv2-stage1-660k

## Resumen

TabICLv2 untied 4-block control (stage 1, 660K steps) es un modelo de clasificación tabular mediante aprendizaje en contexto (in-context learning, ICL), publicado por Tabloop bajo licencia BSD-3-Clause. No es un modelo de lenguaje: es una red transformer especializada en predecir etiquetas a partir de tablas numéricas y categóricas, donde el conjunto de entrenamiento se pasa como contexto en la propia entrada y el modelo infiere directamente sobre filas nuevas sin reentrenamiento de parámetros.

Su relevancia es metodológica: se trata de un control experimental diseñado para aislar el efecto del *looping* (reutilización de bloques) frente al del recuento de parámetros en la arquitectura TabICLv2. Concretamente, sustituye los 12 bloques transformer originales de la etapa ICL por 4 bloques distintos aplicados una sola vez, manteniendo los mismos 10,4 M de parámetros que la variante con 4 bloques atados aplicados k veces, y se entrena durante 660K pasos para igualar el cómputo total (18,26 EFLOP) del modelo con looping y del baseline de 12 bloques.

El resultado es un modelo funcional de clasificación tabular que, a igualdad de cómputo de entrenamiento, rinde por debajo de ambas alternativas, lo que respalda la hipótesis de que la ganancia del modelo con looping proviene de la reutilización de bloques y no únicamente de su tamaño. El checkpoint final ocupa 42 MB y el repositorio completo, con 132 checkpoints intermedios cada 5K pasos, 5,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para ICL tabular (TabICLv2), etapa ICL con 4 bloques distintos aplicados una vez |
| Parametros totales | 10,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del tamaño del conjunto de entrenamiento pasado como contexto; no se especifica un límite numérico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoint `.ckpt` (state_dict + config + curr_step, sin estado del optimizador), 42 MB por checkpoint |

## Arquitectura y entrenamiento

El modelo replica la etapa 1 del recetario de TabICLv2: un transformer que recibe como contexto las filas de entrenamiento y predice la etiqueta de las filas de consulta en una sola pasada (ICL). La modificación respecto al baseline consiste en reducir la etapa ICL de 12 bloques a 4 bloques no atados, aplicados una única vez, sin inyección de entrada (`injection: false`, `loop_lo: 1`, `loop_hi: 1`, `eval_loops: 1`). Esto lo convierte funcionalmente en una pila plana de 4 bloques.

El entrenamiento emplea tablas sintéticas generadas a partir del prior de TabICLv2, con el mismo optimizador, forma de schedule y tamaño de batch que el baseline, durante 660K pasos en lugar de 500K para igualar el cómputo (27,67 TFLOP por paso frente a 36,44 TFLOP del baseline de 12 bloques y del modelo con looping). Se ejecutó una sola semilla y una sola anchura de modelo. El objetivo del diseño es un control de parámetros y cómputo: misma huella (10,4 M) que el modelo con 4 bloques atados y mismo cómputo total (18,26 EFLOP) que este y que el baseline de 12 bloques (18,22 EFLOP).

## Capacidades

- Clasificación tabular supervisada en contexto: ajuste sobre `X_train, y_train` y predicción de probabilidades sobre `X_test` mediante `TabICLClassifier`.
- Manejo de tablas con columnas numéricas y categóricas según el prior sintético de TabICLv2.
- Inferencia sin reentrenamiento de parámetros: el "aprendizaje" ocurre en la pasada de contexto.
- Integración con el ecosistema scikit-learn (interfaz `fit` / `predict_proba`).
- Selección de checkpoint: se puede cargar cualquiera de los 132 checkpoints intermedios.
- No soporta generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso; es un modelo exclusivamente tabular.

## Casos de uso

- Clasificación tabular de referencia en experimentos de ablación: sirve para contrastar el efecto del looping frente al de los parámetros en la arquitectura TabICLv2, cargando el checkpoint final o intermedios con `load_classifier(ckpt=...)`.
- Clasificación binaria en dominios pequeños o medianos: el demo incluido reporta 0,9649 de accuracy y 0,9943 de ROC AUC en breast-cancer, un caso típico de datasets tabulares de cientos de filas donde un modelo ICL evita el ajuste manual de hiperparámetros.
- Prototipado rápido en pipelines de scikit-learn: al exponer `fit` / `predict_proba`, se puede insertar en un `Pipeline` o en validación cruzada sin escribir código de inferencia propio.
- Evaluación comparativa de checkpoints: los 132 checkpoints cada 5K pasos permiten trazar curvas de aprendizaje y estudiar la estabilidad del entrenamiento a lo largo de 660K pasos.
- Reproducción de resultados de investigación: permite verificar las cifras de TALENT y TabArena reportadas en la model card con una sola semilla y el protocolo del autor.
- Docencia y experimentación con ICL tabular: el tamaño reducido (42 MB por checkpoint) y la dependencia única de `tabicl==2.1.1` facilitan ejecutarlo en entornos modestos para estudiar cómo el contexto afecta a las predicciones.

## Benchmarks y rendimiento

Datos reportados por el autor a igualdad de cómputo de entrenamiento:

| Modelo | Log loss held-out (prior sintético) | Accuracy TALENT (200 datasets) | Elo TabArena (38 datasets, 594 splits) |
|---|---|---|---|
| Baseline 12 bloques sin atar, 500K | 0,4588 | 0,8392 | 1396 |
| Looped k=3 (por defecto), 500K | 0,4583 | 0,8410 | 1409 |
| Looped k=4, 500K | 0,4572 | 0,8418 | 1424 |
| Este control, 660K | 0,4681 | 0,8346 | 1343 (checkpoint 645K) |

El error por dataset del control en TabArena es un 2,8% superior al del baseline (ratio de media geométrica 1,028; IC 95% [1,002, 1,055], checkpoint 645K) y un 3,1% superior al del modelo con looping k=3 (IC 95% [0,993, 1,070]). El log loss held-out se mide en el checkpoint final sobre 16 batches fijos de tablas sintéticas del prior de entrenamiento. Los valores de Elo son relativos al leaderboard de TabArena. Una sola semilla por modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 10,4 M de parámetros y checkpoints de 42 MB, la inferencia cabe holgadamente en cualquier GPU consumer, aunque el consumo real depende de la longitud del contexto tabular.
- GPU recomendadas: cualquier GPU con suficiente memoria para el contexto; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por tamaño de pesos; el factor limitante es el tamaño del conjunto de entrenamiento pasado como contexto.
- Despliegue: librería `tabicl==2.1.1` con `pandas`, `scikit-learn` y `huggingface_hub`; requiere instalar `looped_patch.py` antes de construir `TabICLClassifier`. El parámetro `device` de `TabICLClassifier` permite seleccionar CPU o GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cómputo de entrenamiento | Elo TabArena | Accuracy TALENT | Licencia |
|---|---|---|---|---|---|
| Este control (4 bloques sin atar, 660K) | 10,4 M | 18,26 EFLOP | 1343 | 0,8346 | BSD-3-Clause |
| Looped TabICLv2 k=3 (500K) | 10,4 M | 18,22 EFLOP | 1409 | 0,8410 | no disponible |
| Looped TabICLv2 k=4 (500K) | 10,4 M | 18,22 EFLOP | 1424 | 0,8418 | no disponible |
| Baseline TabICLv2 12 bloques (500K) | 27,6 M | 18,22 EFLOP | 1396 | 0,8392 | no disponible |

## Limitaciones y advertencias

- Solo etapa 1: no incluye las etapas posteriores de ajuste fino del recetario completo de TabICLv2.
- Exclusivamente clasificación: no soporta regresión ni otras tareas tabulares.
- Una sola semilla y una sola anchura de modelo: los resultados no permiten estimar varianza entre semillas ni generalizar a otros tamaños.
- Modelo de investigación y control de ablación, no un modelo de producción afinado; su rendimiento es inferior al de las alternativas comparadas a igualdad de cómputo.
- Requiere instalar un parche en tiempo de ejecución (`looped_patch.py`) antes de construir el clasificador; sin él, la carga falla o no refleja la arquitectura correcta.
- Dependencia estricta de `tabicl==2.1.1`; versiones distintas pueden romper la compatibilidad del checkpoint.
- El contexto tabular no tiene un límite documentado; tablas muy grandes pueden degradar el rendimiento o agotar memoria.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar los términos completos antes de redistribuir.
- No se documentan sesgos; el riesgo de alucinación no aplica en el sentido lingüístico, pero sí el de calibración deficiente en distribuciones alejadas del prior sintético de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/untied4-control-tabiclv2-stage1-660k
- Modelo con looping: https://huggingface.co/tejasvaidhya/looped-tabiclv2-stage1-500k
- Baseline de 12 bloques sin atar: https://huggingface.co/tejasvaidhya/tabiclv2-replication-stage1-500k
