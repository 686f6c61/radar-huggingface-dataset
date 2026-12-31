# PotoSacho/epicl

## Resumen
EpICL (Epistemic Tabular Foundation Models for Full Bayesian Inference) es un modelo fundacional para datos tabulares orientado a regresión, distribuido por PotoSacho en Hugging Face y derivado de NVIDIA Kumo-Tabular. En lugar de devolver una predicción puntual de la esperanza condicional, devuelve una posterior sobre la ley P(Y | X), lo que permite obtener una distribución predictiva conjunta sobre multiples filas de test y descomponer la incertidumbre de cada fila en componente epistémica (reducible) y aleatorica (irreducible).

Su valor practico radica en el aprendizaje en contexto (in-context learning): el modelo se condiciona en las filas de entrenamiento en una sola pasada hacia adelante, sin reentrenamiento ni ajuste fino. Mantiene congelado el tronco de Kumo-Tabular y reentrena una copia de las dos últimas capas in-context para emitir un proceso Student-t sobre las filas de test en un espacio deformado fila a fila. Se publica junto al articulo arXiv:2612.04473 y una API de Python (`epicl`), con variantes L y S y variantes latentes.

La relevancia actual es doble: cubre la cuantificación de incertidumbre completa (epistémica y aleatorica, predicción conjunta) en tabulares, un nicho donde los modelos fundacionales tabulares suelen limitarse a estimaciones puntuales; y lo hace con pesos pequeños (19,2 M de parámetros reentrenados en la variante L) sobre la base congelada, con repositorios de 0,94 GB y 0,13 GB según el tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular sobre tronco Kumo-Tabular congelado; se reentrenan las dos ultimas capas in-context (norm y cabeza) para emitir un proceso Student-t; las variantes Lat mezclan procesos mediante una variable latente (32 draws por defecto, `n_draws`) |
| Parametros totales | No disponible el total del modelo combinado; la parte reentrenada de EpICL L es de 19,2 M de parametros y 4,9 M en S. Las copulas amortizadas son de 19,0 M en L y 4,8 M en S |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el condicionamiento es exacto y cubico en el numero de filas de entrenamiento, util hasta unas 10 000 filas; con `rff=1024` pasa a ser lineal mediante random Fourier features |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje; entrada tabular) |
| Licencia | OpenMDW 1.1 (etiqueta `other`, `license_name: openmdw-1.1`), heredada de los pesos de NVIDIA Kumo-Tabular contenidos en el repositorio |
| Formato de pesos | safetensors (`kumo-large.safetensors`, `kumo-small.safetensors`, y `model.safetensors` en cada subcarpeta epicl-*) |

## Arquitectura y entrenamiento
EpICL parte de NVIDIA Kumo-Tabular (revisión v1.0.0), cuyo tronco queda congelado. Los autores reentrenan una copia de las dos ultimas capas in-context, la normalización y la cabeza para que la salida sea un proceso Student-t sobre las filas de test, evaluado en un espacio de características transformado fila a fila. Las variantes EpICL-Lat añaden una variable latente que mezcla procesos Student-t (32 draws por defecto), de modo que la posterior sobre P(Y | X) se aproxima mediante una mezcla. Las copulas amortizadas se entrenan tras el articulo sobre las marginales congeladas de Kumo-Tabular y emiten directamente la ley de los rangos en las filas de test, sin condicionar en las filas de entrenamiento; sus detalles de entrenamiento se publicarán en una nueva versión del articulo.

El modelo aprende en contexto: `fit` no entrena, solo registra las filas de entrenamiento y condiciona en ellas en la pasada hacia adelante. El hiperparametro `n_estimators` (16 por defecto en el modelo grande, 8 en el pequeño) forma un ensamble de vistas de la tabla mediante la receta de preprocesado de Kumo-Tabular, en linea con cómo Kumo-Tabular ensambla sus estimadores (el articulo reporta configuraciones con 1 y 16). No se proporcionan en la model card el numero de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO; para un modelo tabular no aplican las metodologías habituales de alineamiento de LLM y esos datos figuran como no disponibles.

