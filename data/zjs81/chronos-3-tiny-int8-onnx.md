# zjs81/Chronos-3-tiny-int8-onnx

## Resumen

Chronos-3-tiny-int8-onnx es una exportación a ONNX del modelo amazon/chronos-3-tiny, un modelo de forecasting de series temporales basado en la familia Chronos de Amazon. El autor, zjs81, ha adaptado el modelo base para forecasting univariante, lo ha exportado a formato ONNX y lo ha cuantizado a INT8 con escalas dinámicas por canal, produciendo un artefacto de 16,6 MiB que se ejecuta en CPU mediante ONNX Runtime.

El modelo resuelve el problema de la predicción de series temporales univariantes sin necesidad de GPU: acepta historiales de entre 1 y 2.048 observaciones y devuelve 48 pasos futuros con 11 niveles de cuantil (desde 0,005 hasta 0,995), lo que permite obtener intervalos de predicción además de la mediana. Es relevante porque demuestra que un modelo de forecasting de la familia Chronos puede desplegarse en entornos con recursos muy limitados (CPU, edge, contenedores ligeros) manteniendo una precisión cercana a la versión nativa en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Chronos-3-tiny de Amazon; exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 1 a 2.048 observaciones de historial (entrada `context`) |
| Tipos de cuantizacion | INT8 dinamica con escalas por canal en pesos de matriz |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado INT8), tamano 16,6 MiB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base amazon/chronos-3-tiny. La model card indica unicamente que se trata de una exportacion ONNX del modelo original en la revision `2e83f1493447bff4ff28c9e810298afca3d52273`, adaptada para forecasting univariante y cuantizada con pesos INT8 dinamicos por canal. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo tecnicas de RLHF o DPO.

El grafo ONNX incluye post-procesado: promediado de los pasos sobremuestreados, promediado simetrico de cuantiles, recorte a cero y redondeo a enteros. El aprendizaje entre series cruzadas esta deshabilitado, por lo que cada fila de la entrada se procesa de forma independiente. La entrada `upsample` (booleano escalar) debe ser verdadera para historiales de hasta 1.024 pasos y falsa para historiales mas largos.

## Capacidades

- Forecasting univariante de series temporales con historiales de 1 a 2.048 observaciones.
- Salida de 48 pasos futuros con 11 niveles de cuantil (0,005, 0,01, 0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95, 0,99 y 0,995), con la mediana (P50) en el indice 5.
- Gestion de historiales de distinta longitud mediante padding con NaN a la izquierda.
- Post-procesado integrado en el grafo: promediado de pasos sobremuestreados, promediado simetrico de cuantiles, recorte a cero y redondeo a enteros.
- Ejecucion en CPU con ONNX Runtime, sin requisito de GPU.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Prediccion de trafico web diario: el modelo acepta historiales de hasta 2.048 observaciones y devuelve la mediana y los cuantiles de los proximos 48 pasos; la model card indica que la mediana se mantiene dentro de aproximadamente un 0,5% respecto a la version nativa en PyTorch sobre trafico web diario, lo que lo hace adecuado para planificacion de capacidad en servidores.
- Monitorizacion de infraestructura en edge: al ocupar 16,6 MiB y ejecutarse en CPU con ONNX Runtime, puede desplegarse en dispositivos con recursos limitados para predecir metricas como CPU, memoria o latencia y disparar alertas.
- Planificacion de demanda en comercio electronico: la salida de 11 cuantiles permite construir intervalos de prediccion (por ejemplo, P10-P90) para gestionar stock con margenes de seguridad.
- Deteccion de anomalias en series de sensores: comparar las observaciones reales con los cuantiles extremos (0,005 y 0,995) permite identificar desviaciones significativas en series industriales o de IoT.
- Forecasting de consumo energetico: el modelo puede procesar historiales horarios o diarios de hasta 2.048 pasos y generar predicciones a 48 pasos para gestion de carga o mercados de energia.
- Integracion en pipelines de datos en produccion: al ser un grafo ONNX estandar, puede embeberse en servicios Python con ONNX Runtime o en entornos con requisitos de baja latencia y sin acceso a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de precision es la indicada en la model card: las medianas del modelo ONNX se mantienen dentro de aproximadamente un 0,5% (mediana) respecto a Chronos-3 Tiny nativo en PyTorch sobre trafico web diario. La model card tambien advierte de que leer los primeros pasos de la salida de 48 pasos difiere ligeramente de un forecast nativo de esa longitud exacta.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se requiere GPU; no hay datos de rendimiento en GPU.
- Cabe en cualquier CPU moderna: el artefacto ocupa 16,6 MiB y el historial maximo es de 2.048 observaciones por serie.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), con integracion directa en Python mediante `onnxruntime.InferenceSession`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de reproducibilidad: las escalas de activacion INT8 dinamicas se calculan por lote, por lo que el forecast de una serie puede variar ligeramente segun el resto de series del lote; para resultados reproducibles se recomienda ejecutar una serie por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zjs81/Chronos-3-tiny-int8-onnx | no disponible | 1-2.048 observaciones | ONNX INT8 (16,6 MiB) | Apache 2.0 | Ejecucion en CPU, 48 pasos, 11 cuantiles |
| amazon/chronos-3-tiny | no disponible | no disponible en la informacion | PyTorch (modelo base) | Apache 2.0 (segun el modelo derivado) | Modelo original del que deriva esta exportacion |
| Otras alternativas de forecasting | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- El modelo solo realiza forecasting univariante; el aprendizaje entre series cruzadas esta deshabilitado.
- Las escalas de activacion INT8 dinamicas se calculan por lote, lo que introduce variabilidad en los resultados segun la composicion del lote; para reproducibilidad, ejecutar una serie por llamada.
- La precision se degrada ligeramente respecto a la version nativa en PyTorch (dentro de aproximadamente un 0,5% en medianas sobre trafico web diario), y leer los primeros pasos de la salida de 48 pasos difiere de un forecast nativo de esa longitud exacta.
- El historial maximo es de 2.048 observaciones; los historiales mas cortos deben rellenarse con NaN a la izquierda.
- La salida esta limitada a 48 pasos futuros y 11 niveles de cuantil fijos.
- No se dispone de informacion sobre sesgos, alucinacion (no aplica en el sentido de generacion de texto) ni limitaciones de idioma, al tratarse de un modelo numerico.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; el autor indica que es una version modificada del modelo original y remite a `NOTICE` y `LICENSE`.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria extendida.

## Enlaces

- Hugging Face: https://huggingface.co/zjs81/Chronos-3-tiny-int8-onnx
- Modelo base: https://huggingface.co/amazon/chronos-3-tiny
- Revision del modelo base citada: `2e83f1493447bff4ff28c9e810298afca3d52273`
- Checksum SHA-256 de `chronos-3-tiny-int8.onnx`: `a346cf1517344f66430769137539bdc2b924bbf262cb8ebc7d3ab73609b9d6aa`
