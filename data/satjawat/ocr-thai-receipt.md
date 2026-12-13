# satjawat/ocr-thai-receipt

## Resumen

Thai Receipt OCR es un sistema de reconocimiento óptico de caracteres (OCR) especializado en recibos y facturas fiscales tailandesas e inglesas. Lo desarrolla el usuario satjawat y se distribuye a través de Hugging Face como un paquete que combina pesos en formato ONNX con un SDK de Python, de modo que la inferencia se ejecuta localmente sobre CPU sin necesidad de GPU. El modelo no es un transformer generativo al uso, sino un pipeline de document understanding que devuelve datos estructurados (documento, comercio, líneas de detalle y totales) a partir de una imagen.

El sistema resuelve un problema muy concreto: la digitalización fiable de tickets y facturas tailandesas, un dominio con particularidades tipográficas y de formato que los OCR genéricos suelen fallar. Para ello combina el motor OpenThai para la detección y reconocimiento primario de texto, un clasificador multilingüe MiniLM para validar y parsear el recibo, y opcionalmente AksonOCR o PaddleOCR para recuperar importes y líneas de detalle. El resultado se entrega como JSON con confidencias y tiempos de procesamiento.

Es relevante ahora porque ofrece una alternativa ligera (0,1 GB de repositorio) y desplegable en local para un caso de uso empresarial frecuente en el sudeste asiático, con una licencia de componentes que conviene revisar antes de usarlo en producción. No se trata de un modelo de lenguaje general, sino de una herramienta vertical de extracción de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR híbrido: OpenThai (detección y reconocimiento de texto) + clasificador MiniLM + AksonOCR/PaddleOCR opcionales; pesos en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX listo para CPU) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | component-specific (SDK y OpenThai OCR bajo Apache-2.0; clasificador MiniLM bajo MIT; otros activos según NOTICE-project) |
| Formato de pesos | ONNX (dentro del snapshot descargable junto al SDK de Python) |

## Arquitectura y entrenamiento

El modelo no sigue la arquitectura de un transformer generativo monolítico. Se trata de un pipeline modular de OCR y document understanding: OpenThai se encarga de la detección y el reconocimiento primario del texto de la imagen; un clasificador multilingüe basado en MiniLM interviene en el parseo del recibo para validar que la imagen es efectivamente un recibo y estructurar los campos; y, de forma opcional, AksonOCR o PaddleOCR se emplean para recuperar importes y líneas de detalle que el OCR primario no resuelve con suficiente fiabilidad. La inferencia se ejecuta con ONNX Runtime sobre CPU.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La única indicación técnica relevante es la naturaleza local y determinista del pipeline, que devuelve campos estructurados con valores nulos cuando no puede extraer un dato y una lista de ítems vacía cuando la imagen es rechazada por el control de recibo.

## Capacidades

- Extracción de texto OCR en tailandés e inglés sobre imágenes de recibos y facturas fiscales.
- Estructuración de la salida en campos: documento (tipo, número, número de libro, fecha de emisión), comercio (nombre y NIF), ítems (descripción, cantidad, precio unitario, importe de línea) y totales (subtotal, descuento, importe tras descuento, impuesto y total).
- Validación de que la imagen es un recibo mediante clasificador, con rechazo explícito de imágenes no válidas.
- Devolución de valores de confianza OCR cuando están disponibles y tiempo de procesamiento en milisegundos.
- Modo de depuración (`predict_debug`) que permite distinguir entre imágenes rechazadas y recibos con campos ausentes.
- Ejecución local en CPU con ONNX Runtime, sin dependencia de servicios en la nube.
- SDK de Python con API `AutoReceiptModel.from_pretrained()` y compatibilidad con el import previo desde `ocr_thai_receipt`.
- Demo web en el navegador mediante WebAssembly (Node.js 22 LTS), con opción de usar los archivos del snapshot local.

## Casos de uso

