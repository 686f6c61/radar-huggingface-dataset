# Tabloop/tabiclv2-replication-stage2-stage3

## Resumen

TabICLv2 replication, stages 2 and 3 es una replicación desde cero del modelo fundacional tabular TabICLv2, centrada exclusivamente en clasificación tabular con un máximo de 10 clases (`max_classes=10`). Lo desarrolla Tabloop a partir del trabajo original de Ayush Kaushal (Nolano AI) y continúa la estela del checkpoint de la etapa 1 publicado por tejasvaidhya. El modelo resuelve el problema de clasificación supervisada sobre datos tabulares mediante aprendizaje en contexto (in-context learning, ICL): se le pasan ejemplos de entrenamiento como parte del contexto y predice sobre filas nuevas sin necesidad de reentrenamiento por tarea.

La arquitectura es la estándar de TabICLv2: un codificador por columnas, un codificador por filas y una etapa de ICL de 12 bloques, con un total de 27,6 millones de parámetros. El repositorio contiene todos los checkpoints guardados de las etapas 2 (40 000 pasos) y 3 (10 000 pasos), con el estado del optimizador eliminado, y el modelo final corresponde al checkpoint `stage3/step-10000.ckpt`.

Es relevante porque permite reproducir y auditar el proceso de preentrenamiento completo de un modelo fundacional tabular de pequeño tamaño, con un rendimiento cercano al modelo oficial publicado (Elo 1537,6 frente a 1557,7 en TabArena-Lite) y con licencia Apache 2.0. No obstante, el propio autor lo describe como un artefacto de investigación, no como un producto soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador por columnas, codificador por filas y etapa de in-context learning de 12 bloques |
| Parametros totales | 27,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las tablas de entrenamiento llegan a 60 000 filas en la etapa 3, con un 80 % en contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints `.ckpt` (state_dict, config, curr_step); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TabICLv2: un módulo de codificación por columnas que proyecta cada característica, un módulo de codificación por filas que agrega la información de cada registro y una etapa final de 12 bloques transformer dedicada al aprendizaje en contexto. La clasificación se limita a 10 clases como máximo. El entrenamiento se realizó en tres etapas secuenciales: la etapa 1 (500 000 pasos) proviene del repositorio de tejasvaidhya; la etapa 2 añade 40 000 pasos con 64 tablas por paso, filas de 400 a 10 240 en escala log-uniforme y un 80 % de filas en contexto; la etapa 3 añade 10 000 pasos con filas de 400 a 60 000 y el mismo 80 % en contexto.

Los datos son tablas sintéticas generadas con el prior de TabICLv2 (currículos de las etapas 2 y 3) en un nodo de CPU separado. El optimizador es Muon con tasa de aprendizaje máxima 1e-4 en la etapa 2 y 2e-5 en la etapa 3, con un grupo auxiliar AdamW, weight decay 0,1, recorte de gradiente 10 y 1,0 respectivamente, y un schedule coseno con warmup de 800 y 200 pasos. Se usó autocast bf16 con islas de estabilidad en fp32 y checkpointing de activaciones por encima de 20 000 filas. El tiempo de cómputo fue de aproximadamente 2 días para la etapa 2 y 2,3 días para la etapa 3 en una H100. El autor documenta varias desviaciones respecto a los scripts oficiales (weight decay 0,1 en lugar de 0,01, fracción en contexto exactamente 0,80, warmup del 2 %, entre otras).

## Capacidades

- Clasificación tabular supervisada con hasta 10 clases.
- Aprendizaje en contexto: no requiere ajuste fino por tarea, basta con pasar los ejemplos de entrenamiento en el contexto.
- Predicción de probabilidades por clase mediante `predict_proba`.
- Manejo de tablas de hasta 60 000 filas en entrenamiento (la etapa 3 se entrenó con ese rango).
- Inferencia sobre datasets de tamaño medio (suite de 15 000 a 48 000 filas evaluada).
- No soporta generación de texto, código, matemáticas, visión, audio ni tool calling.
- No dispone de capacidades multilingües ni de agentes; es un modelo puramente numérico/tabular.

## Casos de uso

