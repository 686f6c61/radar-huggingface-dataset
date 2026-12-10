# satjawat/ocr-thai-receipt

## Resumen

Thai Receipt OCR es un sistema de reconocimiento optico de caracteres (OCR) especializado en tickets de compra y facturas fiscales tailandesas e inglesas. Lo desarrolla el usuario satjawat y se distribuye como un paquete de Python que ejecuta la inferencia localmente sobre CPU mediante ONNX Runtime, sin necesidad de GPU ni de conexion a servicios externos. A diferencia de un modelo de lenguaje generativo, el repositorio empaqueta un pipeline completo de extraccion de documentos que devuelve datos estructurados en JSON: tipo de documento, numero, fecha de emision, datos del comercio, lineas de detalle con cantidades y precios, y totales con impuestos.

El sistema combina varios componentes: el motor OpenThai para la deteccion y reconocimiento primario de texto, un clasificador multilingue MiniLM (basado en MIT) para el parseo del ticket y, opcionalmente, AksonOCR o PaddleOCR para recuperar importes y lineas de detalle. El repositorio ocupa aproximadamente 0,1 GB y esta pensado para integrarse en flujos contables y de digitalizacion de gastos donde el idioma principal es el tailandes.

Su relevancia practica esta en la salida estructurada y en la ejecucion local: permite procesar tickets en entornos con requisitos de privacidad o sin conectividad, y ofrece un indicador de confianza OCR y un modo de depuracion para distinguir imagenes rechazadas de tickets con campos incompletos. No es un modelo de pesos unicos con parametros publicados, sino un ensamblaje de modelos y reglas empaquetado como SDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR multi-componente: OpenThai (deteccion y reconocimiento), clasificador MiniLM, parsers con AksonOCR/PaddleOCR opcionales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | no disponible; pesos en ONNX para ejecucion en CPU |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | component-specific (componentes: Apache-2.0 para SDK y OpenThai, MIT para MiniLM; ver NOTICE-project) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Runtime | ONNX Runtime sobre CPU |
| Version de Python requerida | 3.10 o superior |
| Entrada | ruta a imagen o imagen Pillow |
| Salida | JSON estructurado (document, merchant, items, totals, ocr_confidence, elapsed_ms) |

## Arquitectura y entrenamiento

El repositorio no describe un entrenamiento de un transformer unico, sino un pipeline de inferencia compuesto. La deteccion y el reconocimiento primario de texto los realiza OpenThai OCR; el parseo del ticket se apoya en un clasificador multilingue MiniLM que decide la estructura del documento, y la recuperacion de importes y lineas de detalle puede delegarse en AksonOCR o PaddleOCR. Todo el conjunto se ejecuta con ONNX Runtime en CPU, lo que explica el tamano reducido del repositorio (0,1 GB) frente a un modelo generativo multimodal.

La model card no proporciona datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF/DPO) ni innovaciones de decodificacion. El SDK incorpora ademas una comprobacion de "es ticket" que rechaza imagenes que no considera tickets, devolviendo una lista de items vacia y campos nulos; el metodo `predict_debug` expone la bandera `is_receipt` para distinguir ese rechazo de un ticket valido con campos faltantes. La informacion disponible no permite detallar mas el entrenamiento de cada componente.

## Capacidades

- Extraccion de texto OCR en tailandes e ingles sobre imagenes de tickets y facturas fiscales.
- Salida estructurada en JSON con secciones de documento, comercio, lineas de detalle y totales.
- Deteccion de tipo de documento, numero, numero de libro y fecha de emision.
- Extraccion de nombre del comercio y numero de identificacion fiscal (tax ID).
- Extraccion de lineas con descripcion, cantidad, precio unitario e importe de linea.
- Calculo de subtotal, descuento, importe tras descuento, impuesto y total.
- Indicador de confianza OCR (`ocr_confidence`) cuando esta disponible.
- Medida de tiempo de procesamiento en milisegundos (`elapsed_ms`) para tickets aceptados.
- Comprobacion de validez de ticket con modo de depuracion (`predict_debug`).
- Ejecucion local en CPU con ONNX Runtime, sin dependencia de GPU ni de API externa.
- Demo en navegador mediante WebAssembly con Node.js 22 LTS.

