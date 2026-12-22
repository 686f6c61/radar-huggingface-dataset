# Thuul/Timestral-5M-quantized

## Resumen

Timestral-5M-quantized es una versión cuantizada a 8 bits de Timestral-5M, un modelo de predicción de series temporales desarrollado originalmente por Mistral AI. La cuantización la ha realizado el usuario independiente Thuul, que no está afiliado ni respaldado por Mistral AI. El objetivo del release es exclusivamente reducir el tamaño de descarga: pasa de 20,8 MB del checkpoint original en float32 a 5,6 MB, una reducción de 3,7 veces.

El modelo se distribuye con un script de dequantización (`timestral_dequantize.py`) que reconstruye un checkpoint float32 convencional con los mismos nombres y formas de tensor que el modelo original, de modo que el paquete `timestral` lo carga sin cambios. Por tanto, el consumo de memoria y la velocidad de inferencia son idénticos a los del modelo original una vez expandido: la única ganancia real es el tamaño del artefacto descargado.

La relevancia de esta ficha es acotada: se trata de un artefacto derivado, con 0 descargas y 0 likes en el momento de la consulta, pensado para escenarios donde cada megabyte de descarga cuenta. Para cualquier otro caso, la recomendación del propio autor es usar directamente el modelo base `mistralai/Timestral-5M`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de predicción de series temporales; el modelo base se distribuye bajo el paquete `timestral`) |
| Parametros totales | no disponible (el nombre del modelo sugiere 5M, sin confirmación en la información proporcionada) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en la evaluación se usaron contextos de 512 a 2.048 pasos) |
| Tipos de cuantizacion | 8 bits (variante `8bit`, plan de cuantización no detallado; se menciona un plan alternativo round-to-nearest con grupo 128 que no fue el publicado) |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit (MIT modificada de Mistral AI con condición de ingresos) |
| Formato de pesos | safetensors cuantizados en 8 bits; el script de dequantización genera `model.safetensors` en float32 más `config.json` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Timestral-5M en la documentación proporcionada: no se detalla si es un transformer, un modelo autorregresivo sobre tokens de series temporales u otra familia. Lo que sí se documenta es la interfaz de uso: el modelo recibe un contexto de series temporales en forma `(series, variates, pasos)` y produce una predicción con 21 niveles de cuantil por paso, es decir, una distribución predictiva completa y no solo un punto.

Tampoco se documentan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO o similar). La información disponible se centra en el proceso de cuantización: se evaluaron 23 planes candidatos fijados de antemano sobre un conjunto de selección y se validaron una sola vez sobre un conjunto held-out de 384 series sintéticas, antes de generar la primera predicción de validación. De esos 23 planes, 4 perdieron el criterio de no inferioridad en el conjunto held-out.

La evaluación cubre 12 tipos de series sintéticas: estacionales, doble estacionalidad, tendencia, paseo aleatorio, estacionalidad multiplicativa, intermitentes, cambios de nivel, picos, niveles grandes, bloques con valores ausentes, covariables futuras conocidas y covariables pasadas con retardo. Los horizontes evaluados van de 48 a 1.280 pasos y los contextos de 512 a 2.048 pasos.

## Capacidades

- Predicción de series temporales con salida probabilística: 21 niveles de cuantil por paso de predicción, lo que permite construir intervalos de confianza (se reportan coberturas al 80 % y 90 %).
- Soporte de múltiples series y múltiples variates por serie en una misma llamada (`forecast.quantiles.shape` es `[series, variates, steps, quantiles]`).
- Manejo de contextos largos: la evaluación cubre contextos de hasta 2.048 pasos.
- Manejo de series con valores ausentes (bloques missing) y de series intermitentes.
- Soporte de covariables: futuras conocidas y pasadas con retardo.
- Predicción multi-horizonte: horizontes evaluados de 48 a 1.280 pasos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; el pipeline declarado es exclusivamente `time-series-forecasting`.

## Casos de uso

