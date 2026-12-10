# RhizomeResearch/tabpfn-v3-regressor-timeseries

## Resumen

TabPFN-3 es un modelo fundacional para datos tabulares desarrollado por Prior Labs. A diferencia de los modelos de lenguaje, no genera texto: resuelve tareas de clasificación y regresión sobre una tabla nueva mediante aprendizaje en contexto (in-context learning), en un único forward pass y sin entrenamiento por gradiente. El repositorio que nos ocupa, `RhizomeResearch/tabpfn-v3-regressor-timeseries`, es una conversión independiente del checkpoint regresor especializado en series temporales de TabPFN-3, publicada por Rhizome Research para su uso con Meristax, una librería JAX/Equinox de modelos multimodales.

La relevancia de esta ficha es doble. Por un lado, documenta una variante concreta (regresión sobre datos con estructura temporal) de un modelo fundacional tabular que compite directamente con gradient boosting y con el entrenamiento supervisado clásico. Por otro, ilustra un patrón de distribución creciente: conversiones de pesos a ecosistemas alternativos (JAX/Equinox, safetensors) que mantienen la licencia upstream.

El checkpoint contiene 58.274.936 parámetros (unos 58,3 M) y ocupa 233,2 MB en safetensors. Se trata de un transformer de tamaño contenido, pensado para inferencia en CPU o GPU modesta, y hereda la licencia TabPFN-3 License v1.0 de Prior Labs, no la licencia del proyecto Meristax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para aprendizaje en contexto (tabpfn), variante regresor especializada en series temporales |
| Parametros totales | 58.274.936 (58,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el contexto lo define el conjunto de entrenamiento pasado en el forward pass) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no aplica (modelo tabular, no linguistico) |
| Licencia | TabPFN-3 License v1.0 (tabpfn-3-license-v1.0) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Libreria | meristax |
| Tamano del repo | 0,2 GB |
| Modelo base | Prior-Labs/tabpfn_3 |
| Pipeline | tabular-regression |
| Modalidad | tabular |

## Arquitectura y entrenamiento

El modelo es un transformer que implementa el paradigma de aprendizaje en contexto aplicado a datos tabulares: el conjunto de entrenamiento (filas con sus etiquetas) se pasa como contexto de entrada y el modelo predice directamente sobre las filas de consulta en un solo forward pass, sin actualizar pesos. La variante `timeseries` está especializada en tablas con estructura temporal, según indica la model card al listar variantes para datos binarios, multiclase, fuera de distribución, de tamano medio y de series temporales.

Los pesos originales provienen de `Prior-Labs/tabpfn_3`, en concreto del checkpoint `tabpfn-v3-regressor-v3_20260506_timeseries.ckpt`. La conversión se realizó desde un archivo Equimo 1.1.1-a6 del repositorio `poiretclement/equimo` (SHA-256 `377783118033c84e6a8b6ee66f12579a013e7d23642378091b88080de7f44d01`) al layout de parámetros JAX/Equinox de Meristax, almacenado en safetensors. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el informe técnico referenciado (arXiv:2605.13986) es la fuente primaria para esos datos.

La innovación técnica central es el propio enfoque in-context: elimina el ajuste de hiperparámetros y el entrenamiento por tarea, sustituyéndolos por una inferencia condicionada al conjunto de entrenamiento. La conversión a Meristax añade verificación de integridad (SHA-256 por archivo) y permite cargar los pesos directamente en otra precisión o en acelerador mediante `dtype=` y `device=`.

## Capacidades

- Regresión tabular en contexto: predice variables objetivo continuas sobre una tabla nueva sin entrenamiento por gradiente.
- Especialización en series temporales: variante entrenada para tablas con estructura temporal.
- Inferencia en un único forward pass: el conjunto de entrenamiento actúa como contexto.
- Ejecución vectorizada: el modelo toma un ejemplo no batcheado; el batching se hace con `jax.vmap`.
- Carga con verificación de integridad (SHA-256) y control de precisión y dispositivo.
- Sin capacidades de generación de texto, visión, audio ni tool calling: es un modelo estrictamente tabular.
- Multilingüismo: no aplica.