## Casos de uso

- Digitalizacion de gastos corporativos: el SDK procesa imagenes de tickets tailandeses y devuelve lineas y totales en JSON, listos para volcar en un sistema de gestion de gastos sin intervencion manual.
- Contabilidad y conciliacion fiscal: la extraccion de tax ID, fecha de emision y totales permite validar facturas fiscales contra los registros contables de la empresa.
- Procesamiento por lotes en servidor sin GPU: al ejecutarse en CPU con ONNX Runtime, se puede desplegar en contenedores estandar y escalar horizontalmente sin coste de GPU.
- Escaneo en dispositivos con requisitos de privacidad: al no enviar imagenes a servicios externos, es adecuado para entornos donde los tickets contienen datos personales o fiscales sensibles.
- Automatizacion de reembolsos de viajes: la salida estructurada con comercio, importes e impuestos alimenta flujos de aprobacion de dietas y reembolsos.
- Control de calidad con confianza OCR: el campo `ocr_confidence` y el modo de depuracion permiten enrutar a revision humana los tickets con baja confianza o con campos nulos.
- Demo web para validacion rapida: la demo en WebAssembly permite a un equipo probar el pipeline sobre imagenes reales antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no requiere GPU.
- VRAM estimada: no aplica (ejecucion en CPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,1 GB y la inferencia es en CPU.
- Despliegue: SDK de Python (`ocr_thai_receipt`) instalado desde el snapshot descargado con `huggingface_hub`; opcion de demo en navegador con WebAssembly y Node.js 22 LTS (22.13 o superior).
- Latencia: el propio modelo expone `elapsed_ms` por ticket procesado; no se publican cifras agregadas de throughput.
- Almacenamiento: unos 0,1 GB para el snapshot completo del modelo y SDK.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de modelos alternativos en la informacion proporcionada. Como referencia cualitativa, el sistema se apoya en componentes de OCR genericos como OpenThai, AksonOCR y PaddleOCR, que pueden usarse por separado, pero no se aportan cifras de rendimiento comparativo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Thai Receipt OCR (satjawat) | no disponible | no aplica | component-specific | Hugging Face (repo + SDK + demo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tickets recortados, borrosos o con impresion tenue pueden producir campos faltantes, importes incorrectos o un rechazo completo del documento.
- La comprobacion de validez puede rechazar imagenes validas; hay que usar `predict_debug` y comprobar `is_receipt` para interpretar correctamente los resultados vacios.
- Los importes y numeros de identificacion fiscal extraidos deben verificarse contra la imagen original antes de usarlos en contabilidad.
- Cobertura linguistica limitada a tailandes e ingles; no se garantiza funcionamiento con otros idiomas.
- La licencia es especifica por componente: el SDK y OpenThai son Apache-2.0, el clasificador MiniLM es MIT, y el resto de activos se rigen por NOTICE-project. Es imprescindible revisar ese aviso antes de un uso comercial.
- No se publican datos de sesgo, tasas de alucinacion ni evaluacion formal de precision; la fiabilidad depende del componente OCR subyacente.
- El proyecto depende de Python 3.10 o superior y de versiones concretas de Node.js para la demo web; cambios de version pueden romper la instalacion.
- El repositorio es pequeno (0,1 GB) y con pocas descargas (147) y ningun "like" en el momento de la consulta, lo que sugiere un proyecto joven sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/ocr-thai-receipt
- Demo en Spaces: https://huggingface.co/spaces/satjawat/thai-receipt-ocr-demo
- Aviso de licencia del proyecto: https://huggingface.co/satjawat/thai-receipt-ocr/blob/main/NOTICE-project
- Licencia del SDK y OpenThai (referenciada en la model card): LICENSE y NOTICE dentro del repositorio
- Model card original de MiniLM (referenciada): notices/minilm-original-model-card.md
