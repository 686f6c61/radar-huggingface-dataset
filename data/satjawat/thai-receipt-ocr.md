# satjawat/thai-receipt-ocr

## Resumen

Thai Receipt OCR es un sistema de reconocimiento óptico de caracteres (OCR) especializado en tickets y facturas fiscales tailandesas e inglesas, publicado por el usuario satjawat en Hugging Face. A diferencia de un modelo de lenguaje generativo, se distribuye como un SDK de Python que orquesta varios componentes de visión por computador (OpenThai OCR, un clasificador MiniLM y, opcionalmente, AksonOCR o PaddleOCR) sobre ONNX Runtime, y devuelve datos estructurados en JSON con campos de documento, comercio, líneas de detalle e importes.

El paquete resuelve un problema muy concreto: extraer información contable fiable de documentos de compra en tailandés, un idioma con escritura sin espacios y con requisitos fiscales específicos (número de libro, identificación tributaria del comercio). Al ejecutarse en CPU con ONNX Runtime, no requiere GPU ni servicios en la nube, lo que facilita su integración en flujos de digitalización de gastos y contabilidad.

El repositorio ocupa aproximadamente 0,1 GB y la licencia es de tipo "component-specific": el SDK y OpenThai OCR usan Apache-2.0, el clasificador MiniLM usa MIT, y el resto de activos se rigen por el aviso del proyecto. La información pública no detalla arquitectura de red ni parámetros del modelo, por lo que muchos datos técnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR multi-componente sobre ONNX Runtime (OpenThai OCR para deteccion y reconocimiento de texto, clasificador MiniLM multilingue, recuperacion opcional con AksonOCR o PaddleOCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa una imagen por inferencia) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | component-specific: SDK y OpenThai OCR Apache-2.0; clasificador MiniLM MIT; otros activos segun NOTICE-project |
| Formato de pesos | ONNX, empaquetado junto con el SDK de Python y una demo WebAssembly |
| Tamano del repositorio | 0,1 GB |
| Entrada | imagen de ticket o factura (ruta de archivo o imagen Pillow) |
| Salida | JSON estructurado (document, merchant, items, totals, ocr_confidence, elapsed_ms) |
| Requisitos de entorno | Python 3.10 o superior; Node.js 22 LTS (22.13+) solo para la demo web |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del sistema: la model card no documenta el conjunto de datos, el número de tokens o imágenes utilizadas, ni si hubo ajuste fino supervisado o técnicas de alineación. Lo que sí se describe es la arquitectura de inferencia: OpenThai OCR realiza la detección y el reconocimiento primario de texto; un clasificador MiniLM multilingüe interviene durante el parseo del ticket; y el SDK puede invocar AksonOCR o PaddleOCR como mecanismos de recuperación para importes y líneas de detalle. Todo el pipeline se ejecuta localmente sobre ONNX Runtime en CPU.

La innovación destacable no está en el modelo lingüístico sino en la orquestación: el sistema valida si la imagen es realmente un ticket (con `predict_debug` y el campo `debug["is_receipt"]`), devuelve `null` en los campos ausentes y expone `ocr_confidence` y `elapsed_ms` para monitorizar la calidad de la extracción. La demo web compila el pipeline a WebAssembly para ejecutarse en el navegador.

## Capacidades

- Extracción de texto en tailandés e inglés de tickets y facturas fiscales.
- Detección del tipo de documento, número de documento, número de libro y fecha de emisión.
- Identificación del comercio: nombre e identificación tributaria (tax ID).
- Extracción de líneas de detalle con descripción, cantidad, precio unitario e importe de línea.
- Cálculo y extracción de totales: subtotal, descuento, importe tras descuento, impuesto y total.
- Validación de que la imagen es un ticket; las imágenes rechazadas devuelven `items` vacío y campos `null`.
- Salida estructurada en JSON lista para consumo programático, con valores de confianza OCR cuando están disponibles.
- Ejecución local en CPU sin dependencia de servicios externos.
- Demo interactiva en navegador mediante WebAssembly.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre: es un extractor de documentos, no un LLM.

## Casos de uso

