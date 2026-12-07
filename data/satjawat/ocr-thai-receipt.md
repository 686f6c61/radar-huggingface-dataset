# satjawat/ocr-thai-receipt

## Resumen

OCR Thai Receipt es un sistema de reconocimiento óptico de caracteres (OCR) especializado en recibos y facturas fiscales tailandesas e inglesas, publicado por el usuario satjawat en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un pipeline de document understanding que combina detección y reconocimiento de texto (OpenThai), un clasificador multilingüe basado en MiniLM y módulos opcionales de recuperación de importes (AksonOCR o PaddleOCR) para devolver datos estructurados: tipo de documento, número, fecha de emisión, datos del comercio, líneas de detalle y totales.

El paquete se distribuye como un SDK de Python que se ejecuta localmente sobre CPU mediante ONNX Runtime, sin necesidad de GPU, y expone una API sencilla (`AutoReceiptModel`) que acepta una ruta de imagen o un objeto Pillow y devuelve un diccionario JSON con los campos extraídos. El repositorio ocupa aproximadamente 0,1 GB e incluye también una demo de navegador basada en WebAssembly que se sirve con Node.js y Vite.

Su relevancia radica en la combinación de un dominio muy concreto (recibos tailandeses, un nicho poco cubierto por los OCR genéricos) con un despliegue ligero y local, pensado para integrarse en flujos de contabilidad o digitalización de gastos sin depender de servicios en la nube. La licencia es mixta: el SDK y OpenThai usan Apache-2.0, el clasificador MiniLM usa MIT y el resto de activos se rigen por el aviso del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR híbrido: detección y reconocimiento de texto (OpenThai) + clasificador MiniLM + módulos de recuperación de importes (AksonOCR/PaddleOCR) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa imágenes, no secuencias de texto) |
| Tipos de cuantización | no disponible; inferencia en ONNX Runtime (CPU) y WebAssembly en navegador |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | component-specific (SDK y OpenThai: Apache-2.0; MiniLM: MIT; otros activos según NOTICE-project) |
| Formato de pesos | ONNX (runtime) y artefactos WebAssembly para la demo; el SDK se instala como paquete Python |

## Arquitectura y entrenamiento

El sistema no es un transformer único entrenado de extremo a extremo, sino una orquestación de componentes. OpenThai se encarga de la detección y el reconocimiento del texto primario; un clasificador multilingüe basado en MiniLM se emplea durante el análisis del recibo para la clasificación de documentos; y, cuando es necesario, se invocan AksonOCR o PaddleOCR para recuperar importes y líneas de detalle que el OCR principal no ha resuelto con suficiente fiabilidad. La inferencia se ejecuta con ONNX Runtime sobre CPU, y la demo web reutiliza los mismos artefactos mediante WebAssembly.

No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica interna de cada componente más allá de su función en el pipeline. El autor documenta una verificación de "es un recibo" (`debug["is_receipt"]`) que permite distinguir imágenes rechazadas de recibos con campos ausentes.

## Capacidades

- Extracción de texto OCR en tailandés e inglés sobre imágenes de recibos y facturas fiscales.
- Devolución de datos estructurados en JSON con las claves `document`, `merchant`, `items`, `totals`, `ocr_confidence` y `elapsed_ms`.
- Detección del tipo de documento, número, número de libro y fecha de emisión.
- Extracción del nombre del comercio y su identificador fiscal (tax ID).
- Extracción de líneas de detalle con descripción, cantidad, precio unitario e importe de línea.
- Cálculo de subtotal, descuento, importe tras descuento, impuesto y total.
- Puntuaciones de confianza OCR cuando están disponibles y tiempo de procesamiento en milisegundos.
- Verificación de que la imagen es un recibo (`predict_debug`), con rechazo controlado de imágenes no válidas.
- Ejecución local en CPU sin GPU, y demo en navegador vía WebAssembly.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje generativo.

