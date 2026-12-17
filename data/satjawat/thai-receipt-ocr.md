# satjawat/thai-receipt-ocr

## Resumen

Thai Receipt OCR es un modelo especializado de reconocimiento óptico de caracteres (OCR) y extracción estructurada de datos para recibos y facturas tributarias en tailandés e inglés, desarrollado por el usuario satjawat. A diferencia de un OCR genérico, el modelo no devuelve texto plano, sino un JSON estructurado con totales (`subtotal`, `discount`, `tax`, `total`) y líneas de detalle (`description`, `quantity`, `unit_price`, `amount`), lo que lo convierte en una herramienta de document understanding orientada directamente a la contabilidad.

Técnicamente se distribuye como un paquete ONNX de aproximadamente 0,1 GB que se ejecuta localmente en CPU mediante ONNX Runtime a través de un SDK de Python (`thai_receipt_ocr`). La extracción combina el reconocimiento de texto de OpenThai con un clasificador neuronal (`classifier.onnx`) que puntúa totales y líneas de artículo, y un modelo de ítems que predice los límites de la descripción e infiere cantidades. Es relevante ahora porque cubre un nicho poco servido —recibos tailandeses con facturación fiscal— y permite procesar documentos sensibles sin enviar imágenes a servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline OCR: reconocimiento OpenThai + clasificador neuronal `classifier.onnx` + modelo de ítems) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada multimodal imagen, no texto) |
| Tipos de cuantización | No disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Otra: `component-specific` (ver NOTICE-project, NOTICE y LICENSE del SDK) |
| Formato de pesos | ONNX |
| Tamaño del repositorio | 0,1 GB |
| Pipeline | image-to-text |
| Librería | ocr-thai-receipt |
| Entrada | Imagen de recibo (ruta de archivo o imagen Pillow) |
| Salida | JSON con `totals` e `items` |

## Arquitectura y entrenamiento

El modelo es un pipeline de document understanding compuesto por varias etapas: un motor de reconocimiento de texto (OpenThai) que extrae el texto de la imagen, un clasificador neuronal en formato ONNX (`classifier.onnx`) que puntúa de forma conjunta los totales y las líneas de artículo, y un modelo de ítems que predice los límites de las descripciones e infiere una cantidad de uno cuando no aparece explícitamente. Ambas ramas (totales e ítems) pueden seleccionar valores numéricos o devolver `null`, lo que permite manejar campos ausentes sin forzar una extracción errónea. Todo el pipeline se ejecuta en CPU con ONNX Runtime.

No se dispone de datos sobre el número de tokens, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La documentación indica que la evaluación se realizó sobre recibos sintéticos y remite a `training/README.md` y `training/results.json` del repositorio para los detalles de entrenamiento y resultados. La versión 0.3 eliminó funcionalidades presentes en 0.2 (rechazo de recibos, campos de comercio y documento, confianza, tiempos, postprocesadores personalizados y modos de depuración), por lo que la arquitectura actual es más reducida y centrada exclusivamente en la extracción numérica.

## Capacidades

- Reconocimiento de texto en tailandés e inglés sobre imágenes de recibos y facturas tributarias.
- Extracción estructurada de totales: `subtotal`, `discount`, `tax` y `total`.
- Extracción de líneas de detalle: `description`, `quantity`, `unit_price` y `amount`.
- Predicción de límites de descripción de cada artículo e inferencia de cantidad igual a uno cuando no se detecta.
- Manejo de campos ausentes devolviendo `null` en lugar de valores forzados.
- Ejecución 100 % local en CPU con ONNX Runtime, sin dependencia de API externa.
- SDK de Python (`AutoReceiptModel`, `ReceiptOCR`, `NeuralReceiptModel`) con carga desde directorio local.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento; no es un modelo generativo de texto.

## Casos de uso

