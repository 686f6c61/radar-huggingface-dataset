# OpenSTEF/chronos-2-onnx

## Resumen

Chronos-2 ONNX es la exportación al formato ONNX del modelo fundacional de series temporales amazon/chronos-2, realizada por el equipo de OpenSTEF para su uso dentro del ecosistema de predicción energética OpenSTEF. No se trata de un modelo nuevo: los pesos no se reentrenan ni se ajustan, sino que se reimplementan en ONNX los operadores que el trazador no soporta de forma nativa (media y suma con tolerancia a NaN, arcsinh y la reconfiguración de parches) y se exporta el grafo resultante en variantes estáticas y dinámicas, en fp32 e int8.

El interés de esta ficha radica en que permite ejecutar un modelo fundacional de forecasting de series temporales sin depender de PyTorch, con un runtime ligero como ONNX Runtime y con la posibilidad de compilar a CoreML en la variante estática. El repositorio ocupa 3,3 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo original.

La relevancia práctica está en el dominio energético: la ventana estática está dimensionada explícitamente para 60 días de contexto a resolución de 15 minutos y un horizonte de 7 días, con una serie objetivo y tres covariables, que es exactamente el patrón de carga y predicción de un sistema de gestión de red eléctrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer fundacional para series temporales (arquitectura interna de amazon/chronos-2, no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 5760 pasos en la variante estatica (60 dias a 15 minutos); variable en las dinamicas |
| Tipos de cuantizacion | fp32 (estatica y dinamica) e int8 (dinamica) |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (static fp32, dynamic fp32, dynamic int8) |

## Arquitectura y entrenamiento

El modelo subyacente es amazon/chronos-2, un modelo fundacional para pronóstico de series temporales. La model card del export no describe la arquitectura interna del transformer original ni los datos de entrenamiento (número de tokens, composición del corpus o si hubo ajuste por RLHF/DPO); esa información correspondería a la model card de amazon/chronos-2, no incluida en la información proporcionada.

La aportación técnica de este repositorio es exclusivamente de exportación. El grafo ONNX reimplementa con operadores equivalentes la media y la suma tolerantes a NaN, la función arcsinh y la reconfiguración de parches (patch reshape), y recalcula el buffer de frecuencias del embedding rotatorio que el cargador original deja sin inicializar. Las variantes estáticas congelan todas las dimensiones (batch de 4 series, contexto de 5760 pasos, horizonte de 672 pasos), lo que las hace aptas para CoreML y más rápidas de cargar, a cambio de aceptar una única ventana. Las variantes dinámicas dejan libres los ejes de contexto, horizonte y número de covariables. Cada variante se validó contra la referencia en PyTorch antes de publicarse.

## Capacidades

- Pronóstico de series temporales multivariante con covariables futuras conocidas.
- Manejo de valores ausentes mediante operadores tolerantes a NaN en el grafo exportado.
- Soporte de contexto largo: hasta 5760 pasos (60 días a 15 minutos) en la variante estática.
- Horizonte de predicción de hasta 672 pasos (7 días a 15 minutos) en la variante estática.
- Procesamiento por lotes de varias series simultáneas (4 series en la variante estática: una objetivo y tres covariables).
- Ejecución sin PyTorch mediante ONNX Runtime; compilación a CoreML en la variante estática.
- No soporta generación de texto, código, visión, tool calling ni razonamiento multi-step: es un modelo puramente numérico de forecasting.

## Casos de uso

- Previsión de carga eléctrica a 7 días: con contexto de 60 días a 15 minutos y horizonte de 672 pasos, la variante estática encaja directamente en la planificación semanal de demanda de un operador de red.
- Predicción de generación renovable: usar la serie de producción eólica o solar como objetivo y la previsión meteorológica como covariable futura, aprovechando el soporte nativo de `future_covariates`.
- Despacho y equilibrado de red: la variante int8 reduce el tamaño del artefacto para despliegues con memoria limitada en nodos de borde de subestación, a costa de una desviación máxima frente a PyTorch de 0,8853.
- Integración en pipelines OpenSTEF: el modelo se resuelve mediante `HubCheckpoint` y el fichero de metadatos adyacente a los pesos determina la ruta de inferencia, lo que simplifica el cambio de versión del checkpoint.
- Pronóstico con covariables exógenas en entornos industriales: temperatura, calendario o variables de proceso como series auxiliares, hasta tres covariables en la variante estática y sin límite fijo en las dinámicas.
- Despliegue en dispositivos Apple: la variante estática fp32 es elegible para CoreML, lo que permite ejecutar el pronóstico en local sin servidor.
- Backtesting y evaluación de modelos: las variantes dinámicas permiten variar contexto y horizonte en tiempo de ejecución para reproducir configuraciones de validación distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión predictiva en la información disponible. La model card solo aporta métricas de fidelidad de la exportación frente a la referencia en PyTorch:

| Variante | Precision | Formas estaticas | Desviacion maxima vs torch |
|---|---|---|---|
| chronos-2_static.onnx | fp32 | si | 9,537e-06 |
| chronos-2.onnx | fp32 | no | 8,583e-06 |
| chronos-2_int8.onnx | int8 | no | 0,8853 |

## Requisitos de hardware

- El repositorio completo ocupa 3,3 GB, pero el peso en memoria depende de la variante descargada; no se detalla el tamaño individual de cada fichero.
- La variante int8 está pensada para reducir tamaño y es la opción para entornos con memoria restringida.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el modelo se ejecuta sobre ONNX Runtime, que soporta CPU y GPU, pero la model card no especifica aceleradores validados.
- Cabe en GPU de consumo: no confirmado en la información disponible; la ejecución en CPU es viable por el uso de ONNX Runtime y por la exportación realizada con `torch=2.12.1+cpu`.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.27.0), CoreML para la variante estática, e integración con OpenSTEF vía `HubCheckpoint`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTEF/chronos-2-onnx | no disponible | 5760 pasos (estatico) | ONNX | apache-2.0 | Hugging Face |
| amazon/chronos-2 | no disponible | no disponible en esta ficha | PyTorch (formato original) | apache-2.0 | Hugging Face |
| Otros modelos fundacionales de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es frente al modelo original: chronos-2-onnx no modifica los pesos, solo el formato de ejecución, por lo que la calidad predictiva debería ser equivalente salvo por la desviación numérica indicada (del orden de 1e-05 en fp32).

