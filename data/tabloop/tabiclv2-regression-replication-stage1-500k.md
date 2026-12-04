# Tabloop/tabiclv2-regression-replication-stage1-500k

## Resumen

TabICLv2 regressor (réplica de stage 1) es un checkpoint intermedio de un reentrenamiento desde cero del regresor oficial TabICLv2, desarrollado por Tabloop a partir de la arquitectura y receta originales de SodA-Inria. Se trata de un modelo de regresión tabular basado en in-context learning (ICL): en lugar de ajustar pesos por tabla, el modelo recibe el conjunto de entrenamiento como contexto en la propia secuencia y predice directamente sobre filas nuevas, sin entrenamiento específico por dataset.

El modelo tiene 28,54 M de parámetros y emplea 12 bloques ICL distintos aplicados una sola vez, con embeddings de objetivo, LayerNorm sin sesgo y una cabeza de 999 cuantiles. Este checkpoint corresponde únicamente al stage 1 de una receta de tres etapas (500.000 pasos sobre tablas fijas de 1.024 filas), por lo que, tal como advierte el autor, no es un buen regresor sobre tablas reales por sí solo: su interés es la investigación de la trayectoria de entrenamiento y la reproducibilidad de la receta oficial.

La relevancia actual reside en que permite auditar y replicar el pipeline de entrenamiento de TabICLv2 con checkpoints intermedios cada 5.000 pasos (100 en total), en el formato oficial del regresor, y verificar la conversión entre implementaciones (diferencia relativa máxima de cuantiles de 2,5e-06 frente a los pesos originales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con in-context learning tabular (12 bloques ICL aplicados una vez, embeddings de objetivo, LayerNorm sin sesgo, cabeza de 999 cuantiles) |
| Parametros totales | 28,54 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 filas por tabla en stage 1 (hasta 60.000 filas en stage 3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico-tabular, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Checkpoint `.ckpt` (diccionario con `config`, `state_dict` y `curr_step`; estado del optimizador eliminado, 114 MB por checkpoint) |

## Arquitectura y entrenamiento

La arquitectura replica la del regresor oficial TabICLv2: 12 bloques ICL distintos aplicados una sola vez sobre la secuencia que combina filas de contexto y filas de consulta, con embeddings específicos para la variable objetivo y una cabeza que emite 999 cuantiles bajo pérdida pinball. El entrenamiento usa el prior graph-SCM oficial de TabICLv2 (código público de `tabicl` 2.2.0) con ambos filtros de aprendibilidad y entre 1 y 100 características.

El stage 1 aquí publicado entrena 500.000 pasos con 64 tablas por paso, tablas fijas de 1.024 filas, entre el 30 % y el 90 % de contexto, LR pico de 8e-4 con Muon sobre todos los parámetros, warmup de 5.000 pasos, recorte de gradiente de 10, precisión fp32 con matmuls TF32, schedule coseno hasta 1e-7, momentum de Muon 0,9, weight decay 0,01 y semilla 43. Se ejecutó sobre 8× A100 80GB (2 nodos) a ~2,0-2,3 pasos/s. Los stages 2 y 3 (40.000 y 10.000 pasos, con tablas de 400-10.240 y 400-60.000 filas respectivamente y atención en fp16 q/k/v con loss scaling) se publican en un repositorio aparte.

## Capacidades

- Regresión tabular mediante in-context learning: predicción directa sobre filas nuevas sin ajuste de pesos por dataset.
- Estimación cuantílica completa (999 cuantiles) por instancia, no solo la media condicional.
- Manejo de tablas con entre 1 y 100 características numéricas según el prior de entrenamiento.
- Reproducibilidad de la receta oficial de tres etapas con checkpoints intermedios cada 5.000 pasos.
- Compatibilidad con el paquete público `tabicl==2.2.0` y con el cargador de TabLoop.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico-tabular, no un modelo de lenguaje.

## Casos de uso

- Investigación de la trayectoria de entrenamiento: los 100 checkpoints cada 5.000 pasos permiten estudiar cómo evoluciona la calidad de la regresión (Elo en TabArena-Lite) a lo largo del stage 1 y calibrar curvas de escalado de pasos.
- Reproducibilidad y auditoría de TabICLv2: comparar la implementación propia con los pesos oficiales mediante la verificación de cuantiles (diferencia relativa máxima de 2,5e-06) y el demo de diabetes (RMSE 55,84 frente a 55,48 del oficial).
- Validación de infraestructura de entrenamiento: servir como referencia para comprobar que un pipeline propio (TabLoop u otro) reproduce el comportamiento del entrenamiento oficial antes de lanzar runs largos.
- Desarrollo de métodos de regresión tabular: punto de partida para experimentos de fine-tuning o de mezcla de etapas sobre un backbone ICL ya preentrenado.
- Pruebas de integración de la librería `tabicl`: el script `inference.py` y el formato de checkpoint permiten validar cargadores y APIs de predicción en entornos de CI.
- Docencia y divulgación: ilustrar el funcionamiento del in-context learning tabular y de las recetas multi-etapa con un modelo pequeño (28,54 M de parámetros) y checkpoints abundantes.

## Benchmarks y rendimiento

Evaluación en TabArena-Lite regression (13 datasets, primer split; Elo con IC del 95 %), snapshot de julio de 2026 con 78 métodos. Cada checkpoint se puntúa en su propio tablero:

| Paso | 50K | 100K | 200K | 300K | 400K | 500K (final) |
|---|---|---|---|---|---|---|
| Lite Elo | 1307 (+171/-163) | 1214 (+181/-214) | 1232 (+221/-241) | 1182 (+259/-294) | 1160 (+265/-328) | 1149 (+270/-334) |

Referencias del mismo tablero: el regresor oficial evaluado con el mismo wrapper puntúa ~1700-1720 y la entrada propia de TabICLv2 en TabArena ~1670-1690. Tras los stages 2 y 3, el mismo modelo alcanza 1824 (stage 2, 40K) y 1776 (stage 3, 10K). Con solo 13 datasets los intervalos son amplios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,54 M de parámetros y checkpoints de 114 MB, la inferencia cabe holgadamente en cualquier GPU consumer (estimación orientativa por debajo de 1 GB en fp32, sin contar el contexto).
- GPU recomendadas para entrenamiento: 8× A100 80GB en 2 nodos para el stage 1 completo (~2,0-2,3 pasos/s).
- GPU consumer: sí, la inferencia es viable en RTX 4090, RTX 3090 o incluso GPUs con menos VRAM; el coste dominante es el tamaño del contexto tabular, no los pesos.
- Opciones de despliegue: paquete `tabicl==2.2.0` con scikit-learn y `huggingface_hub`, o el cargador `tabloop.models.convert.load_tabicl_checkpoint` con `TabLoopRegressor`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (filas) | Elo TabArena-Lite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2 stage 1 (este) | 28,54 M | 1.024 | 1149 (500K) | BSD-3-Clause | Hugging Face |
| TabICLv2 stage 2 (réplica Tabloop) | 28,54 M | 400-10.240 | 1824 | BSD-3-Clause | Hugging Face |
| TabICLv2 stage 3 (réplica Tabloop) | 28,54 M | 400-60.000 | 1776 | BSD-3-Clause | Hugging Face |
| Regresor oficial TabICLv2 | 28,54 M | No disponible | ~1700-1720 | No disponible en la información | Hugging Face (jingang/TabICL) |

## Limitaciones y advertencias

- El propio autor advierte que el stage 1 aislado no es un buen regresor sobre tablas reales: entrena con tablas fijas de 1.024 filas y su Elo (1149 en el paso 500K) queda muy por debajo del modelo oficial (~1700-1720). Para predicciones debe usarse el checkpoint de stage 3.
- Los intervalos de confianza del Elo son muy amplios (±270/-334 en el paso final) por evaluarse solo sobre 13 datasets.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones, tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación en sentido estadístico: al ser un regresor cuantílico puede producir predicciones mal calibradas fuera de la distribución del prior graph-SCM de entrenamiento (1-100 características).
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y conservación del aviso de copyright; conviene revisar las condiciones del modelo oficial del que deriva la receta.
- El `train_config_stage1.yaml` incluido no registra la cabeza de cuantiles; el autor indica que el campo `config` del checkpoint es la fuente autoritativa.
- El estado del optimizador se ha eliminado de los checkpoints, por lo que no es posible reanudar el entrenamiento exactamente desde ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/tabiclv2-regression-replication-stage1-500k
- Stages 2 y 3: https://huggingface.co/tejasvaidhya/tabiclv2-regression-replication-stage2-stage3
- Colección Tabloop (Regression): Stage-1: https://huggingface.co/collections/tejasvaidhya/tabloop-regression-stage-1-6adc5741e3bd2eea8d623ae1
- Modelo oficial TabICL: https://huggingface.co/jingang/TabICL
- Repositorio de la receta oficial: soda-inria/tabicl (`scripts/train_v2_reg_stage{1,2,3}.sh`)
