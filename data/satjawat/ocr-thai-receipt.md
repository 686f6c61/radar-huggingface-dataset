# satjawat/ocr-thai-receipt

## Resumen

`satjawat/ocr-thai-receipt` es un modelo de OCR especializado en recibos y facturas de impuestos en tailandés e inglés, distribuido en formato ONNX y acompanado de un SDK de Python que se ejecuta localmente en CPU mediante ONNX Runtime. El modelo no es un VLM generativo al uso: combina un reconocedor de texto (OpenThai) con un clasificador neuronal (`classifier.onnx`) que extrae de forma estructurada los totales (`subtotal`, `discount`, `tax`, `total`) y las líneas de producto (`description`, `quantity`, `unit_price`, `amount`) a partir de una imagen de recibo.

Su relevancia practica reside en el despliegue ligero: el repositorio ocupa unos 0,1 GB, no requiere GPU y devuelve JSON directamente, lo que lo hace adecuado para automatizacion de gastos y contabilidad en entornos con recursos limitados. La version actual (0.3) ha simplificado el esquema de salida respecto a la 0.2, eliminando campos de comercio, documento, confianza y rechazo de recibos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: reconocedor de texto OpenThai + clasificador neuronal ONNX para extraccion estructurada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ya exportados a ONNX) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | other / component-specific (ver `NOTICE-project`, `LICENSE` y `NOTICE` del SDK) |
| Formato de pesos | ONNX (incluye `classifier.onnx`) |

## Arquitectura y entrenamiento

El sistema se organiza en dos ramas: OpenThai se encarga del reconocimiento de texto sobre la imagen del recibo y un clasificador neuronal (`classifier.onnx`) puntua y selecciona los valores numericos de totales y de cada linea de producto. Ambas ramas pueden devolver `null` cuando no encuentran un valor valido; el modelo de items tambien predice los limites de la descripcion e infiere cantidad igual a uno cuando no aparece explicita.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la evaluacion se realizo sobre recibos sinteticos y remite a `training/README.md` y `training/results.json` para el detalle de entrenamiento y resultados.

## Capacidades

- Reconocimiento de texto (OCR) en tailandes e ingles sobre imagenes de recibos y facturas de impuestos.
- Extraccion estructurada de totales: `subtotal`, `discount`, `tax` y `total`.
- Extraccion de lineas de producto: `description`, `quantity`, `unit_price` y `amount`.
- Prediccion de limites de descripcion e inferencia de cantidad igual a uno.
- Seleccion de valores numericos o retorno de `null` en ambas ramas.
- Ejecucion local en CPU con ONNX Runtime, sin dependencia de GPU ni de API externa.
- Entrada aceptada: ruta a fichero de imagen o imagen de Pillow.
- No soporta tool calling, razonamiento multi-paso, agentes, vision general ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de gastos de empresa: procesar lotes de fotos de recibos tailandeses y extraer totales y lineas en JSON para volcarlos en un ERP o en una hoja de calculo, aprovechando que el modelo corre en CPU y no requiere infraestructura GPU.
- Digitalizacion de facturas de impuestos: obtener `subtotal`, `discount`, `tax` y `total` de facturas en tailandes para conciliacion contable y declaraciones de IVA.
- Aplicacion movil o de escritorio de gestion de gastos: integrar el SDK de Python en un backend ligero que reciba imagenes del usuario y devuelva el desglose de la compra.
- Auditoria de tickets en comercio minorista: comparar las lineas extraidas (`description`, `quantity`, `unit_price`, `amount`) con el catalogo de productos para detectar discrepancias de precio.
- Extraccion de datos para analitica de precios: agregar descripciones y precios unitarios de recibos de distintos comercios para construir series de precios por producto.
- Prototipado rapido de pipelines documentales: usar el modelo como bloque de extraccion en un flujo mayor (clasificacion de documentos, validacion de importes) gracias a su salida JSON estable y a su instalacion via `pip`.
- Procesamiento en entornos sin conectividad: al ejecutarse completamente en local con ONNX Runtime, es apto para despliegues en tienda o en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que existe una evaluacion sobre recibos sinteticos en `training/results.json`, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el SDK esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa aproximadamente 0,1 GB y la inferencia es en CPU.
- Opciones de despliegue: SDK de Python `thai_receipt_ocr` (clase `AutoReceiptModel`, alias `ReceiptOCR` y `NeuralReceiptModel`), con ONNX Runtime como backend. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisito de entorno: Python 3.10 o superior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de OCR de recibos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satjawat/ocr-thai-receipt | no disponible | no disponible | no disponible | other, component-specific | Hugging Face, ONNX, CPU |
| Alternativas de OCR de recibos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo asume que la entrada es un recibo; no realiza rechazo de documentos no validos en la version 0.3.
- Los importes deben verificarse contra la imagen, especialmente en recibos recortados o borrosos, segun advierte la propia model card.
- La evaluacion se ha realizado sobre recibos sinteticos, lo que puede no reflejar el rendimiento en recibos reales con ruido, arrugas o iluminacion variable.
- La version 0.3 ha retirado el rechazo de recibos, los campos de comercio y documento, la confianza, los tiempos de ejecucion, los postprocesadores personalizados y los modos de depuracion y salida legacy; quien necesite el esquema completo debe usar el checkout 0.2.
- La licencia es `other` con condiciones especificas por componente: es obligatorio revisar `LICENSE`, `NOTICE` y `NOTICE-project` antes de cualquier uso comercial.
- Cobertura linguistica limitada a tailandes e ingles; no se garantiza el tratamiento de otros idiomas o alfabetos.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un extractor con salida `null`, el riesgo principal es la extraccion incorrecta de importes, no la generacion libre de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/ocr-thai-receipt
- Checkout 0.2 con esquema completo y demo WebAssembly: https://huggingface.co/satjawat/thai-receipt-ocr/tree/2f6d047c07d7a36f62f85a5f77d7ba1c5e4b1ac7
- Aviso de licencia de assets: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Documentacion de entrenamiento y evaluacion: `training/README.md` (en el repositorio)
- Resultados de evaluacion: `training/results.json` (en el repositorio)
