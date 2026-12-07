# satjawat/thai-receipt-ocr

## Resumen

Thai Receipt OCR es un sistema de reconocimiento óptico de caracteres (OCR) especializado en recibos y facturas de impuestos en tailandés e inglés. Lo desarrolla el usuario satjawat y se distribuye a través de Hugging Face como un paquete que combina pesos ONNX con un SDK de Python, de modo que la inferencia se ejecuta localmente en CPU mediante ONNX Runtime sin necesidad de GPU ni de servicios en la nube. El modelo no es un transformer generativo al uso, sino un pipeline compuesto: detección y reconocimiento de texto con OpenThai, clasificación con un MiniLM multilingüe para determinar si la imagen es un recibo y recuperación de importes y líneas de detalle con AksonOCR o PaddleOCR.

El problema que resuelve es la digitalización estructurada de documentación fiscal tailandesa, un caso frecuente en contabilidad y gestión de gastos donde los recibos mezclan caracteres tailandeses, cifras arábigas y texto en inglés. En lugar de devolver texto plano, el SDK entrega un JSON estructurado con datos del documento (tipo, número, número de libro y fecha de emisión), del comercio (nombre y NIF), las líneas de artículo (descripción, cantidad, precio unitario e importe) y los totales (subtotal, descuento, importe tras descuento, impuesto y total).

Es relevante por su enfoque práctico: un paquete de 0,1 GB, ejecutable en CPU, con salida estructurada lista para integrarse en flujos contables, y con una demo en el navegador mediante WebAssembly. La licencia es específica por componente: el SDK y OpenThai OCR usan Apache-2.0, el clasificador MiniLM usa MIT y el resto de activos se detallan en el aviso del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR compuesto: detección y reconocimiento de texto con OpenThai, clasificador MiniLM multilingüe y recuperación de importes con AksonOCR/PaddleOCR |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesamiento por imagen, no por secuencia de texto) |
| Tipos de cuantización | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | específica por componente (component-specific); SDK y OpenThai OCR Apache-2.0, clasificador MiniLM MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El sistema es un pipeline modular de visión por computador para documentos, no un modelo único entrenado de extremo a extremo. La detección y el reconocimiento primario de texto recaen en OpenThai; un clasificador MiniLM multilingüe interviene en el análisis del recibo para determinar si la imagen corresponde realmente a un recibo; y, cuando es necesario recuperar importes y líneas de detalle, el SDK puede apoyarse en AksonOCR o PaddleOCR. La orquestación y el parseo a JSON estructurado los aporta el SDK de Python incluido en el repositorio.

No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste supervisado o preferencias (RLHF/DPO) para los componentes. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal, que no aplican a este tipo de sistema. La inferencia se ejecuta con ONNX Runtime en CPU, lo que constituye la decisión de diseño más relevante: prioriza despliegue local, privacidad y coste cero de infraestructura frente a latencia o precisión de modelos servidos en GPU.

## Capacidades

- OCR de texto tailandés e inglés sobre imágenes de recibos y facturas de impuestos.
- Extracción estructurada de datos del documento: tipo, número, número de libro y fecha de emisión.
- Identificación del comercio: nombre y NIF (tax ID).
- Extracción de líneas de artículo con descripción, cantidad, precio unitario e importe de línea.
- Cálculo y extracción de totales: subtotal, descuento, importe tras descuento, impuesto y total.
- Clasificación de la imagen como recibo o no recibo, con resultado vacío para imágenes rechazadas.
- Valores de confianza OCR (`ocr_confidence`) cuando están disponibles y tiempo de procesamiento (`elapsed_ms`).
- Modo de depuración (`predict_debug`) que devuelve el indicador `is_receipt` para distinguir imágenes rechazadas de recibos con campos ausentes.
- Entrada flexible: ruta a fichero de imagen o imagen de Pillow.
- Demo en navegador vía WebAssembly con Node.js 22 LTS.
- No se documenta soporte de tool calling, agentes, visión general, audio ni modo de razonamiento; sus capacidades se limitan al dominio de recibos.

## Casos de uso

