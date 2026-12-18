# rista123/uas-bds

## Resumen

`rista123/uas-bds` es un artefacto de aprendizaje automatico publicado en Hugging Face por el usuario `rista123`, no un modelo de lenguaje. Segun su model card, se trata de un modelo predictivo entrenado sobre datos historicos bursatiles de Apple (`AAPL`) para estimar un objetivo relacionado con la cotizacion a partir de variables de trading. El propio autor lo enmarca como un trabajo academico ("uas" sugiere una evaluacion de asignatura) destinado a analisis de datos y aprendizaje en tareas de prediccion de series temporales o datos tabulares.

El artefacto se distribuye como ficheros serializados con `joblib` (`model.joblib`, `scaler.joblib` y `metadata.joblib`), lo que indica un flujo clasico de `scikit-learn` con un escalador previo y metadatos que describen las columnas numericas y categoricas. No hay informacion sobre arquitectura de red neuronal, parametros, contexto ni licencia. Su relevancia es limitada fuera del ambito docente: es un ejemplo reproducible de pipeline tabular, no un modelo fundacional ni una herramienta lista para produccion.

La ficha se redacta con la informacion disponible en la model card y en los metadatos de Hugging Face; cualquier dato ausente se indica explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de `scikit-learn` con `model.joblib` y `scaler.joblib`; el tipo concreto de estimador no se especifica) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial en inferencia) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos en formatos cuantizables) |
| Idiomas soportados | No disponible como modelo de lenguaje; la model card declara `language: id` (indonesio) para la documentacion |
| Licencia | No disponible |
| Formato de pesos | Serializacion `joblib` (`model.joblib`, `scaler.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del estimador. El codigo de inferencia muestra un flujo de preprocesamiento tabular con `pandas` y `numpy`: se construye una fila de ceros con las columnas esperadas (`metadata["fitur"]`), se rellenan las columnas numericas con los valores de entrada, se aplica codificacion one-hot a las columnas categoricas (generando nombres del tipo `columna_valor`) y finalmente se estandarizan las columnas numericas con el `scaler` guardado. Este patron es compatible con estimadores de `scikit-learn` como regresores lineales, arboles o ensembles, pero el tipo exacto no se declara.

El conjunto de entrenamiento es `AAPL_dataset_copied.csv`, con 1.258 filas y 15 columnas crudas: `Unnamed: 0`, `symbol`, `date`, `close`, `high`, `low`, `open`, `volume`, `adjClose`, `adjHigh`, `adjLow`, `adjOpen`, `adjVolume`, `divCash` y `splitFactor`. El periodo cubierto es del 27 de mayo de 2015 al 22 de mayo de 2020. No se indica el numero de tokens (no aplica), la composicion del dataset mas alla de esas columnas, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplican a un modelo tabular). Tampoco se especifica la variable objetivo ni si la tarea es regresion o clasificacion: la model card deja ambos campos como plantillas sin rellenar.

## Capacidades

- Prediccion tabular sobre datos historicos de `AAPL`: el modelo recibe un diccionario con columnas de trading (`open`, `high`, `low`, `close`, `volume`, `adjOpen`, `adjHigh`, `adjLow`, `adjClose`, `adjVolume`, `divCash`, `splitFactor`) y devuelve una prediccion mediante `model.predict`.
- Preprocesamiento integrado: escalado de variables numericas con `scaler.joblib` y codificacion one-hot de columnas categoricas (`symbol`, `date`) segun `metadata.joblib`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; la documentacion esta en indonesio.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Docencia y evaluacion academica: el artefacto sirve como ejemplo reproducible de un pipeline tabular completo (carga de datos, escalado, one-hot, serializacion con `joblib` y script de inferencia) para asignaturas de ciencia de datos.
- Analisis exploratorio de series bursatiles: permite reproducir el flujo de entrenamiento sobre el CSV de `AAPL` (1.258 filas, 2015-2020) y comparar metricas de regresion o clasificacion en un cuaderno.
- Prototipado de features de trading: el esquema de entrada documentado (`open`, `high`, `low`, `close`, `volume` y sus versiones ajustadas) sirve de plantilla para construir pipelines de features sobre otros tickers.
- Validacion de tecnicas de preprocesamiento: el uso de `metadata["kolom_numerik"]` y `metadata["kolom_kategorikal"]` permite experimentar con escalado y codificacion one-hot sin reescribir el codigo de inferencia.
- Benchmark interno de modelos tabulares: al estar serializado en `joblib`, se puede sustituir `model.joblib` por otro estimador de `scikit-learn` manteniendo el mismo contrato de entrada y comparar resultados.
- Demostracion de despliegue ligero: el artefacto no requiere GPU ni frameworks de inferencia de LLM; basta con `scikit-learn`, `joblib`, `numpy` y `pandas` para ejecutar `model.predict` en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tabla de metricas de la model card aparece como plantilla sin valores (`[Nama metrik, misal: MAE / RMSE / R2 / Accuracy / F1]` y `[Isi angka hasil uji di notebook]`), y no se indica el tipo de tarea ni la variable objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo tabular serializado con `joblib` que se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el artefacto se carga en memoria con `joblib.load` y el dataset de entrenamiento tiene 1.258 filas y 15 columnas, por lo que el consumo de RAM es minimo.
- Opciones de despliegue: ejecucion directa con Python y `scikit-learn` (version no especificada en la model card), `joblib`, `numpy` y `pandas`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un estimador tabular de `scikit-learn`, la inferencia por fila es del orden de microsegundos a milisegundos, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, y el artefacto no declara arquitectura, tamano ni metricas que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card esta incompleta: los campos de tipo de tarea (regresion o clasificacion), significado del target, metrica de evaluacion y version de `scikit-learn` aparecen como plantillas sin rellenar.
- No se declara licencia, por lo que no se puede asumir uso comercial permitido; en ausencia de licencia explicita, los derechos quedan reservados por defecto.
- El dataset cubre un periodo concreto (27 de mayo de 2015 a 22 de mayo de 2020) y un unico ticker (`AAPL`); el modelo no es extrapolable a otros activos ni a regimenes de mercado posteriores sin reentrenamiento.
- Riesgo de sobreajuste y de fuga de informacion: en prediccion de series temporales con datos tabulares es habitual que el split no respete el orden temporal; la model card no documenta la estrategia de particion.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento.
- No se documentan sesgos, limitaciones de idioma ni restricciones de contexto porque no es un modelo de lenguaje.
- El identificador del autor (`rista123`) y el nombre del repositorio (`uas-bds`) sugieren un trabajo academico sin mantenimiento; no hay garantias de soporte ni de actualizaciones.
- El codigo de ejemplo asume que todas las columnas categoricas generan dummies con el formato `columna_valor`; entradas con valores no vistos durante el entrenamiento se ignoraran silenciosamente.

## Enlaces

- Hugging Face: https://huggingface.co/rista123/uas-bds
- Dataset citado en la model card: `AAPL_dataset_copied.csv` (el enlace de origen aparece como plantilla sin rellenar: "[Isi tautan sumber dataset dari tugas/notebook kamu]")
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
