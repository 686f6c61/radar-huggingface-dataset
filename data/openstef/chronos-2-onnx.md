# OpenSTEF/chronos-2-onnx

## Resumen

OpenSTEF/chronos-2-onnx es la exportación a formato ONNX del modelo fundacional de series temporales `amazon/chronos-2`, publicada por el proyecto OpenSTEF para su uso en su ecosistema de previsión energética. No se trata de un modelo nuevo ni reentrenado: los pesos son idénticos a los del modelo original de Amazon y únicamente se ha reescrito el grafo computacional para hacerlo compatible con ONNX Runtime.

La relevancia de esta ficha radica en que facilita el despliegue en producción de un modelo fundacional de forecasting sin dependencias de PyTorch, con variantes estáticas y dinámicas, y con una versión cuantizada en int8 que reduce el tamaño del repositorio (3,3 GB en total). Está pensado para integrarse en pipelines de previsión de demanda eléctrica y renovables dentro de OpenSTEF, aunque al ser un export genérico de Chronos-2 puede emplearse en cualquier tarea de forecasting univariante o multivariante con covariables.

La información disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es limitada, ya que la model card se centra en los detalles de la exportación ONNX y remite al modelo base para esas especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (Chronos-2); detalles internos no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 5760 pasos en la variante estática (60 días a resolución de 15 minutos); las variantes dinámicas aceptan contexto variable |
| Tipos de cuantizacion | fp32 (estática y dinámica) e int8 (dinámica) |
| Idiomas soportados | no aplica (modelo numérico de series temporales) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`chronos-2_static.onnx`, `chronos-2.onnx`, `chronos-2_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `amazon/chronos-2`, un modelo fundacional para previsión de series temporales. La model card de esta exportación no detalla la arquitectura interna (número de capas, dimensión de atención, mecanismo exacto), por lo que esos datos deben consultarse en la ficha del modelo original. Lo que sí se documenta es que el export reimplementa en operadores ONNX equivalentes varias operaciones que el trazador de ONNX no soporta: la media y suma con conciencia de NaN, el arcsinh y el reshape de parches, además de recalcular el buffer de frecuencias del rotary embedding que el cargador original deja sin inicializar.

No se ha realizado ningún reentrenamiento ni ajuste fino: los pesos son los originales de Chronos-2. La exportación se validó comparando cada variante contra la referencia en PyTorch sobre entradas representativas, con desviaciones máximas de 2,098e-05 (estática fp32), 1,049e-05 (dinámica fp32) y 0,7608 (int8). La variante estática fija todas las dimensiones (batch de 4 series: 1 objetivo y 3 covariables, contexto de 5760 pasos, horizonte de 672 pasos), lo que la hace apta para CoreML y más rápida de cargar; las dinámicas dejan libres los ejes de contexto, horizonte y número de covariables, con horizonte máximo de 1344 pasos (14 días).

## Capacidades

- Previsión de series temporales univariantes y multivariantes con covariables futuras.
- Soporte de horizonte de predicción variable en las variantes dinámicas (hasta 1344 pasos, 14 días a resolución de 15 minutos).
- Manejo de valores faltantes mediante operaciones NaN-aware en el grafo exportado.
- Contexto largo en la variante estática (5760 pasos, equivalentes a 60 días a 15 minutos).
- Inferencia sin PyTorch mediante ONNX Runtime.
- Compatibilidad con CoreML en la variante estática fp32.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes, al ser un modelo puramente numérico de forecasting.

## Casos de uso

- Previsión de demanda eléctrica a corto plazo: integrado en OpenSTEF mediante `HubCheckpoint`, el modelo genera previsiones a 7 o 14 días con resolución de 15 minutos usando como covariables temperatura, calendario o históricos de generación.
- Gestión de activos renovables: predecir la producción eólica o solar con covariables meteorológicas futuras, aprovechando el soporte de `future_covariates` del grafo ONNX.
- Despliegue en entornos sin PyTorch: la exportación ONNX permite ejecutar el modelo en servicios ligeros con ONNX Runtime, reduciendo el peso de dependencias en contenedores de producción.
- Ejecución en dispositivos Apple: la variante estática fp32 es elegible para CoreML, lo que facilita la inferencia local en macOS o iOS para aplicaciones de monitorización energética.
- Optimización de tamaño en edge: la variante int8 reduce el espacio en disco y memoria a costa de una desviación mayor (0,7608 frente a ~1e-05 en fp32), adecuada cuando el margen de error lo permite.
- Sistemas de alerta temprana en redes de distribución: con contexto de 60 días el modelo captura estacionalidad semanal y diaria para detectar picos anómalos de consumo.
- Investigación reproducible en forecasting: al mantener los pesos originales y publicar el pipeline de exportación (`openstef-checkpoints`), sirve como referencia para comparar implementaciones ONNX frente a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento documentada es la desviación máxima frente a la referencia en PyTorch:

| Variante | Precisión | Formas estáticas | Desviación máxima vs torch |
|---|---|---|---|
| `chronos-2_static.onnx` | fp32 | sí | 2,098e-05 |
| `chronos-2.onnx` | fp32 | no | 1,049e-05 |
| `chronos-2_int8.onnx` | int8 | no | 0,7608 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 3,3 GB, por lo que cada variante individual será sustancialmente menor, pero no se detalla el tamaño por archivo.
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime puede correr en CPU o GPU compatibles con los execution providers de ONNX Runtime.
- Cabe en GPU de consumo: probablemente sí en función de la variante (int8 y fp32), pero no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (tooling verificado con onnxruntime 1.27.0), CoreML para la variante estática fp32, e integración directa en OpenSTEF mediante `HubCheckpoint`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTEF/chronos-2-onnx | no disponible | hasta 5760 pasos (estática) / variable (dinámica) | apache-2.0 | ONNX | Hugging Face |
| amazon/chronos-2 | no disponible | no disponible en esta ficha | apache-2.0 (según la exportación) | PyTorch (presumible) | Hugging Face |
| Otros modelos fundacionales de forecasting | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas como TimesFM, Moirai o Lag-Llama en la información disponible.

## Limitaciones y advertencias

- La variante estática solo acepta una ventana concreta (batch 4, contexto 5760, horizonte 672); para cualquier otra configuración hay que usar una variante dinámica.
- La cuantización int8 introduce una desviación máxima de 0,7608 frente a la referencia, muy superior a la de fp32 (~1e-05); debe evaluarse si ese error es aceptable en el caso de uso.
- El horizonte máximo de las variantes dinámicas es de 1344 pasos (14 días a 15 minutos); no se soportan horizontes mayores sin cambiar de aproximación.
- Los pesos no han sido reentrenados ni ajustados; el rendimiento depende íntegramente de Chronos-2 original.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo opera sobre datos numéricos, no sobre texto.
- La licencia apache-2.0 permite uso comercial, pero la atribución y los derechos sobre los pesos permanecen en los autores originales de Amazon; se recomienda citar su trabajo en publicaciones.
- La herramienta de exportación (`openstef-checkpoints`) está bajo MPL-2.0, licencia que no se extiende a los pesos.
- El modelo se publica con `inference: false` en los metadatos, lo que puede afectar a la carga automática desde algunas librerías de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenSTEF/chronos-2-onnx
- Modelo base: https://huggingface.co/amazon/chronos-2
- Repositorio OpenSTEF: https://github.com/OpenSTEF/openstef
- Herramienta de exportación: https://github.com/OpenSTEF/openstef-checkpoints
