# ZhangYifeng98/CrossVOI

## Resumen

CrossVOI es un modelo de clasificacion de interacciones proteina-ligando orientado a la prediccion de respuesta OR–VOC (respuesta a compuestos volatiles organicos) mediante una arquitectura de cross-attention entre encoders preentrenados de proteina y ligando. Lo desarrolla el autor ZhangYifeng98 y se publica como repositorio de pesos y metadatos de ejecucion en Hugging Face bajo licencia MIT.

El modelo combina un encoder de proteina (`prot_t5`) y un encoder de ligando (`chemberta2`) con una capa de cross-attention de dimension oculta 256. El repositorio contiene exclusivamente pesos y metadatos: el codigo de inferencia, el pipeline de extraccion de caracteristicas y el kit de interpretabilidad residen en el repositorio de codigo del proyecto. Se publican tres configuraciones de validacion cruzada de 5 folds cada una (split aleatorio, split por similitud de secuencia y split por similitud de ligando), con umbral de decision 0,57.

Es relevante porque proporciona checkpoints reproducibles para evaluar generalizacion fuera de distribucion mediante splits controlados por similitud, ademas de soporte para extraccion de mapas de atencion cruzada con fines de interpretabilidad. El tamano del repositorio es de 0,2 GB y el modelo no es un modelo de lenguaje generativo, sino un clasificador especifico de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de cross-attention proteina-ligando sobre encoders preentrenados (prot_t5 + chemberta2) |
| Parametros totales | No disponible (depende de los encoders congelados/entrenados; no se reporta cifra) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; consume caracteristicas precomputadas, no secuencias crudas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`), un checkpoint por fold (`fold_1.pt` a `fold_5.pt`) |

## Arquitectura y entrenamiento

CrossVOI es un clasificador de cross-attention que toma caracteristicas precomputadas de proteina (generadas por `prot_t5`) y de ligando (generadas por `chemberta2`) y las combina mediante atencion cruzada con dimension oculta 256. El modelo no consume secuencias de aminoacidos ni SMILES en crudo: requiere que las caracteristicas se construyan con el pipeline `data2feature.py` del repositorio de codigo y con los encoders preentrenados correspondientes, que no se redistribuyen en el Hub.

Se publican tres ejecuciones con validacion cruzada de 5 folds y semilla 1: split aleatorio (`random_cv_seed1_20261026_205533`), split por similitud de secuencia con umbral 0,7 (`seqsim_t70_cv_seed1_20261028_193213`) y split por similitud de ligando con umbral 0,7 (`ligsim_t70_cv_seed1_20261028_193215`). Todas emplean `prot_t5` como encoder de proteina, `chemberta2` como encoder de ligando, dimension oculta 256 y umbral de clasificacion 0,57. Los metadatos normalizados se almacenan en `config.json` y `metrics.json` por ejecucion, e incluyen indices de train/validacion por fold en `folds.json`. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificacion binaria de respuesta OR–VOC para pares proteina-ligando mediante cross-attention.
- Extraccion de mapas de atencion cruzada para interpretabilidad (`extract_cross_attention.py`).
- Evaluacion en conjunto de test independiente con ensamblado de 5 folds (`tools/eval_independent_test.py`).
- Sondas multi-fold y multi-run sobre el repositorio del Hub (`tools/extract_multi_attention.py`).
- Generacion de predicciones out-of-fold (`oof_preds.csv`) y metricas por fold (`fold_metrics.csv`) cuando se publican con `--include-predictions`.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling: es un clasificador de dominio especifico.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cribado virtual de compuestos: el modelo puntua pares proteina-ligando con cross-attention para priorizar candidatos antes de ensayos experimentales, usando las caracteristicas precomputadas de `prot_t5` y `chemberta2`.
- Analisis de generalizacion fuera de distribucion: los splits `seqsim_t70` y `ligsim_t70` permiten evaluar si el modelo mantiene AUC cuando las proteinas o los ligandos de test son poco similares a los de entrenamiento.
- Interpretabilidad de la prediccion: la extraccion de mapas de atencion cruzada permite identificar que regiones de la representacion de proteina y ligando contribuyen a la respuesta OR–VOC predicha.
- Ensamblado de 5 folds en produccion: `tools/eval_independent_test.py` promedia o reparte los cinco checkpoints para reducir varianza en la prediccion final sobre nuevos conjuntos.
- Integracion en pipelines de quimioinformatica: los checkpoints se cargan directamente con PyTorch mediante `hf_checkpoint.fetch_run` y `select_checkpoint`, lo que facilita su inclusion en flujos existentes de analisis.
- Auditoria reproducible de resultados: los ficheros `folds.json`, `oof_preds.csv` y `fold_metrics.csv` permiten reproducir las metricas de validacion cruzada y comparar ejecuciones entre splits.
- Estudio de sensibilidad al umbral: con umbral 0,57 fijado en `config.json`, se pueden recalibrar decisiones para distintos costes de falsos positivos y falsos negativos en tareas de cribado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `metrics.json` y, opcionalmente, `oof_preds.csv` y `fold_metrics.csv` por ejecucion, pero no se proporcionan cifras concretas de AUC, precision, recall ni comparaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB, pero la inferencia requiere cargar los encoders `prot_t5` y `chemberta2` y el cache de caracteristicas, cuyo consumo no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un clasificador con encoders preentrenados de tamano moderado, es probable que quepa en GPU de consumo, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: carga directa con PyTorch (`hf_checkpoint.fetch_run`, `fold_checkpoints`, `select_checkpoint`) y las herramientas del repositorio de codigo (`extract_cross_attention.py`, `tools/eval_independent_test.py`, `tools/extract_multi_attention.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de interaccion proteina-ligando con cross-attention) ni datos de rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- El repositorio contiene solo pesos y metadatos: no incluye codigo, pipeline de extraccion de caracteristicas, caches de features, CSV de splits ni pesos de los encoders preentrenados.
- La inferencia exige construir las caracteristicas con `data2feature.py` y disponer de los encoders `prot_t5` y `chemberta2` desde sus repositorios de origen; sin ellos los checkpoints no son utilizables.
- Los encoders preentrenados upstream estan sujetos a sus propias licencias, que pueden diferir de la MIT de los pesos de CrossVOI.
- El modelo consume caracteristicas precomputadas, no secuencias crudas ni SMILES, lo que limita su uso directo en pipelines que no repliquen el preprocesado exacto.
- No se han publicado metricas de rendimiento en la informacion disponible, por lo que no se puede evaluar su calidad predictiva sin ejecutar la evaluacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; el umbral 0,57 esta fijado en los metadatos y debe recalibrarse segun el caso de uso.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no aplica (modelo de dominio biologico, no linguistico).
- El numero de descargas y likes es 0 y la fecha de creacion es 2026-12-19, por lo que no hay evidencia publica de validacion por la comunidad.
- Uso comercial permitido por la licencia MIT de los pesos, con la salvedad de las licencias de los encoders upstream.

## Enlaces

- Hugging Face: https://huggingface.co/ZhangYifeng98/CrossVOI
- Repositorio de codigo: https://github.com/zhangyifeng98/CrossVOI/