- Clasificación de riesgo crediticio: el modelo puede recibir un lote de solicitudes históricas etiquetadas como contexto y predecir la probabilidad de impago de nuevas solicitudes sin reentrenar, gracias a su mecanismo de ICL.
- Detección de fraude transaccional: se le pasa un conjunto de transacciones etiquetadas y clasifica transacciones nuevas, con la ventaja de que el contexto puede actualizarse con casos recientes sin reentrenamiento.
- Diagnóstico asistido sobre datos clínicos tabulares: clasificación de pacientes en categorías de riesgo a partir de variables numéricas y categóricas, usando el conjunto de entrenamiento como contexto.
- Segmentación de clientes para marketing: clasificación de clientes en segmentos predefinidos (hasta 10 clases) a partir de características demográficas y de comportamiento.
- Control de calidad industrial: clasificación de piezas o lotes en categorías de defecto a partir de mediciones de sensores, con la posibilidad de adaptar el contexto a nuevas líneas de producción.
- Investigación en modelos fundacionales tabulares: reproducción de experimentos de preentrenamiento y evaluación de currículos sintéticos, dado que el repositorio incluye todos los checkpoints intermedios de las etapas 2 y 3.
- Evaluación comparativa de modelos tabulares: uso como baseline reproducible en TabArena o TALENT con la misma configuración de evaluación del release original.

## Benchmarks y rendimiento

| Benchmark | Este modelo | TabICLv2 publicado |
|---|---|---|
| TabArena-Lite, Elo | 1537,6 | 1557,7 |
| TALENT, 181 datasets de clasificación, accuracy media | 0,8400 (W/T/L 50/30/101) | 0,8426 |
| Suite de datasets grandes (15–48K filas), accuracy media | 0,9133 | 0,9204 |

En el tablero del estudio de looped-transformer, con todas las entradas en el mismo board, la etapa 1 (500K) obtiene Elo 1389 (IC 95 % +72 / −69) y la etapa 2 en 20K pasos obtiene 1463 (+55 / −64). El autor advierte que estos valores de Elo no son comparables con los de la tabla anterior porque dependen de las entradas presentes en cada tablero.

Demo sobre breast cancer con el checkpoint final: accuracy 0,971 y ROC AUC 0,995. Con el checkpoint de fin de etapa 2: accuracy 0,965 y ROC AUC 0,995.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, ya que el modelo tiene 27,6 M de parámetros (el checkpoint final ocupa 110 MB). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; para entrenamiento se usó una H100.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) sin problema.
- Opciones de despliegue: la librería `tabicl==2.1.1` con pandas y scikit-learn, tal como se documenta en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño de la tabla de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (replicación TabICLv2, etapa 3) | 27,6 M | hasta 60K filas en entrenamiento | TabArena-Lite Elo 1537,6; TALENT 0,8400 | Apache 2.0 | Hugging Face (Tabloop) |
| TabICLv2 publicado (`tabicl-classifier-v2`) | no disponible | no disponible | TabArena-Lite Elo 1557,7; TALENT 0,8426 | no disponible | Hugging Face |
| Replicación etapa 1 (`tejasvaidhya/tabiclv2-replication-stage1-500k`) | no disponible | no disponible | TabArena-Lite Elo 1389 | no disponible | Hugging Face |
| Replicación original (`ayushkaushal4/tabiclv2-replication`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo clasificación, con un máximo de 10 clases (`max_classes=10`); no soporta regresión ni otras tareas tabulares.
- Es un artefacto de investigación, no un producto soportado; el autor lo indica explícitamente.
- El rendimiento es ligeramente inferior al modelo oficial publicado en todos los benchmarks reportados (Elo 1537,6 frente a 1557,7; accuracy 0,8400 frente a 0,8426 en TALENT).
- El autor documenta desviaciones respecto a los scripts oficiales de entrenamiento (weight decay, warmup, fracción en contexto, entre otras), lo que puede afectar a la reproducibilidad exacta.
- Riesgo de sesgo y alucinación: no se documentan análisis de sesgo; al ser un modelo tabular, el riesgo se traslada a los datos de contexto que se le proporcionen.
- Limitaciones de idioma: no aplica, es un modelo numérico sin capacidades lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin garantías, su uso en producción requiere validación propia.
- Los checkpoints no incluyen estado del optimizador, por lo que no permiten reanudar el entrenamiento tal cual.
- No se publican formatos safetensors ni GGUF, solo `.ckpt`, lo que limita su integración con herramientas estándar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/tabiclv2-replication-stage2-stage3
- Replicación etapa 1: https://huggingface.co/tejasvaidhya/tabiclv2-replication-stage1-500k
- Replicación original: https://huggingface.co/ayushkaushal4/tabiclv2-replication