- Digitalización de gastos corporativos: el SDK procesa fotografías de tickets tailandeses y devuelve importes e identificaciones tributarias en JSON, que se pueden volcar directamente a un ERP o a una hoja de cálculo de gastos.
- Contabilidad y cumplimiento fiscal: la extracción del número de libro, número de documento y tax ID del comercio permite archivar facturas fiscales tailandesas con los campos exigidos por la administración.
- Automatización de notas de gastos de viaje: un script por lotes sobre una carpeta de imágenes genera un CSV con subtotal, impuesto y total por ticket, reduciendo la introducción manual.
- Verificación de importes en comercio electrónico: comparar el total extraído con el importe registrado en el pedido para detectar discrepancias antes de conciliar el pago.
- Procesamiento en entornos sin conectividad o con restricciones de privacidad: al ejecutarse en CPU con ONNX Runtime, los tickets no salen del equipo, lo que encaja en auditorías internas o despliegues en sucursal.
- Integración en aplicaciones web internas: la demo WebAssembly sirve como base para un formulario de subida de tickets en el navegador sin backend de inferencia.
- Extracción asistida de líneas de detalle para análisis de compras: descripciones, cantidades y precios unitarios permiten clasificar productos y analizar el gasto por categoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el pipeline se ejecuta en CPU con ONNX Runtime.
- VRAM estimada: 0 GB; el consumo es de RAM del sistema, no cuantificado en la documentación.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier equipo de consumo con Python 3.10 o superior; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: SDK de Python (`thai_receipt_ocr`, con compatibilidad de importación desde `ocr_thai_receipt`), ONNX Runtime y demo web con Node.js 22 LTS y Vite.
- Latencia y throughput: no disponibles; el resultado incluye `elapsed_ms` por ticket aceptado, lo que permite medir el rendimiento en el propio despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| satjawat/thai-receipt-ocr | Pipeline OCR especializado en tickets | th, en | component-specific | Python/ONNX en CPU, WebAssembly | Salida estructurada específica de facturas |
| PaddleOCR | Suite OCR general | Multilingüe | Apache-2.0 | Python, CPU/GPU | OCR de texto general, sin parseo contable de tickets |
| Tesseract OCR | Motor OCR general | Multilingüe | Apache-2.0 | CLI, librerías, CPU | Requiere post-procesado propio para estructurar tickets |
| AksonOCR | OCR tailandés | th | no disponible en la información | no disponible | Usado opcionalmente por este SDK como recuperador |

La comparación cuantitativa de precisión no está disponible porque el autor no publica benchmarks. Frente a PaddleOCR o Tesseract, la ventaja de este paquete es la salida ya estructurada (comercio, líneas, totales) y la validación de que la imagen es un ticket; la desventaja es su especialización exclusiva en tickets y facturas.

## Limitaciones y advertencias

- Tickets recortados, borrosos o con impresión tenue pueden producir campos ausentes, importes incorrectos o el rechazo completo de la imagen.
- El autor recomienda verificar importes e identificaciones tributarias contra el documento original antes de usarlos en contabilidad.
- Las imágenes rechazadas devuelven `items` vacío y campos `null`; es necesario usar `predict_debug` para distinguir un rechazo de un ticket con campos incompletos.
- Solo cubre tailandés e inglés; no se documenta soporte para otros idiomas.
- La licencia es "component-specific" y depende de varios activos con licencias distintas (Apache-2.0, MIT y otras recogidas en NOTICE-project); es imprescindible revisar ese aviso antes de un uso comercial.
- No es un modelo generativo: no admite preguntas abiertas, tool calling ni razonamiento; su ámbito es la extracción de campos predefinidos.
- No se publican benchmarks ni métricas de precisión, por lo que la calidad debe evaluarse empíricamente con el propio corpus de tickets.
- El repositorio tiene un uso muy bajo (149 descargas, 0 likes) y no hay evidencia pública de validación a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/thai-receipt-ocr
- Demo alojada: https://huggingface.co/spaces/satjawat/thai-receipt-ocr-demo
- Aviso de licencia del proyecto: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Aviso de OpenThai OCR: incluido en el repositorio como NOTICE
- Model card de MiniLM: incluida en el repositorio como notices/minilm-original-model-card.md