## Casos de uso

- Predicción de demanda y ventas: dado un histórico de series temporales con variables exógenas, el modelo regresa valores futuros en un solo forward pass, útil para previsiones a corto plazo sin reentrenar por producto.
- Forecasting financiero exploratorio: estimación rápida de series de precios o indicadores con pocos datos históricos, aprovechando el aprendizaje en contexto para prototipar antes de invertir en un pipeline supervisado.
- Mantenimiento predictivo: regresión del tiempo hasta fallo o de la degradación de un sensor a partir de lecturas temporales, con la ventaja de no requerir ajuste de hiperparámetros por máquina.
- Análisis de sensores IoT: regresión sobre flujos de telemetría para estimar magnitudes no medidas directamente (consumo, temperatura, carga) en entornos con datos escasos.
- Baselines rápidos en investigación: referencia fuerte y reproducible para comparar contra gradient boosting o modelos secuenciales en benchmarks de regresión temporal.
- Evaluación en entornos con restricciones de datos: cuando no hay suficientes muestras para entrenar un modelo supervisado, el aprendizaje en contexto permite obtener predicciones razonables con el conjunto disponible como contexto.
- Prototipado en JAX: integración en pipelines de investigación que ya usan JAX/Equinox, con carga directa en acelerador y control de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas (RMSE, MAE, R²) ni comparaciones; el informe técnico de TabPFN-3 (arXiv:2605.13986) es la referencia para evaluar el rendimiento de la familia.

## Requisitos de hardware

- VRAM estimada: con 58,3 M de parámetros, los pesos en fp32 ocupan unos 233 MB; en bf16/fp16, unos 117 MB. El consumo real depende del tamano del contexto (número de filas de entrenamiento) y del batching.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para uso típico; A100, H100 o RTX 4090 sobran para este modelo y solo aportan ventaja en throughput.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para conjuntos pequenos.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamano del contexto y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-regressor-timeseries (esta ficha) | 58,3 M | definido por el conjunto de contexto | Transformer in-context, regresión temporal | TabPFN-3 License v1.0 | Hugging Face (conversión Meristax) |
| TabPFN-3 upstream (Prior-Labs/tabpfn_3) | no disponible | no disponible | Transformer in-context, variantes clasificación/regresión | TabPFN-3 License v1.0 | Hugging Face (oficial) |
| Gradient boosting (XGBoost/LightGBM) | no aplica (modelo por tarea) | no aplica | Árboles potenciados, entrenamiento supervisado | Apache-2.0 / MIT | Amplia |
| Modelos secuenciales para series temporales (p. ej. PatchTST) | variable | variable | Transformer supervisado por tarea | variable | Amplia |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: TabPFN-3 License v1.0, distinta de las licencias MIT y Apache-2.0 de Meristax; conviene revisar los términos vigentes antes de uso comercial, ya que pueden cambiar upstream.
- Conversión no oficial: es una conversión independiente de Rhizome Research, sin aval de los autores originales; no debe presentarse como release oficial.
- Ámbito estricto: solo regresión tabular con especialización temporal; no sirve para texto, visión ni otras modalidades.
- Contexto limitado por recursos: el rendimiento y el coste dependen del tamano del conjunto de entrenamiento pasado como contexto; conjuntos muy grandes pueden degradar latencia y precisión.
- Riesgo de extrapolación: como todo modelo in-context, puede fallar ante distribuciones muy distintas de las vistas en su entrenamiento (datos fuera de distribución).
- Sesgos: no documentados en la información disponible; dependen de los datos de entrenamiento upstream.
- Alucinación: en el sentido tabular, predicciones poco fiables sin señal de incertidumbre calibrada documentada.
- Sin benchmarks publicados en esta ficha: la evaluación de calidad debe hacerse contra el informe técnico de TabPFN-3.
- Idiomas: no aplica; no es un modelo lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-regressor-timeseries
- Modelo base upstream: https://huggingface.co/Prior-Labs/tabpfn_3
- Repositorio TabPFN (Prior Labs): https://github.com/PriorLabs/TabPFN
- Informe técnico TabPFN-3: https://arxiv.org/abs/2605.13986
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