- Digitalización de gastos corporativos: el modelo convierte fotografías de recibos tailandeses en JSON con totales e ítems listos para volcar a un ERP o a una hoja de cálculo, evitando transcripción manual.
- Automatización contable de facturas tributarias: al extraer `subtotal`, `tax` y `total` de forma separada, permite conciliar el IVA tailandés (VAT) con los registros fiscales de la empresa.
- Procesamiento local con requisitos de privacidad: al ejecutarse en CPU sin llamadas a la nube, es adecuado para entornos donde las imágenes de recibos contienen datos financieros sensibles y no pueden salir del perímetro.
- Integración en pipelines de tickets de gasto: el SDK de Python permite invocar `model(ruta_imagen)` dentro de un flujo batch que procesa carpetas de recibos y genera un JSON agregado por empleado o viaje.
- Validación de líneas de pedido: la extracción de `description`, `quantity`, `unit_price` y `amount` por artículo sirve para comprobar que la suma de líneas coincide con el total declarado en el recibo.
- Aplicaciones móviles o de escritorio offline: al pesar 0,1 GB y correr en CPU, puede empaquetarse en una herramienta de captura de gastos que funcione sin conexión en dispositivos modestos.
- Digitalización de documentación histórica en tailandés: el soporte simultáneo de tailandés e inglés permite procesar recibos bilingües de comercios y cadenas internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la evaluación utiliza recibos sintéticos y remite a `training/results.json`, pero no se incluyen métricas concretas (precisión de campos, F1, exactitud de totales) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se requieren; no se documenta aceleración por GPU.
- Compatibilidad con GPU de consumo: irrelevante, al ser un pipeline de inferencia en CPU.
- Tamaño en disco: aproximadamente 0,1 GB para los archivos ONNX y el SDK.
- Opciones de despliegue: SDK de Python `thai_receipt_ocr` con ONNX Runtime; descarga mediante `huggingface_hub` o el CLI `hf`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos de entorno: Python 3.10 o superior.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo, este modelo se diferencia de OCR genéricos (como Tesseract o PaddleOCR) en que devuelve campos estructurados de recibo en lugar de texto plano, y de soluciones comerciales de extracción de recibos en que se ejecuta localmente en CPU y se distribuye como ONNX.

| Modelo | Tipo | Idiomas | Salida | Ejecución | Licencia |
|---|---|---|---|---|---|
| satjawat/thai-receipt-ocr | OCR especializado en recibos | th, en | JSON estructurado | Local, CPU (ONNX) | component-specific |
| OCR genérico (Tesseract, PaddleOCR) | OCR de texto | múltiples | Texto plano | Local | según componente |
| Servicios comerciales de receipt parsing | API de document understanding | múltiples | JSON estructurado | Nube | propietaria |

## Limitaciones y advertencias

- El modelo asume que la entrada es un recibo; no incluye rechazo de imágenes que no sean recibos (funcionalidad retirada en la versión 0.3).
- Los valores numéricos pueden ser erróneos en recibos recortados o borrosos; la propia documentación recomienda verificar las cantidades contra la imagen.
- La evaluación se realizó con recibos sintéticos, por lo que el rendimiento en recibos reales con ruido, arrugas o iluminación variable no está cuantificado.
- La versión 0.3 eliminó campos de comercio y documento, puntuaciones de confianza, tiempos de ejecución y modos de depuración; quien necesite ese esquema completo debe usar el checkout 0.2.
- La licencia es `component-specific` y depende de varios componentes (SDK, OpenThai, assets); es obligatorio revisar `LICENSE`, `NOTICE` y `NOTICE-project` antes de cualquier uso comercial.
- Soporte limitado a tailandés e inglés; no se documentan otros idiomas.
- No es un modelo generativo: no admite preguntas abiertas sobre la imagen ni razonamiento multi-paso.
- El repositorio tiene un número muy bajo de descargas (181) y cero likes, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/thai-receipt-ocr
- Aviso de licencia de assets: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Checkout de la versión 0.2: https://huggingface.co/satjawat/thai-receipt-ocr/tree/2f6d047c07d7a36f62f85a5f77d7ba1c5e4b1ac7
