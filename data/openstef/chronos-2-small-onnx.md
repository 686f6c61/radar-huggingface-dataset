# OpenSTEF/chronos-2-small-onnx

## Resumen

Chronos-2-small ONNX es la exportación a formato ONNX del modelo fundacional de series temporales `autogluon/chronos-2-small`, publicada por el proyecto OpenSTEF (Open Short-Term Energy Forecasting). No se trata de un modelo nuevo ni reentrenado: los pesos son idénticos a los del modelo original de AutoGluon, y el trabajo del exportador consiste en traducir el grafo de PyTorch a ONNX para permitir inferencia sin dependencia de PyTorch, con variantes de forma estática y dinámica y precisión fp32 e int8.

El modelo resuelve el problema de forecasting multivariante con covariables: dado un contexto histórico de una serie objetivo y varias series covariables, produce un horizonte de predicción. La exportación está pensada específicamente para el caso de uso energético de OpenSTEF, con una ventana estática calibrada a resolución de 15 minutos (60 días de contexto, 7 días de horizonte), que es el régimen típico de previsión de carga y generación en redes eléctricas.

La relevancia de esta ficha es práctica: ofrece a desarrolladores que despliegan modelos de series temporales en producción una vía de inferencia portable (ONNX Runtime, CoreML) sin arrastrar el stack de PyTorch, con validación numérica explícita frente a la referencia en torch. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer fundacional para series temporales (Chronos-2), exportado a grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 5760 pasos en la variante estática (60 días a 15 minutos); libre en las variantes dinámicas |
| Tipos de cuantizacion | fp32 (estática y dinámica) e int8 (dinámica) |
| Idiomas soportados | no aplica (modelo numérico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chronos-2-small_static.onnx`, `chronos-2-small.onnx`, `chronos-2-small_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `autogluon/chronos-2-small`, un modelo fundacional de series temporales de la familia Chronos-2 de AutoGluon. La model card del export no detalla la arquitectura interna más allá de identificar el modelo fuente, por lo que los detalles de capas, dimensiones y mecanismo de atención no están disponibles en la información proporcionada. Lo que sí documenta el exportador es el proceso de conversión: se reimplementan en operadores ONNX equivalentes varias operaciones que el trazador de ONNX no soporta (media y suma con propagación de NaN, arcsinh y el reshape de parches), y se recalcula el buffer de frecuencias del rotary embedding que el cargador original deja sin inicializar.

No hay reentrenamiento ni ajuste fino: los pesos se mantienen intactos. La validación numérica reportada es de una desviación máxima de 7,629e-05 frente a la referencia en torch para las variantes fp32, y de 13,6 para la variante int8. Esa desviación de 13,6 en int8 es un dato importante: indica que la cuantización introduce un error numérico sustancial en la salida y debe evaluarse contra la tolerancia del caso de uso antes de adoptarla en producción.

## Capacidades

- Previsión de series temporales univariantes y multivariantes con covariables futuras conocidas.
- Soporte de covariables: la variante estática acepta una serie objetivo más tres series covariables por lote.
- Enmascaramiento de atención (`attention_mask`) para gestionar huecos o longitudes variables en el contexto.
- Enmascaramiento de covariables futuras (`future_covariates_mask`) para horizontes parcialmente conocidos.
- Identificadores de grupo (`group_ids`) para tratar varias series dentro de un mismo lote.
- Inferencia portable vía ONNX Runtime, sin dependencia de PyTorch.
- Variantes de forma dinámica que permiten variar contexto, horizonte y número de covariables en tiempo de ejecución.
- Variante estática compatible con CoreML por fijar todas las dimensiones.
- No dispone de tool calling, generación de texto, visión ni capacidades de agente: es un modelo puramente numérico de forecasting.

## Casos de uso

- Previsión de carga eléctrica a corto plazo: con la variante estática se alimenta un contexto de 60 días a resolución de 15 minutos y se obtiene un horizonte de 7 días, que es exactamente el régimen de planificación semanal de un operador de red o un agregador.
- Previsión de generación renovable: usando temperatura, irradiancia o velocidad de viento como covariables futuras (las tres series adicionales que admite la variante estática), el modelo produce la predicción de producción solar o eólica para el horizonte semanal.
- Despliegue en dispositivos sin PyTorch: la variante estática fp32, elegible para CoreML, permite ejecutar el modelo en entornos Apple o en contenedores mínimos donde instalar torch es inviable por tamaño o por política de dependencias.
- Integración en pipelines de OpenSTEF: el proyecto resuelve estos checkpoints vía `HubCheckpoint`, de modo que un operador que ya usa OpenSTEF puede sustituir la ruta de inferencia por ONNX Runtime sin cambiar el resto del pipeline.
- Predicción de demanda en edificios o subestaciones: con las variantes dinámicas se ajusta el contexto a la historia disponible de cada serie (por ejemplo, 30 días en instalaciones nuevas) y el horizonte al ciclo de planificación propio.
- Escenarios con horizonte variable: la variante dinámica permite reutilizar un único grafo para previsiones a 24 horas, 48 horas o 7 días, lo que simplifica el mantenimiento de un servicio de forecasting multi-cliente.
- Prototipado rápido de servicios de previsión: al ser ONNX de 0,8 GB y Apache 2.0, se puede empaquetar en una imagen de servicio sin las dependencias pesadas del ecosistema de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la desviación numérica frente a la referencia en torch:

| Variante | Precision | Formas estaticas | Desviacion maxima vs torch |
|---|---|---|---|
| `chronos-2-small_static.onnx` | fp32 | sí | 7,629e-05 |
| `chronos-2-small.onnx` | fp32 | no | 7,629e-05 |
| `chronos-2-small_int8.onnx` | int8 | no | 13,6 |

No hay datos de MASE, SMAPE, CRPS ni de ningún otro metrico de forecasting en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (0,8 GB) incluye las tres variantes; la variante fp32 individual es sustancialmente menor, pero no se especifica su tamaño exacto.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser un modelo pequeño de la familia Chronos-2, es razonable esperar que quepa en GPUs de consumo, pero no hay confirmación en la model card.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; la existencia de variantes int8 y de una variante estática elegible para CoreML sugiere despliegue en entornos con recursos limitados.
- Opciones de despliegue: ONNX Runtime (versión usada en la exportación: 1.27.0), CoreML para la variante estática fp32, y el propio stack de OpenSTEF vía `HubCheckpoint`.
- Latencia y throughput: no disponibles.
- La variante estática carga más rápido que la dinámica según la model card, a costa de aceptar únicamente la ventana para la que fue construida (lote de 4 series, contexto de 5760 pasos, horizonte de 672 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenSTEF/chronos-2-small-onnx | no disponible | 5760 pasos (estático) / libre (dinámico) | ONNX | Apache 2.0 | Export de inferencia, sin PyTorch |
| autogluon/chronos-2-small | no disponible | no disponible | PyTorch (safetensors) | Apache 2.0 | Modelo fuente; requiere stack torch |
| Otros modelos fundacionales de series temporales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa con alternativas de la misma categoría (otros modelos fundacionales de forecasting) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido reentrenado ni ajustado: hereda todos los sesgos y limitaciones del modelo fuente `autogluon/chronos-2-small`, cuyos detalles no se documentan en esta model card.
- La variante int8 presenta una desviación máxima de 13,6 frente a la referencia en torch, un error numérico que puede ser inaceptable en aplicaciones de previsión con tolerancias estrictas; conviene validarla contra el caso de uso concreto.
- La variante estática solo acepta la ventana exacta para la que fue construida (4 series, contexto de 5760 pasos, horizonte de 672 pasos); cualquier otro tamaño requiere la variante dinámica.
- La variante estática asume exactamente una serie objetivo y tres covariables; no admite un número distinto de series sin reexportar.
- El modelo está orientado a forecasting numérico: no procesa texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento del modelo fuente.
- La licencia Apache 2.0 permite uso comercial, pero la atribución y los derechos sobre los pesos siguen correspondiendo a los autores originales de AutoGluon; se recomienda citar su trabajo en publicaciones.
- Las herramientas de exportación (`openstef-checkpoints`) están bajo MPL-2.0, licencia que no se extiende a los pesos.
- El modelo fue exportado con versiones concretas de tooling (onnx 1.22.0, onnxruntime 1.27.0, torch 2.12.1); diferencias de versión en el runtime de destino pueden alterar el comportamiento numérico.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSTEF/chronos-2-small-onnx
- Modelo fuente: https://huggingface.co/autogluon/chronos-2-small
- Repositorio del exportador: https://github.com/OpenSTEF/openstef-checkpoints
- Proyecto OpenSTEF: https://github.com/OpenSTEF/openstef
