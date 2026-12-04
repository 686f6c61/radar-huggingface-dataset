# Tabloop/tabiclv2-regression-replication-stage2-stage3

## Resumen

TabICLv2 regressor (réplica de TabLoop) es un modelo de regresión tabular basado en in-context learning (ICL) que reproduce desde cero el regresor oficial TabICLv2. Lo desarrolla TabLoop (publicado bajo la cuenta `tejasvaidhya`) y se distribuye con licencia BSD-3-Clause. El modelo resuelve el problema de la predicción sobre datos tabulares sin entrenamiento específico por tarea: se le pasa un conjunto de entrenamiento en el contexto y predice directamente sobre nuevas filas, eliminando el ajuste de hiperparámetros y el reentrenamiento por dataset.

Arquitectónicamente es un transformer de 28,54 millones de parámetros con 12 bloques ICL distintos aplicados una sola vez, embeddings de objetivo, LayerNorm sin sesgo y una cabeza de 999 cuantiles. El repositorio contiene los checkpoints de las etapas 2 (40K pasos) y 3 (10K pasos) de un recetario de tres etapas, siendo `stage3-10k.ckpt` el modelo final. Es relevante porque demuestra que una receta de entrenamiento reproducible con hardware modesto (8x A100 80GB en dos nodos) puede igualar o superar ligeramente al regresor oficial en el benchmark TabArena.

El modelo se publica como pesos en formato de checkpoint propio (`.ckpt`) compatible con el paquete público `tabicl==2.2.0` y con TabLoop, no como safetensors ni GGUF. Su tamaño de repositorio es de 5,7 GB e incluye checkpoints intermedios cada 1.000 pasos de ambas etapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 12 bloques ICL aplicados una vez, embeddings de objetivo, LayerNorm sin sesgo y cabeza de 999 cuantiles |
| Parametros totales | 28,54 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Filas por tabla: 400-10.240 en etapa 2; 400-60.000 en etapa 3; cuota de contexto del 79-81 % |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico-tabular, sin procesamiento de lenguaje natural) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Checkpoint `.ckpt` con `config`, `state_dict` y `curr_step` (formato oficial TabICLv2); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura oficial de TabICLv2: 12 bloques ICL distintos aplicados una sola vez sobre el contexto de entrenamiento, embeddings de objetivo, LayerNorm sin sesgo y una cabeza que emite 999 cuantiles, entrenada con pérdida pinball sobre esos 999 cuantiles. El prior de entrenamiento es el graph-SCM oficial de TabICLv2 (código público de `tabicl` 2.2.0) con ambos filtros de aprendibilidad y entre 1 y 100 características.

El entrenamiento se realizó en tres etapas con el recetario oficial (`scripts/train_v2_reg_stage{1,2,3}.sh` de `soda-inria/tabicl`). La etapa 1 (500.000 pasos, inicialización aleatoria) se publica en un repositorio aparte. La etapa 2 (40.000 pasos, inicializada desde la etapa 1 con optimizador nuevo) usa 400-10.240 filas por tabla en escala log-uniforme, cuota de contexto del 79-81 %, LR pico de 1e-4 con warmup de 400 pasos, Muon en todos los parámetros, gradient clip 10 y atención en fp16 q/k/v con loss scaling (equivalente a la ruta oficial FA3). La etapa 3 (10.000 pasos, inicializada desde la etapa 2 con optimizador nuevo) amplía el rango a 400-60.000 filas, LR pico de 2e-5 con warmup de 100 pasos y gradient clip 1. Comunes: 64 tablas por paso, schedule coseno hasta 1e-7, momento Muon 0,9, weight decay 0,01, fp32 con matmuls TF32 y semilla 43. Se entrenó en 8x A100 80GB repartidas en dos nodos.

## Capacidades

- Regresión tabular mediante in-context learning: predice sobre nuevas filas a partir de un conjunto de entrenamiento pasado en el contexto, sin ajuste de hiperparámetros por tarea.
- Predicción cuantílica: la cabeza de 999 cuantiles permite obtener intervalos de predicción además de la estimación puntual.
- Manejo de tablas de hasta 60.000 filas en la etapa 3 (hasta 10.240 en la etapa 2).
- Soporte de 1 a 100 características por tabla, según el prior de entrenamiento.
- Compatibilidad con el paquete público `tabicl==2.2.0` y con el ecosistema TabLoop (conversión de checkpoints y `TabLoopRegressor`).
- No dispone de tool calling, function calling, capacidades de agente, multilingües ni de visión o audio: es un modelo puramente numérico-tabular.

## Casos de uso

- Predicción de precios o valoraciones: se pasa al modelo un conjunto histórico de inmuebles con características y precio, y predice sobre nuevas filas sin entrenar un modelo específico, gracias al ICL sobre contextos de hasta 60.000 filas.
- Estimación de demanda o ventas: útil en series tabulares agregadas por producto y periodo, donde el modelo puede ingerir el histórico completo en el contexto y generar predicciones puntuales y cuantílicas para planificación de stock.
- Scoring de riesgo crediticio: el modelo produce una estimación puntual y una distribución cuantílica que permite fijar umbrales de decisión con intervalos de confianza, sin reentrenamiento por cartera.
- Predicción de tiempos de entrega o duración de procesos: con tablas de cientos a miles de filas y decenas de variables operativas, el modelo se ajusta en el contexto y predice la variable objetivo continua.
- Evaluación rápida de datasets en investigación: al no requerir entrenamiento por tarea, sirve como baseline fuerte en experimentos de regresión tabular y en la comparación con métodos clásicos (gradient boosting, etc.).
- Prototipado de pipelines de datos: integrable vía Python con `tabicl==2.2.0` o TabLoop para validar rápidamente la viabilidad de un problema de regresión antes de invertir en un modelo dedicado.
- Benchmarking reproducible: los checkpoints intermedios cada 1.000 pasos permiten estudiar curvas de aprendizaje y reproducir los resultados de TabArena publicados por el autor.

