# RhizomeResearch/tabpfn-v3-regressor-mediumdata

## Resumen

tabpfn-v3-regressor-mediumdata es la conversión a JAX/Equinox del checkpoint regresor de TabPFN-3 especializado en tablas de tamaño medio, publicada por RhizomeResearch dentro de su librería Meristax. TabPFN-3 es el modelo fundacional tabular de Prior Labs basado en transformer: resuelve clasificación y regresión sobre una tabla nueva mediante aprendizaje en contexto (in-context learning), en un único forward pass y sin entrenamiento por gradiente sobre los datos del usuario. Este repositorio contiene únicamente la variante regresora `mediumdata`.

El interés de esta ficha es doble. Por un lado, documenta un checkpoint de 58,27 millones de parámetros (233,2 MB en safetensors) que reproduce la arquitectura y los pesos del modelo original en el ecosistema JAX, lo que permite integrarlo en pipelines acelerados con XLA y `jax.vmap`. Por otro, aclara el régimen de licencia: los pesos derivan de TabPFN-3 y conservan la TabPFN-3 License v1.0, no las licencias MIT y Apache-2.0 de Meristax.

No se dispone de información pública sobre benchmarks, idiomas soportados ni detalles del dataset de entrenamiento en la información proporcionada; esta ficha lo indica explícitamente en cada apartado afectado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para datos tabulares (familia TabPFN), implementación JAX/Equinox |
| Parametros totales | 58.274.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del número de filas y columnas de la tabla de contexto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, con opción de cargar en otra precisión mediante `dtype=` |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | TabPFN-3 License v1.0 (license_name: tabpfn-3-license-v1.0) |
| Formato de pesos | safetensors (233,2 MB), con `config.json` de procedencia |
| Pipeline | tabular-regression |
| Libreria | meristax |
| Modelo base | Prior-Labs/tabpfn_3 |
| Variante | tabpfn_v3_regressor_mediumdata |
| Tamano del repo | 0,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia TabPFN orientado a regresión tabular. La innovación central de TabPFN es el aprendizaje en contexto: el conjunto de entrenamiento se pasa como contexto en el propio forward pass y el modelo infiere la predicción sobre las filas nuevas sin ajuste de parámetros ni entrenamiento por gradiente. Esta variante `mediumdata` está especializada en tablas de tamaño medio, según la nomenclatura del upstream, que publica además variantes para datos binarios, multiclase, out-of-distribution y series temporales.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO (conceptos, por otra parte, poco habituales en modelos tabulares). Sí se documenta el proceso de conversión: los pesos se transformaron desde un archivo Equimo 1.1.1-a6 del repositorio `poiretclement/equimo` (SHA-256 `0fc1f352a4a3ef9fae568cad477498ff1104396970c546fc61023e58ba915407`) al layout de parámetros JAX/Equinox de Meristax y se almacenaron en safetensors. La carga verifica cada archivo contra su digest SHA-256 y construye la arquitectura sin asignar pesos aleatorios previamente. El modelo toma un ejemplo no batcheado; el batching se realiza con `jax.vmap`.

## Capacidades

- Regresión tabular en contexto: predice la variable objetivo de filas nuevas a partir de una tabla de contexto, en un solo forward pass.
- Aprendizaje sin entrenamiento sobre los datos del usuario: no requiere ajuste de gradientes ni búsqueda de hiperparámetros por tabla.
- Especialización en tablas de tamaño medio, según la variante `mediumdata`.
- Ejecución en JAX con aceleración XLA y batching mediante `jax.vmap`.
- Carga configurable en otra precisión o dispositivo con los argumentos `dtype=` y `device=`.
- Verificación de integridad de pesos por SHA-256 en la carga.
- No disponible: soporte de tool calling, capacidades de agente, modalidad de visión o audio y capacidades multilingües (el modelo es tabular, no lingüístico).

## Casos de uso

- Predicción de precios o demanda sobre tablas de tamaño medio: se pasa el histórico como contexto y el modelo devuelve la estimación para las filas nuevas sin reentrenar, lo que reduce el ciclo de iteración frente a un gradient boosting convencional.
- Baselines rápidos en proyectos de ciencia de datos: sirve como referencia inmediata antes de invertir en ingeniería de features y ajuste de modelos clásicos, gracias a su funcionamiento en un único forward pass.
- Evaluación de pipelines JAX: al estar convertido a JAX/Equinox, permite probar integraciones con XLA, `jax.vmap` y aceleradores sin salir del ecosistema.
- Prototipado de modelos tabulares en producción con verificación de integridad: la comprobación SHA-256 en la carga encaja en pipelines que exigen trazabilidad de artefactos.
- Investigación sobre aprendizaje en contexto: permite reproducir y analizar el comportamiento de TabPFN-3 en el régimen de tablas medianas dentro de un stack JAX.
- Experimentos comparativos de regresión tabular: útil para contrastar el rendimiento de un modelo fundacional tabular frente a métodos clásicos en conjuntos de tamaño medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 233,2 MB en safetensors; con 58,27 millones de parámetros, la inferencia en fp32 requiere del orden de 0,25 GB solo para pesos, más el estado de activaciones del contexto tabular.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; el tamaño del modelo no exige A100 ni H100, aunque estas aceleran el cómputo XLA.
- GPU de consumo: cabe holgadamente en tarjetas de consumo actuales (por ejemplo, series RTX 30/40), condicionado por la memoria necesaria para el contexto tabular.
- Opciones de despliegue: librería Meristax sobre JAX/Equinox; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-regressor-mediumdata (esta ficha) | 58.274.936 | no disponible | Regresión tabular en contexto | TabPFN-3 License v1.0 | Hugging Face (RhizomeResearch) |
| Prior-Labs/tabpfn_3 | no disponible en la información | no disponible | Clasificación y regresión tabular | TabPFN-3 License v1.0 | Hugging Face (upstream oficial) |
| Modelos clásicos de regresión tabular (gradient boosting) | no aplica | no aplica | Regresión tabular con entrenamiento | variable | amplia |

La información proporcionada no incluye datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia: los pesos conservan la TabPFN-3 License v1.0, no las licencias MIT y Apache-2.0 de Meristax; los términos pueden cambiar upstream y deben consultarse antes de cualquier uso, incluido el comercial.
- Esta conversión es independiente y no es un lanzamiento oficial de Prior Labs; no implica respaldo de los autores originales.
- Ámbito restringido a regresión tabular: no es un modelo de lenguaje, visión ni audio.
- El rendimiento depende del tamaño y la calidad de la tabla de contexto; la variante está especializada en tablas medianas y no cubre necesariamente otros regímenes.
- No se documentan sesgos conocidos ni tasas de alucinación; en modelos tabulares el riesgo se traslada a predicciones mal calibradas fuera de la distribución del contexto.
- Sin datos publicados de benchmarks, idiomas ni latencia, la evaluación en producción debe realizarse con validación propia.
- El modelo procesa un ejemplo no batcheado por llamada; el batching exige `jax.vmap`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-regressor-mediumdata
- Modelo upstream: https://huggingface.co/Prior-Labs/tabpfn_3
- Repositorio TabPFN: https://github.com/PriorLabs/TabPFN
- Paper TabPFN-3: https://arxiv.org/abs/2605.13986
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
- Licencia upstream: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