## Casos de uso

- Digitalización de gastos de empleados: el SDK procesa fotografías de recibos tailandeses y devuelve importes, impuestos y datos del comercio listos para volcar en un sistema de contabilidad, sin enviar imágenes a la nube.
- Automatización de la contabilidad de pymes en Tailandia: la extracción estructurada de `totals` y `merchant` permite conciliar facturas fiscales con asientos contables de forma semiautomática.
- Verificación de facturas fiscales: el campo `document` (tipo, número, fecha) facilita la validación contra registros internos antes de aceptar un documento como válido.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime sobre CPU, se puede desplegar en contenedores ligeros o en el propio portátil del usuario para digitalizar lotes de recibos.
- Aplicación web de captura de recibos: la demo WebAssembly permite al usuario final subir una imagen desde el navegador y obtener el JSON sin instalar nada en el servidor.
- Auditoría de gastos con revisión humana: las puntuaciones `ocr_confidence` y el indicador `is_receipt` permiten enrutar los documentos dudosos a revisión manual en lugar de aceptarlos automáticamente.
- Integración en flujos de reembolso o notas de gastos: el JSON estructurado encaja en pipelines que ya consumen JSON (por ejemplo, para generar asientos o rellenar formularios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU mediante ONNX Runtime.
- GPU recomendadas: no se requiere GPU; no se documentan requisitos de GPU.
- Cabe en cualquier equipo de consumo: el repositorio ocupa aproximadamente 0,1 GB y el SDK está pensado para ejecutarse localmente en CPU.
- Despliegue: paquete Python instalable con `pip` desde el snapshot descargado con `huggingface_hub`; demo de navegador con Node.js 22 LTS (22.13 o superior en la serie 22.x) y Vite sobre WebAssembly.
- Latencia y throughput: el resultado incluye `elapsed_ms` por documento aceptado, pero no se publican cifras agregadas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satjawat/ocr-thai-receipt | Pipeline OCR especializado en recibos | th, en | CPU (ONNX), navegador (WASM) | component-specific (Apache-2.0/MIT según componente) | Hugging Face, 107 descargas |
| PaddleOCR | OCR genérico | multilingüe | CPU/GPU | Apache-2.0 | Ampliamente disponible |
| Tesseract | OCR genérico | multilingüe | CPU | Apache-2.0 | Ampliamente disponible |
| AksonOCR | OCR (componente del pipeline) | no disponible | no disponible | según NOTICE-project | Referenciado en este proyecto |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los recibos recortados, borrosos o poco legibles pueden producir campos ausentes, importes incorrectos o un resultado rechazado.
- El autor advierte explícitamente de que se deben comprobar los importes y los identificadores fiscales extraídos contra el documento original antes de usarlos en contabilidad.
- Los valores ausentes se devuelven como `null`; una imagen rechazada devuelve `items` vacío y todos los campos a `null`, por lo que hay que usar `predict_debug` para distinguir rechazo de extracción incompleta.
- Cobertura limitada a tailandés e inglés; no se documenta soporte para otros idiomas.
- Licencia mixta por componente: es necesario revisar el aviso del proyecto (NOTICE-project) antes de un uso comercial, ya que no todos los activos son Apache-2.0 ni MIT.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- No se publican métricas de precisión, sesgos ni evaluación de robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/ocr-thai-receipt
- Aviso del proyecto (licencias de activos): https://huggingface.co/satjawat/ocr-thai-receipt/blob/main/NOTICE-project
- Licencia del SDK y OpenThai: https://huggingface.co/satjawat/ocr-thai-receipt/blob/main/LICENSE
- Aviso de OpenThai: https://huggingface.co/satjawat/ocr-thai-receipt/blob/main/NOTICE
- Model card original de MiniLM: https://huggingface.co/satjawat/ocr-thai-receipt/blob/main/notices/minilm-original-model-card.md
