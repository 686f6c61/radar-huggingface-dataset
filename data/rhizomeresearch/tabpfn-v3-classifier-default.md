# RhizomeResearch/tabpfn-v3-classifier-default

## Resumen

TabPFN-3 es un modelo fundacional de tipo transformer disenado especificamente para datos tabulares, desarrollado por Prior Labs. Resuelve tareas de clasificacion y regresion sobre tablas nuevas mediante aprendizaje en contexto (in-context learning): en una sola pasada hacia adelante, sin entrenamiento por gradiente ni ajuste fino, el modelo recibe las filas de entrenamiento y las de consulta y predice directamente. Esta ficha cubre el checkpoint `tabpfn-v3-classifier-default`, una conversion no oficial de los pesos originales al formato JAX/Equinox de la libreria Meristax, publicada por RhizomeResearch.

El checkpoint contiene 53.153.136 parametros y ocupa 0,2 GB en el repositorio. Es un modelo especializado en clasificacion tabular con hasta 160 clases, pensado para sustituir pipelines clasicos de machine learning (gradient boosting, random forest) en escenarios donde no hay tiempo ni datos para entrenar un modelo a medida. Su relevancia radica en que elimina la necesidad de entrenamiento por tarea: el mismo conjunto de pesos resuelve problemas de clasificacion distintos sin reentrenamiento.

La conversion mantiene la licencia upstream TabPFN-3 License v1.0, que no es la licencia MIT/Apache-2.0 habitual de Meristax. Se trata de una release independiente, sin aval de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para datos tabulares (TabPFN), aprendizaje en contexto |
| Parametros totales | 53.153.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por filas de entrenamiento en contexto; el modelo acepta hasta 160 clases) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | TabPFN-3 License v1.0 (upstream; no es MIT ni Apache-2.0) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Modalidad | tabular |
| Tamano del repo | 0,2 GB |
| Libreria | meristax |
| Modelo base | Prior-Labs/tabpfn_3 |

## Arquitectura y entrenamiento

TabPFN-3 es un transformer que implementa aprendizaje en contexto sobre datos tabulares. En lugar de entrenar un modelo por tabla, el modelo recibe en una sola pasada una matriz de caracteristicas `x` (filas x columnas, `float32`), un vector de etiquetas `y` (`int32`, hasta 160 clases) y un escalar `n_train` que indica cuantas filas iniciales se usan como datos de entrenamiento en contexto. Las filas restantes se predicen como consulta. El modelo no requiere descenso de gradiente en el momento de la inferencia.

Los pesos de este repositorio fueron convertidos desde un checkpoint de TabPFN-3 (variante `tabpfn-v3-classifier-v3_default`) al layout de parametros JAX/Equinox de Meristax y almacenados en safetensors. La model card indica que la conversion parte de un archivo Equimo 1.1.1-a6 con SHA-256 verificado. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; el informe tecnico referenciado (arXiv:2605.13986) seria la fuente para esos datos. La familia TabPFN-3 incluye variantes especializadas para datos binarios, multiclase, fuera de distribucion, tamanos medianos y series temporales, pero este repositorio contiene unicamente el checkpoint clasificador por defecto.

## Capacidades

- Clasificacion tabular en contexto: predice etiquetas sobre tablas nuevas en una sola pasada, sin entrenamiento por tarea.
- Soporte de hasta 160 clases en la salida de clasificacion.
- Aprendizaje en contexto (in-context learning): las filas de entrenamiento se pasan como parte de la entrada.
- Procesamiento de una sola muestra sin lote; el batching se realiza externamente con `jax.vmap`.
- Carga con verificacion de integridad SHA-256 de cada archivo descargado.
- Seleccion de precision y dispositivo en la carga mediante `dtype=` y `device=`.
- No dispone de generacion de texto, codigo, vision, audio ni tool calling: es un modelo estrictamente tabular.
- Capacidades multilingues: no aplicables (no procesa lenguaje).

## Casos de uso

