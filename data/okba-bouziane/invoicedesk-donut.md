# okba-bouziane/invoicedesk-donut

## Resumen

InvoiceDesk-donut es un modelo de comprensión de documentos basado en la arquitectura Donut (Vision Encoder-Decoder) de Naver, afinado por okba-bouziane para extraer campos estructurados de facturas de proveedor y responder preguntas sobre ellas. El modelo parte de `naver-clova-ix/donut-base` y se ha entrenado en una única GPU Kaggle T4 durante 135 minutos (3 épocas, entrada de 1280×960), combinando el dataset público CORD-v2 de recibos con facturas argelinas generadas sintéticamente y preguntas sobre esas mismas facturas.

La propuesta es eminentemente práctica: sustituir pipelines frágiles de OCR más reglas por un modelo end-to-end que devuelve directamente los campos que un contable teclearía (proveedor, NIF, RC, número de factura, fecha, cliente, líneas, total HT, TVA, timbre y total TTC) o responde a preguntas en francés o inglés. El modelo tiene 202 millones de parámetros, una licencia MIT permisiva y un export ONNX de 8 bits (91 MB encoder + 188 MB decoder) que permite ejecutarlo en el navegador con transformers.js, lo que lo hace relevante para aplicaciones de contabilidad y gestión documental que necesitan desplegarse sin infraestructura GPU dedicada.

Su interés actual reside en la combinación de tres tareas en un solo checkpoint (facturas, recibos CORD y VQA documental), un rendimiento medido con rigor frente a una línea base de Tesseract más reglas, y una degradación controlada al cuantizar a 8 bits (F1 de 0,968 a 0,964 en layouts vistos). Es un modelo pequeño, especializado y auditable, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Encoder-Decoder (Donut: Swin Transformer encoder + BART decoder) |
| Parametros totales | 202.149.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (decodificador con `max_length` de 512 en el ejemplo de uso) |
| Tipos de cuantizacion | 8 bits por canal (ONNX quantized); export ONNX en precisión completa |
| Idiomas soportados | fr, en |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (encoder y decoder, completos y cuantizados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Donut: un encoder visual Swin Transformer que procesa la imagen de la factura y un decoder autorregresivo de tipo BART que genera una secuencia de tokens estructurada con etiquetas tipo `<s_vendor>...</s_vendor>` y `<s_items>...</s_items>`. No requiere un motor de OCR separado ni detección de layout: la imagen entra directamente y la secuencia de campos sale del decoder. El primer token del decoder selecciona la tarea: `<s_dzinv>` para facturas, `<s_cord-v2>` para recibos estilo CORD y `<s_docvqa><s_question>...</s_question><s_answer>` para preguntas documentales.

El entrenamiento se realizó sobre tres fuentes simultáneas: el dataset CORD-v2 (recibos, CC BY 4.0), facturas argelinas generadas sintéticamente (empresas, personas y números inventados, ya que no existe un dataset público de facturas argelinas) y preguntas generadas sobre esas facturas. Fueron 3 épocas con entrada de 1280×960 en una T4 de Kaggle, 135 minutos en total. No se documenta en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento. La innovación destacable es la multitarea por token de tarea y la disponibilidad de un export ONNX cuantizado a 8 bits por canal que conserva casi todo el rendimiento del modelo completo.

## Capacidades

- Extracción de campos estructurados de facturas de proveedor: proveedor, NIF, RC, número de factura, fecha, cliente, líneas de detalle, total HT, TVA, timbre y total TTC.
- Lectura de recibos estilo CORD-v2 mediante el token de tarea `<s_cord-v2>`.
- Respuesta a preguntas sobre la imagen de la factura (document question answering) en francés e inglés.
- Generación de secuencias estructuradas con etiquetas semánticas listas para parsear a JSON.
- Ejecución en navegador mediante ONNX de 8 bits y transformers.js.
- Capacidades multilingües limitadas a francés e inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general fuera de documentos, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de contabilidad de proveedores: el modelo recibe la foto o el escaneo de una factura y devuelve directamente los campos que el contable introduciría en el ERP, eliminando el paso intermedio de OCR más plantillas por proveedor.
- Validación de totales en pipelines financieros: combinado con `invoicedesk/normalize.py`, que comprueba los totales, se puede usar para detectar facturas con sumas incoherentes antes de registrarlas.
- Digitalización de facturas argelinas: es uno de los pocos modelos entrenados específicamente con layouts y campos de facturas argelinas (NIF, RC, timbre), lo que lo hace adecuado para mercados sin datasets públicos.
- Asistente documental para auditores: la tarea de VQA permite preguntar en francés o inglés por datos concretos de una factura sin extraer todos los campos, útil en revisiones puntuales.
- Procesamiento de recibos de gastos: con el token `<s_cord-v2>` puede extraer campos de recibos de estilo CORD, cubriendo el flujo de notas de gastos además del de facturas formales.
- Aplicación web sin backend GPU: el export ONNX de 8 bits (91 MB + 188 MB) permite ejecutar la extracción en el navegador del usuario con transformers.js, útil para demos, herramientas internas o entornos con requisitos de privacidad que impiden enviar documentos a un servidor.
- Preprocesado para sistemas de gestión documental: la salida estructurada se puede encadenar a un motor de reglas o a un LLM para clasificación y enrutamiento de facturas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre imágenes de test no vistas:

| Conjunto de test | Este modelo (F1 de campo) | Tesseract OCR + reglas |
|---|---|---|
| Facturas en los 6 layouts de entrenamiento (300) | 0,968 | 0,428 |
| Layout y fuente nunca vistos en entrenamiento (300) | 0,698 | 0,477 |
| Recibos CORD-v2 de test (100) | 0,592 | n/a |
| Preguntas con formulación distinta a las de entrenamiento, exact match (300) | 0,777 | n/a |

Comparativa entre modelo completo y ONNX de 8 bits:

| Métrica | Modelo completo | 8 bits |
|---|---|---|
| F1 de campo, layouts de entrenamiento (300) | 0,968 | 0,964 |
| F1 de campo, layout no visto (300) | 0,700 | 0,620 |
| Exact match en preguntas, layouts de entrenamiento | 0,777 | 0,747 |
| Exact match en preguntas, layout no visto | 0,737 | 0,707 |

El campo más débil es el NIF, con un 61,7 % de aciertos exactos, normalmente con un dígito erróneo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: en torno a 1-2 GB para los 202 millones de parámetros más las activaciones del encoder visual a 1280×960; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, T4, A10). El entrenamiento se realizó en una T4 de Kaggle.
- Cabe en GPU consumer: sí, en todas las RTX modernas e incluso en GPUs de gama baja.
- Opciones de despliegue: transformers (PyTorch con safetensors), ONNX Runtime en CPU, transformers.js en navegador con `dtype: 'q8'`. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a este Vision Encoder-Decoder.
- Latencia y throughput: no se publican cifras de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InvoiceDesk-donut | 202 M | no disponible | Extracción de facturas + VQA documental, fr/en | MIT | Hugging Face, ONNX, demo en navegador |
| naver-clova-ix/donut-base | 202 M | no disponible | Document understanding general (base) | MIT | Hugging Face |
| Tesseract OCR + reglas | n/a | n/a | OCR clásico más postproceso | Apache 2.0 | Local |
| LayoutLMv3 (Microsoft) | ~133 M (base) | 512 tokens de texto | Comprensión documental con layout y texto | MIT (según variante) | Hugging Face |

