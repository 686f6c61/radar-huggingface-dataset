# Tabloop/looped-tabiclv2-regression-u28-stage2-stage3

## Resumen

Looped TabICLv2 regressor (stages 2-3, schedule de profundidad uniforme U{2..8}) es un checkpoint de investigación publicado por Tabloop para regresión tabular mediante in-context learning. Parte del modelo base TabICLv2 en su receta oficial de regresión y aplica una modificación estructural: en lugar de 12 bloques transformer independientes, encadena solo 4 bloques distintos aplicados k veces con weight tying e inyección de entrada (looped transformer), reduciendo el tamaño de 28,5M a 11,4M parámetros.

El modelo se entrena en tres etapas; este repositorio contiene los checkpoints de la etapa 2 (40.000 pasos) y la etapa 3 (10.000 pasos), continuando desde el checkpoint de etapa 1 de 500.000 pasos del autor tejasvaidhya. Durante las etapas 2 y 3 el número de aplicaciones del bucle se muestrea por forward pass como k ~ U{2,...,8} (media 5), lo que convierte a k en un dial libre en inferencia (por defecto k = 4, el mejor valor en TabArena).

Es relevante porque demuestra que un transformer con pesos atados y profundidad recurrente puede acercarse al rendimiento de una réplica no atada de 12 bloques (28,5M) en regresión tabular, con menos de la mitad de parámetros. En TabArena obtiene un Elo de 1695 con k = 4 y una tasa de victoria del 50 % en TALENT frente a los controles del estudio. El repositorio es de 2,3 GB e incluye checkpoints intermedios cada 1.000 pasos, configuraciones de entrenamiento y un parche de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con in-context learning y bucle de pesos atados (looped transformer); 4 bloques distintos aplicados k veces con inyección de entrada |
| Parametros totales | 11,4M (modelo oficial de regresión TabICLv2: 28,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el modelo opera sobre tablas de 400 a 60.000 filas en entrenamiento (etapa 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico-tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints `.ckpt` en formato oficial del regresor TabICLv2 (`icl_num_blocks: 4`), sin optimizador; requiere `looped_patch.py` y `looped_config.json` sobre el paquete público `tabicl` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de in-context learning para regresión tabular en el que la etapa ICL mantiene 4 bloques transformer distintos aplicados k veces con weight tying e inyección de entrada, en lugar de los 12 bloques independientes del TabICLv2 oficial. El entrenamiento usa truncated BPTT sobre las últimas 8 aplicaciones del bucle y muestrea k ~ U{2,...,8} (media 5) en cada forward pass, lo que permite variar la profundidad efectiva en inferencia sin reentrenar.

La etapa 2 parte del checkpoint de etapa 1 (500.000 pasos) y ejecuta 40.000 pasos con 400 de warmup, scheduler coseno de 1e-4 a 1e-7, 64 tablas por paso y tablas de 400 a 10.240 filas. La etapa 3 parte de la etapa 2 y ejecuta 10.000 pasos con tablas de 400 a 60.000 filas. El optimizador es Muon en todos los parámetros con weight decay 0,01 y clipping 10, en fp32 con atención en fp16 y escalado dinámico de pérdida. Cada ejecución se realizó en una H100 de 80 GB. La equivalencia numérica con el paquete público `tabicl` 2.2.0 más el parche está verificada con una diferencia relativa máxima de 3,1e-06 para k = 3.

## Capacidades

- Regresión tabular supervisada mediante in-context learning: predice una variable objetivo continua a partir de un conjunto de filas de contexto y filas de consulta, sin ajuste de pesos por dataset.
- Profundidad ajustable en inferencia mediante el dial `--loops` (k), con valor por defecto k = 4.
- Manejo de tablas de hasta 60.000 filas en la etapa de entrenamiento final.
- Generalización entre datasets: el mismo checkpoint se evalúa en 13 datasets de TabArena (222 splits) y 100 datasets de regresión de TALENT.
- No soporta tool calling, function calling, agentes, multimodalidad ni generación de texto: es un modelo numérico-tabular.
- Capacidades multilingües: no aplica; el modelo no procesa lenguaje natural.

## Casos de uso

- Predicción de precios o valoraciones: dadas tablas históricas con variables numéricas y categóricas codificadas, el modelo estima la variable continua objetivo en inferencia sin reentrenamiento, aprovechando el esquema de in-context learning.
- Modelado de riesgo crediticio en prototipos: con un conjunto de contexto de solicitudes etiquetadas, se obtienen puntuaciones continuas de impago para nuevas solicitudes, útil para comparar rápidamente contra baselines tipo gradient boosting.
- Forecasting de demanda a nivel de SKU: se alimenta el modelo con series históricas tabuladas y covariables, y se generan predicciones puntuales por producto, ajustando k para equilibrar coste y precisión.
- Evaluación comparativa de arquitecturas: sirve como referencia reproducible para estudiar el efecto del weight tying y la profundidad recurrente frente a transformers no atados en datos tabulares.
- Investigación en eficiencia de parámetros: con 11,4M parámetros frente a 28,5M del modelo oficial, es adecuado para experimentos sobre compresión y recurrencia en modelos tabulares.
- Estimación de variables físicas o industriales: en entornos con tablas de sensores y mediciones, el modelo puede predecir magnitudes continuas a partir de contexto etiquetado, integrándose en pipelines de scikit-learn mediante el paquete `tabicl`.
- Selección de hiperparámetros de profundidad: el dial k permite desplegar una variante más barata (k = 2) o más precisa (k = 4 u 8) según la latencia objetivo, con diferencias medidas pequeñas en RMSE (por ejemplo, 56,36 con k = 2 frente a 56,56 con k = 4 en diabetes).

## Benchmarks y rendimiento

Resultados de la etapa 3 final en TabArena (13 datasets de regresión, 222 splits) y TALENT (100 datasets de regresión):

| Modelo | TabArena Elo | Tasa de victoria TALENT |
|---|---|---|
| Este modelo, k = 4 | 1695 (+318/-148) | 50 % |
| Looped, Poisson truncada k = 5 | 1732 | 62 % |
| Réplica no atada de 12 bloques (28,5M) | 1721 | 64 % |
| Looped, U{2,3,4} k = 4 | 1709 | 58 % |
| Looped, U{2,3,4} k = 3 | 1704 | 53 % |
| Looped, U{2..8} k = 4 | 1695 | 50 % |
| Control no atado de 4 bloques, k = 1 | 1654 | 41 % |

La tasa de victoria TALENT es el porcentaje de victorias por RMSE por pares frente a {no atado, control, U{2,3,4} k=2/3/4}. El R2 medio en TALENT de este modelo en su mejor k es 0,713. RMSE en diabetes según k: k = 2, 56,36; k = 3, 56,66; k = 4, 56,56; k = 8, 56,55.

## Requisitos de hardware

- El entrenamiento se realizó en una H100 de 80 GB por ejecución; el repositorio ocupa 2,3 GB e incluye checkpoints intermedios cada 1.000 pasos.
- VRAM de inferencia estimada: no disponible en la información proporcionada; con 11,4M parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque el consumo real depende del tamaño de la tabla de contexto.
- GPU recomendadas: cualquier GPU con suficiente memoria para la tabla de contexto; una H100 80GB fue la unidad de entrenamiento, y para tablas grandes conviene una GPU de datacenter (A100, H100) por memoria, no por parámetros.
- Cabe en GPU consumer: sí, por tamaño de parámetros; el límite práctico es la memoria necesaria para procesar tablas de hasta 60.000 filas.
- Despliegue: paquete `tabicl` 2.2.0 con `looped_patch.py` y `looped_config.json` aplicados antes de construir el modelo; `inference.py` del repositorio aplica el parche automáticamente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Profundidad | TabArena Elo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo, k = 4 | 11,4M | 4 bloques atados, k variable | 1695 | BSD-3-Clause | Hugging Face (Tabloop) |
| Looped TabICLv2, Poisson truncada k = 5 | 11,4M (misma familia) | 4 bloques atados | 1732 | BSD-3-Clause | Hugging Face (familia Tabloop) |
| Réplica no atada de 12 bloques | 28,5M | 12 bloques independientes | 1721 | BSD-3-Clause | TabICLv2 oficial |
| Control no atado de 4 bloques, k = 1 | no disponible | 4 bloques, una aplicación | 1654 | BSD-3-Clause | Estudio Tabloop |

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Requiere aplicar un parche (`looped_patch.py`) sobre el paquete público `tabicl` antes de construir el modelo; sin el parche, los checkpoints no son cargables en el formato estándar.
- El rendimiento depende del dial k; el valor por defecto (k = 4) no es el mejor de la familia: la variante con Poisson truncada k = 5 obtiene 1732 de Elo y 62 % de victoria en TALENT.
- Los checkpoints están guardados sin optimizador, por lo que no permiten reanudar el entrenamiento tal cual.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de la distribución tabular de entrenamiento; al ser un regresor numérico, el riesgo principal es el sobreajuste al contexto y la degradación con tablas fuera del rango de 400 a 60.000 filas.
- No hay información sobre cuantización, latencia ni requisitos de memoria de inferencia; cualquier despliegue en producción requiere medición propia.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero el modelo base TabICLv2 y el paquete `tabicl` pueden tener condiciones adicionales que deben verificarse por separado.
- Los resultados de benchmarks provienen del propio autor y de una caché de TabArena (698b3d92); no se han replicado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-regression-u28-stage2-stage3
- Checkpoint de etapa 1: https://huggingface.co/tejasvaidhya/looped-tabiclv2-regression-stage1-500k
- Paquete `tabicl` (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