- Planificación de demanda con series intermitentes: el modelo se evaluó específicamente con series intermitentes y cambios de nivel, lo que lo hace adecuado para previsión de ventas de productos de baja rotación donde los métodos clásicos fallan. La salida por cuantiles permite dimensionar stock de seguridad con intervalos al 80 % y 90 %.
- Previsión de carga o consumo con estacionalidad múltiple: los tipos de serie evaluados incluyen doble estacionalidad y estacionalidad multiplicativa, escenarios típicos de consumo eléctrico o tráfico. El contexto de hasta 2.048 pasos cubre varios ciclos completos.
- Monitorización con covariables exógenas: el soporte de covariables futuras conocidas (por ejemplo, calendario o festivos) y de covariables pasadas con retardo permite incorporar señales externas al pronóstico, algo habitual en previsión de ventas minoristas.
- Rellenado de huecos en series con bloques ausentes: el modelo se evaluó con series que contienen bloques de valores faltantes, por lo que puede emplearse para imputar tramos perdidos en registros de sensores o telemetría.
- Detección de anomalías por desviación del intervalo predictivo: al disponer de 21 cuantiles por paso, se pueden marcar como anómalas las observaciones que caen fuera del intervalo del 90 %, un patrón estándar en monitorización industrial.
- Despliegue en entornos con ancho de banda o almacenamiento restringidos: el artefacto de 5,6 MB frente a 20,8 MB facilita la distribución del modelo a dispositivos edge o contenedores con límites estrictos de tamaño de imagen, siempre que la dequantización a float32 se haga en el destino.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una evaluación propia sobre series sintéticas, no a benchmarks estándar del sector. El autor indica explícitamente que no se ejecutó ningún benchmark con datos reales (GIFT-Eval, fev-bench, TIME) con estos pesos.

La métrica empleada es la scaled quantile loss (SQL): media de la pinball loss sobre los 21 niveles de cuantil, escalada por serie con el error seasonal-naive de su contexto. No es la wQL de GluonTS, Chronos o fev. Δ es el cociente entre la SQL media de la variante y la del modelo float32, menos 1, con error estándar por método delta emparejado.

| Variante | Conjunto | Δ SQL (SE) | Cota superior | Cambio mediano por serie | Series peores que float32 | Desplazamiento de cobertura 80 % / 90 % | Criterio cumplido |
|---|---|---|---|---|---|---|---|
| `8bit` | held-out | +0, (dato truncado en la información disponible) | no disponible | no disponible | 59 % (ties excluidos) | no disponible | Sí, criterio de "como máximo 1 % de pérdida" |
| `8bit` | selección | no disponible | no disponible | no disponible | 60 % (ties excluidos) | no disponible | Sí, criterio de "como máximo 1 % de pérdida" |

Datos adicionales aportados por el autor:

