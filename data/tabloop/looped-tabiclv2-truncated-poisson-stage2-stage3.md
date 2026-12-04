# Tabloop/looped-tabiclv2-truncated-poisson-stage2-stage3

## Resumen

Looped TabICLv2 (TabLoop) es un clasificador tabular basado en aprendizaje en contexto (ICL) que sustituye la etapa ICL de TabICLv2 por 4 bloques transformer con pesos compartidos aplicados k veces, dando una profundidad efectiva de 4k. Desarrollado por Tabloop (autor `tejasvaidhya`), este repositorio contiene los checkpoints finales de las etapas 2 y 3 del entrenamiento con un calendario de profundidad basado en una distribución de Poisson truncada. El modelo resuelve clasificación tabular sin entrenamiento específico por tarea: se le pasan filas de entrenamiento y predicción como contexto y devuelve probabilidades por clase.

Frente al TabICLv2 original con 12 bloques no atados (27,6M parámetros), esta variante reduce el coste a 10,4M parámetros mediante atado de pesos, manteniendo una profundidad efectiva ajustable en inferencia. La innovación clave es que k es un hiperparámetro libre en tiempo de inferencia, lo que permite intercambiar latencia por precisión sin reentrenar. Con k=8 tras la etapa 3 alcanza un Elo de 1611 en TabArena, superando ligeramente al TabICLv2 oficial (1602) y al baseline no atado (1533).

