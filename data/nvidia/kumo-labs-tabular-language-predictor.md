# nvidia/Kumo-Labs-Tabular-Language-Predictor

## Resumen

Kumo Labs Tabular Language Predictor (TLP) es un modelo fundacional tabular-lenguaje desarrollado por NVIDIA que combina el modelo de lenguaje Nemotron 3 Nano 4B con el modelo tabular fundacional Kumo Tabular mediante una fusión de pesos (merge). El objetivo es resolver tareas de clasificación sobre datos estructurados mediante aprendizaje en contexto (in-context learning): el usuario proporciona unas pocas filas etiquetadas como contexto, junto con descripciones textuales de la tabla y de cada columna, y el modelo predice las probabilidades de clase para filas nuevas.

La relevancia del modelo radica en que supera a sus dos componentes por separado en escenarios de pocas filas de contexto. Según la model card, con tan solo 2 filas de contexto iguala el rendimiento que el modelo tabular fundacional (TFM) necesita entre 64 y 256 filas para alcanzar, y mejora el AUROC hasta un 22 % respecto al TFM y un 12 % respecto al LLM en contextos pequeños. Además, su longitud de prompt no crece con el número de filas, lo que permite una inferencia hasta 15 veces más rápida que el LLM en el mayor tamaño de contexto evaluado.