## Limitaciones y advertencias

- La variante estática solo acepta una ventana concreta: batch de 4 series, contexto de 5760 pasos y horizonte de 672 pasos. Cualquier otra configuración requiere una variante dinámica.
- La cuantización int8 introduce una desviación máxima de 0,8853 frente a la referencia en PyTorch, muy superior a la del fp32; conviene validar la precisión en el caso de uso antes de desplegarla en producción.
- El modelo base está entrenado para series temporales; no procesa texto ni otros dominios, y no dispone de capacidades de razonamiento o generación.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo numérico, el riesgo principal es el mal rendimiento fuera de la distribución de entrenamiento del modelo original.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de pronósticos poco fiables en series con patrones no vistos o con covariables mal especificadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la atribución y los derechos sobre los pesos permanecen en los autores originales; el código de `openstef-checkpoints` está bajo MPL-2.0, que no se extiende a los pesos.
- El campo `inference: false` en la model card indica que el modelo no está pensado para el pipeline de inferencia estándar de Hugging Face; debe consumirse a través de ONNX Runtime u OpenSTEF.
- No se especifica la versión concreta del modelo fuente (`amazon/chronos-2 @ unknown`), lo que dificulta la trazabilidad exacta respecto a una revisión concreta del repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenSTEF/chronos-2-onnx
- Modelo base: https://huggingface.co/amazon/chronos-2
- Herramienta de exportación: https://github.com/OpenSTEF/openstef-checkpoints
- Proyecto OpenSTEF: https://github.com/OpenSTEF/openstef
