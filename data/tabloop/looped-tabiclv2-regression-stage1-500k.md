# Tabloop/looped-tabiclv2-regression-stage1-500k

## Resumen

Looped TabICLv2 regressor (stage 1, 500K pasos) es un checkpoint de investigación publicado por Tabloop que aplica una arquitectura de transformer con pesos compartidos (looped transformer) sobre el regresor TabICLv2. El modelo original de TabICLv2 emplea 12 bloques transformer distintos en su etapa de in-context learning (ICL); esta variante los reduce a 4 bloques únicos que se aplican k veces con inyección de entrada entre aplicaciones, lo que rebaja el recuento de parámetros de 28,5M a 10,4M.

El modelo se entrena desde cero con el trainer TabLoop siguiendo la receta oficial de regresión de TabICLv2, con el prior graph-SCM oficial y las dos fases de filtrado de aprendibilidad. Su propósito es estudiar si el weight tying en la etapa ICL degrada o no la calidad de la regresión tabular, comparándolo con una replicación de 12 bloques sin atar (tejasvaidhya/tabiclv2-regression-replication-stage1-500k).

Es relevante por su valor metodológico: demuestra una receta reproducible para reducir el coste paramétrico de un modelo fundacional tabular manteniendo el paradigma de in-context learning, y porque expone k como un dial de inferencia (`--loops`) que permite ajustar el cómputo en tiempo de ejecución. El autor advierte explícitamente de que el stage 1 por sí solo no es un buen regresor en tablas reales, ya que solo entrena con tablas de 1.024 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos (looped transformer) sobre la etapa ICL de TabICLv2; 4 bloques únicos aplicados k veces con inyección de entrada |
| Parametros totales | 10,4M (el regresor oficial TabICLv2 tiene 28,5M con 12 bloques distintos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con tablas de 1.024 filas) |
| Tipos de cuantizacion | no disponible (checkpoints en fp32) |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.ckpt` en formato oficial del regresor TabICLv2 (`config`, `state_dict`, `curr_step`), con estado del optimizador eliminado |

## Arquitectura y entrenamiento

La etapa ICL mantiene 4 bloques transformer distintos que se aplican k veces con atado de pesos e inyección de entrada (la entrada de la etapa se reañade antes de cada aplicación a partir de la primera). Las etapas de columna y fila no se modifican respecto a TabICLv2. Durante el entrenamiento, k se muestrea por paso forward de {2, 3, 4}, lo que resulta en 8 a 16 aplicaciones de bloque (media 12); en inferencia k es un parámetro libre (`--loops`), con valor por defecto 3. El entrenamiento usa truncated BPTT sobre las últimas 8 aplicaciones.

El entrenamiento comprende 500.000 pasos con decaimiento coseno hasta 1e-7 y 5.000 pasos de warmup, 64 tablas por paso de 1.024 filas y entre 1 y 100 características. El optimizador es Muon sobre todos los parámetros, con LR pico 8e-4, weight decay 0,01, momentum 0,9 y gradiente clip 10, en fp32 con matmuls TF32. La pérdida es pinball sobre 999 cuantiles, con el prior graph-SCM oficial de TabICLv2 y ambos filtros de aprendibilidad. Se ejecutó en 4x H100/A100 en bloques de 3 horas con reanudación desde el último checkpoint. La pérdida final de entrenamiento (suavizada) es 0,059.

## Capacidades

- Regresión tabular mediante in-context learning: predice la distribución de la variable objetivo a partir de un conjunto de contexto de filas de entrenamiento, sin ajuste de pesos en inferencia.
- Estimación cuantílica: la pérdida pinball sobre 999 cuantiles implica que el modelo produce una distribución predictiva completa, no solo una estimación puntual.
- Ajuste de cómputo en inferencia mediante el dial `--loops`, que controla cuántas veces se aplican los 4 bloques compartidos.
- Manejo de tablas con 1 a 100 características y 1.024 filas en entrenamiento.
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto: es un modelo específicamente tabular.
- Capacidades multilingües: no aplicable.

## Casos de uso

- Investigación sobre weight tying en modelos fundacionales tabulares: permite comparar directamente el rendimiento de 4 bloques atados frente a 12 bloques sin atar con el mismo presupuesto de entrenamiento, aislando el efecto del atado de pesos.
- Experimentos de eficiencia paramétrica: con 10,4M parámetros frente a 28,5M del original, sirve para estudiar el compromiso entre tamaño del modelo y calidad en ICL tabular.
- Estudio del dial de inferencia k: al poder variar `--loops` en tiempo de ejecución, permite trazar curvas de calidad frente a cómputo sin reentrenar.
- Punto de partida para fine-tuning o entrenamiento de stage 2: el checkpoint está en el formato oficial de TabICLv2 y puede cargarse con el parche de runtime para continuar el entrenamiento sobre tablas de mayor tamaño.
- Reproducción de resultados: los 100 checkpoints intermedios cada 5K pasos permiten analizar la dinámica de entrenamiento y la estabilidad del atado de pesos a lo largo del tiempo.
- Docencia y divulgación sobre arquitecturas looped: caso concreto y de tamaño manejable (4,6 GB de repo) para explicar transformers con pesos compartidos e inyección de entrada.
- No se recomienda su uso directo en producción sobre tablas reales en esta etapa, según advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ofrecen cifras de benchmark en esta release y que el stage 1 por sí solo no es un buen regresor en tablas reales, al haberse entrenado únicamente con tablas de 1.024 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 10,4M parámetros en fp32 el peso de los parámetros ronda los 42 MB, por lo que el cuello de botella es el contexto tabular (1.024 filas x hasta 100 características) y no el modelo.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de contexto; el entrenamiento se realizó en 4x H100/A100, pero la inferencia del checkpoint es muy ligera.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 en adelante), aunque no se han publicado mediciones.
- Opciones de despliegue: paquete `tabicl==2.2.0` con el parche `looped_patch.py` aplicado antes de construir el modelo; el repo incluye `inference.py` como cargador y demo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etapa ICL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tabloop/looped-tabiclv2-regression-stage1-500k | 10,4M | tablas de 1.024 filas | 4 bloques atados, k aplicaciones | BSD-3-Clause | Hugging Face |
| tejasvaidhya/tabiclv2-regression-replication-stage1-500k | no disponible (replicación de 12 bloques sin atar) | tablas de 1.024 filas | 12 bloques distintos, 1 aplicación | no disponible | Hugging Face |
| TabICLv2 regresor oficial | 28,5M | no disponible | 12 bloques distintos, 1 aplicación | no disponible | paquete `tabicl` |

El rendimiento comparado no está disponible: el autor no publica cifras de benchmark para esta release ni para la replicación sin atar en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el stage 1 aislado no es un buen regresor en tablas reales, porque solo se entrena con tablas de 1.024 filas; no debe desplegarse en producción sin una etapa posterior.
- No se han publicado métricas de calidad ni benchmarks, por lo que no hay evidencia cuantitativa de que el atado de pesos preserve el rendimiento del modelo original.
- El checkpoint de 4 bloques no carga en el modelo estándar de 12 bloques del paquete `tabicl`: es obligatorio instalar `looped_patch.py` antes de construir el modelo.
- El estado del optimizador está eliminado de los checkpoints, lo que impide reanudar el entrenamiento exactamente donde se dejó sin reinicializar el optimizador.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantía; conviene revisar las condiciones de los datos y del prior graph-SCM subyacente.
- Sesgos conocidos: no documentados, pero al entrenarse exclusivamente con el prior sintético graph-SCM, el modelo puede no representar bien distribuciones de tablas reales.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones mal calibradas fuera de la distribución del prior de entrenamiento.
- Limitaciones de idioma: no aplicable; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-regression-stage1-500k
- Replicación sin atar de referencia: https://huggingface.co/tejasvaidhya/tabiclv2-regression-replication-stage1-500k
- Paquete `tabicl` (versión 2.2.0 requerida): no disponible en la información proporcionada
- Paper de TabICLv2: no disponible en la información proporcionada
- Repositorio del trainer TabLoop: no disponible en la información proporcionada