- Clasificacion de riesgo crediticio: el modelo recibe una tabla de clientes con historial y etiquetas de impago y predice la probabilidad de impago de nuevos solicitantes sin reentrenar, util para prototipos rapidos donde no hay datos suficientes para un modelo supervisado clasico.
- Deteccion de fraude en transacciones: con una tabla de transacciones etiquetadas como fraudulentas o legitimas pasada en contexto, el modelo clasifica transacciones nuevas en una sola pasada, adecuado para evaluacion offline y pruebas de concepto.
- Triaje clinico sobre datos tabulares: clasificacion de pacientes segun variables numericas y categoricas (analiticas, edad, antecedentes) para priorizar casos, aprovechando el soporte de hasta 160 clases para codigos de diagnostico.
- Clasificacion de clientes (churn, segmentacion): prediccion de abandono o asignacion de segmento a partir de tablas de comportamiento, sin pipeline de entrenamiento, util para equipos que necesitan una linea base inmediata.
- Etiquetado de datos para curación de datasets: usar el modelo como etiquetador automatico sobre tablas parcialmente anotadas para acelerar el etiquetado manual de grandes volúmenes.
- Evaluacion rapida de features en investigacion: comparar el poder predictivo de distintos conjuntos de columnas pasando subconjuntos de la tabla en contexto, sin coste de entrenamiento por combinacion.
- Clasificacion de series temporales tabuladas: con la variante adecuada de la familia TabPFN-3, clasificar ventanas temporales representadas como filas de caracteristicas; este checkpoint concreto es el clasificador por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas tabulares comparativas; para datos de rendimiento habria que consultar el informe tecnico TabPFN-3 (arXiv:2605.13986).

## Requisitos de hardware

- VRAM estimada para inferencia: con 53,1 M de parametros, los pesos en `float32` ocupan aproximadamente 213 MB; en `float16`/`bfloat16` unos 106 MB. El consumo real depende del tamano de la tabla de entrada (filas x columnas) y del estado intermedio del transformer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente para tablas pequenas y medianas; A100/H100 no son necesarias, aunque aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para tablas pequenas.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de filas y columnas de la tabla y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-classifier-default (este) | 53,1 M | no disponible | Clasificacion tabular en contexto | TabPFN-3 License v1.0 | Hugging Face (conversion Meristax) |
| Prior-Labs/tabpfn_3 (upstream) | no disponible | no disponible | Clasificacion y regresion tabular en contexto | TabPFN-3 License v1.0 | Hugging Face (oficial) |
| Gradient boosting (XGBoost/LightGBM) | no aplica | no aplica | Clasificacion/regresion tabular supervisada | Apache-2.0 / MIT | Amplia |
| Random forest (scikit-learn) | no aplica | no aplica | Clasificacion/regresion tabular supervisada | BSD-3-Clause | Amplia |

Frente a los metodos clasicos de boosting y bosques aleatorios, TabPFN-3 elimina el entrenamiento por tarea a cambio de un mayor coste de inferencia por prediccion y de dependencia de la calidad del conjunto de entrenamiento pasado en contexto. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo estrictamente tabular: no procesa texto, imagenes ni audio, y no ofrece generacion ni razonamiento en lenguaje natural.
- Limite de 160 clases en clasificacion; problemas con mas clases no estan soportados por este checkpoint.
- El rendimiento depende criticamente del conjunto de entrenamiento pasado en contexto (filas, columnas y `n_train`); tablas muy grandes pueden exceder la capacidad practica del modelo.
- Riesgo de calibracion imperfecta en predicciones fuera de la distribucion de entrenamiento; la familia incluye variantes especificas para OOD que este checkpoint no cubre.
- Licencia TabPFN-3 License v1.0: no es una licencia permisiva tipo MIT/Apache-2.0; es necesario revisar los terminos upstream antes de uso comercial, y pueden cambiar en el repositorio original.
- Conversion no oficial: no hay aval de Prior Labs ni de los autores originales; la integridad se verifica por SHA-256 pero no hay garantia de equivalencia funcional exacta con el checkpoint upstream.
- Sin datos publicados de benchmarks ni de sesgos en la informacion disponible; no se puede evaluar su comportamiento en dominios sensibles (credito, salud) sin validacion propia.
- No apto para produccion de alto rendimiento sin medir latencia y throughput en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-classifier-default
- Modelo base upstream: https://huggingface.co/Prior-Labs/tabpfn_3
- Licencia upstream: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
- Paper TabPFN-3: https://arxiv.org/abs/2605.13986
- Repositorio TabPFN: https://github.com/PriorLabs/TabPFN
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