- Digitalización de tickets de compra en comercios tailandeses: el pipeline extrae comercio, NIF, líneas de detalle y totales de cada ticket para volcarlos a un sistema de contabilidad, aprovechando que el modelo está especializado en el formato fiscal tailandés.
- Automatización de la contabilidad de gastos: integración del SDK en un script de Python que procesa lotes de imágenes de facturas y genera asientos con subtotal, impuesto y total ya estructurados, reduciendo la introducción manual.
- Verificación de facturas fiscales para cumplimiento: uso de los campos `document.number`, `document.book_number` y `merchant.tax_id` para validar la autenticidad y completitud de facturas antes de registrarlas.
- Procesamiento en local por privacidad: al ejecutarse en CPU con ONNX Runtime, permite tratar recibos con datos sensibles sin enviarlos a servicios externos, algo relevante para despachos contables y gestorías.
- Digitalización de archivos históricos en papel: el modo `predict_debug` permite identificar qué imágenes fueron rechazadas por el control de recibo y reintentar con mejores condiciones de captura.
- Demo y validación en navegador: el despliegue WebAssembly permite a un equipo de producto probar el pipeline sobre imágenes de ejemplo sin instalar nada, antes de decidir su integración.
- Extracción de líneas de detalle para análisis de compras: los campos `items` con descripción, cantidad y precio unitario permiten construir informes de gasto por producto o categoría a partir de los recibos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el SDK está diseñado para ejecutarse localmente con ONNX Runtime sobre CPU, sin requisito de GPU.
- VRAM estimada: no aplica; no requiere GPU para el pipeline principal.
- GPU recomendadas: no aplica para el flujo estándar; no se documenta aceleración por GPU.
- ¿Cabe en GPU de consumo? Sí, pero no es necesario; el despliegue previsto es en CPU.
- Tamaño del repositorio: 0,1 GB, lo que permite descargarlo y ejecutarlo en equipos modestos.
- Opciones de despliegue: SDK de Python (`thai_receipt_ocr` / `ocr_thai_receipt`), ONNX Runtime y demo web con WebAssembly y Node.js 22 LTS (22.13 o superior).
- Latencia y throughput: el modelo devuelve `elapsed_ms` por recibo aceptado, pero no se publican cifras agregadas de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thai Receipt OCR (satjawat) | Pipeline OCR + document understanding en ONNX | th, en | Imagen de recibo | component-specific | Hugging Face, ejecución local en CPU |
| PaddleOCR | Pipeline OCR general | multilingüe | Imagen de documento | Apache-2.0 | Open source, ampliamente desplegado |
| Tesseract OCR | Motor OCR clásico | multilingüe | Imagen de documento | Apache-2.0 | Open source, muy extendido |
| AksonOCR | OCR para tailandés | th (principalmente) | Imagen de documento | no disponible | Usado como componente opcional de este pipeline |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La diferencia principal de Thai Receipt OCR frente a PaddleOCR o Tesseract es su especialización en el formato de recibo y factura fiscal tailandesa y la devolución de campos ya estructurados, en lugar de texto plano.

## Limitaciones y advertencias

- Los recibos recortados, borrosos o con impresión tenue pueden producir campos ausentes, importes incorrectos o un rechazo completo del resultado.
- El modelo puede devolver valores nulos en campos concretos aunque la imagen sea válida; hay que distinguir entre rechazo (`items` vacío y campos nulos) y recibo con campos ausentes usando `predict_debug`.
- Los importes y NIF extraídos deben verificarse contra la fuente antes de usarlos en contabilidad; el propio autor lo advierte.
- Cobertura limitada a tailandés e inglés; no se documenta soporte para otros idiomas.
- La licencia es específica por componente: el SDK y OpenThai OCR son Apache-2.0, el clasificador MiniLM es MIT, y el resto de activos se rigen por el aviso del proyecto. Es imprescindible revisar `NOTICE-project` antes de un uso comercial.
- No hay información publicada sobre sesgos, tasas de alucinación en la extracción ni métricas de precisión por campo.
- El proyecto tiene 172 descargas y 0 likes, lo que sugiere una adopción todavía muy limitada y poca validación comunitaria.
- No se documentan requisitos de versión de Python más allá de 3.10 o superior, ni compatibilidad con aceleradores distintos de CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/ocr-thai-receipt
- Demo en Spaces: https://huggingface.co/spaces/satjawat/thai-receipt-ocr-demo
- Aviso de licencia del proyecto: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Model card del clasificador MiniLM: notices/minilm-original-model-card.md (dentro del repositorio)
- Licencia del SDK y OpenThai OCR: LICENSE y NOTICE (dentro del repositorio)