## Capacidades
- Regresión tabular con predicción puntual: `predict(X_test)` devuelve la estimación de la esperanza condicional E[y | x].
- Intervalos predictivos: `predict_interval(X_test, coverage)` devuelve el rango donde caerá una nueva etiqueta.
- Intervalos sobre la media condicional: `predict_mean_interval` y `predict_mean_quantiles` devuelven intervalos y cuantiles arbitrarios de E[y | x].
- Descomposición de incertidumbre: `predict_epistemic` (componente reducible que disminuye al añadir filas de entrenamiento) y `predict_aleatoric` (ruido irreducible).
- Predicción conjunta: `sample_joint(X_test, n_samples)` muestrea la distribución conjunta sobre varias filas de test; `joint_logpdf(X_test, y_test)` calcula la verosimilitud conjunta de las etiquetas.
- Aprendizaje en contexto sin reentrenamiento ni ajuste de hiperparametros.
- Variantes latentes (EpICL-Lat) con mezcla de procesos Student-t (32 draws por defecto).
- Copulas amortizadas para obtener la dependencia de rangos sin factorizar la covarianza de las filas de entrenamiento.
- Compatibilidad con modelos externos: `EpiCopulaRegressor` acopla la dependencia y la descomposición de EpICL a los cuantiles predictivos de cualquier otro modelo de regresión.
- Escalado a tablas mayores de 10 000 filas mediante random Fourier features (`rff=1024`), con kernel aproximado.
- No soporta de forma nativa clasificación: los modelos se entrenan para regresión; para etiquetas de clase la copula puede acoplarse a las probabilidades de cualquier clasificador.
- No dispone de capacidades de texto, visión, audio, tool calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso
- Cuantificación de riesgo en seguros y banca: con `predict_interval` al 90 % y `predict_aleatoric` se pueden separar primas técnicas de márgenes por incertidumbre del modelo, usando `predict_epistemic` para decidir si conviene recolectar más datos en segmentos concretos donde la incertidumbre reducible es alta.
- Detección de regiones con datos insuficientes: `predict_epistemic` indica qué predicciones son poco fiables porque el modelo no ha visto filas parecidas; util para priorizar enriquecimiento del dataset o activar revisión humana en esos registros.
- Evaluación conjunta de carteras o lotes: `sample_joint` y `joint_logpdf` permiten generar escenarios correlacionados de varios registros a la vez, por ejemplo para simular el impacto agregado de un lote de clientes o pedidos, que un modelo de predicciones independientes no capturaría.
- Ajuste rápido en dominios tabulares nuevos: al aprender en contexto en una sola pasada, `EpICLRegressor().fit(X_train, y_train)` funciona como baseline sin entrenamiento para prototipado de modelos de precios, demanda o sensores antes de invertir en un modelo específico.
- Calibración de predicciones de terceros: `EpiCopulaRegressor` añade dependencia y descomposición epistémica/aleatorica a los cuantiles de cualquier otro regresor, útil para enriquecer modelos ya en producción con información de conjunto y de incertidumbre reducible.
- Priorización en experimentación y proceso: con `predict_mean_interval` y `predict_mean_quantiles` sobre E[y | x] se puede decidir si la diferencia entre dos configuraciones es real, separando ruido irreducible de falta de datos.
- Analisis con datos limitados por filas: al condicionar de forma exacta hasta unas 10 000 filas, encaja en conjuntos pequeños o medianos de laboratorio, sanidad o ciencias sociales donde no hay volumen para reentrenar un TFM por tarea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el articulo arXiv:2612.04473 como fuente de donde consultar la calibración de la descomposición epistémica/aleatorica según el numero de filas de entrenamiento, pero no se aportan cifras concretas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Como orientación derivada del tamaño de los ficheros, EpICL L ocupa unos 0,94 GB en disco y EpICL S unos 0,13 GB; con la sobrecarga de los tensores intermedios y del condicionamiento, la variante S debería caber en cualquier GPU de consumo moderna y la L en GPUs con varios GB de VRAM libres.
- GPU recomendadas: no se especifican. Por tamaño de ficheros, la variante S cabe en RTX 3060/4060 en adelante y la L en RTX 4070/4090 sin problemas previsibles; para A100 o H100 el cuello de botella no sería la memoria, sino el tiempo de condicionamiento de las filas de entrenamiento.
- Coste de condicionamiento: exacto y cúbico en el numero de filas de entrenamiento, asumible hasta unas 10 000 filas; por encima, usar `rff=1024`, que reduce a lineal con kernel aproximado.
- `sample_joint` construye una covarianza densa sobre todas las filas de test: funcional hasta unos pocos miles de filas como máximo, lo que hay que tener en cuenta al dimensionar memoria.
- Opciones de despliegue: librería propia `epicl` (instalable con `pip install epicl`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, en linea con un modelo tabular fuera del ecosistema LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros reentrenados | Prediccion conjunta | Descomposicion epistémica/aleatorica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EpICL (este) | TFM tabular de regresión con posterior completa | 19,2 M (L) / 4,9 M (S) sobre tronco Kumo-Tabular congelado | Si (`sample_joint`, `joint_logpdf`) | Si (`predict_epistemic`, `predict_aleatoric`) | OpenMDW 1.1 | Hugging Face (PotoSacho/epicl) |
| NVIDIA Kumo-Tabular | TFM tabular base (marginales y predicción puntual) | No aplica (tronco base) | No documentado en la informacion disponible | No documentado en la informacion disponible | OpenMDW 1.1 | Hugging Face (nvidia/Kumo-Tabular) |
| KumoEpiRegressor (KumoL-Epi, variante incluida) | Marginales de Kumo-Tabular con dependencia y descomposición de EpICL vía copula | Reutiliza EpICL y Kumo-Tabular | Si, vía copula | Si | OpenMDW 1.1 | Incluido en el mismo repositorio |
| Amortised copula (variante incluida) | Copula amortizada sobre marginales congeladas de Kumo-Tabular | 19,0 M (L) / 4,8 M (S) | Si | Si | OpenMDW 1.1 | Incluido en el mismo repositorio |

No se dispone de datos de benchmarks para comparar el rendimiento frente a Kumo-Tabular u otros modelos tabulares fundacionales.

## Limitaciones y advertencias
- La clasificación no es su objetivo: los modelos están entrenados para regresión. Para etiquetas de clase hay que acoplar la copula a las probabilidades de otro clasificador.
- Las columnas categóricas se codifican como códigos ordinales; los valores ausentes se tratan como en Kumo-Tabular, cuyo criterio no se detalla en la información proporcionada.
- El condicionamiento exacto sobre las filas de entrenamiento es cúbico en su numero: práctico hasta unas 10 000 filas. Por encima hay que usar `rff=1024`, lo que introduce un kernel aproximado.
- `sample_joint` construye una covarianza densa sobre todas las filas solicitadas; con decenas de miles o unos pocos miles ya es inviable en memoria.
- La separación epistémica/aleatorica es una estimación del modelo y su calibración depende del numero de filas de entrenamiento; la model card remite al articulo para el detalle.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al ser deriva de Kumo-Tabular, hereda las características del preprocesado de esa base.
- Riesgo de alucinación: no es un modelo generativo de texto, por lo que la alucinación en sentido clásico no aplica; el riesgo se traduce en intervalos predictivos mal calibrados en regiones alejadas de los datos de entrenamiento.
- Restricciones de licencia: OpenMDW 1.1, heredada de los pesos de NVIDIA Kumo-Tabular; antes de uso comercial conviene revisar el fichero `LICENSE` por las condiciones que imponga esa licencia sobre redistribución y productos derivados.
- Caveat de producción: la model card avisa de que los detalles de entrenamiento de las copulas amortizadas se publicarán en una nueva versión del articulo, por lo que esa pieza puede cambiar; esta versión congela los pesos de Kumo-Tabular en el propio repositorio para reducir el riesgo de dependencia de la fuente original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PotoSacho/epicl
- Modelo base NVIDIA Kumo-Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- Articulo: https://arxiv.org/abs/2612.04473
- Codigo: https://github.com/ElSacho/EpICL
- Licencia (en el repositorio): LICENSE dentro de https://huggingface.co/PotoSacho/epicl