El modelo es relevante para quienes despliegan clasificación tabular de altas prestaciones con un footprint de parámetros reducido y control explícito del coste computacional en inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con pesos atados (looped transformer), 4 bloques aplicados k veces, inyección de entrada antes de cada aplicación tras la primera; etapas de columna y fila sin cambios respecto a TabICLv2 |
| Parámetros totales | 10,4M (baseline no atado de 12 bloques: 27,6M) |
| Parámetros activos | no disponible (no es MoE; el atado de pesos reduce el total, no los activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en bf16 para entrenamiento; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.ckpt` (state_dict, config, curr_step); scripts `.py` y JSON de configuración |

## Arquitectura y entrenamiento

La arquitectura parte de TabICLv2, un transformer para clasificación tabular mediante ICL. En esta variante, la etapa ICL se reemplaza por 4 bloques con pesos compartidos aplicados k veces (profundidad efectiva 4k), con inyección de la entrada antes de cada aplicación a partir de la primera. El modelo se inicializa desde el checkpoint looped de etapa 1 (`tejasvaidhya/looped-tabiclv2-stage1-500k`, 500K pasos con k ~ U{2,3,4}) y sigue las recetas y priors de las etapas 2 y 3 de TabICLv2.

El entrenamiento usa un calendario de profundidad de Poisson truncada: k − 2 ~ Poisson(3,2048) truncado a k ∈ {2,…,8} y renormalizado (media exactamente 5), muestreado por micro-lote. La etapa 2 consta de 40.000 pasos con LR 1e-4 (Muon + AdamW), warmup 800, schedule coseno, gradient clip 10; la etapa 3 de 10.000 pasos con LR 2e-5, warmup 200, coseno y gradient clip 1. Cada paso calcula entropía cruzada a profundidad k con retropropagación truncada por los últimos 8 bucles, peso de consistencia latente lambda = 0, weight decay 0,1 y autocast bf16. Ambas etapas se ejecutaron en una H100, con 64 tablas por paso y las mismas tablas de entrenamiento (semilla 42) que el resto del estudio.

## Capacidades

- Clasificación tabular mediante aprendizaje en contexto: se ajusta pasando `X_train`, `y_train` y prediciendo sobre `X_test` con `predict_proba`.
- Profundidad ajustable en inferencia (k libre), permitiendo balancear precisión y coste computacional.
- Manejo de datasets tabulares heterogéneos con las etapas de columna y fila de TabICLv2.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Clasificación tabular en producción con restricciones de memoria: al tener 10,4M parámetros, puede desplegarse en entornos con recursos limitados donde un baseline de 27,6M sería excesivo.
- Predicción de riesgo en datos clínicos tabulares: el demo sobre breast cancer alcanza accuracy 0,9649 y ROC AUC 0,9946 con k=8, adecuado para prototipos de triaje.
- Scoring de crédito y detección de fraude: clasificación binaria sobre features tabulares sin reentrenamiento por cliente, usando el conjunto de entrenamiento como contexto ICL.
- Segmentación de clientes y churn: clasificación multiclase sobre tablas de comportamiento, ajustando k para equilibrar latencia y precisión según el volumen de peticiones.
- Benchmarking de investigación en ICL tabular: comparación de calendarios de profundidad (uniforme, spread-out, Poisson truncada) sobre TabArena y TALENT.
- Despliegue con control de latencia: reducir k a 2 o 5 en entornos de baja latencia aceptando la caída de Elo documentada (1470 en k=2 frente a 1611 en k=8, etapa 3).
- Evaluación de modelos tabulares en pipelines de AutoML: integración como estimador con interfaz scikit-learn (`fit`, `predict_proba`).

## Benchmarks y rendimiento

TabArena (38 datasets de clasificación, 594 splits; Elo con IC 95% sobre un tablero de 121 métodos; TabICLv2 oficial = 1602; baseline no atado = 1512 tras etapa 2 y 1533 tras etapa 3):

| Etapa | k = 2 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|
| 2 | 1452 (+42/-43) | 1590 (+55/-53) | 1580 (+52/-47) | 1565 (+47/-41) | 1489 (+42/-39) |
| 3 | 1470 (+39/-42) | 1611 (+72/-57) | 1606 (+63/-51) | 1592 (+53/-44) | 1510 (+40/-36) |

TALENT (200 datasets de clasificación, accuracy media en test; baseline no atado 0,8439 tras etapa 2 y 0,8446 tras etapa 3):

| Etapa | k = 2 | k = 5 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|---|
| 2 | 0,8389 | 0,8459 | 0,8460 | 0,8460 | 0,8458 | 0,8445 |
| 3 | 0,8389 | 0,8460 | 0,8463 | 0,8464 | 0,8461 | 0,8451 |

Demo breast cancer (stage3-10k.ckpt, k=8, tabicl==2.1.1): accuracy 0,9649, ROC AUC 0,9946.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 10,4M parámetros en bf16 el peso ronda los 21 MB, por lo que el cuello de botella es el contexto tabular, no el modelo.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia cabe holgadamente en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente memoria para el contexto (no se documenta el mínimo exacto).
- Opciones de despliegue: librería `tabicl==2.1.1` con `inference.py` incluido; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles; dependen de k y del tamaño del contexto tabular.

## Comparativa con modelos similares

| Modelo | Parámetros | Profundidad | TabArena (Elo) | TALENT (acc.) | Licencia |
|---|---|---|---|---|---|
| TabLoop Poisson truncada (etapa 3, k=8) | 10,4M | 4 bloques atados × k | 1611 | 0,8463 | BSD-3-Clause |
| Baseline no atado 12 bloques (etapa 3) | 27,6M | 12 bloques | 1533 | 0,8446 | no disponible |
| TabICLv2 oficial | no disponible | no disponible | 1602 | no disponible | no disponible |
| TabLoop uniforme / spread-out | 10,4M (mismo esquema) | 4 bloques atados × k | no disponible en esta ficha | no disponible | BSD-3-Clause |

## Limitaciones y advertencias

- Modelo exclusivamente tabular: no procesa texto, imagen ni audio; no debe evaluarse con métricas de LLM.
- Los sesgos dependen de las tablas de entrenamiento (generador semilla 42) y de los priors de TabICLv2; no se documenta un análisis de sesgos por subgrupo.
- Riesgo de sobreajuste al contexto ICL si el conjunto de entrenamiento pasado es pequeño o está desbalanceado.
- La precisión cae de forma notable con k bajo (Elo 1470 en k=2 frente a 1611 en k=8), por lo que reducir profundidad tiene coste medible.
- El calendario de Poisson truncada se validó con semilla 42; la reproducibilidad con otras semillas no está documentada.
- Licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar los términos completos antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- Los checkpoints se distribuyen como `.ckpt` con `state_dict`; requieren instalar el parche `looped_patch.py` antes de construir el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-truncated-poisson-stage2-stage3
- Checkpoint etapa 1: https://huggingface.co/tejasvaidhya/looped-tabiclv2-stage1-500k
- Baseline no atado etapas 2-3: https://huggingface.co/tejasvaidhya/tabiclv2-replication-stage2-stage3
- Variante con calendario uniforme: https://huggingface.co/tejasvaidhya/looped-tabiclv2-uniform-stage2-stage3
- Variante con calendario spread-out: https://huggingface.co/tejasvaidhya/looped-tabiclv2-spread-out-stage2-stage3
- Colección Tabloop (clasificación, etapas 2-3): https://huggingface.co/collections/tejasvaidhya/tabloop-classification-stage-2-3-6adc3afb82865d0567538ee5