Frente a donut-base, InvoiceDesk aporta el ajuste específico a facturas y la tarea de VQA con token de tarea, pero pierde generalidad documental. Frente a Tesseract más reglas, la mejora medida es de 0,428 a 0,968 en F1 de campo en layouts conocidos, aunque la ventaja se reduce en layouts no vistos (0,477 frente a 0,698). No se dispone de comparación directa con LayoutLMv3 en la información proporcionada.

## Limitaciones y advertencias

- El NIF es el campo más propenso a error: solo un 61,7 % de aciertos exactos, habitualmente por un dígito.
- El rendimiento cae de forma notable en layouts y fuentes no vistos en entrenamiento (F1 de 0,698 frente a 0,968), por lo que la generalización a proveedores nuevos no está garantizada.
- Los datos de facturas argelinas son sintéticos (empresas, personas y números inventados); el modelo puede no reflejar la variabilidad real de facturas del mercado.
- El rendimiento en recibos CORD-v2 es moderado (F1 de 0,592), inferior al de la tarea principal de facturas.
- La cuantización a 8 bits degrada el rendimiento en layouts no vistos (F1 de 0,620 frente a 0,700); para producción con layouts nuevos conviene usar el modelo completo.
- Idiomas limitados a francés e inglés; no se documenta soporte de castellano.
- Riesgo de alucinación en campos no presentes en la imagen o en preguntas ambiguas, inherente a la generación autorregresiva.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a imágenes de baja calidad, rotaciones o manuscritos.
- Licencia MIT permisiva para uso comercial, pero el modelo base Donut y el dataset CORD-v2 tienen sus propias condiciones (MIT y CC BY 4.0 respectivamente) que deben respetarse.
- El modelo es de dominio específico: no debe usarse como OCR general ni como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okba-bouziane/invoicedesk-donut
- Repositorio GitHub (código, generador de datos, entrenamiento y evaluación): https://github.com/okba-bouziane/InvoiceDesk
- Demo en navegador: https://huggingface.co/spaces/okba-bouziane/InvoiceDesk
- Modelo base Donut: https://huggingface.co/naver-clova-ix/donut-base
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
