# satjawat/ocr-thai-receipt

## Resumen

Thai Receipt OCR es un sistema de OCR especializado en recibos y facturas de impuestos en tailandes e ingles, publicado por el usuario satjawat en Hugging Face. No es un modelo generativo en sentido estricto, sino un pipeline de extraccion de informacion de documentos que combina el motor OCR PP-OCRv5 Mobile Thai con clasificadores ONNX ligeros para estructurar los datos del recibo en campos numericos y lineas de detalle.

El sistema resuelve un problema concreto: extraer de forma local, sobre CPU y sin dependencia de servicios en la nube, los totales (subtotal, descuento, impuesto y total) y los items individuales (descripcion, cantidad, precio unitario e importe) de imagenes de recibos tailandeses. El SDK en Python se distribuye junto con los pesos del modelo en el mismo snapshot del repositorio, con un tamano total de aproximadamente 0,1 GB.

Su relevancia actual radica en la combinacion de un modelo OCR maduro y multilingue con clasificadores especializados que resuelven tareas de post-procesado dificiles: enlazar lineas de continuacion, agrupar opciones sin precio bajo su item padre, priorizar candidatos a total final y releer celdas monetarias inciertas directamente de la imagen. La licencia es especifica por componente, con avisos separados para el SDK y para los activos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: PP-OCRv5 Mobile Thai + clasificadores ONNX (incluye un clasificador de atencion experimental sobre cajas OCR cercanas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | component-specific (licencia "other" con avisos por componente) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La primera etapa emplea PP-OCRv5 Mobile Thai para leer el texto de la imagen del recibo. La segunda etapa aplica una coleccion de clasificadores ONNX de pequeno tamano que puntuan las filas de items y los campos numericos. Entre estos clasificadores se incluyen modulos que enlazan lineas de continuacion, agrupan opciones sin precio bajo su item padre y ordenan los candidatos a total final. Ademas, existe un clasificador de atencion experimental que utiliza las cajas OCR cercanas para puntuar campos numericos, y el sistema puede releer de la imagen celdas monetarias aisladas que resulten inciertas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. El repositorio incluye una carpeta de entrenamiento y evaluacion (training/README.md) y una bateria de pruebas unitarias ejecutable con unittest, pero los detalles cuantitativos de entrenamiento no estan publicados en la informacion disponible.

## Capacidades

- Extraccion de texto OCR en tailandes e ingles sobre imagenes de recibos y facturas de impuestos.
- Extraccion estructurada de totales: subtotal, descuento, impuesto y total.
- Extraccion estructurada de lineas de item: descripcion, cantidad, precio unitario e importe.
- Inferencia de precio unitario a partir de importe y cantidad cuando falta uno de los dos datos.
- Inclusion de opciones sin precio dentro de la descripcion del item padre.
- Enlace de lineas de continuacion con su item correspondiente.
- Relectura de celdas monetarias inciertas directamente desde la imagen.
- Revision de valores ausentes o discrepancias aritmeticas mediante la funcion `review_item(item)` del modulo `thai_receipt_ocr.review`.
- Ejecucion local en CPU mediante ONNX Runtime, sin dependencia de GPU ni de servicios externos.
- Acepta rutas a ficheros de imagen o imagenes de Pillow como entrada.

## Casos de uso

- Digitalizacion de gastos empresariales: el sistema extrae totales e items de recibos tailandeses para alimentar sistemas de contabilidad o reembolso de gastos, ejecutandose en local sobre CPU para evitar enviar documentos financieros a servicios en la nube.
- Procesamiento por lotes de facturas de impuestos: la salida estructurada en JSON con campos `subtotal`, `discount`, `tax` y `total` permite integrar los resultados directamente en pipelines de facturacion o ERP.
- Validacion aritmetica de recibos: la funcion `review_item` detecta valores ausentes y discrepancias entre importes, util para controles de calidad en procesos de auditoria o conciliacion.
- Extraccion de lineas de detalle para analitica de compras: los campos `description`, `quantity`, `unit_price` y `amount` permiten construir historicos de consumo por producto o categoria.
- Integracion en aplicaciones moviles o de escritorio: al ejecutarse con ONNX Runtime sobre CPU y ocupar unos 0,1 GB, el SDK es adecuado para aplicaciones que necesitan OCR de recibos sin conexion.
- Automatizacion de la gestion de tickets en comercios: el modelo puede procesar imagenes de recibos emitidos por el propio comercio para verificar importes o generar registros contables.
- Preprocesado para sistemas de gestion documental: la salida JSON estructurada sirve como entrada a sistemas de archivo o busqueda documental que necesitan metadatos numericos de cada recibo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el SDK esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no necesaria; no se documenta soporte GPU en la informacion disponible.
- Cabe en cualquier equipo consumer: el repositorio ocupa aproximadamente 0,1 GB y el motor PP-OCRv5 Mobile esta orientado a dispositivos moviles.
- Opciones de despliegue: SDK de Python `thai_receipt_ocr` con ONNX Runtime; instalacion via `huggingface_hub` (`hf download`) y `pip install .` desde el snapshot descargado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satjawat/ocr-thai-receipt | Pipeline OCR + clasificadores ONNX | th, en | ONNX | component-specific | Hugging Face |
| PP-OCRv5 Mobile Thai | Motor OCR base | th | no disponible | no disponible | Utilizado como componente de este pipeline |
| Alternativas genericas de OCR multilingue | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los valores pueden ser `null` cuando no estan disponibles en el recibo; el SDK no garantiza la extraccion completa de todos los campos.
- El propio autor advierte de que el resultado debe comprobarse contra el recibo antes de registrar una transaccion, especialmente en recibos con descuentos o articulos vendidos por peso.
- La licencia es especifica por componente: existen avisos separados para el SDK (LICENSE), para OpenThai (NOTICE) y para los activos de terceros (NOTICE-project). Es necesario revisar cada uno antes de un uso comercial.
- El alcance linguistico se limita a tailandes e ingles; no se documenta soporte para otros idiomas.
- El clasificador de atencion se describe como experimental, por lo que su comportamiento en produccion puede no estar estabilizado.
- No se han publicado benchmarks que permitan evaluar la precision del sistema frente a alternativas.
- El modelo esta especializado en recibos y facturas de impuestos; no es un OCR generico de documentos.
- Riesgo de sesgo y de alucinacion: no disponible en la informacion proporcionada, aunque al tratarse de un pipeline OCR el riesgo principal es de errores de lectura o de asociacion de campos, no de generacion de texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/satjawat/ocr-thai-receipt
- Aviso de licencia de componentes: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Repositorio referenciado en la model card: https://huggingface.co/satjawat/thai-receipt-ocr
