# satjawat/thai-receipt-ocr

## Resumen

Thai Receipt OCR es un sistema de reconocimiento optico de caracteres (OCR) especializado en recibos y facturas de impuestos tailandesas, desarrollado por el usuario satjawat. A diferencia de un modelo de lenguaje generativo, se trata de un pipeline de vision por computador que combina el motor PP-OCRv5 Mobile Thai con clasificadores ONNX para extraer totales numericos y lineas de producto estructuradas a partir de imagenes de recibos.

El sistema resuelve un problema concreto de automatizacion contable: la digitalizacion fiable de tickets y facturas en tailandes e ingles, devolviendo un JSON con `subtotal`, `discount`, `tax`, `total` y una lista de `items` con descripcion, cantidad, precio unitario e importe. Se ejecuta localmente en CPU mediante ONNX Runtime, sin necesidad de GPU, lo que lo hace adecuado para entornos de procesamiento por lotes o despliegues en dispositivos con recursos limitados.

El repositorio ocupa aproximadamente 0,1 GB, cuenta con 225 descargas y no tiene likes registrados. La licencia es de tipo "other" con condiciones especificas por componente, por lo que es imprescindible revisar los avisos de atribucion antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: PP-OCRv5 Mobile Thai + clasificadores ONNX (clasificador de filas, agrupador de lineas de continuacion, ranking de totales y clasificador de atencion experimental) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa imagenes de recibos) |
| Tipos de cuantizacion | No disponible (pesos en ONNX Runtime) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Other / component-specific (ver NOTICE y NOTICE-project) |
| Formato de pesos | ONNX, distribuido junto con un SDK de Python |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo, sino una cadena de procesamiento OCR. El componente principal de lectura de texto es PP-OCRv5 Mobile Thai, un motor OCR ligero optimizado para tailandes. Sobre esa salida actuan varios clasificadores ONNX pequenos: uno puntua las filas de items y los campos numericos, otro enlaza lineas de continuacion con su item padre, otro agrupa opciones sin precio bajo el item correspondiente y otro ordena los candidatos a total final. Ademas, existe un clasificador de atencion experimental que utiliza las cajas OCR cercanas para puntuar campos numericos, y las celdas monetarias aisladas con incertidumbre pueden releerse directamente de la imagen.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, dado que no es un modelo de lenguaje. Tampoco se documenta el volumen de imagenes de recibos utilizadas para entrenar los clasificadores. La innovacion tecnica destacable es la combinacion de un OCR movil con clasificadores ligeros de post-procesado que estructuran la salida en campos contables, incluyendo inferencia de precio unitario a partir de importe y cantidad.

## Capacidades

- Extraccion de texto OCR en tailandes e ingles sobre imagenes de recibos y facturas de impuestos.
- Estructuracion de la salida en JSON con campos `totals` (`subtotal`, `discount`, `tax`, `total`) e `items` (`description`, `quantity`, `unit_price`, `amount`).
- Clasificacion de filas de items y campos numericos mediante clasificadores ONNX.
- Enlace de lineas de continuacion con su item padre y agrupacion de opciones sin precio bajo el item correspondiente.
- Ranking de candidatos a total final y relectura de celdas monetarias inciertas desde la imagen.
- Inferencia de precio unitario a partir de importe y cantidad cuando falta el dato.
- Funcion auxiliar `review_item(item)` para inspeccionar valores ausentes o discrepancias aritmeticas.
- Ejecucion local en CPU con ONNX Runtime, sin dependencia de GPU.
- Entrada aceptada: ruta a una imagen de recibo o un objeto Pillow.

## Casos de uso

- Digitalizacion masiva de tickets para contabilidad: el SDK procesa lotes de imagenes en CPU y devuelve JSON estructurado con totales e items, adecuado para integrarse en pipelines de ingestion contable sin infraestructura GPU.
- Automatizacion de gastos de empleados: al extraer `subtotal`, `tax` y `total` de facturas tailandesas, el sistema puede alimentar flujos de reembolso y validacion de gastos con revision humana asistida mediante `review_item`.
- Conciliacion de facturas de proveedores: la extraccion de lineas de producto con descripcion, cantidad y precio unitario permite comparar automaticamente contra ordenes de compra o registros de inventario.
- Procesamiento en dispositivos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y ocupar unos 0,1 GB, puede desplegarse en portatiles, servidores pequenos o entornos edge para digitalizar recibos en el punto de venta.
- Extraccion de datos para analitica de gastos: los campos estructurados de miles de recibos pueden agregarse para analisis de categorias de compra, impuestos soportados y evolucion de precios.
- Revision de discrepancias aritmeticas: la funcion `review_item` detecta importes ausentes o incoherencias entre cantidad, precio unitario e importe, util como paso de control de calidad antes de registrar una transaccion.
- Digitalizacion de facturas de impuestos tailandesas: el soporte de tailandes e ingles cubre documentos fiscales bilingues habituales en Tailandia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no requiere GPU.
- VRAM estimada: no aplica (ejecucion en CPU).
- GPU recomendadas: no disponible; el modelo no esta disenado para GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa aproximadamente 0,1 GB y el SDK esta pensado para ejecucion local en CPU.
- Opciones de despliegue: SDK de Python `thai_receipt_ocr` con `AutoReceiptModel.from_pretrained()`; descarga mediante `huggingface_hub` (`hf download`) o Git LFS.
- Requisito de entorno: Python 3.10 o superior.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Los valores pueden ser `null` cuando no estan disponibles; el resultado debe verificarse contra el recibo antes de registrar una transaccion.
- Riesgo de error especialmente en recibos con descuentos o articulos vendidos por peso, donde la inferencia de precio unitario puede ser incorrecta.
- Las opciones sin precio se incluyen en la descripcion del item, lo que puede alterar la estructura esperada de la salida.
- Solo soporta tailandes e ingles; recibos en otros idiomas no estan cubiertos.
- Licencia "other" con condiciones especificas por componente: es obligatorio revisar `LICENSE`, `NOTICE` (OpenThai) y `NOTICE-project` antes de cualquier uso comercial.
- El clasificador de atencion que puntua campos numericos esta marcado como experimental.
- No se han publicado benchmarks ni metricas de precision, por lo que no hay evidencia cuantitativa publica del rendimiento.
- El proyecto tiene 225 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- La libreria `ocr-thai-receipt` es especifica del proyecto y debe instalarse desde el mismo snapshot que los pesos para garantizar compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/thai-receipt-ocr
- Aviso de licencia por componente: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Documentacion de entrenamiento y evaluacion: training/README.md (dentro del repositorio)