El repositorio ocupa 8,9 GB y se distribuye en formato safetensors con la librería `structured-data-models` para inferencia. El modelo está pensado para clasificación binaria y multiclase (hasta 8 clases y hasta 8192 filas de contexto según la evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión (merge) de un modelo de lenguaje Nemotron 3 Nano 4B con un modelo tabular fundacional Kumo Tabular; incluye encoder, projector y pesos de prompt |
| Parametros totales | no disponible (el recuento de parámetros del repositorio no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 8192 filas de contexto tabular en la evaluación; longitud de contexto en tokens no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 para el modelo y los componentes derivados de Kumo Tabular; NVIDIA Nemotron Open Model License para el LM (`lm/`) y el tokenizer (`tokenizer/`) |
| Formato de pesos | safetensors (`tabular.safetensors` para encoder, projector y prompt; directorios `lm/` y `tokenizer/`) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión (`base_model_relation: merge`) entre `nvidia/Kumo-Tabular`, un modelo fundacional tabular, y `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`, un modelo de lenguaje de 4B parámetros en BF16. La arquitectura integra un encoder tabular, un projector y pesos de prompt específicos (`tabular.safetensors`), junto con el LM y su tokenizer, de modo que el modelo procesa simultáneamente representaciones tabulares y descripciones textuales de columnas y tabla.

El entrenamiento se apoya en aprendizaje en contexto: el modelo recibe un conjunto de filas etiquetadas (`x_context`, `y_context`), filas de consulta (`x_query`) y descripciones textuales (`description`, `column_descriptions`) para producir probabilidades de clase. La evaluación se realizó sobre 31 conjuntos de datos compilados de los benchmarks tabulares TabArena, BeyondArena y STRABLE, orientados a clasificación de hasta 8 clases y con soporte de hasta 8192 filas de contexto. Para cada tabla se generaron descripciones textuales de forma agéntica con el fin de minimizar el error de predicción en un split de validación reservado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación tabular binaria y multiclase (hasta 8 clases en la evaluación) mediante in-context learning.
- Predicción de probabilidades de clase a partir de filas de contexto etiquetadas y filas de consulta.
- Incorporación de descripciones textuales de la tabla y de cada columna para guiar la predicción.
- Manejo de tipos de columna estructurados mediante `sdm.TableTensor` e inferencia de tipos (`infer_stypes`).
- Escalado a contextos de hasta 8192 filas sin que la longitud del prompt crezca con el número de filas.
- Inferencia en GPU (CUDA) o CPU.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Clasificación con pocas etiquetas: en escenarios donde solo se dispone de unas pocas filas etiquetadas (por ejemplo, 2 filas de contexto), el modelo iguala el rendimiento que el TFM necesita 64-256 filas para alcanzar, lo que lo hace adecuado para dominios con datos etiquetados escasos.
- Predicción de riesgo en datos tabulares de negocio: clasificación binaria (por ejemplo, impago o fraude) usando un puñado de casos históricos etiquetados y descripciones de columnas en lenguaje natural.
- Clasificación multiclase de registros estructurados: asignación de categorías (hasta 8 clases) a filas nuevas de tablas como inventarios, registros clínicos o tickets, aprovechando las descripciones de columnas para desambiguar.
- Análisis exploratorio asistido: evaluación rápida de la calidad predictiva de una tabla antes de entrenar un modelo específico, usando el modelo como baseline en contexto con descripciones generadas de forma agéntica.
- Clasificación de datos tabulares con contexto grande: hasta 8192 filas de contexto, donde el LLM base se degrada por falta de contexto y el TLP mantiene el rendimiento del TFM con una inferencia hasta 15 veces más rápida.
- Integración en pipelines de datos estructurados: mediante la librería `structured-data-models`, el modelo se integra en flujos de Python que convierten DataFrames de pandas en `TableTensor` y devuelven probabilidades de clase para alimentar sistemas downstream.

## Benchmarks y rendimiento

La model card no presenta una tabla numérica de benchmarks por dataset, sino resultados agregados sobre 31 conjuntos de datos de TabArena, BeyondArena y STRABLE:

| Metrica | Resultado |
|---|---|
| Clasificacion binaria (AUROC, contexto bajo) | TLP supera al TFM hasta un 22 % y al LLM hasta un 12 % |
| Equivalencia de contexto | El TFM necesita 64-256 filas de contexto para igualar al TLP con 2 filas |
| Clasificacion multiclase (NLL, contexto alto) | TLP se mantiene por delante o dentro del error del TFM; el LLM queda por debajo del TFM en todos los tamanos de contexto |
| Tiempo de inferencia (contexto maximo del LLM) | TLP hasta 15 veces mas rapido que el LLM |
| Escalado del prompt | La longitud del prompt del TLP no crece con el numero de filas |

No se han publicado resultados de benchmarks numéricos detallados por dataset en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 8,9 GB en safetensors, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada; el código de ejemplo usa CUDA si está disponible y, en caso contrario, CPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la inferencia se realiza con la librería `structured-data-models` (`pip install structured-data-models`) mediante la clase `sdm.models.kumo.KumoLabsTLP`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card indica que el TLP es hasta 15 veces más rápido que el LLM en el mayor contexto evaluado y que su tiempo de inferencia se mantiene aproximadamente constante al crecer el número de filas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relativo | Licencia |
|---|---|---|---|---|---|
| Kumo Labs Tabular Language Predictor | Fusion TFM + LLM para clasificacion tabular | no disponible | Hasta 8192 filas (evaluacion) | Mejor AUROC en contexto bajo; hasta 15x mas rapido que el LLM | OpenMDW 1.1 + Nemotron Open Model License |
| Kumo Tabular (TFM) | Modelo fundacional tabular | no disponible | Requiere 64-256 filas para igualar al TLP con 2 | Inferior al TLP en contexto bajo; referencia en contexto alto | OpenMDW 1.1 |
| Nemotron 3 Nano 4B | LLM | 4B | Se agota en contextos altos | Inferior al TLP en AUROC (hasta 12 % en contexto bajo) y en NLL multiclase | NVIDIA Nemotron Open Model License |

No se dispone de comparativas con otros modelos fundacionales tabulares fuera de los componentes del propio TLP.

## Limitaciones y advertencias

- El rendimiento depende de la calidad de las descripciones textuales de la tabla y de las columnas; en la evaluación se generaron de forma agéntica para minimizar el error en validación, lo que puede no reproducirse en producción.
- La evaluación se limita a clasificación de hasta 8 clases y hasta 8192 filas de contexto; el comportamiento fuera de ese rango no está documentado.
- La licencia es mixta: el LM y el tokenizer se rigen por la NVIDIA Nemotron Open Model License, con términos distintos de OpenMDW 1.1, lo que debe revisarse antes de uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados; el modelo está orientado a clasificación tabular y no a generación de texto libre.
- El recuento de parámetros del repositorio no está verificado, por lo que no deben inferirse requisitos de memoria a partir del tamaño del repo.
- El modelo requiere la librería `structured-data-models` y el formato `TableTensor`, lo que añade dependencia de un ecosistema específico para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Kumo-Labs-Tabular-Language-Predictor
- Modelo base Kumo Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- Modelo base Nemotron 3 Nano 4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Paper en arXiv: https://arxiv.org/abs/2612.11190
- Repositorio structured-data-models: https://github.com/NVIDIA/structured-data-models
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