- Digitalización de gastos en contabilidad: el SDK procesa la foto de un recibo y devuelve un JSON con comercio, NIF, líneas e impuestos, listo para volcar en el ERP o en una hoja de cálculo sin transcripción manual.
- Gestión de notas de gastos de empleados: integrado en una app móvil o web, el modelo en CPU permite extraer importes y fechas en el propio dispositivo, evitando enviar documentación fiscal a la nube.
- Conciliación de facturas de proveedores: la extracción de número de documento, fecha de emisión y NIF del comercio facilita el cotejo automático contra pedidos y pagos registrados.
- Automatización de la declaración de IVA: los campos de subtotal, descuento, impuesto y total permiten prellenar asientos contables y validar la coherencia aritmética de cada recibo.
- Procesamiento por lotes de archivos históricos: al ejecutarse en CPU con ONNX Runtime, se pueden procesar carpetas completas de imágenes en un servidor modesto sin GPU, con control del tiempo por documento vía `elapsed_ms`.
- Verificación previa a la contabilización: el indicador `is_receipt` y los valores de `ocr_confidence` permiten filtrar imágenes borrosas o recortadas y marcar para revisión manual solo los casos dudosos.
- Demo o validación en navegador: el despliegue WebAssembly con Node.js 22 LTS sirve para que equipos no técnicos prueben la extracción sobre sus propios recibos antes de integrar el SDK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no se requiere GPU.
- VRAM estimada: no aplica (ejecución en CPU).
- Tamaño del repositorio: 0,1 GB, lo que permite alojarlo en equipos de sobremesa o portátiles convencionales.
- GPU recomendadas: no disponibles ni necesarias según la documentación.
- Cabe en cualquier equipo consumer: la limitación relevante es la CPU y la memoria RAM del sistema, no la GPU.
- Opciones de despliegue: SDK de Python (`ocr_thai_receipt`) con ONNX Runtime; demo web con WebAssembly y Node.js 22 LTS (22.13 o superior en la serie 22.x); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- Latencia y throughput: solo se expone el tiempo por documento aceptado mediante `elapsed_ms`; no se publican cifras agregadas de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Salida estructurada | Ejecución | Licencia |
|---|---|---|---|---|---|
| Thai Receipt OCR (satjawat) | Pipeline OCR especializado en recibos | th, en | JSON con documento, comercio, líneas y totales | CPU (ONNX Runtime) | Específica por componente |
| PaddleOCR | Pipeline OCR general | Multilingüe | Texto y cajas, sin esquema de recibo | CPU/GPU | Apache-2.0 |
| Tesseract | Motor OCR general | Multilingüe | Texto plano | CPU | Apache-2.0 |

La comparativa se limita a alternativas de OCR general porque no se dispone de información sobre otros modelos especializados en recibos tailandeses con los que contrastar parámetros, contexto o benchmarks. Thai Receipt OCR se diferencia de PaddleOCR y Tesseract en que entrega directamente un esquema de recibo (comercio, NIF, líneas, impuestos) en lugar de texto sin estructura, a costa de estar acotado al dominio fiscal tailandés.

## Limitaciones y advertencias

- Recibos recortados, borrosos o con impresión tenue pueden producir campos ausentes, importes incorrectos o el rechazo completo de la imagen.
- Los importes y NIF extraídos deben verificarse contra el documento original antes de usarlos en contabilidad; la propia model card lo advierte.
- Las imágenes rechazadas devuelven una lista `items` vacía y campos `null`, lo que puede confundirse con un recibo con datos ausentes si no se usa `predict_debug` y se comprueba `is_receipt`.
- Cobertura lingüística limitada a tailandés e inglés; no se documenta soporte de otros idiomas ni de escrituras mixtas fuera de ese par.
- Licencia específica por componente: es necesario revisar el aviso del proyecto (`NOTICE-project`) antes de un uso comercial, ya que los activos distintos del SDK, OpenThai OCR y MiniLM pueden tener condiciones propias.
- No se publican métricas de precisión, benchmarks ni datos de entrenamiento, lo que dificulta estimar el rendimiento esperado en dominios distintos al de los recibos tailandeses.
- El sistema está especializado en recibos y facturas de impuestos; no es un OCR de propósito general ni un modelo de lenguaje, por lo que no admite tool calling, agentes ni generación de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/thai-receipt-ocr
- Demo alojada: https://huggingface.co/spaces/satjawat/thai-receipt-ocr-demo
- Licencia del SDK: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/LICENSE
- Aviso de OpenThai: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE
- Aviso del proyecto: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Model card original de MiniLM: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/notices/minilm-original-model-card.md