## Benchmarks y rendimiento

Resultados en TabArena (regresión, 13 datasets; Elo con IC del 95 %):

| Configuracion | Board | Nuestro modelo | Regresor oficial, mismo wrapper | TabICLv2 (entrada de TabArena) |
|---|---|---|---|---|
| Etapa 2 (40K), TabArena completo (todos los splits) | Oct-2026, 102 métodos | 1784 (+248/-195), #18 | 1670 | 1688 |
| Etapa 2 (40K), TabArena completo | Jul-2026, 78 métodos | 1754 (+314/-185), #3 | 1648 | 1666 |
| Etapa 2 (40K), Lite (primer split) | Oct-2026, 102 métodos | 1862 (+328/-216), #20 | 1745 | 1714 |
| Etapa 2 (40K), Lite | Jul-2026, 78 métodos | 1824 (+390/-209), #7 | 1718 | 1688 |
| Etapa 3 (10K), Lite | Jul-2026, 78 métodos | 1776 (+419/-192), #8 | 1718 | 1686 |

Evolución de la etapa 2 en Lite durante el entrenamiento (board de Jul-2026): 6K 1768, 10K 1780, 20K 1780, 30K 1809, 40K 1824. La etapa 3 no se ha puntuado aún en TabArena completo. Con 13 datasets los intervalos son amplios y el autor indica que la comparación etapa 2 frente a etapa 3 debe leerse como un empate.

Comprobaciones de release: el código oficial de `tabicl` sobre cada checkpoint final convertido reproduce TabLoop sobre los pesos originales (diferencia relativa máxima de cuantil de 2,1e-06 en etapa 2 y 2,6e-06 en etapa 3). Demo de diabetes con `tabicl==2.2.0` / TabLoop: etapa 2 56,24 / 56,24; etapa 3 56,34 / 56,34 (el regresor oficial: 55,48 de RMSE).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,54 M de parámetros el peso del modelo es de decenas de MB, pero el consumo real depende del tamaño de la tabla pasada en contexto (hasta 60.000 filas en etapa 3), que domina el uso de memoria.
- GPU recomendadas: el entrenamiento usó 8x A100 80GB en dos nodos; para inferencia no se especifican requisitos mínimos.
- GPU de consumo: no disponible; por el tamaño del modelo (28,54 M de parámetros) es plausible que quepa en GPUs de consumo, pero el autor no lo confirma.
- Opciones de despliegue: paquete público `tabicl==2.2.0` (con scikit-learn y huggingface_hub) o TabLoop mediante `load_tabicl_checkpoint` y `TabLoopRegressor`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (filas) | TabArena Lite (Jul-2026, 78 métodos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2 regressor (réplica TabLoop, etapa 3) | 28,54 M | 400-60.000 | 1776 (#8) | BSD-3-Clause | Hugging Face |
| Regresor oficial TabICLv2, mismo wrapper | 28,54 M (arquitectura oficial) | no disponible | 1718 | no disponible en la informacion | Hugging Face (`jingang/TabICL`) |
| TabICLv2 (entrada de TabArena) | no disponible | no disponible | 1686 | no disponible en la informacion | TabArena |

El modelo replica la arquitectura y la receta oficiales, por lo que la comparación relevante es frente al regresor oficial y a la entrada de TabArena; en Lite (Jul-2026) la réplica obtiene 1776 frente a 1718 y 1686 respectivamente.

## Limitaciones y advertencias

- Los intervalos de confianza de TabArena con 13 datasets son amplios; el autor advierte de que la diferencia entre etapa 2 y etapa 3 debe interpretarse como un empate.
- La etapa 3 no se ha evaluado en TabArena completo, solo en Lite.
- El modelo está pensado exclusivamente para regresión tabular numérica; no procesa texto, imágenes ni audio.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo numérico, el riesgo relevante es la extrapolación fuera de la distribución del prior de entrenamiento (1-100 características, hasta 60.000 filas).
- La licencia BSD-3-Clause permite uso comercial con atribución y sin garantías; conviene revisar los términos exactos del paquete `tabicl` y de los datos de entrenamiento.
- Los checkpoints están en formato `.ckpt` propietario del ecosistema TabICL/TabLoop, no en safetensors ni GGUF, lo que limita su uso fuera de esas herramientas.
- Los ficheros `train_config_stage{2,3}.yaml` no registran la cabeza de cuantiles; el autor indica que el `config` del checkpoint es la fuente autoritativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/tabiclv2-regression-replication-stage2-stage3
- Repositorio de la etapa 1: https://huggingface.co/tejasvaidhya/tabiclv2-regression-replication-stage1-500k
- Colección Tabloop (Regression): Stage-2/3: https://huggingface.co/collections/tejasvaidhya/tabloop-regression-stage-2-3-6adc57418a9fcd3cba7667c6
- Modelo oficial TabICL: https://huggingface.co/jingang/TabICL
- Recetario de entrenamiento (soda-inria/tabicl): https://github.com/soda-inria/tabicl
