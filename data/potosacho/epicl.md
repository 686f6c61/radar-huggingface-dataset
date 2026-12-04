# PotoSacho/epicl

## Resumen

EpICL es un modelo fundacional para datos tabulares orientado a regresión que, en lugar de devolver una única predicción puntual, estima una posterior sobre la ley P(Y | X). Es decir, a partir de las filas de entrenamiento el modelo no aprende una función fija, sino una distribución sobre las posibles funciones que podrían explicar los datos. Esto permite obtener una ley predictiva conjunta sobre múltiples filas de test y descomponer la incertidumbre de cada predicción en su parte epistémica (reducible con más datos) y aleatórica (ruido irreducible).

Lo desarrolla PotoSacho (Sacha Braun y colaboradores, según la citación del paper) sobre el tronco congelado de nvidia/Kumo-Tabular, un modelo tabular de NVIDIA. EpICL reentrena únicamente las dos últimas capas in-context de Kumo-Tabular para emitir un proceso Student-t sobre las filas de test, en un espacio deformado fila a fila. Existe además una variante latente (EpICL-Lat) que mezcla estos procesos mediante una variable latente.

El modelo aprende en contexto: condiciona sobre las filas de entrenamiento en un único forward pass, sin necesidad de entrenamiento ni ajuste de hiperparámetros por parte del usuario. Es relevante para escenarios donde la cuantificación de incertidumbre es crítica (decisiones con riesgo, experimentación científica, datos escasos) y donde se necesita una inferencia bayesiana completa sin el coste de métodos como MCMC o ensembles profundos. El repo ocupa 1,2 GB e incluye pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular con capas in-context; proceso Student-t sobre filas de test (variantes con mezcla latente) |
| Parametros totales | No disponible (la parte reentrenada tiene 19,2 M en L y 4,9 M en S; el tronco Kumo-Tabular se mantiene congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condiciona sobre filas de entrenamiento; coste cúbico hasta ~10 000 filas, lineal con `rff=1024`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

EpICL parte del tronco de Kumo-Tabular, que se mantiene completamente congelado. Sobre él se reentrena una copia de las dos últimas capas in-context, junto con la normalización y la cabeza de salida, para producir un proceso Student-t sobre las filas de test en un espacio deformado fila a fila. Las variantes latentes (EpICL-Lat) mezclan varios de estos procesos a través de una variable latente, con 32 muestras por defecto (`n_draws`). La parte reentrenada contiene 19,2 M de parámetros en el modelo L y 4,9 M en el S.

El modelo aprende en contexto: condiciona sobre las filas de entrenamiento en un único forward pass, sin entrenamiento ni tuning por parte del usuario. El condicionamiento es exacto y de coste cúbico en el número de filas de entrenamiento, manejable hasta unas 10 000 filas; por encima se puede activar `rff=1024` para hacerlo lineal mediante random Fourier features, a cambio de un kernel aproximado. El ensemble interno (`n_estimators`, 16 por defecto en el modelo grande y 8 en el pequeño) agrega varias vistas de la tabla siguiendo la receta de preprocesado de Kumo-Tabular. La model card no detalla el volumen de datos de entrenamiento ni si se usó RLHF/DPO (no aplica en un modelo tabular).

## Capacidades

- Regresión tabular con predicción de la posterior sobre P(Y | X), no solo una estimación puntual.
- Predicción de intervalos para una nueva etiqueta (`predict_interval`) y para la media condicional E[y | x] (`predict_mean_interval`).
- Cálculo de cuantiles arbitrarios de E[y | x] (`predict_mean_quantiles`).
- Descomposición de la incertidumbre en epistémica (`predict_epistemic`, reducible con más filas) y aleatórica (`predict_aleatoric`, ruido irreducible).
- Muestreo conjunto de etiquetas sobre muchas filas de test (`sample_joint`) y log-verosimilitud conjunta (`joint_logpdf`).
- Aprendizaje en contexto: no requiere entrenamiento ni ajuste de hiperparámetros.
- Variantes con mezcla latente (EpICL-Lat) para modelar dependencias más complejas.
- Componentes auxiliares: `KumoEpiRegressor` (marginales de Kumo-Tabular con dependencia y descomposición de EpICL vía cópula) y `EpiCopulaRegressor` (adjunta la misma dependencia y descomposición a las probabilidades de cualquier otro modelo).
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente tabular.

## Casos de uso

- Cuantificación de riesgo en scoring crediticio: el modelo devuelve intervalos de confianza sobre la probabilidad de impago y separa la incertidumbre debida a datos escasos (epistémica) de la variabilidad intrínseca del cliente (aleatórica), lo que permite decidir cuándo derivar un caso a revisión manual.
- Predicción de demanda con datos limitados: al aprender en contexto, se puede condicionar sobre el histórico de una serie concreta sin reentrenar; los intervalos de `predict_interval` alimentan la planificación de stock con niveles de servicio explícitos.
- Experimentación científica y ensayos con pocas muestras: la posterior sobre P(Y | X) y el muestreo conjunto (`sample_joint`) permiten propagar incertidumbre a través de simulaciones aguas abajo, algo que una regresión puntual no ofrece.
- Detección de regiones con datos insuficientes: `predict_epistemic` identifica dónde el modelo carece de evidencia (por ejemplo, en un nuevo segmento de mercado), guiando la recogida de datos adicionales.
- Estimación de incertidumbre en precios o valoración de activos: la log-verosimilitud conjunta (`joint_logpdf`) permite evaluar la calibración de un modelo sobre un lote de test y comparar candidatos antes de desplegar.
- Ajuste de modelos existentes con cópulas: `EpiCopulaRegressor` adjunta la dependencia y la descomposición epistémica/aleatórica a las predicciones de cualquier otro regresor ya en producción, sin sustituirlo.
- Modelado de tablas con hasta ~10 000 filas en un único forward pass: adecuado para prototipado rápido en notebooks o pipelines de análisis donde no se quiere entrenar un modelo por dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un paper (*EpICL: Epistemic Tabular Foundation Models for Full Bayesian Inference*) con enlace arXiv pendiente (TODO), pero no incluye cifras de MMLU, HumanEval ni métricas tabulares comparativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo L ocupa 0,94 GB en disco y el S 0,13 GB; la inferencia requiere cargar además el tronco Kumo-Tabular congelado, por lo que el consumo real de memoria es superior al tamaño de los pesos reentrenados.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño de los pesos, cabe previsiblemente en GPUs de consumo (RTX 3090, RTX 4090) e incluso en configuraciones con menos VRAM para la variante S, aunque no se confirma.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de los ficheros, pero no hay confirmación oficial.
- Opciones de despliegue: paquete Python `epicl` (`pip install epicl`), con API tipo scikit-learn (`EpICLRegressor().fit(...)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste de condicionamiento es cúbico en el número de filas de entrenamiento hasta ~10 000, y lineal con `rff=1024` por encima; `sample_joint` construye una covarianza densa y está limitado a unos pocos miles de filas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Incertidumbre | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EpICL (este) | 19,2 M reentrenados (L) sobre tronco Kumo-Tabular congelado | Filas de entrenamiento hasta ~10 000 (exacto) | Posterior completa, descomposición epistémica/aleatórica, muestreo conjunto | OpenMDW 1.1 | Hugging Face + pip |
| Kumo-Tabular (NVIDIA) | No disponible | No disponible | Marginales (EpICL añade dependencia y descomposición vía cópula) | OpenMDW 1.1 | Hugging Face |
| Regresión bayesiana clásica (p. ej. procesos gaussianos) | No aplica | Coste cúbico en filas | Posterior gaussiana, sin mezcla latente | Variable | Librerías estándar |
| Ensembles profundos (deep ensembles) | Múltiple del tamaño base | No aplica | Incertidumbre por ensemble, sin separación epistémica/aleatórica nativa | Variable | Requiere entrenamiento |

La comparación con procesos gaussianos y ensembles es cualitativa: no hay cifras de rendimiento publicadas en la información disponible para establecer una comparativa numérica.

## Limitaciones y advertencias

- La clasificación no es óptima: los modelos están entrenados para regresión. Para etiquetas de clase, la cópula de EpICL puede adjuntarse a las probabilidades de cualquier clasificador (ver el notebook de clasificación del repositorio de código).
- Las columnas categóricas se codifican como códigos ordinales, lo que puede introducir un sesgo de orden artificial en variables nominales.
- Los valores perdidos se tratan como en Kumo-Tabular; no hay un mecanismo propio de imputación documentado.
- El condicionamiento exacto tiene coste cúbico en el número de filas de entrenamiento: práctico hasta unas 10 000 filas. Por encima, `rff=1024` lo hace lineal pero con un kernel aproximado.
- `sample_joint` construye una covarianza densa sobre todas las filas dadas, limitado a unos pocos miles de filas.
- La descomposición epistémica/aleatórica es una estimación del modelo; su calibración depende del número de filas de entrenamiento (ver el paper, pendiente de enlace).
- La licencia OpenMDW 1.1 incluye los pesos de Kumo-Tabular de NVIDIA; conviene revisar sus términos para uso comercial.
- El paper aún no tiene enlace arXiv publicado (TODO en la model card), lo que limita la verificación independiente de los resultados.
- No hay datos de benchmarks ni de sesgos publicados; el modelo no procesa lenguaje natural, por lo que las advertencias típicas de sesgo lingüístico no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/PotoSacho/epicl
- Modelo base Kumo-Tabular (NVIDIA): https://huggingface.co/nvidia/Kumo-Tabular
- Repositorio de código: https://github.com/ElSacho/EpICL
- Paper: *EpICL: Epistemic Tabular Foundation Models for Full Bayesian Inference* (enlace arXiv pendiente, marcado como TODO en la model card)
- Licencia OpenMDW 1.1: fichero `LICENSE` del repositorio