- El criterio estricto de "como máximo 0,2 % de pérdida" no se pudo demostrar a este tamaño; el criterio de "como máximo 1 %" sí se cumplió en ambos conjuntos.
- La variante obtiene una puntuación ligeramente peor que float32 en aproximadamente 6 de cada 10 series (60 % en selección, 59 % en held-out, excluyendo empates).
- Un segundo plan de 8 bits (round-to-nearest, grupo 128) cumplió el criterio en el conjunto de selección y lo incumplió en el held-out.
- De los 23 planes candidatos evaluados, 4 perdieron su criterio en el conjunto held-out.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo expandido ocupa 20,8 MB en float32, por lo que el peso de los parámetros es despreciable frente a cualquier GPU moderna; el consumo real vendrá determinado por el tamaño del batch, la longitud de contexto (hasta 2.048 pasos en la evaluación) y el número de series procesadas simultáneamente.
- GPU recomendadas: no se especifican. Dado el tamaño del modelo, cualquier GPU con soporte de PyTorch es suficiente; no se requiere una GPU de datacenter.
- Cabe en GPU de consumo: sí, con margen amplio, dado que el checkpoint float32 son 20,8 MB. La documentación de referencia se probó en CPU.
- Opciones de despliegue: el modelo se carga mediante el paquete `timestral` (`TimestralForecaster.from_pretrained`), instalable con `pip install git+https://github.com/mistralai/timestral.git`, que arrastra numpy, torch, safetensors y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La prueba de referencia se ejecutó en CPU con Python 3.11, torch 2.16.0, huggingface_hub 2.8.0 y timestral 1.0.0, sin cifras de rendimiento publicadas.
- Nota importante: la cuantización no reduce el uso de memoria ni mejora la velocidad en inferencia, porque el flujo de uso exige dequantizar a float32 antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thuul/Timestral-5M-quantized (8 bits) | no disponible (nombre sugiere 5M) | no disponible (evaluado hasta 2.048 pasos) | Δ SQL dentro del criterio de 1 % frente a float32 en series sintéticas; peor en ~60 % de las series | mistral-modified-mit con umbral de ingresos de 20 M USD/mes | Hugging Face, 5,6 MB, requiere dequantización |
| mistralai/Timestral-5M | no disponible (nombre sugiere 5M) | no disponible | Referencia float32 de la comparación anterior | mistral-modified-mit con umbral de ingresos de 20 M USD/mes | Hugging Face, 20,8 MB, carga directa con `timestral` |
| Otros modelos de forecasting de series temporales (Chronos, GluonTS, fev) | no disponible | no disponible | No comparables con los datos aportados: la métrica SQL empleada no es la wQL de esas librerías y no se ejecutaron sus benchmarks | no disponible | no disponible |

La comparación relevante es únicamente entre la variante cuantizada y su modelo base: la única diferencia medible es el tamaño de descarga (3,7 veces menor) a cambio de una pérdida de precisión pequeña pero no nula. Frente a otras familias de modelos de forecasting no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Restricción de licencia comercial: la licencia Mistral Modified MIT impide ejercer cualquiera de los derechos que concede (uso, copia, modificación, fusión, publicación, distribución, sublicencia, venta) si los ingresos consolidados mensuales globales de la empresa o del empleador superan los 20 millones de dólares (o su equivalente) en el mes anterior. La condición se aplica tanto al modelo como a cualquier derivado, incluidos estos pesos. Las copias deben conservar la atribución y los avisos de permiso.
- La cuantización no aporta beneficios de memoria ni de velocidad: el flujo documentado obliga a expandir a float32 antes de la inferencia, con lo que el consumo y el rendimiento son los del modelo original. Si el tamaño de descarga no es un factor limitante, el modelo base es la opción preferible.
- Precisión: la variante es ligeramente peor que float32 en aproximadamente el 60 % de las series evaluadas. El criterio estricto de 0,2 % de pérdida no se pudo demostrar.
- Evaluación limitada a datos sintéticos: no se ejecutó ningún benchmark con datos reales (GIFT-Eval, fev-bench, TIME). El comportamiento en series reales no está validado.
- Riesgo de sobreajuste del plan de cuantización: de 23 planes candidatos, 4 perdieron su criterio en el conjunto held-out, lo que indica que la selección de planes es sensible al conjunto de validación.
- La métrica reportada (SQL) no es directamente comparable con la wQL de GluonTS, Chronos o fev, por lo que no se pueden extraer conclusiones frente a esos sistemas sin reevaluar.
- Este release no está afiliado ni respaldado por Mistral AI; la responsabilidad de la cuantización recae en el autor independiente.
- No se documentan sesgos, cobertura idiomática ni comportamiento fuera de la tarea de forecasting; el modelo no debe usarse para generación de texto ni otras tareas.
- Estado del artefacto: 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento comunitario.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Thuul/Timestral-5M-quantized
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Timestral-5M
- Repositorio del paquete `timestral`: https://github.com/mistralai/timestral
- Licencia del modelo (archivo `LICENSE` en el repositorio del modelo cuantizado): https://huggingface.co/Thuul/Timestral-5M-quantized/blob/main/LICENSE
