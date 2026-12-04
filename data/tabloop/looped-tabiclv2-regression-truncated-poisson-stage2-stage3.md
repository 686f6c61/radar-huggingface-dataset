# Tabloop/looped-tabiclv2-regression-truncated-poisson-stage2-stage3

## Resumen

Looped TabICLv2 regressor (stages 2-3, truncated Poisson depth schedule) es un modelo de regresión tabular desarrollado por Tabloop. Se trata de una variante "looped" del regresor oficial TabICLv2, en la que la etapa de in-context learning (ICL) aplica un mismo conjunto de 4 bloques transformer un número variable de veces k mediante weight tying e input injection. El resultado es un modelo de 11,4M parámetros frente a los 28,5M del regresor oficial, con una reducción de tamaño sustancial manteniendo el rendimiento.

El modelo parte del checkpoint de stage 1 publicado por tejasvaidhya y se continúa entrenando con la receta oficial de regresión de TabICLv2 bajo el trainer TabLoop. Durante los stages 2 y 3 el número de bucles se muestrea por forward pass siguiendo una Poisson truncada, de modo que en inferencia k actúa como un dial libre; el valor por defecto k = 5 es el que mejor resultado obtiene en TabArena.

Su relevancia radica en que demuestra que un transformer con pesos compartidos y profundidad efectiva variable puede igualar o superar a una réplica no atada de 12 bloques (28,5M) en la suite TabArena, con un Elo de 1732 frente a 1721, y con una fracción de los parámetros. Está pensado para predicción sobre datos tabulares mediante in-context learning, sin reentrenamiento por dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques ICL atados (4 bloques únicos aplicados k veces), input injection y truncated BPTT |
| Parametros totales | 11,4M |
| Parametros activos | no disponible (no es MoE; el cómputo efectivo depende de k) |
| Longitud de contexto | no disponible (el entrenamiento usa tablas de 400 a 60.000 filas en stage 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints `.ckpt` en formato oficial del regresor TabICLv2 (`icl_num_blocks: 4`), con `looped_patch.py` y `looped_config.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de in-context learning para regresión tabular en el que la etapa ICL consta de 4 bloques transformer distintos que se aplican k veces con weight tying e input injection entre aplicaciones. El entrenamiento usa truncated backpropagation through time sobre las últimas 8 aplicaciones del bucle. El número de bucles se muestrea por forward pass como k - 2 ~ Poisson(3,20) truncada a k en {2, ..., 8}, con media 5, lo que convierte a k en un parámetro ajustable en inferencia.

El stage 2 parte del checkpoint looped de stage 1 (500K pasos) y se entrena durante 40.000 pasos con 400 de warmup, scheduler coseno de 1e-4 a 1e-7, 64 tablas por paso y tablas de 400 a 10.240 filas. El stage 3 parte del stage 2 y se entrena 10.000 pasos más ampliando el rango de tablas hasta 60.000 filas. El optimizador es Muon sobre todos los parámetros con weight decay 0,01 y clip 10, en fp32 con atención en fp16 y dynamic loss scaling. Cada ejecución se realizó en una única H100 de 80 GB.

## Capacidades

- Regresión tabular mediante in-context learning: predice una variable objetivo continua a partir de un conjunto de tablas de contexto, sin ajuste de pesos por dataset.
- Profundidad efectiva ajustable en inferencia mediante el parámetro `--loops` (k), con valor por defecto 5.
- Manejo de tablas de muy distinto tamaño, desde cientos hasta decenas de miles de filas (hasta 60.000 en entrenamiento).
- Compatibilidad con el paquete público `tabicl` 2.2.0 aplicando el parche incluido; diferencia relativa máxima verificada de 3,1e-06 frente al runtime nativo de TabLoop (k = 3).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo exclusivamente numérico-tabular.
- No dispone de modo thinking ni de generación de texto.

## Casos de uso

- Predicción de siniestralidad en seguros: usar la tabla histórica de pólizas como contexto ICL y predecir la severidad esperada de nuevas pólizas, aprovechando la capacidad de manejar tablas de decenas de miles de filas sin reentrenar.
- Estimación de demanda y series agregadas: alimentar el modelo con tablas de ventas históricas por producto y región para obtener predicciones puntuales, ajustando k según el tamaño y la complejidad del contexto.
- Scoring de riesgo crediticio en entornos con pocos datos etiquetados: el in-context learning permite incorporar nuevos conjuntos de contexto sin reentrenamiento, lo que simplifica la validación y el despliegue por cliente.
- Regresión en pipelines de investigación con TabArena o TALENT: evaluar y comparar variantes de modelos tabulares usando el checkpoint como baseline looped de referencia en las 13 tareas de TabArena o los 100 datasets de TALENT.
- Predicción de precios inmobiliarios: introducir como contexto tablas de características de inmuebles y precios de venta para estimar el valor de nuevas propiedades, con la ventaja de que el modelo no requiere ajuste por ciudad o segmento.
- Modelado de experimentos científicos con datos tabulares: estimar variables continuas (rendimiento, concentración, tiempos) a partir de tablas de mediciones previas, ajustando k para equilibrar coste computacional y precisión.
- Prototipado rápido de modelos de regresión en producción: al ser un modelo de 11,4M parámetros con licencia BSD-3-Clause, puede integrarse en servicios de inferencia ligeros sin las restricciones de licencia de otros modelos tabulares.

## Benchmarks y rendimiento

Resultados publicados en la model card (stage 3 final, TabArena regression, 13 datasets y 222 splits, caché TabArena 698b3d92):

| Modelo | TabArena Elo | TALENT win rate |
|---|---|---|
| Este modelo, k = 5 | 1732 (+324/-153) | 62 % |
| Looped, truncated Poisson k=5 | 1732 | 62 % |
| Réplica no atada de 12 bloques (28,5M) | 1721 | 64 % |
| Looped, U{2,3,4} k=4 | 1709 | 58 % |
| Looped, U{2,3,4} k=3 | 1704 | 53 % |
| Looped, U{2..8} k=4 | 1695 | 50 % |
| Control no atado de 4 bloques, k=1 | 1654 | 41 % |

El win rate de TALENT es la tasa de victorias por RMSE por pares sobre 100 datasets de regresión de TALENT frente a {untied, control, U{2,3,4} k=2/3/4}. El R2 medio en TALENT de este modelo en su mejor k es 0,722. RMSE en diabetes por k: k=2 56,63; k=3 56,53; k=4 56,67; k=8 56,55.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,4M parámetros el modelo es muy ligero, aunque el consumo real depende del tamaño de la tabla de contexto y del número de bucles k.
- GPU recomendadas: el entrenamiento se realizó en una H100 de 80 GB por ejecución; para inferencia no se especifican requisitos, pero por tamaño cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con suficiente memoria para el contexto tabular; no se publican cifras concretas.
- Opciones de despliegue: paquete público `tabicl` 2.2.0 con `looped_patch.py` aplicado, o el runtime nativo de TabLoop; `inference.py` incluido aplica el parche automáticamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen linealmente de k y del número de filas de la tabla de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TabArena Elo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (k=5) | 11,4M | no disponible (tablas hasta 60.000 filas en entrenamiento) | 1732 | BSD-3-Clause | Hugging Face |
| Réplica no atada de 12 bloques | 28,5M | no disponible | 1721 | no disponible | checkpoint de referencia en la model card |
| Looped U{2,3,4} k=4 | no disponible | no disponible | 1709 | no disponible | variante del mismo autor |
| Control no atado de 4 bloques, k=1 | no disponible | no disponible | 1654 | no disponible | variante del mismo autor |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en regresión tabular; no genera texto, código ni admite tareas de razonamiento lingüístico.
- El rendimiento depende del valor de k elegido en inferencia; la model card solo valida k = 5 como mejor opción en TabArena, y el comportamiento fuera del rango {2, ..., 8} no está documentado.
- Requiere aplicar `looped_patch.py` antes de construir el modelo con el paquete público `tabicl`; sin el parche la arquitectura no coincide con los pesos.
- Los checkpoints incluyen únicamente el estado del modelo con el optimizador eliminado; no se documentan conversiones a safetensors ni GGUF.
- No se publican datos sobre sesgos, calibración ni robustez frente a distribuciones fuera del entrenamiento; la evaluación se limita a TabArena y TALENT.
- No hay información sobre idiomas ni datos textuales, por lo que no aplica el análisis de sesgo lingüístico.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones de los checkpoints de origen (stage 1 de tejasvaidhya) antes de redistribuir.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-regression-truncated-poisson-stage2-stage3
- Checkpoint de stage 1 de origen: https://huggingface.co/tejasvaidhya/looped-tabiclv2-regression-stage1-500k
- Paquete `tabicl` (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- TabArena (referenciada en la model card): no disponible como enlace directo en la información proporcionada
- TALENT (referenciado en la model card): no disponible como enlace directo en la información proporcionada
